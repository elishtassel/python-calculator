import unittest
from main import add, subtract, multiply, divide, average

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(2.5, 4), 10.0)

    def test_divide_normal(self):
        self.assertEqual(divide(10, 2), 5.0)

    def test_average_normal(self):
        self.assertEqual(average([1, 2, 3, 4]), 2.5)

    def test_divide_zero_by_number(self):
        self.assertEqual(divide(0, 5), 0.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_average_empty_list(self):
        with self.assertRaises(ValueError):
            average([])
            

if __name__ == "__main__":
    unittest.main()
