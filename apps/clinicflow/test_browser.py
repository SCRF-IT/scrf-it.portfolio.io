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
        expect(page.locator("#visits")).to_have_text("6")
        expect(page.locator("#capacity")).to_have_text("31.9%")
        expect(page.locator("#minutes")).to_contain_text("345")
        expect(page.locator("#conflicts")).to_have_text("2")
        expect(page.locator("#wait")).to_have_text("12.5m")
        assert page.evaluate("conflictPairs([{id:'a',start:'08:00',duration:30,date:'2026-12-21',provider:'A',room:'R1'},{id:'b',start:'08:30',duration:30,date:'2026-12-21',provider:'A',room:'R1'}]).length") == 0
        assert page.evaluate("conflictPairs([{id:'a',start:'08:00',duration:30,date:'2026-12-21',provider:'A',room:'R1'},{id:'b',start:'08:10',duration:30,date:'2026-12-22',provider:'A',room:'R1'}]).length") == 0
        assert page.evaluate("summary([]).avg") is None
        expect(page.locator("#flags li")).to_have_count(2)
        with page.expect_download() as dl:
            page.locator("#export").click()
        with open(dl.value.path(), newline="") as f:
            rows = list(csv.reader(f))
        assert len(rows) == 8 and rows[1][10] == "12" and "Room 2" in rows[2][-1]
        page.locator("#visit").fill("TEST-008")
        page.locator("#start").fill("16:55")
        page.locator("#duration").fill("30")
        page.locator("#save").click()
        expect(page.locator("#form-message")).to_contain_text("Schedule within 08:00–17:00")
        page.locator("#start").fill("11:00")
        page.locator("#duration").fill("30")
        page.locator("#arrival").fill("10:55")
        page.locator("#service").fill("10:50")
        page.locator("#save").click()
        expect(page.locator("#form-message")).to_contain_text("check-in time")
        page.locator("#service").fill("11:05")
        page.locator("#status").select_option("Complete")
        page.locator("#save").click()
        expect(page.locator("#visits")).to_have_text("7")
        expect(page.locator("#minutes")).to_contain_text("375")
        expect(page.locator("#wait")).to_have_text("11.7m")
        page.get_by_role("button", name="Edit TEST-008").click()
        page.locator("#status").select_option("Cancelled")
        page.locator("#save").click()
        expect(page.locator("#visits")).to_have_text("6")
        expect(page.locator("#wait")).to_have_text("12.5m")
        page.reload()
        expect(page.locator("#rows tr")).to_have_count(8)
        page.get_by_role("button", name="Remove TEST-008").click()
        expect(page.locator("#rows tr")).to_have_count(7)
        page.locator("#day").fill("2026-12-22")
        expect(page.locator("#visits")).to_have_text("0")
        expect(page.locator("#export")).to_be_disabled()
        page.locator("#day").fill("2026-12-21")
        expect(page.locator("#visits")).to_have_text("6")
        page.locator("#clear").click()
        expect(page.locator("#visits")).to_have_text("0")
        page.reload()
        expect(page.locator("#rows")).to_contain_text("No visits scheduled")
        page.locator("#sample").click()
        expect(page.locator("#visits")).to_have_text("6")
        assert not errors, errors
        page.screenshot(path=str(HERE / "screenshot.png"), full_page=True)
        page.set_viewport_size({"width": 390, "height": 844})
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        page.screenshot(path=str(HERE / "screenshot-mobile.png"), full_page=True)
        browser.close()
    print("PASS ClinicFlow: sample metrics, time/overlap rules, conflict reports, valid/invalid add/edit/remove, CSV, date filter, persistence, clear/reset, mobile, no page errors.")

if __name__ == "__main__":
    run()
