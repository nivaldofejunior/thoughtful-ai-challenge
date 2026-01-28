import unittest
from main import sort

class TestPackgeSort(unittest.TestCase):
    def test_standard_package(self):
        # Not bulky (vol < 1000000, dims < 150), Not heavy (mass < 20)
        self.assertEqual(sort(10, 10, 10, 10), "STANDARD")
        
    def test_bulky_by_volume(self):
        # Vol = 1000000, Not heavy
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        
    def test_bulky_by_dimension_width(self):
        # Width = 150, Not heavy
        self.assertEqual(sort(150, 10, 10, 10), "SPECIAL")

    def test_bulky_by_dimension_height(self):
        # Height = 150, Not heavy
        self.assertEqual(sort(10, 150, 10, 10), "SPECIAL")
        
    def test_bulky_by_dimension_length(self):
        # Length = 150, Not heavy
        self.assertEqual(sort(10, 10, 150, 10), "SPECIAL")

    def test_heavy_package(self):
        # Heavye (mass >= 20), Not bulky
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        
    def test_rejected_package(self):
        # Bulky AND Heavy
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        
    def test_rejected_by_dimension_and_heavy(self):
        # Bulky (dim) AND Heavy
        self.assertEqual(sort(150, 10, 10, 20), "REJECTED")

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            sort(-10, 10, 10, 10)
        with self.assertRaises(ValueError):
            sort(10, 10, 10, -5)
        with self.assertRaises(ValueError):
            sort(0, 10, 10, 10)
        with self.assertRaises(ValueError):
            sort(10, 10, 10, 0)
        with self.assertRaises(ValueError):
            sort(10, 0, 10, 10)
        with self.assertRaises(ValueError):
            sort(10, 10, 0, 10)

if __name__ == '__main__':
    unittest.main(exit=False)
