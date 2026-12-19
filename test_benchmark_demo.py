import tempfile
import unittest
from pathlib import Path
from performance_compare import compare
from html_report import write_report

class BenchmarkDemoTests(unittest.TestCase):
    def test_documented_metrics_and_report(self):
        examples = Path(__file__).resolve().parent / "examples"
        baseline = examples / "benchmark_baseline.csv"
        candidate = examples / "benchmark_candidate.csv"
        result = compare(baseline, candidate)
        self.assertEqual(result["baseline_frames"], 5)
        self.assertEqual(result["candidate_frames"], 5)
        self.assertAlmostEqual(result["metrics"]["average_fps"]["percent_change"], 36.363636, places=5)
        self.assertAlmostEqual(result["metrics"]["p95_frame_ms"]["percent_change"], -40)
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "benchmark.html"
            write_report(baseline, candidate, output)
            self.assertIn("36.36%", output.read_text(encoding="utf-8"))
