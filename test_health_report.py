import tempfile
import unittest
from pathlib import Path
from health_report import write_health_report

class HealthReportTests(unittest.TestCase):
    def test_report(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/"Assets").mkdir()
            output = root/"health.html"
            write_health_report(root,output)
            self.assertIn("References",output.read_text(encoding="utf-8"))
            with self.assertRaises(FileExistsError):
                write_health_report(root,output)
