import sys, unittest
sys.path.insert(0, "tools")
from milestone_risk import Milestone, completion_ratio, slip_risk, risk_band, riskiest

ON_TRACK = Milestone("api", 10, 5, 20, 10)
BEHIND = Milestone("ui", 10, 1, 20, 10)
DONE = Milestone("docs", 4, 4, 10, 10)

class T(unittest.TestCase):
    def test_ratio(self):
        self.assertEqual(completion_ratio(ON_TRACK), 0.5)
        self.assertEqual(slip_risk(ON_TRACK), 0.0)
        self.assertEqual(risk_band(ON_TRACK), "low")
    def test_behind(self):
        self.assertEqual(slip_risk(BEHIND), 0.4)
        self.assertEqual(risk_band(BEHIND), "high")
    def test_riskiest(self):
        self.assertEqual([m.name for m in riskiest([ON_TRACK, BEHIND, DONE])], ["ui", "api", "docs"])
        with self.assertRaises(ValueError):
            completion_ratio(Milestone("x", 0, 0, 5, 1))

if __name__ == "__main__":
    unittest.main()
