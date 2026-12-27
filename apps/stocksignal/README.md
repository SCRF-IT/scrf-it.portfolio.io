# StockSync

> **Free core • Inventory and order pick planning.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Load sample to view fictional inventory and orders. Upload or paste the inventory and open-order CSVs for a different scenario.
2. Select Calculate stock. Review on-hand, demanded, allocated and unfilled units; inspect reorder warnings and unknown SKUs.
3. Filter by inventory status or search for a SKU/bin. Review the Pick queue and check unfilled lines.
4. Download Stock report CSV and Pick list CSV. Verify your priorities and available quantities before fulfilling orders.

**Expected example:** The example has 6 SKUs, 86 units demanded, 81 allocated and 5 unfilled; the pick list never allocates more than on hand.

**Data and scope:** The free core uses row-order allocation and local CSV input, not live warehouse counts or supplier purchasing.

## Custom version (optional, separately scoped)

A polished paid build could add: Barcode workflows, supplier rules, stock history, shipping-priority allocation and ERP/e-commerce integrations. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=StockSync%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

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
