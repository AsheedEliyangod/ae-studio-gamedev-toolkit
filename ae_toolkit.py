"""Unified read-only toolkit command line."""
import argparse
import json
from toolkit import performance
from unity_diagnostics import inspect_project
from asset_validator import scan
from football_lab import rolling_pass
from passing_prediction import predict
from passing_lanes import analyze_lane
from pass_selection import rank_passes
from performance_compare import compare
from unity_references import scan_references
from interception import interception_risk
from html_report import write_report
from health_report import write_health_report
from release_checker import check
from mesh_diagnostics import inspect_mesh_report

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("doctor", "performance", "assets", "release"):
        s = sub.add_parser(name)
        s.add_argument("path")
        if name == "assets":
            s.add_argument("--max-bytes", type=int, default=10485760)
        if name == "release":
            s.add_argument("required", nargs="+")
    s = sub.add_parser("mesh")
    s.add_argument("path")
    s.add_argument("--triangle-budget", type=int, default=50000)
    s = sub.add_parser("pass")
    s.add_argument("distance", type=float)
    s.add_argument("--deceleration", type=float, default=1.5)
    s.add_argument("--arrival-speed", type=float, default=1.0)
    s = sub.add_parser("predict")
    for name in ("origin", "receiver", "velocity"):
        s.add_argument("--"+name, nargs=2, type=float, required=True)
    s.add_argument("--horizon", type=float, default=5)
    for name in ("lanes", "rank", "intercept"):
        s = sub.add_parser(name)
        s.add_argument("path", help="JSON scenario file")
        if name != "intercept":
            s.add_argument("--radius", type=float, default=1.5)
    s = sub.add_parser("compare")
    s.add_argument("baseline")
    s.add_argument("candidate")
    s = sub.add_parser("references")
    s.add_argument("path")
    s = sub.add_parser("report")
    s.add_argument("baseline")
    s.add_argument("candidate")
    s.add_argument("output")
    s = sub.add_parser("health")
    s.add_argument("path")
    s.add_argument("output")
    s.add_argument("--frames")
    a = p.parse_args(argv)
    try:
        if a.command == "doctor":
            result = inspect_project(a.path)
        elif a.command == "performance":
            result = performance(a.path)
        elif a.command == "assets":
            if a.max_bytes <= 0:
                raise ValueError("max-bytes must be positive")
            result = scan(a.path, a.max_bytes)
        elif a.command == "mesh":
            result = inspect_mesh_report(a.path, a.triangle_budget)
        elif a.command == "predict":
            prediction = predict(a.origin, a.receiver, a.velocity, horizon=a.horizon)
            result = {"found": prediction is not None, "prediction": prediction}
        elif a.command in ("lanes", "rank", "intercept"):
            with open(a.path, encoding="utf-8") as f:
                scenario = json.load(f)
            if a.command == "lanes":
                result = analyze_lane(scenario["origin"], scenario["target"], scenario["defenders"], a.radius)
            elif a.command == "intercept":
                result = interception_risk(scenario["origin"], scenario["target"], scenario["defenders"])
            else:
                result = {"candidates": rank_passes(scenario["origin"], scenario["receivers"], scenario["defenders"], a.radius)}
        elif a.command == "compare":
            result = compare(a.baseline, a.candidate)
        elif a.command == "references":
            result = scan_references(a.path)
        elif a.command == "report":
            result = write_report(a.baseline, a.candidate, a.output)
        elif a.command == "health":
            result = write_health_report(a.path, a.output, a.frames)
        elif a.command == "release":
            result = check(a.path, a.required)
        else:
            result = rolling_pass(a.distance, a.deceleration, a.arrival_speed)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(bool(result.get("issues")) or result.get("ready") is False)

if __name__ == "__main__":
    raise SystemExit(main())
