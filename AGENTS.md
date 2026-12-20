# Repository Guidelines

## Project Structure

This repository packages the self-contained **Long Run** agent skill (`skills/long-run/`):

- `skills/long-run/SKILL.md` — concise, high-freedom delegation instructions in platform-neutral English (follows the user's language at runtime).
- `skills/long-run/agents/openai.yaml` — OpenAI Codex / Agent UI metadata (`$long-run`).
- `skills/long-run/references/` — on-demand add-ons:
  - `exploratory-runs.md` (open-theme research & discriminating experiments)
  - `hosts.md` (three-harness execution: Codex Persistent/`/goal`, Claude Code `/goal`, Antigravity `/goal`)
  - `cross-review.md` (three-harness blind read-only cross-review & isolated cross-CLI execution protocol)
  - `iteration.md` (how to evolve the skill by subtraction and blind property checks)
- `scripts/install_skills.py` — stdlib-only cross-harness installer (`--list`, `--link`, `--dest`).
- `scripts/check_repo.py` — zero-dependency validator for metadata, relative links, `evals/cases.yaml`, and open-source privacy hygiene.
- `evals/cases.yaml` — sanitized behavioral regression cases.
- `assets/` — showcase HTML/PNG graphics for bilingual READMEs.

Keep `skills/long-run/` self-contained. Do not add per-skill READMEs or changelogs inside `skills/long-run/`, and never commit private session logs, machine paths, or unpublished research material.

## Validation Commands

```sh
python3 scripts/check_repo.py
git diff --check
```
