import unittest
from calc.selection import statistic


class StatisticTests(unittest.TestCase):

    def test_minimum(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 1, seed=1), 11)

    def test_middle(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 4, seed=1), 35)

    def test_maximum(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 9, seed=1), 87)

    def test_single_element(self):
        values = [7]
        self.assertEqual(statistic(values, 1, seed=1), 7)

    def test_two_elements(self):
        values = [5, 1]
        self.assertEqual(statistic(values, 1, seed=1), 1)

    def test_small_arrays(self):
        arrays = [
            [3, 1, 2],
            [4, 2, 1, 3],
            [5, 3, 1, 4, 2]
        ]

        for original in arrays:
            expected = sorted(original)

            for k in range(1, len(original) + 1):
                with self.subTest(array=original, k=k):
                    values = original.copy()

                    self.assertEqual(
                        statistic(values, k, seed=1),
                        expected[k - 1]
                    )

    def test_sorted_array(self):
        values = [1, 2, 3, 4, 5]
        self.assertEqual(statistic(values, 3, seed=1), 3)

    def test_reverse_array(self):
        values = [5, 4, 3, 2, 1]
        self.assertEqual(statistic(values, 3, seed=1), 3)

    def test_negative_values(self):
        values = [-5, -1, -3, 0, 2]
        self.assertEqual(statistic(values, 2, seed=1), -3)

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_equal_elements(self):
        values = [7, 7, 7, 7]
        self.assertEqual(statistic(values, 1, seed=1), 7)

    def test_empty_array(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_zero_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_negative_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], -1)

    def test_rank_above_length(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 4)

    def test_float_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 1.5)

    def test_bool_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], True)

    def test_all_ranks(self):
        arrays = [
            [5, -1, 2, 2],
            [3, 1, 5, 2, 4],
            [7, 7, 7],
            [-100, 100, 0, -100, 100]
        ]

        seeds = [1, 2, 42]

        for original in arrays:
            expected = sorted(original)

            for seed in seeds:
                for k in range(1, len(original) + 1):

                    with self.subTest(
                        array=original,
                        seed=seed,
                        k=k
                    ):
                        values = original.copy()

                        result = statistic(values, k, seed)

                        self.assertEqual(
                            result,
                            expected[k - 1]
                        )

                        self.assertEqual(
                            sorted(values),
                            expected
                        )

    def test_composition(self):
        original = [5, 2, 2, -1, 9]

        values = original.copy()

        statistic(values, 3, seed=1)

        self.assertCountEqual(values, original)


if __name__ == "__main__":
    unittest.main()
