# PayPulse

> **Free core • Invoice and payment reconciliation.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Load sample ledgers to see fictional invoices and payments. To use your own anonymized data, paste or upload the two CSVs.
2. Select the reporting date and Reconcile ledgers. Review matched payments, positive open balances and overdue invoices.
3. Investigate duplicate, unmatched or ambiguous records in the Review queue; use the register filters to inspect them.
4. Select Export report CSV to save the complete reconciliation report. Correct the underlying data and recalculate if needed.

**Expected example:** The example recognizes $3,360 in invoices, $2,240 matched, $1,170 positive open balances and $500 overdue, with five exceptions.

**Data and scope:** Use anonymized ledgers; no bank connection or automated accounting advice. Invoice IDs must match exactly.

## Custom version (optional, separately scoped)

A polished paid build could add: Accounting platform imports, scheduled reconciliation, business-specific exception policies and multi-user review. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=PayPulse%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A browser-only ledger reconciliation demonstrator for bookkeepers and professional-service businesses. Open `index.html` in a modern browser; no server, packages, API keys or paid services are required.

## Quick demo

1. Open the page with the fictional sample ledgers already loaded as of December 26, 2026.
2. Review recognized invoice totals, matched payment amount, positive open balances, overdue balances, and the exception queue.
3. Filter the invoice register. Export the complete report (not just visible filtered rows).
4. Upload or paste your own CSV sets, set the reporting date, and reconcile again. Editing invalidates the previous result.

CSV schemas:
- invoices: `invoice_id,customer,issue_date,due_date,amount`
- payments: `payment_id,invoice_id,payment_date,amount`

Sample data and known expected values are in `fixtures/`. Dates are ISO YYYY-MM-DD, amounts nonnegative with up to 2 decimals, implicitly USD. Amounts use integer cents. Duplicate invoice IDs and duplicate payment IDs (as of the selected date) are excluded conservatively rather than resolved silently; unmatched or ambiguous payments are excluded from totals. Payments past the selected date and invoices issued after that date are ignored. The due date itself is not overdue. Positive open balances do not net out overpayments. Payments are matched strictly by invoice ID, not payer name or bank transaction ID. Export protects string cells from spreadsheet formula injection.

The demo does not connect to any accounting or bank system and is not accounting advice. Data lives only in the current tab and chosen downloaded file; reload restores the fictional sample. No automatic sync or reconciliation of credits/refunds.

## Test

From this directory run `python test_browser.py` with Python Playwright and Chromium installed. Set CHROME_PATH if Chromium isn't at /usr/bin/chromium. The test opens the actual HTML, tests sample calculations, edge cases, UI filters, invalid data, CSV export, mobile layout, and saves desktop and mobile screenshots.
