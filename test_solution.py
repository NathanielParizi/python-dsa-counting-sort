import unittest

from solution import sort_values


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        values = [5, -2, 4, 4, 0]
        sort_values(values)
        self.assertEqual(values, [-2, 0, 4, 4, 5])

    def test_case_2(self):
        from random import Random
        rng = Random(49)
        for trial in range(500):
            limit = 128 if trial % 2 else 3
            values = [rng.randint(-limit, limit) for _ in range(rng.randrange(65))]
            expected = sorted(values)
            sort_values(values)
            self.assertEqual(values, expected)

    def test_case_3(self):
        with self.assertRaises(ValueError):
            sort_values([0, 100], budget=100)


if __name__ == "__main__":
    unittest.main()
