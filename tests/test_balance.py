import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from balance import parse_line


class ParseLine(unittest.TestCase):
    def test_stable(self):
        self.assertEqual(parse_line("ST,GS,  ,   1.234  g"), {"stable": True, "grams": 1.234})

    def test_unstable_negative(self):
        self.assertEqual(parse_line("US,GS,  ,-  0.010  g"), {"stable": False, "grams": -0.01})

    def test_rejects_garbage(self):
        for bad in ("", "hello", "ST,GS,  ,  1.0  kg"):
            with self.assertRaises(ValueError):
                parse_line(bad)


if __name__ == "__main__":
    unittest.main()
