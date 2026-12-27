# SpaceScan

> **Free core • Listing comparison with user-selected priorities.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Reload sample data to see fictional properties, or Add a listing / Import a CSV using name, cost, commute, space and beds.
2. Adjust the relative priority sliders. Choose how to sort the listings, and expand individual score details.
3. Check raw values and missing criteria; a listing missing a positively weighted criterion remains unranked.
4. Choose Export report to keep the raw criteria, relative scores and selected weights.

**Expected example:** The sample has four listings, three comparable under the default weights. Scores change as you adjust priorities or listings.

**Data and scope:** No scraping, appraisal, investment forecasts, or professional housing or financial advice. Scores compare only the supplied data.

## Custom version (optional, separately scoped)

A polished paid build could add: Branded listing reports, business-specific criteria, authorized property-data integrations and team review. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=SpaceScan%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A local, transparent property-listing comparison tool. A property seeker or agent can enter their own candidate listings, set relative criteria weights, and export an inspectable comparison. Uses fictional sample listings by default.

## Run

Open `index.html` directly in a modern browser or serve it from a static web server. No API, account or network access is needed. Use the four sliders to change relative priorities (0–10), switch sort order, expand a candidate's score breakdown, and add/edit/remove local listings. Import `sample.csv` to test the format: `name,cost,commute,space,beds`. Import appends validated rows; malformed input rejects the entire file.

## Transparent scoring

Each criterion is normalized using its minimum and maximum known values across the loaded listings. Lower cost and commute, higher floor space and bedrooms are favored. For equal observed values, the criterion scores 1. With nonzero total weight, the final score is 100 × weighted normalized values / total weight. A candidate with missing data for any positively weighted criterion is unranked (NR) rather than advantaged by missing fields. A criterion weighted zero does not affect ranking. If all weights are zero, all listings are unranked. Scores are comparative and change when listings or weights change; they are not absolute quality or price assessments.

CSV exports the raw values, score, missing criteria and weights. Data persists in the current browser when local storage is available; reset restores the fictional sample. No scraping, address verification, actual listing feed, APR or investment/price forecasts. This is a user-controlled decision aid, not professional valuation or financial advice. Only cost and commute are minimized; bedrooms and floor space are maximized by design.

## Verify

Run `python test_browser.py` with Python Playwright installed and set `CHROMIUM_PATH` to Chromium if not at `/tmp/chromium`. The real UI tests known 0/100 scores and missing values, sorting, zero criterion weight, add/edit/delete, quoted CSV import and invalid row rejection, persistence, download content and mobile layout. Screenshots are `desktop.png` and `mobile.png` after the test.

Status: locally runnable browser demo, not a live listing or appraisal platform.
