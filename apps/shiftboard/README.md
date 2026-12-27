# ShiftBoard

A practical hospitality handoff dashboard for a restaurant shift lead. It combines menu availability, a checklist, and handoff notes so the next shift can see unfinished operations at a glance.

## Run

Open `index.html` in a modern browser or serve as static HTML. No API, server, account, or Internet is needed. The sample dinner shift contains fictional menu items and notes from `sample.json`. Try completing a checklist task, changing an item from available to limited or sold out, viewing menu exceptions, adding a note, editing its text, and marking it in progress or resolved. Update the shift label, date and lead initials, add or remove tasks and menu items, then **Export report** to download the entire shift as plain text. A print option is also available.

The top-level counters are derived from the current local state. Checklist progress, availability, and note status update immediately without requiring a reload. Data persists in the current browser when local storage is available; **Reload sample data** resets all local edits. The report always includes every menu item, regardless of current filter, and both resolved and open notes for context.

The app is local-first, single-device, single-current-shift. It has no login, POS, payroll, worker tracking, real customer data or synchronization. Do not enter private customer or personnel information into this demo. Use the exported summary for the handoff.

## Verify

Run `python test_browser.py` with Python Playwright and set `CHROMIUM_PATH` if Chromium is not at `/tmp/chromium`. The test exercises the actual UI: task completion, derived metrics, menu filter and state changes, editable notes, status changes, adding records, local state after reload, export content, and 390 px mobile layout. Screenshots are `desktop.png` and `mobile.png` after a successful test.

Status: locally runnable browser MVP, not a production restaurant operations suite.
