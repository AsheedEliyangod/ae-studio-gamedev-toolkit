"""Generate a standalone, escaped HTML performance comparison report."""
from html import escape
from pathlib import Path
from performance_compare import compare

def render_report(result, title="AE Studio performance comparison"):
    rows = []
    charts = []
    for name, metric in result["metrics"].items():
        change = metric["percent_change"]
        improved = change > 0 if name.endswith("fps") else change < 0
        status = "Unchanged" if change == 0 else ("Improved" if improved else "Regressed")
        maximum = max(metric["baseline"], metric["candidate"])
        bars = []
        for label, key in (("Baseline", "baseline"), ("Candidate", "candidate")):
            value = metric[key]
            width = 100 * value / maximum if maximum else 0
            bars.append(f"<div class='barrow'><span>{label}</span><div class='track'><div class='bar {key}' style='width:{width:.3f}%'></div></div><strong>{value:.2f}</strong></div>")
        charts.append(f"<section class='metric'><h2>{escape(name.replace('_',' ').title())}</h2>{''.join(bars)}<p>{status}: {change:+.2f}%</p></section>")
        rows.append(f"<tr><th scope='row'>{escape(name)}</th><td>{metric['baseline']:.2f}</td><td>{metric['candidate']:.2f}</td><td>{change:+.2f}%</td><td>{status}</td></tr>")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title><style>
body{{font:16px system-ui,sans-serif;max-width:960px;margin:40px auto;padding:0 20px;color:#172033;background:#f5f7fa}}table{{width:100%;border-collapse:collapse;background:white}}th,td{{padding:12px;text-align:left;border-bottom:1px solid #ddd}}thead{{background:#172033;color:white}}.scroll{{overflow-x:auto}}caption{{text-align:left;padding:12px}}footer{{margin-top:24px;color:#475569}}.charts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:24px 0}}.metric{{background:white;border:1px solid #cbd5e1;border-radius:12px;padding:16px}}.metric h2{{font-size:16px;margin-top:0}}.barrow{{display:grid;grid-template-columns:80px 1fr 65px;align-items:center;gap:8px;margin:10px 0;font-size:13px}}.track{{background:#e2e8f0;height:14px;border-radius:4px;overflow:hidden}}.bar{{height:100%;background:#64748b}}.candidate{{background:#2563eb}}
</style></head><body><main><h1>{escape(title)}</h1><p>Baseline: {result['baseline_frames']} frames. Candidate: {result['candidate_frames']} frames.</p><div class="charts">{''.join(charts)}</div><div class="scroll"><table><caption>Frame-time comparison</caption><thead><tr><th>Metric</th><th>Baseline</th><th>Candidate</th><th>Change</th><th>Assessment</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div><footer>Compare equivalent workloads. FPS increases and frame-time decreases indicate improvement; these results do not establish statistical significance.</footer></main></body></html>"""

def write_report(baseline, candidate, output):
    report = render_report(compare(baseline,candidate))
    with Path(output).open("x", encoding="utf-8") as f:
        f.write(report)
    return {"report":str(output)}
