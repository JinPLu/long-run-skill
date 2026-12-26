"""Run with python3 evals/test_check_goal.py from the repository root."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[1] / "skills/long-run/scripts/check_goal.py"


class GoalPreflight(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.task = Path(folder.name) / "TASK.md"
        self.task.write_text("Resume\n---\nBrief", encoding="utf-8")

    def check(self, expected, *args):
        run = subprocess.run([sys.executable, str(CHECK), "--task", str(self.task),
                              "--json", *args], capture_output=True, text=True)
        self.assertEqual(run.returncode, expected, run.stdout + run.stderr)
        report = json.loads(run.stdout)
        self.assertEqual(report["result"], "FAIL" if expected else "OK")
        self.assertEqual(bool(report["errors"]), bool(expected))
        return report

    def test_length_boundaries(self):
        for size, allow, status in [(800, False, 0), (801, False, 1), (801, True, 0),
                                    (3999, True, 0), (4000, True, 1), (4001, False, 1)]:
            with self.subTest(size=size, allow=allow):
                goal = "/goal " + "验" * (size - 6)
                flags = ["--allow-long-goal"] if allow else []
                report = self.check(status, "--goal-text", goal, *flags)
                self.assertEqual(report["goal_chars"], size)
                self.assertEqual(bool(report["warnings"]), allow and not status)
        self.check(1, "--goal-text", "a" * 801, "--max-goal-chars", "900")
        self.check(1, "--goal-text", "a" * 4000, "--host-limit", "5000", "--allow-long-goal")

    def test_header_boundaries(self):
        for divider in ("---", "───", "## Brief"):
            with self.subTest(divider=divider):
                header = "## " + "字" * 597
                text = header + "\n" + divider + "\n" + "x" * 900
                self.task.write_text(text, encoding="utf-8")
                report = self.check(0, "--goal-text", "/goal Read TASK.md")
                self.assertEqual(report["recovery_chars"], 600)
                self.assertEqual(report["task_chars"], len(text))
                self.task.write_text(header + "字", encoding="utf-8")
                self.check(1, "--goal-text", "go")

    def test_placeholders_and_fences(self):
        text = "Now\n---\n<12 and <=800\n```md\n<TASK.md>\n```\n"
        self.task.write_text(text, encoding="utf-8")
        self.check(0, "--goal-text", "x<12 and y>4\n~~~\n<demo>\n~~~")
        for token in ("<placeholder>", "<progress-file>", "<the question...>", "<HH:MM...>"):
            self.check(1, "--goal-text", "/goal " + token)
        self.task.write_text(text + "<TASK.md>", encoding="utf-8")
        self.check(1, "--goal-text", "go")

    def test_files_and_overrides(self):
        goal = self.task.with_name("goal.txt")
        self.check(1, "--goal-file", str(goal))
        goal.write_bytes(b"go\r\n")
        report = self.check(0, "--goal-file", str(goal))
        self.assertEqual(report["goal_chars"], 4)
        self.check(1, "--goal-file", str(goal), "--host-limit", "4", "--allow-long-goal")
        self.check(1, "--goal-text", "go", "--max-goal-chars", "1")
        self.check(1, "--goal-text", "go", "--max-recovery-chars", "5")
        self.check(1, "--goal-text", " ")
        for data in (b"", b"   \n", b"\xff"):
            self.task.write_bytes(data)
            self.check(1, "--goal-text", "go")
        self.task.unlink()
        self.check(1, "--goal-text", "go")


if __name__ == "__main__":
    unittest.main()
