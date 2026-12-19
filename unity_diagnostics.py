"""Inspect Unity package manifests and project version without editing files."""
import json
from pathlib import Path

def inspect_project(root):
    root = Path(root)
    issues = []
    version = None
    dependencies = {}
    if not (root / "Assets").is_dir():
        issues.append("Missing Assets directory")
    try:
        lines = (root / "ProjectSettings/ProjectVersion.txt").read_text(encoding="utf-8-sig").splitlines()
        version = next((s.split(":", 1)[1].strip() for s in lines if s.startswith("m_EditorVersion:")), None)
        if not version:
            issues.append("Missing editor version")
    except (OSError, UnicodeError):
        issues.append("Cannot read ProjectVersion.txt")
    try:
        manifest = json.loads((root / "Packages/manifest.json").read_text(encoding="utf-8-sig"))
        deps = manifest.get("dependencies") if isinstance(manifest, dict) else None
        if not isinstance(deps, dict) or not all(isinstance(v, str) and v.strip() for v in deps.values()):
            issues.append("Invalid manifest dependencies")
        else:
            dependencies = deps
    except (OSError, ValueError):
        issues.append("Cannot read valid package manifest")
    return {"editor_version": version, "package_count": len(dependencies), "issues": issues}
