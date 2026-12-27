# StockSignal

A lightweight inventory health and order-picking demonstrator. Open `index.html` directly in a modern browser. No external services, API keys or dependencies are required.

## Demo flow

- Default fictional example contains six SKUs, eight order lines, one unknown SKU and order quantities exceeding one SKU's available stock.
- Load your own CSVs or paste records into text fields. Click Calculate stock after editing; previously computed results are hidden when input changes.
- Filter stock by status and search SKU, item or bin location; filter pick lines by ready or unfilled status.
- Export complete stock report and order-line pick list CSVs, regardless of the current filters.

Inventory schema: `sku,item,location,on_hand,reorder_point`  
Orders schema: `order_id,sku,quantity`

Stock = available on hand less total order demand. Calculated position may be negative; picks never exceed on-hand. Orders are allocated in original CSV row order (not by shipping priority). Duplicate inventory SKUs are rejected; repeated order IDs/SKUs are allowed because each row is a line item. Unknown SKUs are flagged and counted as unfilled. The reorder signal triggers at or below the configured threshold; minimum replenishment restores that threshold and is not a supplier recommendation. Quantities are whole units. Data remains in the current browser page; refresh restores the sample. No live warehouse/ERP integration, authentication, or shared inventory state.

## Test

Run `python test_browser.py` with Playwright and Chromium installed. Use CHROME_PATH to select an alternative browser executable. Tests open the actual entry point, verify sample allocation, duplicate/invalid handling, filtering, imports, exports and mobile width; save screenshots.
