"""Customer walkthrough and free-core onboarding checks (no external navigation)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent.parent
names={'fieldquote':'RateRift','tickettriage':'TaskTrace','invoicecheck':'PayPulse','stocksignal':'StockSync','studysprint':'LearnLink','clipkit':'FrameFlux','qualitylog':'CheckChain','clinicflow':'CareCore','volunteermatch':'CrewCast','propertycompare':'SpaceScan','shiftboard':'ShiftStack','tradetag':'TradeTag'}
with sync_playwright() as pw:
    executable=os.environ.get('CHROME_BIN')
    b=pw.chromium.launch(**({'executable_path':executable} if executable else {}),headless=True,args=['--no-sandbox','--single-process','--no-zygote','--disable-dev-shm-usage','--disable-gpu'])
    p=b.new_page(viewport={'width':390,'height':844});errors=[];p.on('pageerror',lambda e: errors.append(str(e)))
    for slug,name in names.items():
        p.goto((root/'apps'/slug/'index.html').as_uri());assert name in p.title();assert name in p.locator('h1').first.inner_text()
        p.locator('.scrf-start summary').click();assert p.locator('.scrf-start').get_attribute('open') is not None
        assert p.locator('.scrf-start ol li').count()==4;assert p.locator('.scrf-guide-link').is_visible()
        assert p.locator('.scrf-guide-link').get_attribute('href').startswith('https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),slug
        p.set_viewport_size({'width':320,'height':720});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),slug
        p.set_viewport_size({'width':390,'height':844});print('PASS',name,'four-step guide, mobile 390/320px, scoped custom-build link',flush=True)
        if slug=='fieldquote':p.screenshot(path=str(root/'qa'/'raterift-guide-mobile.png'),full_page=False)
    p.goto((root/'guide.html').as_uri());assert p.locator('.guide-card').count()==12;assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    for link in p.locator('.guide-card a.button').all():
        assert (root/link.get_attribute('href')).is_file()
    p.screenshot(path=str(root/'qa'/'business-guide-mobile.png'),full_page=True)
    p.set_viewport_size({'width':1440,'height':1000});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    p.screenshot(path=str(root/'qa'/'business-guide-desktop.png'),full_page=False)
    assert not errors,errors
    print('PASS business guide: 12 functional local routes, mobile/desktop, no JS errors.');b.close()
