import json
import unittest
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from ae_toolkit import main

class InterceptionCLITests(unittest.TestCase):
    def test_example(self):
        path = Path(__file__).parent / "examples/interception.json"
        with redirect_stdout(StringIO()) as out:
            self.assertEqual(main(["intercept", str(path)]), 0)
        self.assertFalse(json.loads(out.getvalue())["clear"])
