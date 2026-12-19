import tempfile
import unittest
from pathlib import Path
from toolkit import performance
from unity_references import scan_references

class DiagnosticReliabilityTests(unittest.TestCase):
    def test_duplicate_frame_column(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "frames.csv"
            path.write_text("frame_ms,frame_ms\n10,20\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                performance(path)

    def test_reference_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            assets = Path(tmp) / "Assets"
            assets.mkdir()
            for name in ("z.prefab", "a.prefab"):
                (assets / name).write_text("%YAML\nguid: " + "a"*32, encoding="utf-8")
            result = scan_references(tmp)
            self.assertEqual([r["asset"] for r in result["unresolved_candidates"]],
                             ["Assets/a.prefab", "Assets/z.prefab"])
