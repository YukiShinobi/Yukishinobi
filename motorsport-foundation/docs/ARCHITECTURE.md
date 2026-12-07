# Architecture decisions

Start as one workspace so the projects share data contracts and tests. Split repositories only when components have independent releases. Python owns analysis, C# owns the API, and C++ will own the measured performance experiment. The local dashboard now consumes Python telemetry endpoints that reuse the validator. The C# API still serves separate synthetic lap records; integration and live streaming remain planned.

Use integer milliseconds for stored lap times, seconds for sample timestamps, km/h for speed and percentages for pedals. Do not silently mix units. Preserve session IDs and data provenance when persistent import is added.

Start with synthetic fixtures to keep development reproducible and offline. A real-data adapter must record licensing and field mapping. Start with PostgreSQL for the later persistent API, using versioned migrations; the initial API has no database dependency.

Strategy assumptions: identical tyres, a fixed base lap, linear degradation, constant pit loss, no traffic/weather/fuel/safety car/compound rules. Stops occur AFTER the numbered lap; new tyre age is zero on the following lap. Results illustrate the model only.
