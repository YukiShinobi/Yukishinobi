# Yuki Motorsport Engineering Lab

An independent learning portfolio for software engineering in motorsport. Not affiliated with Formula 1 or a racing team. **Foundation stage**, not a finished product.

## Start here

Requires Python 3.11+. From this directory:

```sh
python -m unittest discover -s tests -v
python -m motorsport.telemetry data/sample-telemetry.csv
python -m motorsport.strategy
```

On Windows use `py -3` instead of `python` if necessary. No Python packages, credentials or real telemetry are required.

Implemented: strict CSV telemetry validation, per-lap sampled statistics, a deterministic simplified strategy model and regression tests. All fixture data is synthetic. Sampled mean speed is not time-weighted; sample duration is not a measured full lap time.

The C# API is a separate scaffold with synthetic in-memory lap records, health/list/detail routes and a smoke test. The initial .NET 10 build and HTTP smoke tests passed in GitHub Actions. It still needs database persistence and broader integration tests. See [API instructions](projects/race-data-api/README.md).

## Learning sequence

1. Explain and extend the telemetry validator and its tests.
2. Run and extend the C# race-data API; add a persistent database.
3. Build a dashboard consuming the API.
4. Add replay/live transport and failure recovery.
5. Extend and validate the strategy model.
6. Build and benchmark a C++ processing implementation.

See [roadmap](docs/ROADMAP.md), [architecture](docs/ARCHITECTURE.md), [GitHub review](docs/GITHUB-REVIEW.md), and [first tasks](docs/FIRST-TASKS.md).

## Engineering rules

Use explicit units, label synthetic data, test invalid inputs, record measured results with hardware and dataset size, and never claim production readiness from a green unit test alone. Do not commit credentials or proprietary team/game data. Record source, licence and permitted usage before importing external datasets.

This starter was prepared with AI assistance. Yuki should implement the learning tasks, review each change, and be able to explain the code before using it as interview evidence.

Start our guided coding sessions with [Lesson 1](docs/LESSON-01.md).

## Open the telemetry dashboard

Run `python -m motorsport.dashboard`, then open http://127.0.0.1:8765. The [dashboard guide](projects/telemetry-dashboard/README.md) explains comparison charts, CSV import and current limits.
