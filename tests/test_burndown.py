
import unittest,sys; sys.path.insert(0,"tools")
from burndown import burndown, projected_finish
class T(unittest.TestCase):
 def test_burndown(self): self.assertEqual(burndown(40,[10,10,5]),[30,20,15])
 def test_projection(self):
  self.assertEqual(projected_finish(40,[10,10]),2); self.assertIsNone(projected_finish(40,[]))
if __name__=="__main__": unittest.main()
