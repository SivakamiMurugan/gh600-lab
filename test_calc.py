import unittest

from calc import add, subtract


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


if __name__ == "__main__":
    unittest.main()
