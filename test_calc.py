import unittest

from calc import add, divide, subtract


class TestAdd(unittest.TestCase):
    def test_add_integers(self):
        """Test adding integer values."""
        self.assertEqual(add(2, 3), 5)

    def test_add_decimals(self):
        """Test adding decimal values."""
        self.assertEqual(add(1.5, 2.25), 3.75)


class TestSubtract(unittest.TestCase):
    def test_subtract_integers(self):
        """Test subtracting integer values."""
        self.assertEqual(subtract(5, 3), 2)

    def test_subtract_decimals(self):
        """Test subtracting decimal values."""
        self.assertEqual(subtract(5.5, 2.25), 3.25)


class TestDivide(unittest.TestCase):
    def test_divide_integers(self):
        """Test dividing integer values."""
        self.assertEqual(divide(8, 2), 4)

    def test_divide_decimals(self):
        """Test dividing decimal values."""
        self.assertEqual(divide(7.5, 2.5), 3)

    def test_divide_by_zero(self):
        """Test that dividing by zero raises a clear error."""
        with self.assertRaisesRegex(ValueError, "Cannot divide by zero"):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
