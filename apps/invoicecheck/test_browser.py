from pathlib import Path
from playwright.sync_api import sync_playwright
import os, csv
base=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--single-process','--no-zygote','--disable-gpu'])
 page=b.new_page(viewport={'width':1440,'height':1050},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((base/'index.html').as_uri());assert page.locator('#billed').inner_text()=='$3,360.00';assert page.locator('#matched').inner_text()=='$2,240.00';assert page.locator('#open').inner_text()=='$1,170.00';assert page.locator('#overdue').inner_text()=='$500.00';assert page.locator('#exception-count').inner_text()=='5';assert page.locator('#rows tr').count()==7
 page.screenshot(path=str(base/'screenshot.png'),full_page=True)
 page.locator('#filter').select_option('partial');assert page.locator('#rows tr').count()==1;assert 'INV-1002' in page.locator('#rows').inner_text();page.locator('#filter').select_option('duplicate');assert page.locator('#rows tr').count()==2
 with page.expect_download() as d:page.locator('#export').click()
 rows=list(csv.reader(open(d.value.path(),newline='')));assert len(rows)==15 and any(r[0]=='exception' and r[1]=='PAY-3004' for r in rows)
 page.locator('#invoices').fill('bad');assert not page.locator('#results').is_visible();page.locator('#reconcile').click();assert page.locator('#error').is_visible();assert 'columns' in page.locator('#error').inner_text();page.locator('#load-sample').click();assert page.locator('#results').is_visible()
 out=page.evaluate('''()=>InvoiceCheck.reconcile('invoice_id,customer,issue_date,due_date,amount\\nA,"Alpha, Inc.",2026-01-01,2026-01-02,0.30\\nB,Beta,2026-01-03,2026-01-04,12.00','payment_id,invoice_id,payment_date,amount\\nP,A,2026-01-02,0.10\\nQ,A,2026-01-02,0.20\\nF,A,2026-01-03,1.00','2026-01-02')''');assert out['billed']==30 and out['matched']==30 and out['open']==0 and out['futureInvoices']==1 and out['futurePayments']==1
 page.locator('#clear').click();assert page.locator('#billed').inner_text()=='$0.00';page.locator('#load-sample').click();page.locator('#invoice-file').set_input_files(str(base/'fixtures/invoices.csv'));page.locator('#payment-file').set_input_files(str(base/'fixtures/payments.csv'));page.locator('#reconcile').click();assert page.locator('#billed').inner_text()=='$3,360.00'
 mobile=b.new_page(viewport={'width':390,'height':844},is_mobile=True);mobile.goto((base/'index.html').as_uri());assert mobile.evaluate('document.documentElement.scrollWidth===innerWidth');mobile.screenshot(path=str(base/'screenshot-mobile.png'),full_page=True);assert not errors,errors;b.close()
 print('PASS: sample totals, exception logic, duplicate handling, export records, filters, invalid input, exact cents, future-date cutoff, clear/upload, mobile width')
