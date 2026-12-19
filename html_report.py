"""Generate a standalone, escaped HTML performance comparison report."""
from html import escape
from pathlib import Path
from performance_compare import compare

def render_report(result, title="AE Studio performance comparison"):
    rows = []
    for name, metric in result["metrics"].items():
        change = metric["percent_change"]
        improved = change > 0 if name.endswith("fps") else change < 0
        status = "Unchanged" if change == 0 else ("Improved" if improved else "Regressed")
        rows.append(f"<tr><th scope='row'>{escape(name)}</th><td>{metric['baseline']:.2f}</td><td>{metric['candidate']:.2f}</td><td>{change:+.2f}%</td><td>{status}</td></tr>")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title><style>
body{{font:16px system-ui,sans-serif;max-width:960px;margin:40px auto;padding:0 20px;color:#172033;background:#f5f7fa}}table{{width:100%;border-collapse:collapse;background:white}}th,td{{padding:12px;text-align:left;border-bottom:1px solid #ddd}}thead{{background:#172033;color:white}}.scroll{{overflow-x:auto}}caption{{text-align:left;padding:12px}}footer{{margin-top:24px;color:#475569}}
</style></head><body><main><h1>{escape(title)}</h1><p>Baseline: {result['baseline_frames']} frames. Candidate: {result['candidate_frames']} frames.</p><div class="scroll"><table><caption>Frame-time comparison</caption><thead><tr><th>Metric</th><th>Baseline</th><th>Candidate</th><th>Change</th><th>Assessment</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div><footer>Compare equivalent workloads. FPS increases and frame-time decreases indicate improvement; these results do not establish statistical significance.</footer></main></body></html>"""

def write_report(baseline, candidate, output):
    report = render_report(compare(baseline,candidate))
    with Path(output).open("x", encoding="utf-8") as f:
        f.write(report)
    return {"report":str(output)}
