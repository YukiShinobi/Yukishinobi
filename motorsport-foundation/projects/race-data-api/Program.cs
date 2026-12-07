var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
var laps = new[] { new Lap(1, "SYNTHETIC-01", 1, 90123), new Lap(2, "SYNTHETIC-01", 2, 89500) };
app.MapGet("/health", () => Results.Ok(new { status = "ok", dataSource = "synthetic" }));
app.MapGet("/api/laps", () => Results.Ok(laps));
app.MapGet("/api/laps/{id:int}", (int id) =>
{
    var lap = Array.Find(laps, item => item.Id == id);
    return lap is null ? Results.NotFound() : Results.Ok(lap);
});
app.Run();
record Lap(int Id, string SessionId, int LapNumber, int LapTimeMs);
