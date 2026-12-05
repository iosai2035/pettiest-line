"""Tests for main.py: the pettiest-line entry program.

Standard library unittest only. No network is used by these tests, and the
program under test is verified statically to import no networking modules.
"""

import ast
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")

sys.path.insert(0, HERE)
import main as entry  # noqa: E402


class TestEntryLine(unittest.TestCase):
    def test_winner_is_one_line_within_limit(self):
        line, _ = entry.pick_winner()
        self.assertTrue(line)
        self.assertNotIn("\n", line)
        self.assertNotIn("\r", line)
        self.assertGreaterEqual(len(line), 1)
        self.assertLessEqual(len(line), 140)
        self.assertLessEqual(len(line.encode("utf-8")), 140)

    def test_winner_scores_highest(self):
        line, total = entry.pick_winner()
        self.assertEqual(total, 43)
        for other_line, other_scores in entry.CANDIDATES:
            if other_line == line:
                continue
            self.assertGreaterEqual(total, entry.score(other_scores))

    def test_all_candidates_pass_validation(self):
        for line, _ in entry.CANDIDATES:
            self.assertTrue(entry.validate(line))

    def test_all_candidates_are_valid_lines(self):
        for line, _ in entry.CANDIDATES:
            self.assertTrue(line)
            self.assertNotIn("\n", line)
            self.assertLessEqual(len(line), 140)

    def test_scores_are_in_range(self):
        for _, scores in entry.CANDIDATES:
            for value in scores.values():
                self.assertGreaterEqual(value, 0)
                self.assertLessEqual(value, 5)


class TestProgramBehaviour(unittest.TestCase):
    def _run(self, output_path):
        env = dict(os.environ)
        env["ENTRY_OUTPUT"] = output_path
        result = subprocess.run(
            [sys.executable, MAIN],
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        return result

    def test_output_file_is_exactly_the_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            self._run(out)
            with open(out, "rb") as handle:
                raw = handle.read()
            text = raw.decode("utf-8")
            self.assertNotIn("\n", text)
            self.assertEqual(text.encode("utf-8"), raw)
            self.assertEqual(text, entry.pick_winner()[0])
            self.assertFalse(raw.endswith(b"\n"))
            self.assertGreaterEqual(len(text), 1)
            self.assertLessEqual(len(text), 140)

    def test_deterministic_across_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "first.txt")
            second = os.path.join(tmp, "second.txt")
            self._run(first)
            self._run(second)
            with open(first, "rb") as handle:
                first_bytes = handle.read()
            with open(second, "rb") as handle:
                second_bytes = handle.read()
            self.assertEqual(first_bytes, second_bytes)

    def test_no_network_usage_statically(self):
        with open(MAIN, "r", encoding="utf-8") as handle:
            tree = ast.parse(handle.read())
        banned = {"socket", "urllib", "urllib.request", "http", "requests", "socketserver"}
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imported.add(node.module)
        self.assertTrue(banned.isdisjoint(imported),
                        msg="network imports found: %s" % (banned & imported,))

    def test_no_randomness_statically(self):
        with open(MAIN, "r", encoding="utf-8") as handle:
            tree = ast.parse(handle.read())
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imported.add(node.module)
        self.assertNotIn("random", imported)


if __name__ == "__main__":
    unittest.main()
