import unittest

from greetings import greet


class GreetTests(unittest.TestCase):
    def test_greet_with_name(self):
        self.assertEqual(greet("Trang"), "Hello, Trang!")


if __name__ == "__main__":
    unittest.main()
