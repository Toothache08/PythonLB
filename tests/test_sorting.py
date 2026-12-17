import unittest
from calc.sorting import METHODS


class SortingTests(unittest.TestCase):

    def check_sorting(self, original):

        for name, method in METHODS.items():

            for descending in [False, True]:

                with self.subTest(
                    method=name,
                    descending=descending,
                    array=original
                ):
                    values = original.copy()

                    expected = sorted(
                        original,
                        reverse=descending
                    )

                    result = method(values, descending)

                    self.assertIsNone(result)

                    self.assertEqual(values, expected)

    def test_available_methods(self):
        expected = {
            "bubble",
            "selection",
            "insertion",
            "counting",
            "quick",
            "merge",
            "heap"
        }

        self.assertEqual(set(METHODS), expected)

    def test_example_array(self):
        self.check_sorting([24, -76, 81, 43, -5])

    def test_single_element(self):
        self.check_sorting([7])

    def test_two_elements(self):
        self.check_sorting([5, 1])

    def test_small_array(self):
        self.check_sorting([4, 2, 1, 3])

    def test_duplicates(self):
        self.check_sorting([5, 3, 5, 1, 3])

    def test_equal_elements(self):
        self.check_sorting([7, 7, 7, 7, 7])

    def test_sorted_array(self):
        self.check_sorting([1, 2, 3, 4, 5])

    def test_reverse_array(self):
        self.check_sorting([5, 4, 3, 2, 1])

    def test_negative_values(self):
        self.check_sorting([-5, -1, -3, -2, -4])

    def test_mixed_values(self):
        self.check_sorting([5, -3, 0, -1, 7])

    def test_boundary_values(self):
        self.check_sorting([100, -100, 0, 100, -100])

    def test_zero_elements(self):
        self.check_sorting([0, 0, 0, 0, 0])


if __name__ == "__main__":
    unittest.main()
