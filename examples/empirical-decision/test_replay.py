import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from replay import count_misses


class ReplayTests(unittest.TestCase):
    def test_policy_tradeoff(self):
        # At the fourth access both policies hit; the next insertion evicts
        # a under FIFO and b under LRU. The final read distinguishes them.
        for last, expected in (("a", (5, 4)), ("b", (4, 5))):
            trace = ["a", "b", "c", "a", "d", last]
            with self.subTest(last=last):
                self.assertEqual(
                    tuple(count_misses(trace, 3, p) for p in ("fifo", "lru")),
                    expected,
                )

    def test_equal_policies(self):
        for policy in ("fifo", "lru"):
            self.assertEqual(count_misses(list("abca"), 3, policy), 3)
            self.assertEqual(count_misses(list("abab"), 1, policy), 4)

    def test_invalid_inputs(self):
        for args in ((["a"], 0, "fifo"), ([], 3, "fifo"), (["a"], 3, "other")):
            with self.assertRaises(ValueError):
                count_misses(*args)

    def test_cli_reports_counts_and_rejects_missing_trace(self):
        script = Path(__file__).with_name("replay.py")
        with tempfile.TemporaryDirectory() as directory:
            trace = Path(directory) / "workload.txt"
            command = [sys.executable, str(script), str(trace), "--capacity", "3"]
            trace.write_text("a b c a d a\n", encoding="utf-8")
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(result.stdout), {
                "accesses": 6, "capacity": 3, "misses": {"fifo": 5, "lru": 4},
            })
            trace.unlink()
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
