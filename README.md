# SCRF Technology Portfolio & Industry Lab

A responsive, source-first portfolio of software for practical workflows. Four existing public source projects are presented separately from eleven focused Industry Lab apps. Seller Suite is an existing Python/Tkinter project with its own API configuration; the Industry Lab is a collection of independent, browser-only demos.

## Run locally

1. Keep all files and folders together after extracting the source ZIP.
2. Open `index.html` in a current Firefox, Chrome or Edge browser. Click **Industry lab**, choose an industry category, then open any verified app.
3. Each app includes fictional sample data or an original built-in example to run the workflow. Read its `README.md` for exact steps, supported inputs, tests and limitations.

No paid API, account, build step, package installation or backend is required for the Lab demos. If your browser restricts downloads or storage under `file://`, use the same files through Python's development server:

```sh
python -m http.server 8000
```

Visit `http://localhost:8000/index.html` and stop the server with Ctrl+C when finished. On Windows, `py -m http.server 8000` is an alternative.

## Industry Lab

**Status:** All eleven browser demos passed their app-level workflow tests. They are linked in the integrated portfolio and remain local prototypes until GitHub publication is approved and verified.

| App | Industry | Workflow | Evidence |
| --- | --- | --- | --- |
| [FieldQuote](apps/fieldquote/index.html) | Field service | Line items → printable quote | [README](apps/fieldquote/README.md) · [Screenshot](apps/fieldquote/screenshot.png) · [test_fieldquote.py](apps/fieldquote/test_fieldquote.py) |
| [TicketTriage](apps/tickettriage/index.html) | IT support | Tickets → prioritized CSV | [README](apps/tickettriage/README.md) · [Screenshot](apps/tickettriage/screenshot.png) · [test_tickettriage.py](apps/tickettriage/test_tickettriage.py) |
| [InvoiceCheck](apps/invoicecheck/index.html) | Accounting admin | Invoices + payments → report | [README](apps/invoicecheck/README.md) · [Screenshot](apps/invoicecheck/screenshot.png) · [test_browser.py](apps/invoicecheck/test_browser.py) |
| [StockSignal](apps/stocksignal/index.html) | Logistics | Inventory + orders → pick list | [README](apps/stocksignal/README.md) · [Screenshot](apps/stocksignal/screenshot.png) · [test_browser.py](apps/stocksignal/test_browser.py) |
| [StudySprint](apps/studysprint/index.html) | Education | Lesson outline → study session | [README](apps/studysprint/README.md) · [Screenshot](apps/studysprint/screenshot.png) · [smoke.mjs](apps/studysprint/tests/smoke.mjs) |
| [ClipKit](apps/clipkit/index.html) | Creative & marketing | Image / video still → resized variants | [README](apps/clipkit/README.md) · [Screenshot](apps/clipkit/screenshot.png) · [check_zip.py](apps/clipkit/tests/check_zip.py), [smoke.mjs](apps/clipkit/tests/smoke.mjs) |
| [QualityLog](apps/qualitylog/index.html) | Manufacturing | Inspections → quality report | [README](apps/qualitylog/README.md) · [Screenshot](apps/qualitylog/screenshot.png) · [test_browser.py](apps/qualitylog/test_browser.py) |
| [ClinicFlow](apps/clinicflow/index.html) | Healthcare admin | Fictional schedule → report | [README](apps/clinicflow/README.md) · [Screenshot](apps/clinicflow/screenshot.png) · [test_browser.py](apps/clinicflow/test_browser.py) |
| [VolunteerMatch](apps/volunteermatch/index.html) | Nonprofit | Roster + shifts → assignments | [README](apps/volunteermatch/README.md) · [Screenshot](apps/volunteermatch/desktop.png) · [test_browser.py](apps/volunteermatch/test_browser.py) |
| [PropertyCompare](apps/propertycompare/index.html) | Real estate | Listings → weighted comparison | [README](apps/propertycompare/README.md) · [Screenshot](apps/propertycompare/desktop.png) · [test_browser.py](apps/propertycompare/test_browser.py) |
| [ShiftBoard](apps/shiftboard/index.html) | Hospitality | Tasks + notes → handoff | [README](apps/shiftboard/README.md) · [Screenshot](apps/shiftboard/desktop.png) · [test_browser.py](apps/shiftboard/test_browser.py) |

## Project structure

- `index.html`, `styles.css`, `app.js` — responsive portfolio and accessible category filters; links remain available with JavaScript disabled.
- `apps/<app>/index.html` — standalone app. Each app has its own README and automated test/fixture evidence.
- `favicon.svg` — SCRF monogram.
- `CNAME` — existing custom domain configuration (unchanged).

## Demo boundaries

The Lab apps are small working prototypes, not hosted services or production-ready products. They use deterministic local workflows with sample/fictional data, not live integrations or AI-backed predictions. They do not send data to servers, authenticate users, connect to external accounts, or replace professional review. Browser storage, where used, is device/browser/origin-specific and is not an encrypted or secure records system. Use only fictional or non-sensitive data; clear sample changes or export them as appropriate. The existing four source projects have different requirements documented at their linked repositories. Their project-card artwork is illustrative, not a running-app screenshot. Industry Lab screen previews depict the actual demo interface.

## Publishing

All Lab routes are relative to the portfolio root and suitable for static hosting. Review the changed files, create a branch and pull request, then merge only after approval to the branch configured in GitHub Pages. Confirm the actual Pages settings and DNS before describing the existing `scrf.tech` custom domain as live. There has been no deployment as part of this local build.
