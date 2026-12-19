import tempfile
import unittest
from pathlib import Path
from performance_compare import compare
from unity_references import scan_references

class AdvancedTests(unittest.TestCase):
    def test_comparison(self):
        with tempfile.TemporaryDirectory() as d:
            a,b = Path(d)/"a.csv",Path(d)/"b.csv"
            a.write_text("frame_ms\n20\n")
            b.write_text("frame_ms\n10\n")
            self.assertEqual(compare(a,b)["metrics"]["average_fps"]["percent_change"],100)
    def test_reference(self):
        with tempfile.TemporaryDirectory() as d:
            a = Path(d)/"Assets"
            a.mkdir()
            (a/"known.meta").write_text("guid: "+"a"*32)
            (a/"scene.unity").write_text("%YAML 1.1\nguid: "+"a"*32+"\nguid: "+"b"*32)
            self.assertEqual(scan_references(d)["unresolved_candidates"],[{"asset":"Assets/scene.unity","guid":"b"*32}])
