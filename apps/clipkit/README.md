# FrameFlux

> **Free core • Social and marketing image variants.** No payment, account, installation, API key or server is needed to try the browser utility with its built-in example. Open `index.html`; open **Start here** inside the app for the quick walkthrough. The free scope remains available without a paid purchase.

## Business quick start

1. Select Load original sample or choose/drop a permitted image. A compatible video can be used to select a still frame.
2. Choose your output size presets or enter a custom width and height. Set Fill or Fit and adjust crop focus/background.
3. Preview the results. Choose PNG, JPEG or WebP and quality where supported.
4. Download individual assets or select Download all (.zip) to keep a batch of image variants.

**Expected example:** The sample is original geometric artwork; output previews show their exact pixel sizes and the batch ZIP contains the actual images.

**Data and scope:** Use only media you own or have permission to edit. The free version creates still images; no video transcoding or cloud uploads.

## Custom version (optional, separately scoped)

A polished paid build could add: Brand kits, reusable campaign templates, processing queues, transparent exports and custom video workflows. These are customization ideas, not currently included or sold. [Request a custom build](https://github.com/SCRF-IT/scrf-it.portfolio.io/issues/new?title=FrameFlux%20custom%20build%20inquiry). Feature requests are public, so describe the workflow without private records, passwords or contact details.

## Technical notes and reviewer evidence

A browser-based SCRF Lab creative asset prototype that resizes and composes images (and still frames from compatible video files) locally. Open `index.html` in a modern browser or serve it statically. No account, API, backend, paid tooling, or build step.

1. Load the original generated geometric sample, upload your own image, or load a browser-decodable video (up to 40 MB; frame extraction only; codec support varies).
2. Select square, portrait, landscape, story, and wide presets, or enter a custom size (16–4096 pixels per side, at most 16 MP custom, 40 MP total batch).
3. Choose fill with adjustable crop focus, or fit the entire image on a solid background. Preview every output and choose PNG, JPEG, or WebP (encoder support varies by browser). JPEG/WebP quality is adjustable.
4. Download one asset or all selected sizes as a real uncompressed ZIP file containing the encoded image bytes. Output dimensions match shown values exactly.

The generated sample is original Canvas artwork; no stock images, personal information, or remote uploads. Input files remain in browser memory; this demo does not retain them after reload. All outputs are flattened onto the selected solid background, including PNG, for a consistent composition. Presets are common design dimensions, not a claim of current platform-specific requirements. Video export is still image only; FrameFlux does not transcode, trim, or combine videos. Use media you own or have permission to edit.

`tests/smoke.mjs` runs UI and export smoke tests with Playwright/Chromium (`node tests/smoke.mjs`, optional `CHROMIUM_PATH`). `tests/check_zip.py` validates downloaded batch entries and PNG dimensions via Python's standard library. Tests use only synthetic media, including `tests/synthetic-frame.webm` (FFmpeg testsrc2, 320×240, VP8, 2 seconds) to verify video decoding and frame seeking. Actual browser run passed at desktop and 390/320-pixel mobile widths. 
