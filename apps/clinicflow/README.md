# CareCore — fictional healthcare administration demo

> **Free core • Fictional appointment scheduling review.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Load sample to view fictional appointments. Choose the Appointment day.
2. Use Add demo visit to enter an anonymous fictional visit ID, provider, room, time and duration.
3. Review provider lanes, Scheduling alerts and conflict pairs. Edit or remove a fictional visit to test the schedule.
4. Select Export day CSV to save a nonclinical schedule report for that selected date.

**Expected example:** The sample has six active visits, two conflicting pairs and 31.9% booked provider capacity; wait time is based only on entered timestamps.

**Data and scope:** Fictional data only. Never enter actual patient, medical, contact or health records. This is not HIPAA-certified or clinical software.

## Custom version (optional, separately scoped)

A polished paid build could add: A separately scoped administrative scheduling system with business-specific rules, integrations and appropriate privacy/security review. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=CareCore%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A dependency-free standalone browser demo for reviewing a synthetic appointment schedule.

## Run
Open `index.html` in a modern browser. Sample data appears on the first visit. Load sample restores the starting fixture after confirmation. Use the date selector to view a single day.

## Workflow and definitions
- Add/edit/remove anonymous fictional visit IDs, dates, providers, rooms, times, duration and status. All scheduled visits must fit 08:00–17:00 on one date.
- Provider and room conflicts are flagged when non-cancelled visits overlap on the same day. Touching boundaries are not overlaps. Conflicting visits are saved intentionally for coordinator review.
- The provider board shows booked minutes and highlights overlapping appointments **by provider**; room conflict pairs are in the alerts and ledger.
- Capacity equals union of booked non-cancelled minutes across both providers divided by 1,080 available provider minutes per day (9 hours per provider, no time-off adjustment). Overlaps are counted only once per provider. Cancelled visits are excluded.
- Observed wait means actual service start minus actual check-in and is calculated only where both timestamps were entered for non-cancelled visits. It does not forecast wait or count currently waiting visits. Times are local and same-day.
- Export day CSV includes appointment status, resource conflict flags, and observed wait where available. CSV values that might be interpreted as formulas are escaped.

Data is stored in the browser when storage is available. Use fictional IDs only; no patient names, medical information, diagnoses, or other real personal information. This is a showcase for administrative scheduling, not a production medical scheduling tool, clinical advice, or a compliance-certified system. No external services or networking are used.

## Tests
`python test_browser.py` requires Python Playwright and Chromium (set `CHROMIUM_EXECUTABLE` if needed). It verifies sample metrics, conflict rules and capacity, valid/invalid add/edit/remove, CSV download, persistence, reset, date filtering and mobile layout; generates actual desktop/mobile screenshots.
