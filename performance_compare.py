"""Compare two frame-time captures using consistent metrics."""
from toolkit import performance

def compare(baseline, candidate):
    a,b = performance(baseline),performance(candidate)
    metrics = {}
    for key in ("average_fps","one_percent_low_fps","p95_frame_ms","p99_frame_ms","max_frame_ms"):
        delta = b[key]-a[key]
        metrics[key] = {"baseline":a[key],"candidate":b[key],"delta":delta,
                        "percent_change":100*delta/a[key]}
    return {"baseline_frames":a["frames"],"candidate_frames":b["frames"],"metrics":metrics}
