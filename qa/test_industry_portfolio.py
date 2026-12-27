"""Integration smoke test for SCRF portfolio. Requires Python Playwright + Chromium.
Usage: python test_industry_portfolio.py [--require-all] [--http]
"""
import argparse, contextlib, os, threading
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, urljoin
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parent.parent
OUT=Path(__file__).resolve().parent/'generated'
OUT.mkdir(exist_ok=True)
APPS={'fieldquote':'FieldQuote','tickettriage':'TicketTriage','invoicecheck':'InvoiceCheck','stocksignal':'StockSignal','studysprint':'StudySprint','clipkit':'ClipKit','qualitylog':'QualityLog','clinicflow':'ClinicFlow','volunteermatch':'VolunteerMatch','propertycompare':'PropertyCompare','shiftboard':'ShiftBoard'}
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args): pass
@contextlib.contextmanager
def serve(enabled):
    if not enabled:
        yield (ROOT/'index.html').as_uri(); return
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(QuietHandler,directory=ROOT))
    thread=threading.Thread(target=server.serve_forever,daemon=True); thread.start()
    try: yield f'http://127.0.0.1:{server.server_port}/index.html'
    finally: server.shutdown(); server.server_close()

def run(browser, url, require_all):
    transport='HTTP' if url.startswith('http') else 'file'
    context=browser.new_context(viewport={'width':1440,'height':1000},device_scale_factor=1)
    page=context.new_page(); errors=[]; page.on('pageerror',lambda err:errors.append(str(err)))
    page.goto(url)
    assert page.title()=='SCRF — Practical software. Real problems.'
    assert page.locator('#work .project').count()==4
    assert page.locator('#lab-grid article:visible').count()==11
    assert page.locator('#lab-grid article h3').all_text_contents()==list(APPS.values())
    demos=page.locator('#lab-grid [data-status=demo]').count()
    if require_all: assert demos==11, f'Expected all 11 present: {demos}'
    assert page.locator('#lab-grid .lab-demo').count()==demos
    assert page.locator('#lab-grid [data-status=planned]').count()==11-demos
    assert page.locator('#lab-grid .lab-preview img').count()==demos
    previews=page.evaluate('''async () => { const images=Array.from(document.querySelectorAll('.lab-preview img')); images.forEach(img=>img.loading='eager'); await Promise.all(images.map(img=>img.decode())); return images.map(img=>[img.getAttribute('src'),img.naturalWidth]); }''')
    assert all(width>0 and (ROOT/src).is_file() for src,width in previews), previews
    print(f'PASS {transport}: {demos} actual app screenshots loaded and decoded.')
    for width,height in [(1440,1000),(1024,900),(768,1000),(390,844),(360,800),(320,640)]:
        page.set_viewport_size({'width':width,'height':height}); page.goto(url)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'Horizontal overflow at {width}'
        for group,n in [('operations',4),('business',3),('people',4),('all',11)]:
            page.locator(f'[data-filter={group}]').click()
            assert page.locator('#lab-grid article:visible').count()==n
            assert page.locator(f'[data-filter={group}]').get_attribute('aria-pressed')=='true'
            assert page.locator('#lab-count').text_content()==f'{n} industry apps'
        for link in page.locator('a[href^="#"]').all():
            assert page.locator(link.get_attribute('href')).count()==1
        for link in page.locator('a[href^="https://"]').all():
            assert urlparse(link.get_attribute('href')).hostname=='github.com'
            assert 'noopener' in link.get_attribute('rel')
        if transport=='file' and width in (1440,390) and (require_all or demos==0):
            page.evaluate('''async ()=>{const images=Array.from(document.querySelectorAll('.lab-preview img'));images.forEach(img=>img.loading='eager');await Promise.all(images.map(img=>img.decode()));}''')
            page.evaluate('window.scrollTo({top:0,behavior:"instant"})');page.screenshot(path=OUT/f'portfolio-{width}-hero.png')
            page.locator('#industry').scroll_into_view_if_needed();page.evaluate('document.querySelector("#industry").scrollIntoView({block:"start",behavior:"instant"})');page.screenshot(path=OUT/f'portfolio-{width}-industry.png')
            page.locator('#industry').screenshot(path=OUT/f'portfolio-{width}-industry-full.png')
            page.screenshot(path=OUT/f'portfolio-{width}-full.png',full_page=True)
        print(f'PASS {transport} {width}×{height}: all cards, category filters, accessible state, anchors, no horizontal overflow.')
    assert not errors, errors
    for slug,name in APPS.items():
        page.set_viewport_size({'width':1440,'height':1000});page.goto(url)
        card=page.locator(f'[data-app={slug}]');link=card.locator('.lab-demo')
        if not link.count():
            assert not require_all;continue
        assert link.get_attribute('href')==f'apps/{slug}/index.html'
        assert (ROOT/f'apps/{slug}/index.html').is_file()
        assert (ROOT/f'apps/{slug}/README.md').is_file()
        errors.clear();link.click();page.wait_for_load_state('domcontentloaded');page.wait_for_timeout(150)
        assert urlparse(page.url).path.endswith(f'/apps/{slug}/index.html'), page.url
        assert name.lower().replace(' ','') in (page.title()+' '+page.locator('h1').all_text_contents().__str__()).lower().replace(' ',''),(name,page.title())
        assert page.locator('body').inner_text().strip(),name
        assert not errors,(name,errors)
        page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(80)
        overflow=page.evaluate('document.documentElement.scrollWidth > innerWidth')
        assert not overflow,(name,'mobile overflow')
        back=page.locator('a[href^="../../index.html"]')
        assert back.count(),(name,'missing portfolio backlink')
        back.first.click();page.wait_for_load_state('domcontentloaded');assert urlparse(page.url).path.endswith('/index.html') and '/apps/' not in urlparse(page.url).path,page.url
        assert not errors,(name,errors)
        print(f'PASS {transport} {name}: card launches working entrypoint, no unhandled error or mobile overflow, portfolio backlink works.')
    return demos

def run_nojs(browser,url,demos):
    transport='HTTP' if url.startswith('http') else 'file'
    context=browser.new_context(java_script_enabled=False,viewport={'width':390,'height':844});page=context.new_page();page.goto(url)
    assert page.locator('#lab-grid article:visible').count()==11
    assert page.locator('#lab-grid .lab-demo').count()==demos
    print(f'PASS {transport} JavaScript disabled: all 11 cards remain visible, {demos} verified demo links accessible.')
    context.close()

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--require-all',action='store_true');parser.add_argument('--http',action='store_true');args=parser.parse_args()
    with sync_playwright() as p:
        executable=os.environ.get('CHROME_BIN')
        def launch():
            return p.chromium.launch(**({'executable_path':executable} if executable else {}),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--single-process','--no-zygote','--disable-gpu'])
        for enabled in ([False,True] if args.http else [False]):
            with serve(enabled) as url:
                browser=launch();demos=run(browser,url,args.require_all);browser.close()
                browser=launch();run_nojs(browser,url,demos);browser.close()
