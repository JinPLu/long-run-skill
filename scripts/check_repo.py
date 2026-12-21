#!/usr/bin/env python3
"""Zero-dependency repository validator for long-run-skill."""

from __future__ import annotations

from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "long-run"
SKILL_MD = SKILL_DIR / "SKILL.md"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
EVALS_YAML = ROOT / "evals" / "cases.yaml"

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)\)")
FORBIDDEN_PATTERNS = (
    re.compile(r"/Users/[A-Za-z0-9_-]+"),
    re.compile(r"\bWorldModel\b"),
    re.compile(r"\bServerPilot\b"),
    re.compile(r"\bRoboDojo\b"),
    re.compile(r"\bmt-code-agent\b"),
    re.compile(r"\bpelican-cot\b"),
    re.compile(r"\bbaidu-baige\b"),
    re.compile(r"\btokenhub\b", re.I),
    re.compile(r"\bpersonal OAuth\b", re.I),
)


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    fm, sep, body = text[4:].partition("\n---\n")
    if not sep:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    meta: dict[str, str] = {}
    for line in fm.splitlines():
        if not line.strip():
            continue
        k, s, v = line.partition(":")
        if not s:
            raise ValueError(f"{path}: invalid frontmatter line: {line}")
        meta[k.strip()] = v.strip().strip('"')
    return meta, body


def validate_skill() -> list[str]:
    errors: list[str] = []
    if not SKILL_MD.is_file():
        return [f"missing {SKILL_MD}"]
    meta, body = parse_frontmatter(SKILL_MD)
    if meta.get("name") != "long-run":
        errors.append(f"SKILL.md name must be 'long-run', got {meta.get('name')!r}")
    desc = meta.get("description", "")
    if not (50 <= len(desc) <= 1024):
        errors.append(f"SKILL.md description length out of bounds: {len(desc)}")
    if not meta.get("argument-hint"):
        errors.append("SKILL.md missing argument-hint")
    # Claude Code keeps only the first 5,000 tokens of a skill after compaction; this stays
    # well inside that and stops the file from quietly growing back.
    size = len(SKILL_MD.read_text(encoding="utf-8"))
    if size > 11000:
        errors.append(f"SKILL.md exceeds its 11,000-character budget ({size})")

    # Check relative links inside skills/long-run/
    for md in SKILL_DIR.rglob("*.md"):
        content = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(content):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{md.relative_to(ROOT)}: broken relative link {target!r}")

    # No per-skill README or changelog
    for bad in ("README.md", "README_ZH.md", "CHANGELOG.md", "CHANGELOG_ZH.md"):
        if (SKILL_DIR / bad).exists():
            errors.append(f"do not place {bad} inside skills/long-run/")

    # Validate agents/openai.yaml
    if not OPENAI_YAML.is_file():
        errors.append(f"missing {OPENAI_YAML}")
    else:
        oy = OPENAI_YAML.read_text(encoding="utf-8")
        if "$long-run" not in oy:
            errors.append("agents/openai.yaml default_prompt must invoke $long-run")
        m_sd = re.search(r'short_description:\s*"([^"]+)"', oy)
        if not m_sd or not (25 <= len(m_sd.group(1)) <= 64):
            errors.append("agents/openai.yaml short_description must be 25-64 characters")
    return errors


def validate_evals() -> list[str]:
    errors: list[str] = []
    if not EVALS_YAML.is_file():
        return [f"missing {EVALS_YAML}"]
    text = EVALS_YAML.read_text(encoding="utf-8")
    ids = re.findall(r"^\s*-\s+id:\s*([a-z0-9-]+)\s*$", text, re.M)
    if len(ids) < 5:
        errors.append(f"evals/cases.yaml must have at least 5 cases (found {len(ids)})")
    if len(ids) != len(set(ids)):
        errors.append("evals/cases.yaml contains duplicate case IDs")
    if "skill: long-run" not in text:
        errors.append("evals/cases.yaml missing skill: long-run entries")
    if not re.search(r"^should_not_trigger:\s*$", text, re.M):
        errors.append("evals/cases.yaml missing should_not_trigger requests")
    return errors


def validate_hygiene() -> list[str]:
    errors: list[str] = []
    self_path = Path(__file__).resolve()
    files: list[Path] = []
    res = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard"],
        capture_output=True,
        text=True,
    )
    if res.returncode == 0 and res.stdout.strip():
        files = [(ROOT / rel).resolve() for rel in res.stdout.splitlines()]
    else:
        files = [p.resolve() for p in ROOT.rglob("*") if ".git" not in p.parts]

    for fp in files:
        if fp == self_path or not fp.is_file():
            continue
        if fp.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".pyc"}:
            continue
        content = fp.read_text(encoding="utf-8", errors="replace")
        for pat in FORBIDDEN_PATTERNS:
            m = pat.search(content)
            if m:
                errors.append(f"{fp.relative_to(ROOT)}: forbidden private token {m.group(0)!r}")
    return errors


def main() -> int:
    errors = [*validate_skill(), *validate_evals(), *validate_hygiene()]
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: skill metadata, relative links, evals/cases.yaml, and open-source hygiene all pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
