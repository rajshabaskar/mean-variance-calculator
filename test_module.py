
import unittest
from mean_var_std import calculate


class UnitTests(unittest.TestCase):

    def test_calculate(self):
        actual = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])

        self.assertEqual(
            actual['mean'],
            [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0]
        )

        self.assertEqual(
            actual['max'],
            [[6, 7, 8], [2, 5, 8], 8]
        )

        self.assertEqual(
            actual['min'],
            [[0, 1, 2], [0, 3, 6], 0]
        )

        self.assertEqual(
            actual['sum'],
            [[9, 12, 15], [3, 12, 21], 36]
        )

    def test_error(self):
        with self.assertRaises(ValueError):
            calculate([1, 2, 3, 4, 5])


if __name__ == '__main__':
    unittest.main()
