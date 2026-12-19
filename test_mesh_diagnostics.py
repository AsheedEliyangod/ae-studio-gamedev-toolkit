import tempfile
import unittest
from pathlib import Path
from mesh_diagnostics import inspect_mesh_report

class MeshTests(unittest.TestCase):
    def test_budget(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"mesh.json"
            p.write_text('[{"name":"a","triangles":100},{"name":"b","triangles":200}]')
            r = inspect_mesh_report(p, 150)
            self.assertEqual(r["total_triangles"], 300)
            self.assertEqual(r["over_budget"], [{"name":"b","triangles":200}])
            p.write_text('[{"name":"a","triangles":-1}]')
            with self.assertRaises(ValueError):
                inspect_mesh_report(p)
