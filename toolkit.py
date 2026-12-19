"""Read-only game project diagnostics. Python 3.10+."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import mean

def doctor(root):
    root = Path(root)
    required = ["Assets", "Packages/manifest.json", "ProjectSettings/ProjectVersion.txt"]
    return {"missing": [p for p in required if not (root / p).exists()]}

def performance(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or "frame_ms" not in reader.fieldnames:
            raise ValueError("CSV requires frame_ms column")
        if reader.fieldnames.count("frame_ms") != 1:
            raise ValueError("CSV requires exactly one frame_ms column")
        try:
            samples = [float(row["frame_ms"]) for row in reader]
        except (TypeError, ValueError) as exc:
            raise ValueError("Invalid frame_ms sample") from exc
    if not samples or any(not math.isfinite(x) or x <= 0 for x in samples):
        raise ValueError("Expected positive finite frame_ms samples")
    ordered = sorted(samples)
    slowest = ordered[-max(1, math.ceil(.01 * len(samples))):]
    return {"frames": len(samples), "average_fps": 1000 / mean(samples),
            "p95_frame_ms": ordered[math.ceil(.95 * len(samples)) - 1],
            "p99_frame_ms": ordered[math.ceil(.99 * len(samples)) - 1],
            "one_percent_low_fps": 1000 / mean(slowest),
            "max_frame_ms": ordered[-1],
            "frames_over_33_33_ms": sum(x > 1000/30 for x in samples),
            "frames_over_50_ms": sum(x > 50 for x in samples)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["doctor", "performance"])
    parser.add_argument("path")
    args = parser.parse_args()
    try:
        result = doctor(args.path) if args.command == "doctor" else performance(args.path)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(bool(result.get("missing")))

if __name__ == "__main__":
    raise SystemExit(main())
