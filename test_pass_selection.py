import unittest
from pass_selection import rank_passes

class SelectionTests(unittest.TestCase):
    def test_clear_first(self):
        r = rank_passes((0,0), [((10,0),(0,0)),((0,10),(0,0))], [(5,0)])
        self.assertEqual(r[0]["receiver_index"],1)
        self.assertTrue(r[0]["lane"]["clear"])
    def test_speed_limit(self):
        self.assertEqual(rank_passes((0,0), [((10,0),(0,0))], [], max_launch_speed=1), [])
    def test_empty(self):
        self.assertEqual(rank_passes((0,0), [], []), [])
