import unittest
from interception import interception_risk

class InterceptionTests(unittest.TestCase):
    def test_moving_reach(self):
        self.assertFalse(interception_risk((0,0),(20,0),[((10,4),6,0.1,0.5)])["clear"])
    def test_stationary_clear(self):
        self.assertTrue(interception_risk((0,0),(20,0),[((10,4),0,0.1,0.5)])["clear"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            interception_risk((0,0),(20,0),[],step=0)
