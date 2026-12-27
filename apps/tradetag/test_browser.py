from pathlib import Path
from playwright.sync_api import sync_playwright
import os,csv
here=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox','--single-process','--no-zygote','--disable-dev-shm-usage','--disable-gpu'])
    page=b.new_page(viewport={'width':1440,'height':1050},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((here/'index.html').as_uri());assert page.locator('#net').inner_text()=='$11.71';assert page.locator('#feeOut').inner_text()=='$3.24'
    page.screenshot(path=str(here/'screenshot.png'),full_page=True)
    page.locator('#price').fill('40.00');assert page.locator('#net').inner_text()=='$24.80'
    page.locator('#fee').fill('101');assert not page.locator('#csv').is_enabled()
    page.locator('#fee').fill('13.00');page.locator('#title').fill('=Test title')
    with page.expect_download() as e:page.locator('#csv').click()
    report=e.value.path();rows=list(csv.reader(open(report,encoding='utf-8')));assert rows[1][0]=="'=Test title";assert rows[1][-1]=='24.80'
    with page.expect_download() as e:page.locator('#txt').click()
    assert '=Test title' in Path(e.value.path()).read_text()
    page.locator('#clear').click();assert not page.locator('#txt').is_enabled()
    page.locator('#sample').click();assert page.locator('#net').inner_text()=='$11.71'
    for width in (390,320):
        page.set_viewport_size({'width':width,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
        if width==390:page.screenshot(path=str(here/'screenshot-mobile.png'),full_page=True)
    page.locator('.guide summary').click();assert page.locator('.guide-body li').count()==4;assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    assert not errors,errors; b.close()
print('PASS TradeTag sample margin, live edit, invalid fee, listing TXT, CSV formula-safe text and margin, blank/reset, 390/320px, guide, no JS errors.')
