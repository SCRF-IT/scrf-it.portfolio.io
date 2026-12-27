# RateRift · SCRF Industry Lab

> **Free core • Field service estimate builder.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Start with the fictional garden-cleanup example; select Load example if necessary.
2. Enter your service business, customer placeholder and job details. Select Add item to enter labor and materials; edit quantity, unit and rate.
3. Set the quote validity and an appropriate tax rate (0% if not applicable). Review the live quote and verify every amount.
4. Select Print / save PDF and choose Save as PDF in your browser. Keep the file for your customer review.

**Expected example:** The sample shows a $492.50 subtotal and illustrative $39.40 tax, totaling $531.90. The printed estimate is your takeaway.

**Data and scope:** Use an anonymized example first. You supply the applicable tax rate; this is not a tax determination or invoicing system.

## Custom version (optional, separately scoped)

A polished paid build could add: Branded quote templates, reusable price books, customer records, approvals and invoice integrations. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=RateRift%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A small, browser-based quote builder for independent landscaping and field-service businesses. The first local demo is a fictional garden cleanup and mulch job. This is working demo software, not an invoicing, tax determination, accounting or production customer-record system.

## Run it

Open `index.html` directly in a recent Chromium, Firefox or Safari browser. It needs no network, API key, package install or backend. When hosted alongside the portfolio, the back links return to SCRF. For local testing, use a fresh browser profile (or clear the app's local storage).

1. Load the fictional example, or click **Blank quote**.
2. Edit company/customer, project, issue date and optional service location. Add line items and choose hours, items, square feet, linear feet, load or flat fee.
3. Enter quantities, unit prices and a tax rate (0% if not used), then set the quote validity and optional terms. The paper preview updates live.
4. Click **Print / save PDF** and choose the browser's Save as PDF destination. The print layout contains the quote only. Invalid or incomplete drafts cannot use the print button.

Each quantity and rate uses up to two decimal places. Calculations convert decimal strings to integer hundredths and cents and round each line half up to cents before summing. Tax is rounded once on the subtotal; it is assumed to apply to all line items at the supplied rate. USD only. This app does not derive a legal tax rate or taxability; the sample 8% rate is entirely illustrative.

Browser localStorage preserves one draft per origin; **Load example** and **Blank quote** request confirmation before replacing it. Storage can be disabled and is not encrypted; use fictional or authorized data only. There is no live billing, identity, authentication, payment processing, or cloud synchronization. No quote is sent on your behalf.

## Proof and regression tests

- The default fixture is included in `index.html` and `example-quote.json`. Expected subtotal $492.50, sample tax $39.40, total $531.90.
- `screenshot.png` and `screenshot-mobile.png` are captures from the actual running app; `example-quote.pdf` is the app's print output for its synthetic fixture.
- `test_fieldquote.py` exercises the UI via Python Playwright and tests rounding, invalid quantities/rates, configured tax, row editing and persistence, print gating, example reset, and six viewport widths. Install Playwright and its Chromium browser if you do not already have them. Set `CHROMIUM_PATH` to an existing executable if needed.

```bash
python -m pip install playwright
python -m playwright install chromium
python test_fieldquote.py
```
