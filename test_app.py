import unittest
from app import eoq, reorder_point
class Tests(unittest.TestCase):
    def test_eoq(self): self.assertAlmostEqual(eoq(100, 2, 4),10)
    def test_rop(self): self.assertEqual(reorder_point(10,3,5),35)
    def test_invalid(self):
        with self.assertRaises(ValueError): eoq(100,2,0)
