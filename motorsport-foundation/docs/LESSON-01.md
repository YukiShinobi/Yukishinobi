# Lesson 1: minimum sampled speed

## What changed

Each lap summary now includes `min_speed_kph`. It is the smallest recorded speed in that lap, not necessarily the slowest speed the car reached between samples.

```python
"min_speed_kph": min(row["speed_kph"] for row in rows)
```

`rows` contains one lap's samples. The expression reads the speed from each dictionary; `min` selects the smallest. Grouping by lap happens first, so lap 2 never inherits lap 1's minimum.

For lap 1 in the fixture, speeds are 100, 120 and 90 km/h: minimum 90, maximum 120, sampled mean about 103.33. These are observations, not full-lap measurements.

## Why the tests matter

- Different minima across two laps catch accidentally calculating a session-wide minimum.
- Zero catches code that incorrectly treats a stationary sample as missing.
- One sample catches assumptions that every lap has multiple observations.

Run `python -m unittest discover -s tests -v` and `python -m motorsport.telemetry data/sample-telemetry.csv` from the workspace directory.

## Your turn

Without running code: if a lap has speeds 0, 80 and 100, what are its minimum, maximum and sampled mean? Explain why zero belongs in the calculation.

Next session: implement `speed_range_kph` as maximum minus minimum, beginning with an independently calculated test. Do not mark this exercise complete until Yuki explains and implements it.
