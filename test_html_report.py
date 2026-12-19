import unittest
import tempfile
from pathlib import Path
from html_report import render_report, write_report

class ReportTests(unittest.TestCase):
    def test_escape(self):
        result = {"baseline_frames":1,"candidate_frames":1,"metrics":{}}
        self.assertIn("&lt;script&gt;",render_report(result,"<script>"))
        self.assertNotIn("<script>",render_report(result,"<script>"))
    def test_report(self):
        with tempfile.TemporaryDirectory() as d:
            a,b,o = [Path(d)/x for x in ("a.csv","b.csv","report.html")]
            a.write_text("frame_ms\n20\n")
            b.write_text("frame_ms\n10\n")
            write_report(a,b,o)
            self.assertIn("Improved",o.read_text())
            self.assertIn("bar candidate",o.read_text())
            self.assertIn("width:100.000%",o.read_text())
            with self.assertRaises(FileExistsError):
                write_report(a,b,o)
