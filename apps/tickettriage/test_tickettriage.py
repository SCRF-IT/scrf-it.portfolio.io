"""TicketTriage rule and UI regression tests. Run: python test_tickettriage.py"""
import csv
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).parent
args=["--no-sandbox","--disable-dev-shm-usage","--single-process","--no-zygote","--disable-gpu"]
chromium=os.environ.get("CHROMIUM_PATH") or ("/tmp/chromium" if Path("/tmp/chromium").exists() else None)

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=chromium,headless=True,args=args)
    page=browser.new_page(viewport={"width":1440,"height":1050},device_scale_factor=1,accept_downloads=True)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("dialog",lambda d:d.accept())
    page.goto((ROOT/"index.html").as_uri())
    page.evaluate("localStorage.removeItem('scrf.tickettriage.v1')")
    page.reload()
    assert page.locator("#rows tr").count()==10
    assert page.locator("#statCritical").inner_text()=="2"
    assert page.locator("#statHigh").inner_text()=="2"
    assert page.locator("#detailId").inner_text()=="SD-1042"
    page.screenshot(path=str(ROOT/"screenshot.png"),full_page=False)
    expected={
        "SD-1042":("Availability","P1"), "SD-1043":("Security","P1"),
        "SD-1044":("Access","P2"),"SD-1045":("Performance","P2"),
        "SD-1046":("Billing","P3"),"SD-1047":("Access","P4"),
        "SD-1048":("Bug","P3"),"SD-1049":("General","P4"),
        "SD-1050":("Bug","P3"),"SD-1051":("Access","P4"),
    }
    actual=page.evaluate("() => Object.fromEntries(TicketTriage.sampleTickets().map(t=>[t.ticket_id,[t.category,t.priority]]))")
    assert actual=={k:list(v) for k,v in expected.items()},actual
    test_csv='\ufeffticket_id,subject,description\r\n"A1","Quoted, subject","A multiline\nfield with ""quotes"""\r\n'
    result=page.evaluate("(raw)=>TicketTriage.parseTicketCSV(raw)",test_csv)
    assert result[0]["subject"]=="Quoted, subject" and result[0]["description"]=='A multiline\nfield with "quotes"'
    for invalid in ('id,subject\n1,test','ticket_id,subject,description\na,hello','ticket_id,subject,description\na,"broken,desc','ticket_id,subject,description\na,s,d\nA,s,d'):
        assert page.evaluate("(raw)=>{try{TicketTriage.parseTicketCSV(raw);return false}catch(e){return true}}",invalid)
    formula_export=page.evaluate("""()=>TicketTriage.makeExport([TicketTriage.makeTicket({ticket_id:"A1",subject:"=SUM(A1)",description:"x",requestor:"",created_at:""})])""")
    assert "\"'=SUM(A1)\"" in formula_export
    print("PASS sample rule outcomes (10/10); quoted multiline CSV, BOM, malformed/missing headers, duplicate IDs, formula-safe export.")
    page.locator('[data-quick="P1"]').click()
    assert page.locator("#rows tr").count()==2
    page.locator('[data-quick="all"]').click()
    page.locator("#search").fill("duplicate")
    assert page.locator("#rows tr").count()==1 and page.locator("#detailId").inner_text()=="SD-1046"
    page.locator("#search").fill("")
    page.locator("#category").select_option("Security")
    assert page.locator("#rows tr").count()==1 and page.locator("#detailId").inner_text()=="SD-1043"
    page.locator('[data-quick="all"]').click()
    page.get_by_role("button",name="Review SD-1042: Multiple users report portal outage").click()
    page.locator("#editCategory").select_option("Bug")
    page.locator("#editPriority").select_option("P2")
    page.locator("#save").click()
    assert page.locator("#reviewNote").inner_text().startswith("Human override")
    assert page.locator("#statCritical").inner_text()=="1"
    page.locator("#escalate").click()
    assert page.locator("#statEsc").inner_text()=="1"
    assert page.locator("#detailStatus").inner_text()=="Escalated"
    page.reload()
    assert page.locator("#statEsc").inner_text()=="1"
    page.locator('[data-quick="Escalated"]').click()
    assert page.locator("#rows tr").count()==1
    assert page.locator("#editCategory").input_value()=="Bug" and page.locator("#editPriority").input_value()=="P2"
    with page.expect_download() as dl:
        page.locator("#export").click()
    dl.value.save_as(str(ROOT/"example-escalated-export.csv"))
    with (ROOT/"example-escalated-export.csv").open(encoding="utf-8-sig",newline="") as f:
        exported=list(csv.DictReader(f))
    assert len(exported)==1 and exported[0]["ticket_id"]=="SD-1042"
    assert exported[0]["suggested_priority"]=="P1" and exported[0]["priority"]=="P2" and exported[0]["status"]=="Escalated" and exported[0]["human_override"]=="yes"
    page.locator("#restore").click()
    assert page.locator("#editCategory").input_value()=="Availability"
    assert page.locator("#editPriority").input_value()=="P1"
    assert page.locator("#detailStatus").inner_text()=="Escalated"
    print("PASS quick/search/category filters, human override, escalation, persistence, filtered CSV download and original-rule restore.")
    page.locator("#upload").set_input_files({"name":"bad.csv","mimeType":"text/csv","buffer":b"wrong,header\nabc,xyz\n"})
    page.locator("#error").wait_for(state="visible")
    assert "current queue unchanged" in page.locator("#error").inner_text() and page.locator("#statEsc").inner_text()=="1"
    page.locator("#upload").set_input_files(str(ROOT/"example-tickets.csv"))
    page.wait_for_function("document.getElementById('status').textContent.includes('10 ticket(s) imported')")
    assert page.locator("#rows tr").count()==10 and page.locator("#statEsc").inner_text()=="0"
    page.locator("#search").fill("nonexistent ticket")
    assert page.locator("#export").is_disabled() and page.locator("#noRows").is_visible()
    page.locator("#sample").click()
    assert page.locator("#rows tr").count()==10
    with page.expect_download() as sample_download:
        page.locator("#downloadSample").click()
    assert sample_download.value.suggested_filename=="tickettriage-example.csv"
    print("PASS invalid import preserves queue; valid example CSV import/reset; empty filter and example download.")
    for width in (1440,1024,760,390,360,320):
        page.set_viewport_size({"width":width,"height":844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),f"overflow at {width}"
        assert page.locator("#rows tr").count()==10
        if width==390:
            page.screenshot(path=str(ROOT/"screenshot-mobile.png"),full_page=True)
            page.get_by_role("button",name="Review SD-1042: Multiple users report portal outage").click()
            assert page.evaluate("document.activeElement.id")=="detail-heading"
    assert not errors,errors
    print("PASS responsive widths 1440, 1024, 760, 390, 360 and 320; mobile detail focus; no JS errors.")
    browser.close()
