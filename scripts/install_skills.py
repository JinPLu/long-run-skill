#!/usr/bin/env python3
"""Install the self-contained Long Run skill into agent-harness skills directories."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "long-run"
LEGACY_NAMES = ("mission-brief",)

# Convenience discovery only. The skill does not depend on these harnesses.
# Unknown platforms: pass --dest <that-harness-skills-dir>.
DISCOVERY_DIRS = (
    Path.home() / ".agents" / "skills",
    Path.home() / ".claude" / "skills",
    Path.home() / ".codex" / "skills",
    Path.home() / ".config" / "opencode" / "skills",
    Path.home() / ".copilot" / "skills",
    Path.home() / ".cursor" / "skills",
    Path.home() / ".gemini" / "skills",
    Path.home() / ".gemini" / "config" / "skills",
    Path.home() / ".hermes" / "skills",
    Path.home() / ".kiro" / "skills",
)


def skill_source() -> Path:
    path = ROOT / "skills" / SKILL_NAME
    if not (path / "SKILL.md").is_file():
        raise SystemExit(f"missing installable skill: {path}")
    return path


def discovered_destinations() -> list[Path]:
    return sorted(path for path in DISCOVERY_DIRS if path.is_dir())


def resolve_destinations(explicit: list[Path], discover: bool) -> list[Path]:
    dests: list[Path] = []
    seen: set[Path] = set()
    for path in explicit:
        expanded = path.expanduser()
        key = expanded.resolve() if expanded.exists() else expanded
        if key not in seen:
            dests.append(expanded)
            seen.add(key)
    if discover:
        for path in discovered_destinations():
            key = path.resolve()
            if key not in seen:
                dests.append(path)
                seen.add(key)
    return dests


def remove_existing(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def foreign_entries(target: Path, managed: set[str]) -> list[str]:
    """Top-level entries in an installed folder that this installer did not put there."""
    if target.is_symlink() or not target.is_dir():
        return []
    return sorted(p.name for p in target.iterdir() if p.name not in managed and p.name != ".DS_Store")


def install_into(dest: Path, source: Path, link: bool, dry_run: bool, clean_legacy: bool) -> bool:
    """Install into one skills directory. Returns False if it was skipped to protect user files."""
    managed = {p.name for p in source.iterdir()}
    if not dry_run:
        dest.mkdir(parents=True, exist_ok=True)
    if clean_legacy:
        for legacy in LEGACY_NAMES:
            legacy_path = dest / legacy
            if not (legacy_path.is_symlink() or legacy_path.exists()):
                continue
            extra = foreign_entries(legacy_path, managed)
            if extra:
                print(f"keep {legacy_path}: it also holds {', '.join(extra)}; move those out, then delete it")
                continue
            print(f"remove {legacy_path}")
            if not dry_run:
                remove_existing(legacy_path)
    target = dest / SKILL_NAME
    extra = foreign_entries(target, managed)
    if link and extra:
        print(
            f"skip {target}: it also holds {', '.join(extra)}, which a symlink would replace; "
            "move those out and run again",
            file=sys.stderr,
        )
        return False
    mode_verb = "link" if link else "copy"
    kept = f" (keeping {', '.join(extra)})" if extra else ""
    print(f"{mode_verb} {source.relative_to(ROOT)} -> {target}{kept}")
    if dry_run:
        return True
    if link:
        if target.is_symlink() and target.resolve() == source.resolve():
            return True
        if target.is_symlink() or target.exists():
            remove_existing(target)
        os.symlink(source, target)
        return True
    if target.is_symlink() or target.is_file():
        remove_existing(target)
    for name in managed:
        remove_existing(target / name)
    shutil.copytree(source, target, dirs_exist_ok=True)
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Install the Long Run skill into local agent-harness skills directories. "
            "Copies by default, or symlinks with --link."
        )
    )
    parser.add_argument(
        "--dest",
        action="append",
        type=Path,
        default=[],
        help="skills directory for any harness; repeatable. Created if missing.",
    )
    parser.add_argument(
        "--link",
        action="store_true",
        help="create symlinks to this repository instead of copying folders",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="also install into every existing discovered personal skills directory",
    )
    parser.add_argument(
        "--keep-legacy",
        action="store_true",
        help="do not remove legacy mission-brief folder if present",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="print destination directories and exit",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="print install actions without writing",
    )
    args = parser.parse_args()

    discover = args.all or not args.dest
    dests = resolve_destinations(args.dest, discover=discover)

    if args.list:
        if not dests:
            print("no destinations; pass --dest <skills-dir>")
            return 1
        for dest in dests:
            print(dest)
        return 0

    if not dests:
        print(
            "no skills directories found; copy skills/long-run into your harness "
            "skills path, or pass --dest <skills-dir>",
            file=sys.stderr,
        )
        return 1

    source = skill_source()
    results = [
        install_into(dest, source, link=args.link, dry_run=args.dry_run, clean_legacy=not args.keep_legacy)
        for dest in dests
    ]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
