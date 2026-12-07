# Synthetic fixture

`sample-telemetry.csv` was authored for this project. It is not actual F1, driver or game telemetry. This is one car in one session; elapsed time is measured from session start, not lap start. Missing intervals are intentional: no full lap time may be inferred from these samples.

Contract: exact CSV header; finite numbers; positive non-decreasing integer laps; strictly increasing non-negative session seconds; non-negative speed in km/h; throttle/brake in 0–100 percent; integer forward/neutral gear 0–8. Reverse gear is outside this first contract. More than one car/session requires separate files until IDs are introduced.
