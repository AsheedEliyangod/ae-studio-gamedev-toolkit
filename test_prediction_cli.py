import unittest
import json
from io import StringIO
from contextlib import redirect_stdout
from ae_toolkit import main

class PredictionCLITests(unittest.TestCase):
    def test_prediction(self):
        with redirect_stdout(StringIO()) as output:
            self.assertEqual(main(["predict","--origin","0","0","--receiver","10","0","--velocity","0","1"]),0)
        self.assertTrue(json.loads(output.getvalue())["found"])
