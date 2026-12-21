# Changelog

**English** | [简体中文](CHANGELOG_ZH.md)

All notable user-facing changes to **Long Run (`long-run`)** are documented here. This project follows [Semantic Versioning](https://semver.org/).

## [v1.1.0] — 2026-12-21

Major reliability upgrade distilled from live overnight autonomous runs and two rounds of blind cross-model A/B evaluation.

### What's New
- **Built for post-compaction & cold-start agents:** Long runs compact context every 35–45 minutes while host persistence loops keep pushing forward even under diminishing returns. Briefs now embed four compaction-proof guardrails directly in the prompt and top ASCII dashboard:
  - **Non-downgradable capability & benchmark floor:** Keeps methods open while forbidding silent downgrades into toy surrogates, simplified benchmark templates, or models lacking the mechanism under test.
  - **Early simple-rival parity & hard stop-loss:** Benchmarks the strongest zero-training/simple rival under identical inputs and tools (plus backbone necessity) *before* scaling, and explicitly authorizes immediate branch stop-loss or clean negative wrap-up instead of sunk-cost sweeps.
  - **Live `Now / Last / Next` recovery anchor:** Adds a single-line post-compaction status pointer inside the ASCII dashboard alongside the simple-rival bar, stop-loss trigger, and peer-review verdicts.
  - **Dedicated run-branch hygiene:** Isolates autonomous runs on dedicated `exp/<run-id>` branches inside separate git worktrees, preventing unreviewed overnight commits from polluting `main` or shared team branches.
- **Goal-aware, full-worktree cross-CLI review & isolated delegation (`references/cross-review.md`):**
  - Splits peer-CLI usage cleanly into **Mode A (read-only review)** and **Mode B (isolated delegated execution)** across **Claude Code (`claude`)**, **Codex (`codex`)**, and **Antigravity (`agy`)**, with a heterogeneous pairing matrix (explicitly preventing same-family traps such as calling Claude models via `agy` from Claude Code).
  - Reviews stay **conclusion-blind, never goal-blind**: `question.md` includes the user's original brief verbatim, inspects the **full live worktree** (never a cherry-picked copy folder), writes visible verdicts into `reviews/`, uses realistic 10–20 min timeouts, enforces `HOLD / PIVOT / REJECT` as binding stop-loss gates, and explicitly denies `write_file(*)` / `mcp(*)` for read-only `agy` runs.
  - Delegated execution uses one deterministic pre-created sibling worktree (`$PEER_WT`) across all three CLIs with uniform post-run diff/status audits and safe cleanup (`git branch -D`).
- **Breadth-before-depth exploratory scouting (`references/exploratory-runs.md`):** Recommends 4–8h bounded exploratory windows, enforces cross-axis real probes before deep-diving (no 0-code paper-kills or premature single-toy loops), feeds the full cross-axis menu into Review #1, and checks invariance across normalizations and a second model/task.
- **Leaner, zero-duplication briefs (`SKILL.md` & `references/hosts.md`):** Separates drafter-only standards from pasted instructions (cutting pasted brief length by ~50% on complex runs without losing boundaries), removes duplicated deliverable lists across prose and ASCII map, and adds a side-by-side three-harness execution matrix.

### Quality & Verification
- Expanded `evals/cases.yaml` to 8 regression cases covering capability floors, stop-loss overrides, anti-tunneling exploratory scouting, zero-duplication briefs, and three-harness cross-CLI workflows.

---

## [v1.0.0] — 2026-12-21

Initial open-source release of **Long Run (`long-run`)**.

- Two-step read-only alignment and high-freedom delegation workflow for **Codex** (`Persistent` / `/goal`), **Claude Code** (`/goal`), and **Antigravity** (`/goal`).
- Plain community naming (`base + what changed`), single contribution-slot framing, and a borderless-right one-screen ASCII delivery map.
- Transparent compute pool capacity vs. unit-cost alignment with open-use authorization and idle/crash-loop guardrails.
- Bundled references (`hosts.md`, `cross-review.md`, `exploratory-runs.md`, `iteration.md`), zero-dependency cross-harness installer (`scripts/install_skills.py`), repo validator (`scripts/check_repo.py`), and sanitized behavioral eval cases (`evals/cases.yaml`).
