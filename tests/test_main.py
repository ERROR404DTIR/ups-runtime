import unittest
from main import estimate
class UPSRuntimeTests(unittest.TestCase):
 def test_estimate_uses_all_factors(self):
  r=estimate(24,9,90,.82,.65)
  self.assertAlmostEqual(r["runtime_minutes"],76.75,places=2)
 def test_rejects_zero_load(self):
  with self.assertRaises(ValueError): estimate(12,7,0)
 def test_rejects_invalid_efficiency(self):
  with self.assertRaises(ValueError): estimate(12,7,40,1.2,.7)
if __name__=="__main__": unittest.main()
