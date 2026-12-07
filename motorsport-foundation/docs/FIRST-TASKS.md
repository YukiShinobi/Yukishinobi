# First learning sessions

1. Run Python tests and telemetry summary. Explain each CSV column and why NaN and duplicate timestamps fail.
2. Add minimum sampled speed to the summary. Write a test with independently calculated results before changing code.
3. Run the C# API and smoke test. Explain routes, JSON, HTTP 200/404 and why the data disappears when code is changed.
4. Add a session filter with tests for known, unknown and missing IDs.
5. Design sessions/laps tables, uniqueness rules and a migration; implement persistence and prove restart survival.
6. Build the lap comparison screen using API responses and show empty/error/loading states.

For each session: open a branch, describe expected behaviour, make a small change, run checks, explain the diff aloud, and record what you personally learned. Completion requires understanding as well as passing checks.
