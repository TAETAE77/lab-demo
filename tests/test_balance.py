import subprocess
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


class BalanceCLI(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.check_output(
            [sys.executable, "balance.py", *args, "sample.txt"],
            cwd=Path(__file__).resolve().parent.parent,
            text=True,
        )

    def test_stable_only(self):
        self.assertEqual(self.run_cli("--stable-only"), "1.002 g  안정\n1.001 g  안정\n1.003 g  안정\n")

    def test_default_includes_unstable(self):
        self.assertEqual(
            self.run_cli(),
            "0.412 g  흔들림\n0.957 g  흔들림\n1.002 g  안정\n1.001 g  안정\n1.003 g  안정\n",
        )


if __name__ == "__main__":
    unittest.main()
