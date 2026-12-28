from fractions import Fraction
import unittest

from src.schemes.scheme import Scheme


class TestModTwo(unittest.TestCase):
    def test_odd_denominator(self):
        for x in (Fraction(1, 3), Fraction(-3, 5), Fraction(3, 1)):
            s = Scheme(1, 1, 1, 1, [[x]], [[1 / x]], [[1]], z2=False)
            for den in (1, 3, -5):
                with self.subTest(x=x, den=den):
                    t = s.to_z2(den=den)
                    self.assertEqual((t.u, t.v, t.w), ([[1]], [[1]], [[1]]))
                    self.assertTrue(t.validate())

    def test_even_denominator(self):
        s = Scheme(1, 1, 1, 1, [[Fraction(1, 2)]], [[2]], [[1]], z2=False)
        with self.assertRaises(ValueError):
            s.to_z2(validate=False)
        with self.assertRaises(ValueError):
            Scheme(1, 1, 1, 1, s.u, s.v, s.w, z2=True, validate=False)

    def test_even_den(self):
        with self.assertRaises(ValueError):
            Scheme.naive(2, 3, 4).to_z2(den=2)


if __name__ == "__main__":
    unittest.main()
