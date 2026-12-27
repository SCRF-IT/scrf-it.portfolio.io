# ShiftStack

> **Free core • Service checklist and shift handoff.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Reload sample data to explore a fictional dinner shift. Use Update shift to edit the shift details.
2. Complete checklist items and add a task; change menu availability as needed using the service availability controls.
3. Add or edit handoff notes and update their status so the next shift knows what remains unresolved.
4. Select Export report for the complete text handoff or Print summary to create a printable copy.

**Expected example:** The sample includes six tasks, service availability exceptions and handoff notes; counters update as you complete work.

**Data and scope:** Use non-sensitive notes only. This is a single-browser handoff utility, not payroll, employee tracking or a live POS.

## Custom version (optional, separately scoped)

A polished paid build could add: Multi-shift history, role-based dashboards, restaurant-specific checklists, shared schedules and POS integrations. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=ShiftStack%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A practical hospitality handoff dashboard for a restaurant shift lead. It combines menu availability, a checklist, and handoff notes so the next shift can see unfinished operations at a glance.

## Run

Open `index.html` in a modern browser or serve as static HTML. No API, server, account, or Internet is needed. The sample dinner shift contains fictional menu items and notes from `sample.json`. Try completing a checklist task, changing an item from available to limited or sold out, viewing menu exceptions, adding a note, editing its text, and marking it in progress or resolved. Update the shift label, date and lead initials, add or remove tasks and menu items, then **Export report** to download the entire shift as plain text. A print option is also available.

The top-level counters are derived from the current local state. Checklist progress, availability, and note status update immediately without requiring a reload. Data persists in the current browser when local storage is available; **Reload sample data** resets all local edits. The report always includes every menu item, regardless of current filter, and both resolved and open notes for context.

The app is local-first, single-device, single-current-shift. It has no login, POS, payroll, worker tracking, real customer data or synchronization. Do not enter private customer or personnel information into this demo. Use the exported summary for the handoff.

## Verify

Run `python test_browser.py` with Python Playwright and set `CHROMIUM_PATH` if Chromium is not at `/tmp/chromium`. The test exercises the actual UI: task completion, derived metrics, menu filter and state changes, editable notes, status changes, adding records, local state after reload, export content, and 390 px mobile layout. Screenshots are `desktop.png` and `mobile.png` after a successful test.

Status: locally runnable browser MVP, not a production restaurant operations suite.
