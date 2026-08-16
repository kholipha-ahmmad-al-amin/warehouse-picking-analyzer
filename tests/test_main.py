import unittest
from src.main import analyze
class FunctionalTest(unittest.TestCase):
 def test_report(self):
  report=analyze(); self.assertEqual(report["rows"],5); self.assertGreater(report["total"],0)
if __name__ == "__main__": unittest.main()
