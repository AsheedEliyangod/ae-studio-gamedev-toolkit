import tempfile
import unittest
from pathlib import Path
from release_checker import check

class ReleaseTests(unittest.TestCase):
    def test_missing_empty_and_ready(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"README.md"
            self.assertFalse(check(d, ["README.md"])["ready"])
            p.touch()
            self.assertFalse(check(d, ["README.md"])["ready"])
            p.write_text("hello")
            self.assertTrue(check(d, ["README.md"])["ready"])

    def test_escape(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                check(d, ["../outside"])
