# StudySprint

An offline-first SCRF Lab education prototype. Open `index.html` in a modern browser or serve the folder statically. No build step, API key, or account is required.

## Workflow
1. Load the original networking foundations sample or paste an outline using one `term: reference answer` or `question | answer` pair per line. Markdown plain bullets and numbered lists are accepted. Standalone headings are ignored. Generate a deck (up to 200 cards).
2. Edit, add, or remove prompts/reference answers before practicing. Editing a card resets only that card's review history.
3. Choose flashcards or a practice quiz. Reveal/check a reference response, then self-grade; quiz exact-text matching is only an aid, not semantic grading. Optionally start a 1, 5, 10, or 25 minute timer.
4. Mastery and recall rate update as you practice. Export JSON (including review progress) or import a saved deck to transfer it. LocalStorage saves state when available; export before closing if storage is unavailable.

`tests/smoke.mjs` verifies deck generation, validation, editing, self-graded practice, progress persistence, JSON import/export, timer controls and mobile overflow with Playwright and Chromium. Run `node tests/smoke.mjs` from this directory (or anywhere with Playwright resolvable and `/usr/bin/chromium` or `CHROMIUM_PATH` set). `tests/sample-deck.json` is a synthetic import fixture. Actual browser run passed at desktop and 390/320-pixel mobile widths.

**Scope:** educational personal-study prototype. Does not use AI generation, semantic grading, course-platform integration, or complete graded assignments for users. No personal data collected or remote requests. Keep sensitive decks out of shared browser storage.
