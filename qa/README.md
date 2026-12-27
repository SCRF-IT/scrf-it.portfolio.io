# Portfolio integration checks

All 11 app entries and the portfolio passed local file and HTTP smoke tests. See portfolio-final-test.txt. To rerun, install Python Playwright and Chromium (python -m pip install playwright; python -m playwright install chromium), then run python qa/test_industry_portfolio.py --require-all --http. CHROME_BIN can point to an existing Chromium executable. Per-app workflow tests are documented within each app; running the demos does not require Playwright.
