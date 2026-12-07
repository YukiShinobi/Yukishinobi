# Telemetry dashboard — working local prototype

From `motorsport-foundation`, run:

```sh
python -m motorsport.dashboard
```

Open http://127.0.0.1:8765. On Windows, use `py -3` if `python` is unavailable. Requires Python 3.11+ and a modern browser; no runtime package installation or API key.

## Implemented

- Primary/comparison lap selectors; speed, throttle and brake SVG charts.
- Minimum, maximum, sampled mean speed and recorded span cards.
- Sample table, visible units and data provenance; responsive CSS.
- CSV uploads up to 2 MiB, reusing Python validation. Invalid uploads preserve the displayed dataset.
- Synthetic demo reset, loading/error states and per-point mouse-hover values.

CSV uses the contract in `../../data/README.md`. Uploaded CSVs are parsed in a temporary directory, removed after parsing, and not persisted. Data is sent only to the local Python server. Uploaded provenance is unverified. The default dataset is the six-point synthetic test fixture; it is intentionally sparse.

Charts show observations only, align each lap to its first sample and do not claim full lap times or interpolate gaps. Large datasets render roughly 2,000 points per lap and 500 table rows; statistics use all samples. Select a comparison lap as primary to inspect its exact table values.

## Architecture and scope

Browser HTML/CSS/JavaScript → local Python `/api/telemetry` and `/api/import` → existing telemetry validator and statistics. The separate C# lap API is not yet integrated: it exposes lap records, not sampled telemetry. No live car feed, authentication, database or public deployment is claimed. Bind locally; this development server is not a production upload service.

## Checks

`python -m unittest discover -s tests -v` runs analysis, strategy and HTTP import tests.

Optional browser suite: with Playwright installed and its Chromium browser available, run `node scripts/check_dashboard.cjs` while the server is running. Set `CHROME_PATH` only when using an existing compatible Chromium binary. `SCREENSHOT_DIR` enables desktop/mobile screenshots. CI installs the pinned browser-test dependency and uses the Ubuntu runner’s preinstalled Google Chrome, independently of the runtime.

Next: connect a persistent C# telemetry endpoint, add a richer labelled synthetic fixture, provide keyboard-accessible point inspection and implement virtualised full-sample browsing.
