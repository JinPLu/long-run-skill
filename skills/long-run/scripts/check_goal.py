#!/usr/bin/env python3
"""Check a run's TASK.md and exact launch text without contacting a host."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
DIVIDER = re.compile(r"(?:-{3,}|─{3,})")
# Require a name or ellipsis. Leave numeric comparisons and Markdown URLs alone.
PLACEHOLDER = re.compile(r"<(?![a-zA-Z][\w+.-]*://)(?:[^\W\d]|\.{3}|…)[^<>\r\n]*>")


def inspect_text(text: str) -> tuple[str, list[str]]:
    """Return the recovery header and unresolved placeholders outside fences."""
    header = []
    headings = 0
    in_header = True
    fence = ""
    missing = []
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and not stripped.strip(fence[0]):
                fence = ""
        elif match := FENCE.match(line):
            fence = match[1]
        else:
            if stripped.startswith("## "):
                headings += 1
            if headings == 2 or DIVIDER.fullmatch(stripped):
                in_header = False
            if PLACEHOLDER.search(line):
                missing.append(f"line {number}: replace angle-bracket placeholder")
        if in_header:
            header.append(line)
    return "\n".join(header).strip(), missing


def read_text(path: Path, errors: list[str]) -> str:
    try:
        # Keep the exact launch length, including CRLF and trailing newlines.
        return path.read_bytes().decode("utf-8")
    except (OSError, UnicodeError) as exc:
        errors.append(f"{path}: cannot read UTF-8 text ({exc})")
        return ""


def positive(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("expected a positive character count")
    return number


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument("--task", required=True, type=Path)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--goal-text")
    source.add_argument("--goal-file", type=Path)
    parser.add_argument("--max-goal-chars", type=positive, default=800,
                        help="launch budget including prefix and newlines, at most 800")
    parser.add_argument("--host-limit", type=positive, default=4000,
                        help="exclusive host limit, at most 4000")
    parser.add_argument("--max-recovery-chars", type=positive, default=600,
                        help="printable characters in the recovery header")
    parser.add_argument("--allow-long-goal", action="store_true",
                        help="allow exceeding the budget below the host limit")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    errors, warnings = [], []
    task = read_text(args.task, errors)
    goal = (read_text(args.goal_file, errors) if args.goal_file is not None
            else args.goal_text)
    header, task_issues = inspect_text(task)
    _, goal_issues = inspect_text(goal)
    recovery_chars = sum(c.isprintable() for c in header)
    if not task.strip():
        errors.append("TASK.md must be readable and nonempty")
    elif not recovery_chars:
        errors.append("put a recovery header before the first divider")
    elif recovery_chars > args.max_recovery_chars:
        errors.append(f"shorten recovery header to <= {args.max_recovery_chars} "
                      "visible characters, move details below ---")
    errors.extend(f"TASK.md {issue}" for issue in task_issues)
    errors.extend(f"goal {issue}" for issue in goal_issues)
    budget = min(800, args.max_goal_chars)
    limit = min(4000, args.host_limit)
    if not goal.strip():
        errors.append("launch text is empty")
    elif len(goal) >= limit:
        errors.append(f"goal must be < {limit} characters or the host may truncate or drop it")
    elif len(goal) > budget:
        message = f"goal exceeds {budget} characters"
        if args.allow_long_goal:
            warnings.append(message)
        else:
            errors.append(message + ", shorten it or use --allow-long-goal")

    result = "FAIL" if errors else "OK"
    stats = dict(task_chars=len(task), recovery_chars=recovery_chars, goal_chars=len(goal))
    if args.json:
        print(json.dumps(dict(result=result, **stats, errors=errors, warnings=warnings)))
    else:
        print(result, *(f"{key}={value}" for key, value in stats.items()))
        for message in warnings:
            print("WARNING:", message)
        for message in errors:
            print("ERROR:", message)
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
