import tempfile
import unittest
from pathlib import Path
from toolkit import performance

class MetricsTests(unittest.TestCase):
    def test_tail(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"frames.csv"
            p.write_text("frame_ms\n" + "10\n"*99 + "100\n")
            r = performance(p)
            self.assertEqual(r["one_percent_low_fps"], 10)
            self.assertEqual(r["p99_frame_ms"], 10)
            self.assertEqual(r["max_frame_ms"], 100)
            self.assertEqual(r["frames_over_50_ms"], 1)
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"frames.csv"
            for value in ("nan", "0", "-1", "inf"):
                p.write_text("frame_ms\n"+value+"\n")
                with self.assertRaises(ValueError):
                    performance(p)
