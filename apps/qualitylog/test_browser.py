"""Browser integration test against the real standalone page."""
import csv
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

HERE = Path(__file__).resolve().parent
CHROME = os.environ.get("CHROMIUM_EXECUTABLE", "/tmp/chromium" if Path("/tmp/chromium").exists() else "/usr/bin/chromium")

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-dev-shm-usage", "--single-process", "--no-zygote", "--disable-gpu"])
        page = browser.new_page(viewport={"width": 1440, "height": 1050}, accept_downloads=True)
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.on("dialog", lambda d: d.accept())
        page.goto((HERE / "index.html").as_uri())
        expect(page.locator("#inspected")).to_have_text("880")
        expect(page.locator("#defective")).to_have_text("35")
        expect(page.locator("#rate")).to_have_text("4.0%")
        expect(page.locator("#top-defect")).to_have_text("Surface")
        expect(page.locator(".chart-row").last).to_contain_text("100.0%")
        assert page.evaluate("aggregate([]).rate") == 0
        assert page.evaluate("validate({batch:'A',date:'2026-02-31',units:5,bad:0,category:'None'})")
        assert page.evaluate("validate({batch:'A',date:'2026-02-01',units:5.5,bad:0,category:'None'})")
        assert page.evaluate("validate({batch:'A',date:'2026-02-01',units:5,bad:0,category:'Surface'})")
        page.locator("#filter").select_option("BX-020")
        expect(page.locator("#inspected")).to_have_text("200")
        expect(page.locator("#defective")).to_have_text("17")
        expect(page.locator("#rows tr")).to_have_count(2)
        with page.expect_download() as dl:
            page.locator("#export").click()
        with open(dl.value.path(), newline="") as f:
            report = list(csv.reader(f))
        assert len(report) == 3 and report[1][0] == "BX-020"
        page.locator("#filter").select_option("")
        page.locator("#batch").fill("TEST-001")
        page.locator("#date").fill("2026-12-22")
        page.locator("#units").fill("10")
        page.locator("#bad").fill("11")
        page.locator("#category").select_option("Surface")
        page.locator("#save").click()
        expect(page.locator("#form-message")).to_contain_text("between 0 and units inspected")
        page.locator("#bad").fill("2")
        page.locator("#save").click()
        expect(page.locator("#inspected")).to_have_text("890")
        expect(page.locator("#defective")).to_have_text("37")
        page.get_by_role("button", name="Edit TEST-001 Surface").click()
        page.locator("#bad").fill("0")
        page.locator("#category").select_option("None")
        page.locator("#save").click()
        expect(page.locator("#defective")).to_have_text("35")
        page.reload()
        expect(page.locator("#inspected")).to_have_text("890")
        page.get_by_role("button", name="Remove TEST-001 None").click()
        expect(page.locator("#inspected")).to_have_text("880")
        page.locator("#clear").click()
        expect(page.locator("#inspected")).to_have_text("0")
        expect(page.locator("#export")).to_be_disabled()
        page.reload()
        expect(page.locator("#rows")).to_contain_text("No records yet")
        page.locator("#sample").click()
        expect(page.locator("#inspected")).to_have_text("880")
        assert not errors, errors
        page.screenshot(path=str(HERE / "screenshot.png"), full_page=True)
        page.set_viewport_size({"width": 390, "height": 844})
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        page.screenshot(path=str(HERE / "screenshot-mobile.png"), full_page=True)
        browser.close()
    print("PASS CheckChain: sample metrics, Pareto, input validation, filter/export, add/edit/remove, persistence, clear/reset, mobile, no page errors.")

if __name__ == "__main__":
    run()
