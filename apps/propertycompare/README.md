# PropertyCompare

A local, transparent property-listing comparison tool. A property seeker or agent can enter their own candidate listings, set relative criteria weights, and export an inspectable comparison. Uses fictional sample listings by default.

## Run

Open `index.html` directly in a modern browser or serve it from a static web server. No API, account or network access is needed. Use the four sliders to change relative priorities (0–10), switch sort order, expand a candidate's score breakdown, and add/edit/remove local listings. Import `sample.csv` to test the format: `name,cost,commute,space,beds`. Import appends validated rows; malformed input rejects the entire file.

## Transparent scoring

Each criterion is normalized using its minimum and maximum known values across the loaded listings. Lower cost and commute, higher floor space and bedrooms are favored. For equal observed values, the criterion scores 1. With nonzero total weight, the final score is 100 × weighted normalized values / total weight. A candidate with missing data for any positively weighted criterion is unranked (NR) rather than advantaged by missing fields. A criterion weighted zero does not affect ranking. If all weights are zero, all listings are unranked. Scores are comparative and change when listings or weights change; they are not absolute quality or price assessments.

CSV exports the raw values, score, missing criteria and weights. Data persists in the current browser when local storage is available; reset restores the fictional sample. No scraping, address verification, actual listing feed, APR or investment/price forecasts. This is a user-controlled decision aid, not professional valuation or financial advice. Only cost and commute are minimized; bedrooms and floor space are maximized by design.

## Verify

Run `python test_browser.py` with Python Playwright installed and set `CHROMIUM_PATH` to Chromium if not at `/tmp/chromium`. The real UI tests known 0/100 scores and missing values, sorting, zero criterion weight, add/edit/delete, quoted CSV import and invalid row rejection, persistence, download content and mobile layout. Screenshots are `desktop.png` and `mobile.png` after the test.

Status: locally runnable browser demo, not a live listing or appraisal platform.
