"""Predict a constant-velocity receiver intercept for an idealized rolling pass."""
import math
from football_lab import rolling_pass

def predict(origin, receiver, velocity, deceleration=1.5, arrival_speed=2.0, horizon=5.0, step=0.01):
    if any(len(p) != 2 for p in (origin, receiver, velocity)):
        raise ValueError("Expected two-dimensional coordinates")
    values = (*origin, *receiver, *velocity, deceleration, arrival_speed, horizon, step)
    if not all(math.isfinite(x) for x in values) or not 0 < step <= horizon <= 30 or horizon/step > 100000:
        raise ValueError("Invalid prediction inputs or sampling budget")
    for i in range(math.ceil(horizon/step)+1):
        t = min(i*step, horizon)
        target = tuple(p+v*t for p,v in zip(receiver, velocity))
        result = rolling_pass(math.dist(origin, target), deceleration, arrival_speed)
        if abs(result["travel_seconds"]-t) <= step:
            return {"target": target, "receiver_time": t, **result}
    return None
