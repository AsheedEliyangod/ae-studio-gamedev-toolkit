"""Check a release directory against an explicit list of required files."""
import argparse
import json
from pathlib import Path

def check(root, required):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("Release directory does not exist")
    missing = []
    for name in required:
        p = (root / name).resolve()
        if not p.is_relative_to(root):
            raise ValueError("Required paths must remain inside release directory")
        if not p.is_file() or p.stat().st_size == 0:
            missing.append(name)
    return {"ready": not missing, "missing_or_empty": missing}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory")
    p.add_argument("required", nargs="+")
    a = p.parse_args()
    try:
        result = check(a.directory, a.required)
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["ready"] else 1)
