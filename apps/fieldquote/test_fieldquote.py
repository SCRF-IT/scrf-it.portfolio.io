"""FieldQuote computation and UI regression tests. Run: python test_fieldquote.py"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent
args = ["--no-sandbox", "--disable-dev-shm-usage", "--single-process", "--no-zygote", "--disable-gpu"]
chromium = os.environ.get("CHROMIUM_PATH") or ("/tmp/chromium" if Path("/tmp/chromium").exists() else None)

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=chromium, headless=True, args=args)
    page = browser.new_page(viewport={"width": 1440, "height": 1050}, device_scale_factor=1)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("dialog", lambda d: d.accept())
    page.goto((ROOT / "index.html").as_uri())
    page.evaluate("localStorage.removeItem('scrf.fieldquote.v1')")
    page.reload()
    assert page.locator("#lines .line-item").count() == 4
    assert page.locator("#pSubtotal").inner_text() == "$492.50"
    assert page.locator("#pTax").inner_text() == "$39.40"
    assert page.locator("#pTotal").inner_text() == "$531.90"
    assert page.get_by_role("button",name="Print / save PDF").is_enabled()
    page.screenshot(path=str(ROOT/"screenshot.png"), full_page=False)
    page.emulate_media(media="print")
    assert page.locator(".editor").is_hidden() and page.locator("#paper").is_visible()
    page.pdf(path=str(ROOT/"example-quote.pdf"), format="A4", print_background=True)
    page.emulate_media(media="screen")
    result=page.evaluate("""() => FieldQuote.calculate([{qty:"1.01",rate:"0.50"},{qty:"1",rate:"0.49"}], "0.50")""")
    assert result["amounts"]==[51,49] and result["subtotal"]==100 and result["tax"]==1 and result["total"]==101
    assert page.evaluate("""() => FieldQuote.calculate([{qty:"1.001", rate:"10"}],"8").valid""") is False
    assert page.evaluate("""() => FieldQuote.calculate([{qty:"0", rate:"10"}],"8").valid""") is False
    assert page.evaluate("""() => FieldQuote.calculate([{qty:"1", rate:"0"}],"0").valid""") is True
    assert page.evaluate("""() => FieldQuote.calculate([{qty:"1", rate:"10"}],"101").valid""") is False
    print("PASS integer cent rounding, quantities, zero-rate and tax bounds.")
    page.locator("#qty-0").fill("2.75")
    assert page.locator("#pTotal").inner_text()=="$487.35"
    page.locator("#tax").fill("0")
    assert page.locator("#pTotal").inner_text()=="$451.25"
    page.reload()
    assert page.locator("#qty-0").input_value()=="2.75"
    assert page.locator("#pTotal").inner_text()=="$451.25"
    page.locator("#rate-0").fill("-1")
    assert page.locator("#print").is_disabled() and page.locator("#errors").is_visible()
    assert page.locator("#pTotal").inner_text()=="—"
    page.locator("#rate-0").fill("50.00")
    assert page.locator("#print").is_enabled()
    page.locator("#add").click()
    assert page.locator("#lines .line-item").count()==5 and page.locator("#print").is_disabled()
    page.locator("#desc-4").fill("Sample extra item")
    page.locator("#rate-4").fill("10.75")
    assert page.locator("#print").is_enabled()
    page.get_by_role("button",name="Remove item 5").click()
    assert page.locator("#lines .line-item").count()==4 and page.locator("#print").is_enabled()
    page.locator("#clear").click()
    assert page.locator("#lines .line-item").count()==1 and page.locator("#print").is_disabled()
    page.locator("#sample").click()
    assert page.locator("#pTotal").inner_text()=="$531.90"
    page.evaluate("window.print = () => { window._printed = true; }")
    page.locator("#print").click()
    assert page.evaluate("window._printed") is True
    print("PASS live editing, tax, persistence, invalid-input gating, add/remove, blank/example, print action and generated PDF.")
    for width in (1440,1024,760,390,360,320):
        page.set_viewport_size({"width":width,"height":844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),f"overflow at {width}"
        assert page.locator("#pTotal").inner_text()=="$531.90"
        if width==390: page.screenshot(path=str(ROOT/"screenshot-mobile.png"),full_page=True)
    assert not errors,errors
    print("PASS responsive widths 1440, 1024, 760, 390, 360 and 320; no JS errors.")
    browser.close()
