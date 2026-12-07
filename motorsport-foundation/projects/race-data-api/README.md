# Race Data API — scaffold

Install .NET 10 SDK. From the workspace root:

```sh
dotnet build projects/race-data-api/RaceData.Api.csproj
dotnet run --project projects/race-data-api -- --urls http://127.0.0.1:5080
```

In another terminal: `python scripts/check_api.py`.

GET `/health`, `/api/laps`, `/api/laps/1`; unknown IDs return 404. Records are synthetic and in-memory. The telemetry CSV is a separate fixture and is not yet connected to this API. No write endpoints or credentials. Bind to localhost for development.

Next: persistence, migrations, session/driver entities, validated import, pagination, OpenAPI and integration tests. Do not add public writes before designing authentication and permissions.
