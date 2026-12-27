# Portfolio integration checks

All 12 app entries and the portfolio passed local file and HTTP smoke tests. See portfolio-final-test.txt. To rerun, install Python Playwright and Chromium (python -m pip install playwright; python -m playwright install chromium), then run python qa/test_industry_portfolio.py --require-all --http. CHROME_BIN can point to an existing Chromium executable. Per-app workflow tests are documented within each app; running the demos does not require Playwright.

To verify business onboarding, run `python qa/test_business_guides.py`. This checks all 12 in-app four-step guides and links, mobile overflow, and the customer guide. See business-guide-test.txt and app-workflow-tests.txt for the most recent run.
