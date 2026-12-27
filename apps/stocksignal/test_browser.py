from pathlib import Path
from playwright.sync_api import sync_playwright
import os, csv
base=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--single-process','--no-zygote','--disable-gpu'])
 page=b.new_page(viewport={'width':1440,'height':1050},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((base/'index.html').as_uri());assert page.locator('#sku-count').inner_text()=='6';assert page.locator('#units-note').inner_text()=='237 units on hand';assert page.locator('#demand').inner_text()=='86';assert page.locator('#ready').inner_text()=='81';assert page.locator('#unfilled').inner_text()=='5';assert '4 SKUs flagged' in page.locator('#alert-note').inner_text()
 page.screenshot(path=str(base/'screenshot.png'),full_page=True)
 page.locator('#filter').select_option('alerts');assert page.locator('#stock-rows .stockrow').count()==4;page.locator('#search').fill('BOX-L');assert page.locator('#stock-rows .stockrow').count()==1;assert '-3' in page.locator('#stock-rows').inner_text()
 page.locator('#pick-filter').select_option('unfilled');assert page.locator('#pick-rows tr').count()==2;assert 'Unknown SKU' in page.locator('#pick-rows').inner_text()
 with page.expect_download() as d:page.locator('#export-pick').click()
 rows=list(csv.reader(open(d.value.path(),newline='')));assert len(rows)==9 and rows[-2][0]=='ORD-2106' and rows[-2][6:8]==['2','3']
 with page.expect_download() as d:page.locator('#export-stock').click()
 rows=list(csv.reader(open(d.value.path(),newline='')));assert len(rows)==7 and rows[-1][5]=='-3' and rows[-1][7]=='7'
 page.locator('#inventory').fill('sku,item,location,on_hand,reorder_point\nSKU-1,Paper,B1,2,1\nSKU-1,Paper,B2,2,1');assert not page.locator('#results').is_visible();page.locator('#calculate').click();assert 'duplicate SKU' in page.locator('#error').inner_text()
 page.locator('#sample').click();page.locator('#orders').fill('order_id,sku,quantity\nO-1,BOX-L,-1');page.locator('#calculate').click();assert 'positive whole number' in page.locator('#error').inner_text()
 page.locator('#sample').click();page.locator('#clear').click();assert page.locator('#sku-count').inner_text()=='0'
 page.locator('#inventory-file').set_input_files(str(base/'fixtures/inventory.csv'));page.locator('#orders-file').set_input_files(str(base/'fixtures/orders.csv'));page.locator('#calculate').click();assert page.locator('#unfilled').inner_text()=='5'
 out=page.evaluate("""()=>StockSignal.calculate('sku,item,location,on_hand,reorder_point\\nABC,"Item, quoted",A1,5,2','order_id,sku,quantity\\n1,ABC,3\\n2,ABC,3\\n3,XYZ,1')""");assert out['stock'][0]['position']==-1 and out['stock'][0]['restock']==3 and out['picks'][0]['pick']==3 and out['picks'][1]['pick']==2 and out['unfilled']==2 and out['unknown']==1
 mobile=b.new_page(viewport={'width':390,'height':844},is_mobile=True);mobile.goto((base/'index.html').as_uri());assert mobile.evaluate('document.documentElement.scrollWidth===innerWidth');mobile.screenshot(path=str(base/'screenshot-mobile.png'),full_page=True);assert not errors,errors;b.close()
 print('PASS: sample reconciliation, FIFO allocation, shortage/unknown SKU, threshold, search/filter, full exports, duplicate/invalid inputs, clear/upload, mobile width')
