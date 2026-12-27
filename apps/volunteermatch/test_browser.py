"""Real browser test; run: python test_browser.py. Set CHROMIUM_PATH as needed."""
from pathlib import Path
import os
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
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
    assert text("#volCount")=="5"
    assert text("#filled")=="7/8",text("#filled")
    assert text("#unfilled")=="1"
    assert page.evaluate("()=>{const a=autoMatch(SAMPLE.volunteers,SAMPLE.shifts);return JSON.stringify(a)===JSON.stringify(autoMatch(SAMPLE.volunteers,SAMPLE.shifts))&&Object.entries(a).every(([id,ids])=>ids.length===new Set(ids).size&&ids.every(v=>eligible(SAMPLE.volunteers.find(x=>x.id===v),SAMPLE.shifts.find(s=>s.id===id),a,SAMPLE.shifts)))}")
    page.screenshot(path=str(HERE/"desktop.png"),full_page=True)
    page.locator('[data-action="unassign"][data-shift="s1"]').first.click()
    assert text("#filled")=="6/8"
    page.locator("#assign-s1").select_option(index=1)
    page.locator('[data-action="assign"][data-shift="s1"]').click()
    assert text("#filled")=="7/8"
    page.locator("#sTitle").fill("Invalid interval")
    page.locator("#sStart").fill("14:00")
    page.locator("#sEnd").fill("13:00")
    page.locator("#shiftForm button").click()
    assert "valid same-day" in text("#message")
    page.locator("#vName").fill("Test helper")
    page.locator("#vSkills").fill("First aid")
    page.locator("#volForm button").click()
    page.locator("#auto").click()
    assert text("#filled")=="8/8"
    page.reload()
    assert text("#volCount")=="6"
    with page.expect_download() as d: page.locator("#export").click()
    report=Path(d.value.path()).read_text()
    assert "Welcome & safety" in report and "Test helper" in report
    page.locator("#reset").click()
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    page.screenshot(path=str(HERE/"mobile.png"),full_page=True)
    assert not errors,errors
    browser.close()
server.shutdown()
server.server_close()
print("PASS: core browser interactions, export, persistence, 390px mobile layout, no JavaScript exceptions.")
