import unittest, sys; sys.path.insert(0, "tools")
from datetime import date
from blocker_board import Blocker, age_days, age_bucket, by_owner, summarize

TODAY = date(2026, 12, 25)
B = [Blocker("api down", "sam", date(2026, 12, 24), "critical"),
     Blocker("vendor wait", "lee", date(2026, 12, 10)),
     Blocker("ancient", "sam", date(2026, 10, 1), "high"),
     Blocker("mid", "lee", date(2026, 12, 20))]

class T(unittest.TestCase):
    def test_age(self):
        self.assertEqual(age_days(B[0], TODAY), 1); self.assertEqual(age_days(B[2], TODAY), 85)
    def test_buckets(self):
        self.assertEqual(age_bucket(0), "fresh"); self.assertEqual(age_bucket(5), "week")
        self.assertEqual(age_bucket(20), "month"); self.assertEqual(age_bucket(31), "stale")
    def test_by_owner(self): self.assertEqual(by_owner(B), {"lee": 2, "sam": 2})
    def test_summary(self):
        s = summarize(B, TODAY)
        self.assertEqual(s["total"], 4); self.assertEqual(s["oldest_days"], 85)
        self.assertEqual(s["critical"], 1); self.assertEqual(s["stale_titles"], ["ancient"])
        self.assertEqual(s["by_bucket"], {"fresh": 1, "week": 1, "month": 1, "stale": 1})
    def test_empty(self):
        s = summarize([], TODAY); self.assertEqual(s["total"], 0); self.assertEqual(s["oldest_days"], 0)

if __name__ == "__main__": unittest.main()
