import unittest
import json
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from ae_toolkit import main

class FootballCLITests(unittest.TestCase):
    def test_scenario(self):
        path = str(Path(__file__).parent / "examples/passing_scenario.json")
        for command in ("lanes", "rank"):
            with redirect_stdout(StringIO()) as out:
                self.assertEqual(main([command,path]),0)
            result = json.loads(out.getvalue())
            if command == "lanes":
                self.assertFalse(result["clear"])
            else:
                self.assertEqual(result["candidates"][0]["receiver_index"],1)
