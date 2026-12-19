"""Find unresolved GUID candidates in text-serialized Unity assets."""
import re
from pathlib import Path

GUID = re.compile(r"\bguid:\s*([0-9a-fA-F]{32})\b")
EXTENSIONS = {".unity",".prefab",".asset",".mat",".controller",".anim"}

def scan_references(root):
    root = Path(root)
    if not (root/"Assets").is_dir():
        raise ValueError("Expected Unity project with Assets directory")
    known, findings, skipped = set(), [], []
    roots = [root/"Assets",root/"Packages",root/"Library/PackageCache"]
    for folder in roots:
        for p in sorted(folder.rglob("*.meta")):
            if p.is_symlink():
                continue
            try:
                match = GUID.search(p.read_text(encoding="utf-8-sig"))
                if match:
                    known.add(match.group(1).lower())
            except (OSError,UnicodeError):
                skipped.append(str(p.relative_to(root)))
    for p in sorted((root/"Assets").rglob("*")):
        if p.is_symlink() or p.suffix.lower() not in EXTENSIONS or not p.is_file():
            continue
        try:
            data = p.read_text(encoding="utf-8-sig")
        except (OSError,UnicodeError):
            skipped.append(str(p.relative_to(root)))
            continue
        if not data.startswith("%YAML"):
            skipped.append(str(p.relative_to(root)))
            continue
        for guid in sorted(set(g.lower() for g in GUID.findall(data)) - known):
            if guid == "0"*32 or guid in {"0000000000000000e000000000000000","0000000000000000f000000000000000"}:
                continue
            findings.append({"asset":p.relative_to(root).as_posix(),"guid":guid})
    return {"unresolved_candidates":findings,"skipped":sorted(skipped),"known_guids":len(known)}
