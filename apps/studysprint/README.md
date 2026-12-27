# LearnLink

> **Free core • Training flashcards and practice quizzes.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Load sample to see networking flashcards, or paste a topic outline with one term: answer or question | answer per line.
2. Select Generate deck. Review and edit reference answers, or use Add card to add a missing topic.
3. Choose Flashcards or Practice quiz. Reveal or check answers and mark Got it or Review again; optionally use the timer.
4. Select Export JSON to save your cards and progress; Import JSON restores a saved deck on another browser.

**Expected example:** The original sample creates six cards. Recall and mastery update when you self-grade; the JSON is a portable backup.

**Data and scope:** Reference answers are supplied by you; quiz matching is a study aid, not semantic grading or an employee certification.

## Custom version (optional, separately scoped)

A polished paid build could add: Business-specific training decks, team reporting, shared content libraries and integrations with a learning platform. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=LearnLink%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

An offline-first SCRF Lab education prototype. Open `index.html` in a modern browser or serve the folder statically. No build step, API key, or account is required.

## Workflow
1. Load the original networking foundations sample or paste an outline using one `term: reference answer` or `question | answer` pair per line. Markdown plain bullets and numbered lists are accepted. Standalone headings are ignored. Generate a deck (up to 200 cards).
2. Edit, add, or remove prompts/reference answers before practicing. Editing a card resets only that card's review history.
3. Choose flashcards or a practice quiz. Reveal/check a reference response, then self-grade; quiz exact-text matching is only an aid, not semantic grading. Optionally start a 1, 5, 10, or 25 minute timer.
4. Mastery and recall rate update as you practice. Export JSON (including review progress) or import a saved deck to transfer it. LocalStorage saves state when available; export before closing if storage is unavailable.

`tests/smoke.mjs` verifies deck generation, validation, editing, self-graded practice, progress persistence, JSON import/export, timer controls and mobile overflow with Playwright and Chromium. Run `node tests/smoke.mjs` from this directory (or anywhere with Playwright resolvable and `/usr/bin/chromium` or `CHROMIUM_PATH` set). `tests/sample-deck.json` is a synthetic import fixture. Actual browser run passed at desktop and 390/320-pixel mobile widths.

**Scope:** educational personal-study prototype. Does not use AI generation, semantic grading, course-platform integration, or complete graded assignments for users. No personal data collected or remote requests. Keep sensitive decks out of shared browser storage.
