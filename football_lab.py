"""Idealized rolling-ball model; not a calibrated football engine."""
import argparse
import json
import math

def rolling_pass(distance, deceleration, arrival_speed=1.0):
    if not all(math.isfinite(x) for x in (distance, deceleration, arrival_speed)):
        raise ValueError("Inputs must be finite")
    if distance < 0 or deceleration <= 0 or arrival_speed < 0:
        raise ValueError("Invalid distance, deceleration or arrival speed")
    launch = math.sqrt(arrival_speed**2 + 2*deceleration*distance)
    return {"launch_mps": launch, "arrival_mps": arrival_speed,
            "travel_seconds": 2*distance/(launch+arrival_speed) if distance else 0.0}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("distance", type=float)
    p.add_argument("--deceleration", type=float, default=1.5)
    p.add_argument("--arrival-speed", type=float, default=1.0)
    a = p.parse_args()
    try:
        print(json.dumps(rolling_pass(a.distance, a.deceleration, a.arrival_speed), indent=2))
    except ValueError as exc:
        p.error(str(exc))
