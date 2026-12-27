"""Real browser test; run: python test_browser.py. Set CHROMIUM_PATH as needed."""
from pathlib import Path
import os
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright, expect
HERE=Path(__file__).resolve().parent
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(("127.0.0.1",0),partial(Quiet,directory=HERE))
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH","/tmp/chromium"),args=["--no-sandbox","--disable-dev-shm-usage","--single-process","--no-zygote","--disable-gpu"])
    page=browser.new_page(viewport={"width":1440,"height":1050},accept_downloads=True)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto(f"http://127.0.0.1:{server.server_port}/index.html")
    def text(sel): return page.locator(sel).inner_text()
    assert text("#listingCount")=="4"
    assert text("#comparableCount")=="3"
    assert page.evaluate("()=>{const x=scoreListings([{cost:100,commute:10,space:200,beds:1},{cost:200,commute:20,space:100,beds:0},{cost:null,commute:10,space:200,beds:1}],{cost:1,commute:1,space:1,beds:1}).scored;return x[0].score===100&&x[1].score===0&&x[2].score===null}")
    page.screenshot(path=str(HERE/"desktop.png"),full_page=True)
    page.locator("#sort").select_option("cost")
    assert "Maple Loft" in page.locator("#cards article").first.inner_text()
    page.locator("#w-space").focus()
    page.keyboard.press("Home")
    assert text("#comparableCount")=="4"
    page.locator("#resetWeights").click()
    assert text("#comparableCount")=="3"
    for id,val in [("name","Test listing"),("cost","1000"),("commute","15"),("space","800"),("beds","1")]:page.locator("#"+id).fill(val)
    page.locator("#saveListing").click()
    expect(page.locator("#listingCount")).to_have_text("5")
    row=page.locator("#rows tr").filter(has_text="Test listing")
    row.get_by_text("Edit",exact=True).click()
    page.locator("#space").fill("900")
    page.locator("#saveListing").click()
    assert "900" in row.inner_text()
    row.get_by_text("Remove",exact=True).click()
    assert text("#listingCount")=="4"
    page.get_by_text("Import a CSV (adds rows)").click()
    page.locator("#file").set_input_files({"name":"valid.csv","mimeType":"text/csv","buffer":b'name,cost,commute,space,beds\n"Comma, Name",1000,30,,1\n'})
    page.locator("#import").click()
    expect(page.locator("#listingCount")).to_have_text("5")
    page.locator("#file").set_input_files({"name":"bad.csv","mimeType":"text/csv","buffer":b'name,cost,commute,space,beds\nBad,-24,10,300,1\n'})
    page.locator("#import").click()
    expect(page.locator("#message")).to_contain_text("Invalid monthly cost")
    expect(page.locator("#listingCount")).to_have_text("5")
    page.reload()
    expect(page.locator("#listingCount")).to_have_text("5")
    with page.expect_download() as d: page.locator("#export").click()
    report=Path(d.value.path()).read_text()
    assert "Comma, Name" in report and "NR" in report and "Cost weight" in report
    page.locator("#reset").click()
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    page.screenshot(path=str(HERE/"mobile.png"),full_page=True)
    assert not errors,errors
    browser.close()
server.shutdown()
server.server_close()
print("PASS: core browser interactions, export, persistence, 390px mobile layout, no JavaScript exceptions.")
