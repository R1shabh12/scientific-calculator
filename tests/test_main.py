import unittest
from main import calculate

class Calculator(unittest.TestCase):
    def test_math(self):
        self.assertEqual(calculate('2+3*4'),14)
        self.assertAlmostEqual(calculate('sin(30)'),0.5)
        self.assertEqual(calculate('sqrt(81)+2^3'),17)
    def test_reject(self):
        with self.assertRaises(ValueError): calculate('__import__("os")')
        with self.assertRaises(ZeroDivisionError): calculate('2/0')
