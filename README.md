# Long Run Skill

**English** | [简体中文](README_ZH.md)

[![Release](https://img.shields.io/badge/Release-v0.6.0-111827)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-16A34A)](#quick-start)
[![Works With](https://img.shields.io/badge/Works%20with-Codex%20%C2%B7%20Claude%20Code%20%C2%B7%20Antigravity-2563EB)](#quick-start)

**Delegate 8–24 hour coding and research runs to AI agents — without 200-line checklists, wasted GPUs, or waking up to drifted work.**

Give an overnight agent a vague wish, and it drifts for hours. Hand it a rigid step-by-step script, and you turn a strong reasoning model into a box-checker that ignores better paths. **Long Run (`long-run`)** is a zero-dependency skill for **Codex**, **Claude Code**, and **Antigravity** that fixes overnight delegation in two steps: align your goal and compute budget up front, then hand off a short, high-freedom brief paired with a one-screen morning progress map.

## Why Use Long Run?

- **Align before burning hours or GPUs:** Turns fuzzy ideas into clear deliverables in plain language, and puts your real compute capacity next to realistic cost estimates so you stay in control of spend.
- **High freedom, zero micromanagement:** Replaces bloated checklists with a short brief focused on end-states and true guardrails — letting strong models challenge weak assumptions and find better paths.
- **Resume from the right state.** Each run has its own `TASK.md`. Read the recovery header (up to 600 visible characters), check the commit, jobs and artifacts, and repeat only the checks that need it.
- **Fewer nights lost to the setup:** Tells you what to check before you leave for your agent and host, such as permissions, a machine that stays awake, and jobs that wake the agent when they finish, and which guardrails to enforce instead of just asking for them.
- **Match the collaboration to the task.** Compare independent proposals before you choose, review each claim against primary evidence, or delegate code in a separate worktree with an acceptance test.
- **Wake up to a one-screen ASCII delivery map:** See what landed, what failed, how much compute was used, and what needs your decision in seconds.

## Quick Start

Install once into all detected local agent tools (`Claude Code`, `Codex`, `Cursor`, `Antigravity`, `GitHub Copilot`, `Gemini CLI`, `OpenCode`, `Hermes`, `Kiro`):

```sh
git clone https://github.com/JinPLu/long-run-skill.git
python3 long-run-skill/scripts/install_skills.py
```

<details>
<summary>More install options (preview targets, auto-updating symlink, custom folder, or no Python)</summary>

```sh
# Preview detected local skill folders
python3 long-run-skill/scripts/install_skills.py --list

# Symlink mode (auto-updates on git pull)
python3 long-run-skill/scripts/install_skills.py --link

# Custom destination (or copy directly without Python)
python3 long-run-skill/scripts/install_skills.py --dest /path/to/skills
cp -R long-run-skill/skills/long-run /path/to/skills/
```

</details>

Then invoke `/long-run` (in Claude Code, Antigravity, Cursor) or `$long-run` (in Codex) whenever you plan or debrief a long run:

```text
# Overnight delivery (direction is clear)
/long-run Draft a 16h overnight Codex brief to improve our 9B repair agent on SWE-bench Verified

# Open-ended exploration (compare ideas before committing)
/long-run Draft a 6h exploratory brief using our research_notes/ to test two hypotheses and pick a direction

# Morning debrief (find out why a run drifted)
/long-run Debrief last night's progress file and tell me whether the gap was the brief, project docs, or execution
```

At handoff, keep the frozen brief and dashboard in `TASK.md`. [Preflight](skills/long-run/scripts/check_goal.py) the task and a launch line of at most 800 characters. Follow the [host notes](skills/long-run/references/hosts.md) to confirm the intended goal is active before leaving.

## See It in Action

Before running anything, Long Run stays read-only: it lays out your deliverables in plain terms, previews the exact morning ASCII map, and shows real compute capacity beside estimated cost so you can confirm in one reply.

![Long Run alignment & ASCII delivery map output](assets/long-run-demo-en.png)

## What's Included

| Built-in Guide | What It Helps With |
| --- | --- |
| [Core Workflow](skills/long-run/SKILL.md) | Pre-run goal & compute alignment, concise overnight briefs, morning ASCII progress maps, and post-run debriefs. |
| [Research Runs](skills/long-run/references/research-runs.md) | Runs that end in a claim: fair baselines, trustworthy negatives and positives, held-out data, and 4–8 hour scouting when the direction is still open. |
| [Agent Setup Tips](skills/long-run/references/hosts.md) | What to do before leaving, launch lines, and the limits that stop overnight runs on Codex, Claude Code, and Antigravity. |
| [Cross-Model Review & Delegation](skills/long-run/references/cross-review.md) | Pairing Claude Code, Codex, and Antigravity for independent second opinions and safe, isolated subtask handoffs. |

## Works Great With

Pairs naturally with [**Clear-Eyed Skills**](https://github.com/JinPLu/clear-eyed-skills) and [**Mainline Skill**](https://github.com/JinPLu/mainline-skill) for an end-to-end research and engineering workflow:
`clear-eyed-reading` (read papers critically) → `clear-eyed-deep-review` (audit your own project) → `mainline` (settle the main direction with you and keep it in one file) → **`long-run`** (delegate multi-hour execution cleanly).

Each one works on its own. If your project has a mainline file, Long Run takes the purpose, the contributions, the claims they rest on, and the ruled-out directions from there. When the main claim falls during a research run, the agent rethinks the idea and tests a better one within your budget; it reaches you as a proposal.

## More

See [Why It Is Built This Way](docs/design.md), [What's New](CHANGELOG.md), [Contributing](CONTRIBUTING.md), [Security](SECURITY.md), and [MIT License](LICENSE).
