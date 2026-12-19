"""Read-only asset inventory and duplicate detection."""
import argparse
import hashlib
import json
from pathlib import Path

def scan(root, max_bytes=10*1024*1024):
    if type(max_bytes) is not int or max_bytes < 1:
        raise ValueError("max_bytes must be a positive integer")
    root = Path(root)
    if not root.is_dir():
        raise ValueError("Asset directory does not exist")
    groups, oversized = {}, []
    count = 0
    for p in sorted(root.rglob("*")):
        if p.is_symlink() or not p.is_file() or p.suffix == ".meta":
            continue
        name = p.relative_to(root).as_posix()
        size = p.stat().st_size
        count += 1
        if size > max_bytes:
            oversized.append({"path": name, "bytes": size})
        digest = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                digest.update(chunk)
        groups.setdefault(digest.hexdigest(), []).append(name)
    return {"files": count, "oversized": oversized,
            "duplicates": [v for v in groups.values() if len(v) > 1]}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    parser.add_argument("--max-bytes", type=int, default=10485760)
    args = parser.parse_args()
    if args.max_bytes < 1:
        parser.error("max-bytes must be positive")
    try:
        print(json.dumps(scan(args.directory, args.max_bytes), indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
