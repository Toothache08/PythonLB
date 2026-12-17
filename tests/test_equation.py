import unittest
from calc.equation import solve


class EquationTests(unittest.TestCase):

    def test_two_roots(self):
        kind, d, roots = solve(1, -3, 2)

        self.assertEqual(d, 1)
        self.assertCountEqual(roots, [2, 1])

    def test_one_root(self):
        kind, d, roots = solve(1, 2, 1)

        self.assertEqual(d, 0)
        self.assertEqual(len(roots), 1)
        self.assertAlmostEqual(roots[0], -1)

    def test_no_real_roots(self):
        kind, d, roots = solve(1, 1, 1)

        self.assertEqual(d, -3)
        self.assertEqual(len(roots), 0)

    def test_linear_equation(self):
        kind, d, roots = solve(0, 2, -6)

        self.assertEqual(kind, "линейное")
        self.assertIsNone(d)
        self.assertEqual(len(roots), 1)
        self.assertAlmostEqual(roots[0], 3)

    def test_negative_root(self):
        kind, d, roots = solve(0, 2, 6)

        self.assertEqual(kind, "линейное")
        self.assertAlmostEqual(roots[0], -3)

    def test_zero_root(self):
        kind, d, roots = solve(0, 2, 0)

        self.assertAlmostEqual(roots[0], 0)

    def test_negative_coefficient(self):
        kind, d, roots = solve(-1, 3, -2)

        self.assertEqual(d, 1)
        self.assertCountEqual(roots, [1, 2])

    def test_zero_coefficient_b(self):
        kind, d, roots = solve(1, 0, -4)

        self.assertEqual(d, 16)
        self.assertCountEqual(roots, [-2, 2])

    def test_not_equation(self):
        with self.assertRaises(ValueError):
            solve(0, 0, 5)

    def test_all_zero_coefficients(self):
        with self.assertRaises(ValueError):
            solve(0, 0, 0)

    def test_above_maximum(self):
        coefficients = [
            (10001, 1, 1),
            (1, 10001, 1),
            (1, 1, 10001)
        ]

        for a, b, c in coefficients:

            with self.subTest(a=a, b=b, c=c):

                with self.assertRaises(ValueError):
                    solve(a, b, c)

    def test_below_minimum(self):
        coefficients = [
            (-10001, 1, 1),
            (1, -10001, 1),
            (1, 1, -10001)
        ]

        for a, b, c in coefficients:

            with self.subTest(a=a, b=b, c=c):

                with self.assertRaises(ValueError):
                    solve(a, b, c)

    def test_boundary_coefficients(self):
        kind, d, roots = solve(10000, 0, -10000)

        self.assertEqual(d, 400000000)
        self.assertCountEqual(roots, [-1, 1])


if __name__ == "__main__":
    unittest.main()