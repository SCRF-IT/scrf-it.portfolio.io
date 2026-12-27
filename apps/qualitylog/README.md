# CheckChain — manufacturing inspection dashboard

> **Free core • Inspection logging and defect analysis.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Load sample to see fictional production inspection rows. Choose Add inspection with batch, date and unit counts.
2. Enter the number inspected and number defective; choose one primary category (None if no defective units).
3. Review the defect rate and Pareto chart. Edit/remove records or filter by batch to inspect a specific group.
4. Select Export report CSV to save the filtered inspection log for review.

**Expected example:** The sample includes 880 inspected units and 35 defective units (4.0% rounded), with defect categories ranked by count.

**Data and scope:** Count mutually exclusive inspected-unit groups to avoid double-counting. No hardware control, compliance certification or engineering recommendations.

## Custom version (optional, separately scoped)

A polished paid build could add: Custom defect taxonomies, multi-line reports, lot traceability and quality-system integrations. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=CheckChain%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A dependency-free standalone browser demo for a fictional workshop quality analyst.

## Run
Open `index.html` in a modern browser. Sample inspection records appear on the first visit; use Load sample to restore them. Clear log removes the current browser's saved records after confirmation.

## Workflow
1. Add a batch ID, inspection date, inspected-unit count, defective-unit count, and one primary defect category. Edit or remove records as needed.
2. Review the inspected count, defect rate, highest defect category, and descending Pareto chart with cumulative defect share.
3. Filter by batch and export the matching inspection ledger as CSV.

A zero-defect inspection must use category None. For multiple primary categories, use mutually exclusive groups of inspected units to prevent double-counting. The dashboard counts defective units, not individual defect incidences. CSV cells that might be interpreted as formulas are escaped.

Data persists locally when browser storage is available. The built-in synthetic fixture is included in the page. It contains no real customer or process data. This demonstration does not control manufacturing equipment, integrate with production systems, certify quality, or provide process engineering recommendations.

## Tests
`python test_browser.py` requires Python Playwright and a Chromium executable (set `CHROMIUM_EXECUTABLE` if needed). The test checks the actual HTML entry point, aggregation, validation, add/edit/remove, filters, CSV download, persistence, reset, and mobile layout. It saves a desktop and mobile screenshot when all assertions pass.
