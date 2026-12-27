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
    assert text("#taskMetric")=="3/6"
    assert text("#menuMetric")=="2"
    assert text("#noteMetric")=="2"
    page.screenshot(path=str(HERE/"desktop.png"),full_page=True)
    page.locator('[data-task="t4"]').check()
    assert text("#taskMetric")=="4/6"
    assert page.locator("#progress").get_attribute("aria-valuenow")=="67"
    page.locator('[data-menu="m3"]').select_option("Available")
    assert text("#menuMetric")=="1"
    page.locator("#menuFilter").select_option("exceptions")
    assert page.locator("#menu article").count()==1
    page.locator('[data-note-text="n1"]').fill("Check backup boxes.")
    page.locator('[data-note-status="n1"]').select_option("Resolved")
    assert text("#noteMetric")=="1"
    page.locator("#noteText").fill("Added test handoff.")
    page.locator("#noteForm button").click()
    assert text("#noteMetric")=="2"
    page.locator("#taskName").fill("Check front counter")
    page.locator("#taskForm button").click()
    assert text("#taskMetric")=="4/7"
    page.locator("#itemName").fill("Mocktail")
    page.locator("#menuForm button").click()
    assert page.locator("#menu").get_by_text("Mocktail").is_visible()
    page.locator("#shiftName").fill("Lunch service")
    page.locator("#shiftForm button").click()
    page.reload()
    assert text("#shiftTitle")=="Lunch service"
    assert text("#taskMetric")=="4/7"
    assert page.locator('[data-note-text="n1"]').input_value()=="Check backup boxes."
    with page.expect_download() as d: page.locator("#export").click()
    report=Path(d.value.path()).read_text()
    assert "[x] Front of house — Review reservations with floor team" in report and "Check backup boxes." in report and "Mocktail" in report
    page.locator("#reset").click()
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    page.screenshot(path=str(HERE/"mobile.png"),full_page=True)
    assert not errors,errors
    browser.close()
server.shutdown()
server.server_close()
print("PASS: core browser interactions, export, persistence, 390px mobile layout, no JavaScript exceptions.")
