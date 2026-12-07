# Portfolio roadmap

## Core sequence

| Component | Current status | Goal |
|---|---|---|
| race-data-api | C# scaffold; not locally compiled | Read synthetic laps, then add tested persistence |
| telemetry analysis | Python starter with unit tests | Strict import and sampled lap statistics |
| telemetry-dashboard | Local prototype implemented | Compare laps with speed/pedal charts and explicit units. |
| live-telemetry | Planned | Replay synthetic readings into a dashboard. |
| strategy-simulator | Planned | Extend motorsport/strategy.py into a scenario comparison tool. |
| cpp-telemetry-engine | Planned | Implement and benchmark the telemetry contract in C++. |
| equipment-tracker | Planned | Track components, inspections and audit history. |
| data-pipeline | Planned | Import permitted datasets with validation and provenance. |
| vehicle-dynamics | Planned | Create a simplified acceleration and braking model. |
| sim-racing-analyser | Planned | Compare supported game telemetry from your own driving. |
| anomaly-detection | Planned | Detect unusual synthetic sensor readings. |
| it-support-lab | Planned | Document a reproducible VM support lab. |

## Cross-cutting projects from the original list

- Automated testing: existing Python regression suite; expand API integration/browser tests as features are added.
- Monitoring: build on server-status-hub; later add API metrics and a documented incident exercise.
- Secure deployment: local first, then reproducible containers, least-privilege CI and rollback exercise. No paid cloud provisioning yet.
- Team engineering: preserve the hospital/team repositories, document your own contribution and seek a reviewed motorsport/student engineering contribution.

Focus on the API, dashboard/replay, strategy and C++ engine for the first portfolio release. Optional specialisms can follow. A project is complete only when it runs from a clean checkout, passes meaningful tests, has a demo and limitations, and Yuki can explain the design without reading a generated script.
