# RAILWAY 2.1.0 — PWA

Railway dispatcher game, based on RAILWAY 2.0.1 (Minsk Metro schematic). All six game modes are preserved: campaign, endless, company, builder, crisis and metro. The game uses the original Canvas engine, synthesized sound, local progress, themes and career statistics.

## Play

Expected Pages URL: https://makakaplay.github.io/RAILWAY/ (available after Pages deployment).

On iPhone/iPad: open in Safari, Share → Add to Home Screen → Open as Web App (if offered). Open online at least once to cache the game. On Android/desktop use the browser's install command. Both orientations are supported; there is no orientation lock. Large screens have a dedicated dispatcher sidebar; tablet portrait Metro uses a wide map. Short screens may scroll inside a dialog or control panel intentionally, not the entire page.

## Deployment

The repository root contains the static web application. In Settings → Pages choose GitHub Actions, and run the included Deploy RAILWAY PWA workflow (or choose Deploy from a branch → main → / (root) if the workflow cannot be installed). No credentials or external runtime dependencies are required. For local testing run `python -m http.server 8000` from the root. The service worker uses relative scope, precaches the shell atomically, and does not force activation while older clients are playing. Game storage keys are unchanged. Existing APK/file-origin saves do not automatically migrate to the HTTPS origin, and clearing browser/site data can remove local saves. iOS can purge cached files under storage pressure. A suspended in-memory shift is preserved while the process survives; if iOS terminates the process, only committed progress is retained, as in the prior release.

## QA

See `tests/`. Existing Playwright regression scripts and responsive-layout checks run with Chromium. Physical iOS/Android devices and Safari/WebKit were not available; the test environment blocks direct HTTP navigation, so service-worker cache logic is also tested using a mocked worker environment, not a real installed PWA. No FPS or battery claims are made for physical devices. Minsk Metro is an interactive schematic, not an official geographic map.
