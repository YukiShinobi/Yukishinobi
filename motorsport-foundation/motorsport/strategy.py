"""Educational linear tyre degradation, not an F1 prediction engine."""
import math

def race_time(laps, stops=(), base_lap_s=90.0, degradation_s=0.1, pit_loss_s=20.0):
    if type(laps) is not int or laps < 1:
        raise ValueError("laps must be a positive integer")
    for name, value in (("base_lap_s", base_lap_s), ("degradation_s", degradation_s), ("pit_loss_s", pit_loss_s)):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
            raise ValueError(name + " must be finite and non-negative")
    if base_lap_s == 0:
        raise ValueError("base lap must be positive")
    stops = tuple(stops)
    if any(type(lap) is not int or not 1 <= lap < laps for lap in stops):
        raise ValueError("pit stops must be after a lap and before the final lap")
    if len(set(stops)) != len(stops):
        raise ValueError("duplicate pit stops")
    age, total = 0, 0.0
    for lap in range(1, laps + 1):
        total += base_lap_s + age * degradation_s
        age += 1
        if lap in stops:
            total += pit_loss_s
            age = 0
    return total

if __name__ == "__main__":
    for stops in ((), (10,), (7, 14)):
        print(f"Stops after laps {stops}: {race_time(20, stops):.2f} s")
