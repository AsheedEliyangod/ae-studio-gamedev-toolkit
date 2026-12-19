import unittest
from passing_lanes import analyze_lane

class LaneTests(unittest.TestCase):
    def test_blocked(self):
        r = analyze_lane((0,0),(10,0),[(5,1),(5,4)])
        self.assertFalse(r["clear"])
        self.assertEqual(len(r["risks"]),1)
        self.assertEqual(r["risks"][0]["lane_fraction"],.5)
    def test_clear(self):
        self.assertTrue(analyze_lane((0,0),(10,0),[(5,4)])["clear"])
    def test_zero_length(self):
        with self.assertRaises(ValueError):
            analyze_lane((0,0),(0,0),[])
