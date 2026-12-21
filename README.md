# Long Run Skill

**English** | [简体中文](README_ZH.md)

[![Release](https://img.shields.io/badge/Release-v1.1.0-111827)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-16A34A)](#30-second-quick-start)
[![Works With](https://img.shields.io/badge/Works%20with-Codex%20Persistent%20%C2%B7%20Claude%20Code%20%2Fgoal%20%C2%B7%20Antigravity%20%2Fgoal-2563EB)](#30-second-quick-start)

**Stop writing 200-line checklists that handcuff your overnight agents. Delegate end-states, reasons, and open space — and wake up to an inspectable ASCII delivery map.**

When you launch a 12–24 hour autonomous run, two opposite failures wreck the night: vague wishes cause hours of aimless drift, while rigid step-by-step plans turn strong reasoning models into checklist-gamers that stop early, ignore better paths, or leave GPUs sitting idle behind tiny self-imposed caps. **Long Run (`long-run`)** is a zero-dependency agent skill (`SKILL.md`) that turns overnight delegation into a crisp two-step workflow:

1. **Read-only alignment first:** anchors the run on one clear contribution slot in plain community terms, shows real compute pool capacity alongside realistic cost estimates before asking how to authorize GPUs, and surfaces the 2–3 unresolved decisions in one message.
2. **Compaction-proof, high-freedom delegation (`~18–25 lines`):** built for agents that compact and wake cold every ~35–45 minutes — hands the executor one-line goal & non-downgradable capability floor, early simple-rival parity + explicit stop-loss override, 2–3 true frozen contracts (including dedicated `exp/<run-id>` branch isolation), a compact post-compaction ASCII dashboard, and **goal-aware, full-worktree cross-CLI review** (`Claude Code` / `Codex` / `Antigravity`).

## 30-Second Quick Start

Install once into all detected local agent harnesses (`Claude Code`, `Codex`, `Cursor`, `Antigravity`, `GitHub Copilot`, `Gemini CLI`, `OpenCode`, `Hermes`, `Kiro`):

```sh
git clone https://github.com/JinPLu/long-run-skill.git
python3 long-run-skill/scripts/install_skills.py
```

<details>
<summary>Optional install modes (preview targets, auto-updating symlinks, custom directory, or no Python)</summary>

```sh
# Preview detected local skill directories
python3 long-run-skill/scripts/install_skills.py --list

# Symlink mode (auto-tracks git pull updates)
python3 long-run-skill/scripts/install_skills.py --link

# Install into a custom directory (or copy directly without Python)
python3 long-run-skill/scripts/install_skills.py --dest /path/to/skills
cp -R long-run-skill/skills/long-run /path/to/skills/
```

</details>

Invoke whenever you are preparing or debriefing a multi-hour run (`/long-run` in Claude Code / Antigravity / Cursor; `$long-run` in Codex):

```text
# Mainline delivery run (settled direction, overnight execution)
/long-run Draft a 16h overnight Codex Persistent brief to improve our 9B repair agent on SWE-bench Verified

# Exploratory / theme-settling run (open insight, local notes + discriminating small experiments)
/long-run Draft a 6h exploratory brief using our research_notes/ to test two candidate insights and settle our thesis

# Post-run debrief (diagnose why an overnight run drifted)
/long-run Debrief last night's progress file and tell me whether the gap was the brief, project docs, or execution
```

---

## See It in Action

Phase 1 stays strictly read-only — organizing deliverables by contribution in plain terms, drawing the exact one-screen ASCII map you will inspect in the morning, and putting real compute pool capacity side by side with estimated cost so you decide how freely the pool runs:

![Long Run alignment & ASCII delivery map output](assets/long-run-demo-en.png)

---

## Core Design Principles

- **Reasons over bans:** Past overnight drift comes from bare conclusions without *why*. Giving the reason lets strong models infer exact scope without accumulating defensive rules.
- **Open exploration, not step checklists:** Host `/goal` and Persistent loops audit every line written in the prompt. `long-run` delegates end-states and treats specific datasets or recipes as initial hypotheses the executor can replace with primary evidence — keeping frozen contracts down to 2–3 true scientific or safety boundaries.
- **First principles & single contribution slot:** Separates the **one slot** carrying real innovation (*interface/harness, core method, training/optimization, or benchmark/data*) from mature public foundations reused everywhere else — zero opaque internal codes (`D1`, `L1'''`) or invented jargon.
- **Honest compute alignment:** Separates actual pool capacity (`N GPUs × window`) from unit-cost estimates and never silently turns a tight minimum estimate into a small hard GPU-hour cap.
- **Open on *how*, uncompromising on the capability floor & stop-loss:** Prevents cold-start / post-compaction agents from silently shrinking generative models or multi-entity benchmarks into fast toy surrogates, starving baselines of inputs/tools, grinding falsified branches for hours, or pushing 100+ exploration commits onto `main`.
- **Goal-aware, full-worktree cross-CLI review & isolated delegation:** Separates host `/goal` & Persistent mechanics ([`references/hosts.md`](skills/long-run/references/hosts.md)) from cross-CLI **conclusion-blind (never goal-blind) full-worktree review** — saved visibly in `reviews/` with binding `HOLD/REJECT` stop-loss gates — and **isolated worktree delegated execution** across `Claude Code`, `Codex`, and `Antigravity` ([`references/cross-review.md`](skills/long-run/references/cross-review.md)).

## Two Modes & Three Host Engines

| Built-in Reference | When It Loads |
| --- | --- |
| [`skills/long-run/SKILL.md`](skills/long-run/SKILL.md) | Always — post-compaction native-agent framing, read-only alignment, capability floor & stop-loss discipline, compute transparency, zero-duplication brief + post-compaction ASCII dashboard, and debriefs (~1,500 words). |
| [`references/exploratory-runs.md`](skills/long-run/references/exploratory-runs.md) | Open-theme / exploratory runs (4–8h) — breadth-before-depth gate, whole-menu Review #1, invariance + simple-rival check, hard stop-loss against toy tunneling, and `exp/<run-id>` branch hygiene. |
| [`references/hosts.md`](skills/long-run/references/hosts.md) | Three-harness execution matrix — **Codex** (Persistent `<persistent_mode>` bias & `/goal` + `codex exec`), **Claude Code** (`/goal` dialogue-only judge + `claude -p`), and **Antigravity** (`/goal` stop hook + `agy -p`). |
| [`references/cross-review.md`](skills/long-run/references/cross-review.md) | Cross-CLI protocol across `Claude Code`, `Codex`, and `Antigravity` — heterogeneous pairing matrix, **goal-aware full-worktree read-only review** (visible `reviews/` trail + stop-loss veto), and **isolated worktree delegated execution**. |

## Companion Suite

Pairs naturally with [**Clear-Eyed Skills**](https://github.com/JinPLu/clear-eyed-skills) to form a complete research & engineering loop:
`clear-eyed-reading` (demystify external papers) → `clear-eyed-deep-review` (audit your project & pick the next move) → **`long-run`** (delegate multi-hour autonomous execution cleanly).

## Development & License

Run `python3 scripts/check_repo.py` and `git diff --check` to validate metadata, relative links, [`evals/cases.yaml`](evals/cases.yaml), and open-source privacy hygiene. Showcase graphics render from [`assets/long-run-demo.html`](assets/long-run-demo.html) (`#en` for English). See [`CHANGELOG.md`](CHANGELOG.md), [`CONTRIBUTING.md`](CONTRIBUTING.md), [`SECURITY.md`](SECURITY.md), and [MIT License](LICENSE).
