"""Standalone local Unity health report."""
import json
from html import escape
from pathlib import Path
from unity_diagnostics import inspect_project
from unity_references import scan_references
from asset_validator import scan
from toolkit import performance

def write_health_report(root, output, frames=None):
    root = Path(root)
    data = {"Project": inspect_project(root), "Assets": scan(root/"Assets"),
            "References": scan_references(root)}
    if frames is not None:
        data["Performance"] = performance(frames)
    sections = []
    for name, result in data.items():
        sections.append(f"<section><h2>{escape(name)}</h2><pre>{escape(json.dumps(result,indent=2))}</pre></section>")
    document = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Unity project health</title><style>body{font:16px system-ui;max-width:1000px;margin:32px auto;padding:0 16px;background:#f1f5f9;color:#172033}section{background:white;border:1px solid #cbd5e1;border-radius:12px;padding:20px;margin:16px 0}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:14px}h2{margin-top:0}</style></head><body><main><h1>Unity project health</h1><p>Read-only diagnostics. Unresolved GUIDs are candidates, not confirmed missing assets. Review local paths before sharing.</p>""" + "".join(sections) + "</main></body></html>"
    with Path(output).open("x",encoding="utf-8") as f:
        f.write(document)
    return {"report":str(output)}
