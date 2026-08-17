import unittest


def greet():
    return "Hello, World!"


class TestGreet(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet(), "Hello, World!")


if __name__ == "__main__":
    print(greet())
    unittest.main()
