# Repository Guidelines

## Project Structure

This repository packages the self-contained **Long Run** agent skill (`skills/long-run/`):

- `skills/long-run/SKILL.md` — concise, high-freedom delegation instructions in platform-neutral English (follows the user's language at runtime).
- `skills/long-run/agents/openai.yaml` — OpenAI Codex / Agent UI metadata (`$long-run`).
- `skills/long-run/references/` — on-demand add-ons:
  - `research-runs.md` (runs that make an empirical claim, and scouting when the direction is open)
  - `hosts.md` (pre-departure list and launch facts for Codex, Claude Code, and Antigravity, with sources)
  - `cross-review.md` (read-only review by another vendor's CLI, and delegating a slice of work)
  - `iteration.md` (what to record after a run, and when to add or remove a rule)
- `docs/design.md` — the evidence behind the main choices. Read it before removing or adding a rule, and update it with the change.
- `scripts/install_skills.py` — stdlib-only cross-harness installer (`--list`, `--link`, `--dest`). It keeps files it did not install.
- `scripts/check_repo.py` — zero-dependency validator for metadata, relative links, `evals/cases.yaml`, and open-source privacy hygiene.
- `evals/cases.yaml` — sanitized behavioral regression cases.
- `assets/` — showcase HTML/PNG graphics for bilingual READMEs.

Keep `skills/long-run/` self-contained. Do not add per-skill READMEs or changelogs inside `skills/long-run/`, and never commit private session logs, machine paths, or unpublished research material.

## Validation Commands

```sh
python3 scripts/check_repo.py
git diff --check
```
