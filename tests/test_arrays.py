import unittest
from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):

    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original.copy()

        result = shuffle(values, seed=1)

        self.assertIsNone(result)
        self.assertCountEqual(values, original)

    def test_empty_array(self):
        values = []

        result = shuffle(values, seed=1)

        self.assertEqual(values, [])
        self.assertIsNone(result)

    def test_single_element(self):
        values = [7]

        result = shuffle(values, seed=1)

        self.assertEqual(values, [7])
        self.assertIsNone(result)

    def test_equal_elements(self):
        values = [7, 7, 7, 7]

        shuffle(values, seed=1)

        self.assertEqual(values, [7, 7, 7, 7])

    def test_duplicates(self):
        original = [5, 3, 5, 1, 3]
        values = original.copy()

        shuffle(values, seed=1)

        self.assertCountEqual(values, original)

    def test_reproducibility(self):
        original = [1, 2, 3, 4, 5]

        first = original.copy()
        second = original.copy()

        shuffle(first, seed=1)
        shuffle(second, seed=1)

        self.assertEqual(first, second)

    def test_length(self):
        values = [1, 2, 3, 4, 5]

        original_length = len(values)

        shuffle(values, seed=1)

        self.assertEqual(len(values), original_length)

    def test_boundary_values(self):
        original = [-100, 100, 0, -100, 100]
        values = original.copy()

        shuffle(values, seed=1)

        self.assertCountEqual(values, original)

    def test_multiple_seeds(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]

        for seed in [None, 0, 1, 2, 42]:

            with self.subTest(seed=seed):
                values = original.copy()

                result = shuffle(values, seed=seed)

                self.assertIsNone(result)
                self.assertEqual(len(values), len(original))
                self.assertCountEqual(values, original)


if __name__ == "__main__":
    unittest.main()
