# TaskTrace · SCRF Industry Lab

> **Free core • Support ticket prioritization.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Load sample to see ten fictional tickets. Alternatively, use Import CSV with ticket_id, subject and description (requestor and created_at are optional).
2. Select a ticket to inspect the suggested category, priority and reason. Review the original description.
3. Choose the correct category, priority and status; select Save decision or Escalate ticket. Escalation changes local status only.
4. Filter the queue if needed and select Export filtered queue to save the visible rows as CSV.

**Expected example:** The example starts with two P1, two P2, three P3 and three P4 tickets. The CSV includes rule suggestions and your final decisions.

**Data and scope:** Remove customer, employee and incident-sensitive details from imported data. Rules are suggestions, not security detection.

## Custom version (optional, separately scoped)

A polished paid build could add: ITSM connectors, company-specific routing rules, SLA dashboards and human-approved notifications. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=TaskTrace%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A compact browser workflow for service-desk intake: bring in a local CSV, propose deterministic routing and urgency, review the decision, then export a prioritized queue. Ten fictional sample tickets are built in. This is a working demo, **not** an incident detection system, production help desk, or AI classifier.

## Run it

Open `index.html` in a recent Chromium, Firefox or Safari browser directly, or deploy the static files with the portfolio. There are no network requests, dependencies, login, API keys or backend. Example data and rule logic are in the page itself.

1. Review the built-in ten sample tickets, or import a UTF-8 CSV (download `example-tickets.csv` or use **Download example CSV**).
2. Inspect the initial rule suggestions, the short reason, and the original ticket. Click an item in the queue to open its reviewer.
3. Set category, urgency and status and **Save decision**, or choose **Escalate ticket** to change its local status to Escalated using the currently selected routing. **Restore rules** resets routing but preserves status.
4. Use the metric buttons or the search and category/urgency/status controls to filter. **Export filtered queue** saves exactly the visible rows in queue order as CSV, with suggested and final routing, status, reason and override indicator.

The queue is sorted unresolved first, then P1–P4, then by the provided timestamp text and ticket ID. Use ISO-like timestamps if chronological ordering matters; timestamps are not timezone-normalized. Quick metric buttons show total tickets in each counted state (not just filtered rows).

### CSV import
Required header names (case-insensitive): `ticket_id,subject,description`. Optional: `requestor,created_at`. Additional columns are ignored. The parser supports UTF-8 BOM, quoted cells, quoted commas, escaped quotes, multiline text, LF/CRLF, and checks missing/duplicate IDs, malformed row widths and required fields. Up to 500 records and 500 KB per file; a rejected import leaves the current queue unchanged. A successful import asks before replacing it. Imported text is rendered as text, not HTML. Export prefixes spreadsheet-formula-like fields with an apostrophe.

### Rules
Routing is based on the first matching category rule. Explicit potential compromise/malicious activity and widespread unavailable service yield P1; other security/availability or high-impact signals yield P2. Routine questions and explicitly non-urgent requests may be P4; otherwise P3. Categories are Security, Availability, Access, Billing, Performance, Bug, General. Inspect the exact rules in `classify()`. The heuristic is intentionally limited: it can misinterpret context, negation, impact, and organization-specific policy; human review is mandatory in real use. Escalation is local only, not an alert or external message.

LocalStorage preserves one queue per origin and can be unavailable or cleared. It is not encrypted, contains no access control, and must not contain sensitive real incident or customer records in this demo. New imports recalculate suggestions; prior decisions are preserved only in the saved local queue or exported CSV, not automatically restored from an imported report. No live ITSM, AI, notification, security-event monitoring, customer record, or SLA integrations.

## Proof and tests

- `example-tickets.csv` includes ten synthetic tickets: 2 P1, 2 P2, 3 P3 and 3 P4.
- `example-escalated-export.csv` is an actual app export showing a reviewer overriding a suggested P1 to P2 and escalating the ticket.
- `screenshot.png` and `screenshot-mobile.png` were captured from the running app.
- `test_tickettriage.py` uses Python Playwright to test all ten fixture rule decisions, valid/malformed quoted CSVs, duplicate IDs, formula-safe export, filters, human override, local escalation, CSV download, state persistence, invalid import preservation, sample reset, and six viewport widths. Set `CHROMIUM_PATH` if using a locally provided Chromium executable.

```bash
python -m pip install playwright
python -m playwright install chromium
python test_tickettriage.py
```
