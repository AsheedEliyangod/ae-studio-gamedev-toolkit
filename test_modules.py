import tempfile
import unittest
from pathlib import Path
from asset_validator import scan
from football_lab import rolling_pass

class ModuleTests(unittest.TestCase):
    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as d:
            for name in ("a.bin", "b.bin"):
                (Path(d)/name).write_bytes(b"abc")
            result = scan(d, 2)
            self.assertEqual(result["duplicates"], [["a.bin", "b.bin"]])
            self.assertEqual(len(result["oversized"]), 2)

    def test_pass(self):
        result = rolling_pass(12, 1.5, 2)
        self.assertAlmostEqual(result["launch_mps"]**2, 40)
        self.assertAlmostEqual(result["launch_mps"] - 1.5*result["travel_seconds"], 2)

    def test_invalid_pass(self):
        with self.assertRaises(ValueError):
            rolling_pass(-1, 1)
