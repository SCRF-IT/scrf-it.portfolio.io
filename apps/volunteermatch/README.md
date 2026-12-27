# CrewCast

> **Free core • Volunteer shift coverage.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Reload sample data to explore the fictional roster and shifts. Add volunteer and Add shift can define a new scenario.
2. Use Auto-match shifts to suggest assignments using availability, skill and overlap rules.
3. Review every assignment and uncovered slot, then adjust assignments manually where the rules allow.
4. Select Export report to download your assignment CSV. Review uncovered positions before sharing the schedule.

**Expected example:** Five fictional volunteers cover seven of eight slots; a first-aid slot remains intentionally uncovered.

**Data and scope:** Use fictional names or anonymous identifiers. No automatic messages, global optimization or shared roster service.

## Custom version (optional, separately scoped)

A polished paid build could add: Recurring or overnight shifts, group scheduling, optimized matching, volunteer portals and consent-based communications. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=CrewCast%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A focused nonprofit scheduling demonstration for a volunteer coordinator. The app suggests skill- and availability-based shift assignments, identifies uncovered slots, and lets the coordinator deliberately adjust each assignment.

## Run

Open `index.html` in a modern browser directly or serve this directory as static files. No server, account, key, internet access or installation is required to use the app. Start with the fictional sample roster and schedule from `sample.json`, then try **Auto-match shifts**, remove someone from a shift, and assign another eligible volunteer. Add a new roster entry or shift and rerun matching. Export the current schedule as CSV.

## Matching and sample

- Shifts are sorted chronologically, with a stable identifier to break ties.
- An eligible person has an exact (case-insensitive) required skill tag, a same-date availability window covering the entire shift, and no overlapping assignment.
- Among eligible candidates, the matching rule prefers the least number of assigned shifts, then name and identifier.
- The rule never fills more slots than the stated capacity or assigns the same volunteer twice to a shift. Manual overrides must also pass the constraints.
- The sample starts with five fictional volunteers, five shifts, and eight slots. Seven slots fill; the one first-aid opening is deliberately uncovered.

Data persists in this browser when local storage is available; **Reload sample data** discards local edits. Availability is one same-day window per roster entry; overnight/recurring shifts, multi-skill requirements, optimized global matching and messaging integrations are beyond this MVP. Auto-match replaces previous assignments and may not produce a mathematically maximum matching on every possible roster. No real names, contact details or nonprofit system integration are necessary.

## Verify

`sample.json` is the synthetic fixture. Run `python test_browser.py` with Python Playwright installed. Set `CHROMIUM_PATH` to an available Chromium executable (the test defaults to the cloud environment's bundled `/tmp/chromium`). The test launches the real app, checks sample coverage, deterministic/overlap constraints, manual assignment, interval validation, local persistence, CSV output and 390 px mobile layout. Screenshots are in `desktop.png` and `mobile.png` after a successful test.

Status: locally runnable portfolio demo, not a production volunteer-management system.
