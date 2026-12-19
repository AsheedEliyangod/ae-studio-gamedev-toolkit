import tempfile
import unittest
from pathlib import Path
from unity_diagnostics import inspect_project
from ae_toolkit import main
from contextlib import redirect_stdout
from io import StringIO

class DiagnosticsTests(unittest.TestCase):
    def test_valid_project(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for name in ("Assets", "Packages", "ProjectSettings"):
                (root/name).mkdir()
            (root/"Packages/manifest.json").write_text('{"dependencies":{"com.example":"1.0.0"}}')
            (root/"ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: 6000.0.1f1")
            result = inspect_project(root)
            self.assertEqual(result["issues"], [])
            self.assertEqual(result["package_count"], 1)
            with redirect_stdout(StringIO()):
                self.assertEqual(main(["doctor", d]), 0)
            (root/"Packages/manifest.json").write_text("[]")
            self.assertTrue(inspect_project(root)["issues"])

    def test_missing_project(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(len(inspect_project(d)["issues"]), 3)
            with redirect_stdout(StringIO()):
                self.assertEqual(main(["doctor", d]), 1)
