import tempfile
import unittest
from pathlib import Path
from toolkit import performance
from asset_validator import scan

class InputValidationTests(unittest.TestCase):
    def test_missing_csv_column(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"frames.csv"
            p.write_text("fps\n60\n")
            with self.assertRaises(ValueError):
                performance(p)
    def test_invalid_asset_budget(self):
        with tempfile.TemporaryDirectory() as d:
            for value in (0,-1,True,1.5):
                with self.assertRaises(ValueError):
                    scan(d,value)
