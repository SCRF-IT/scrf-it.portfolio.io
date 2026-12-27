# TradeTag — free resale listing and manual margin calculator

TradeTag's free core turns item information and personally supplied cost/price inputs into a reviewable listing draft and estimated net margin. Open index.html with a modern browser, no setup, account, key, or payment required. The existing SCRF Seller Suite is a separate Python/AI-assisted project, not required to use TradeTag.

## Business quick start
1. Load the fictional botanical field guide example or select Blank listing.
2. Enter an accurate title, category, condition and item notes.
3. Enter your own asking price, acquisition cost, seller-paid shipping, packaging and estimated marketplace fee rate. Review the live listing and estimated net.
4. Download the listing TXT and margin CSV. Verify facts, actual fees and shipping before publishing manually.

**Example:** $24.95 sale, $4 acquisition, $5.25 shipping, $0.75 packaging, 13% illustrative fee ($3.24), estimated net $11.71. Input is limited to nonnegative US dollar amounts with two decimal places, percentage 0–100%. Fee is rounded to cents based only on the asking price. Negative net is possible and highlighted. Exports escape potentially formula-like text. No pricing recommendation or marketplace submission.

**Privacy:** all inputs remain in the local tab until reload; do not include private customer/supplier records; use accurate non-sensitive item information. No external APIs, market comparisons, model calls or marketplace integrations.

## Request a polished version
Custom listing templates, inventory history, marketplace integrations or AI-assisted identification could be separately scoped. No additional paid product is claimed. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=TradeTag%20custom%20build%20inquiry) (public issue; describe needed workflow, do not include confidential information).

## Reviewer tests
Install Python Playwright and Chromium, then run python test_browser.py. Set CHROMIUM_PATH to an existing executable if needed. The test verifies the fictional financial calculation, edited values, errors, TXT and CSV contents, formula-safe export, example reset, responsive layout and screenshot captures.
