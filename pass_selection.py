"""Rank predicted passes using static defender clearance and kick speed."""
from passing_prediction import predict
from passing_lanes import analyze_lane
import math

def rank_passes(origin, receivers, defenders, radius=1.5, max_launch_speed=25.0):
    if not math.isfinite(max_launch_speed) or max_launch_speed <= 0:
        raise ValueError("Maximum launch speed must be positive and finite")
    defenders = list(defenders)
    candidates = []
    for index, (position, velocity) in enumerate(receivers):
        prediction = predict(origin, position, velocity)
        if prediction is None or prediction["launch_mps"] > max_launch_speed:
            continue
        if math.dist(origin, prediction["target"]) == 0:
            continue
        lane = analyze_lane(origin, prediction["target"], defenders, radius)
        candidates.append({"receiver_index": index, "prediction": prediction, "lane": lane})
    return sorted(candidates, key=lambda c: (not c["lane"]["clear"], len(c["lane"]["risks"]), c["prediction"]["travel_seconds"], c["receiver_index"]))
