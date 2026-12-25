import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from balance import parse_line, summarize


class ParseLine(unittest.TestCase):
    def test_stable(self):
        self.assertEqual(parse_line("ST,GS,  ,   1.234  g"), {"stable": True, "grams": 1.234})

    def test_unstable_negative(self):
        self.assertEqual(parse_line("US,GS,  ,-  0.010  g"), {"stable": False, "grams": -0.01})

    def test_rejects_garbage(self):
        for bad in ("", "hello", "ST,GS,  ,  1.0  kg"):
            with self.assertRaises(ValueError):
                parse_line(bad)


class Summarize(unittest.TestCase):
    def test_uses_only_stable(self):
        recs = [parse_line(l) for l in Path(__file__).resolve().parent.parent.joinpath("sample.txt").read_text().splitlines() if l.strip()]
        s = summarize(recs)
        self.assertEqual(s["count"], 3)
        self.assertAlmostEqual(s["mean"], 1.002)
        self.assertAlmostEqual(s["stdev"], 0.001)  # 표본(n-1) 기준

    def test_too_few_values(self):
        self.assertEqual(summarize([]), {"count": 0, "mean": None, "stdev": None})
        one = summarize([{"stable": True, "grams": 2.0}, {"stable": False, "grams": 9.0}])
        self.assertEqual(one, {"count": 1, "mean": 2.0, "stdev": None})


if __name__ == "__main__":
    unittest.main()
