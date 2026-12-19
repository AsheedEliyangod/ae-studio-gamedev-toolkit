import unittest
from passing_prediction import predict

class PredictionTests(unittest.TestCase):
    def test_stationary(self):
        r = predict((0,0),(10,0),(0,0))
        self.assertEqual(r["target"], (10,0))
        self.assertLessEqual(abs(r["travel_seconds"]-r["receiver_time"]), .01)
    def test_moving(self):
        r = predict((0,0),(10,0),(0,1))
        self.assertGreater(r["target"][1], 0)
    def test_no_solution(self):
        self.assertIsNone(predict((0,0),(1000,0),(0,0),horizon=1))
