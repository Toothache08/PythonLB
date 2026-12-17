import unittest
from calc.arrays import binary_search


class BinarySearchTests(unittest.TestCase):

    def test_existing_value(self):
        values = [1, 3, 5, 7, 9]
        target = 5

        index = binary_search(values, target)

        self.assertIsNotNone(index)
        self.assertEqual(values[index], target)

    def test_missing_value(self):
        values = [1, 3, 5, 7, 9]

        self.assertIsNone(binary_search(values, 4))

    def test_first_element(self):
        values = [1, 3, 5, 7, 9]

        self.assertEqual(binary_search(values, 1), 0)

    def test_last_element(self):
        values = [1, 3, 5, 7, 9]

        self.assertEqual(
            binary_search(values, 9),
            len(values) - 1
        )

    def test_single_element_found(self):
        values = [7]

        self.assertEqual(binary_search(values, 7), 0)

    def test_single_element_missing(self):
        values = [7]

        self.assertIsNone(binary_search(values, 3))

    def test_duplicates(self):
        values = [1, 2, 2, 2, 5]
        target = 2

        index = binary_search(values, target)

        self.assertIsNotNone(index)
        self.assertEqual(values[index], target)

    def test_equal_elements(self):
        values = [7, 7, 7, 7]
        target = 7

        index = binary_search(values, target)

        self.assertIsNotNone(index)
        self.assertEqual(values[index], target)

    def test_negative_values(self):
        values = [-9, -7, -5, -3, -1]
        target = -5

        index = binary_search(values, target)

        self.assertIsNotNone(index)
        self.assertEqual(values[index], target)

    def test_zero_value(self):
        values = [-5, -2, 0, 3, 7]

        self.assertEqual(binary_search(values, 0), 2)

    def test_boundary_values(self):
        values = [-100, -50, 0, 50, 100]

        for target in [-100, 100]:

            with self.subTest(target=target):

                index = binary_search(values, target)

                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_outside_range(self):
        values = [-10, -5, 0, 5, 10]

        for target in [-20, 20]:

            with self.subTest(target=target):

                self.assertIsNone(
                    binary_search(values, target)
                )

    def test_all_elements(self):
        values = [-100, -5, 0, 2, 2, 7, 100]

        for target in values:

            with self.subTest(target=target):

                index = binary_search(values, target)

                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_unchanged_array(self):
        values = [-5, -2, 0, 3, 7]
        original = values.copy()

        binary_search(values, 3)

        self.assertEqual(values, original)


if __name__ == "__main__":
    unittest.main()
