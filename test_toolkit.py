import tempfile
import unittest
from pathlib import Path
from toolkit import doctor, performance

class ToolkitTests(unittest.TestCase):
    def test_missing(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(len(doctor(root)["missing"]), 3)

    def test_performance(self):
        with tempfile.TemporaryDirectory() as root:
            p = Path(root) / "frames.csv"
            p.write_text("frame_ms\n10\n20\n", encoding="utf-8")
            self.assertAlmostEqual(performance(p)["average_fps"], 1000 / 15)
            self.assertEqual(performance(p)["p95_frame_ms"], 20)

if __name__ == "__main__":
    unittest.main()
