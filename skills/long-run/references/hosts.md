# Three-Harness Execution Guide (Codex · Claude Code · Antigravity)

Verified 2026-12-21 against live CLIs (`codex`, `claude`, `agy`), raw compaction logs, and official docs (*paraphrased* items come from source/docs inspection — verify exact constants before relying on them).

## Comparison Matrix

| Dimension | Codex (`Persistent` / `/goal`) | Claude Code (`/goal`) | Antigravity (`/goal`) |
| --- | --- | --- | --- |
| **Interactive launch** | **Persistent** + paste brief (or `/goal <brief>`) | Full brief + dashboard at top of progress file; `/goal <short condition>` | `/goal <brief>` (optionally `/plan` or `/grill-me` first) |
| **Loop & exit bias** | `<persistent_mode>` pushes *"keep going"* past diminishing returns — **needs explicit stop-loss + early-exit clauses** | Stop judge sees **chat text only** (no tools, files, or clock); pauses on bg tasks (re-checks at 30m) | Stop hook re-injects elapsed time, continuation count, and **original prompt**; checks deliverables |
| **Unattended policy** | Set approval/sandbox before leaving (network-isolated sandboxes block peer CLIs) | Run in `auto` mode (`/goal` never upgrades policy) | `auto` mode (personal w/ local sandbox) or pre-approved `/permissions` |
| **Hard limits** | 24h wall-clock (waits count); *paraphrased:* ~4,000-char goal cap | 4,000-char `/goal` cap; optional `or stop after N turns` | No turn cap; long prompts waste context every continuation |
| **Compaction (~35–45m)** | Keeps first prompt verbatim, `AGENTS.md`, `<persistent_mode>`, summary + disk | Progress file + ASCII dashboard (optional `SessionStart` `compact` hook) | Progress file + ASCII dashboard doubles as stop-hook ledger |
| **Headless CLI default** | `codex exec`: `read-only`, no network (`-s workspace-write --approve-for-me` to edit) | `claude -p`: `manual`, auto-denies unapproved tools (supports `--bg`) | `agy -p`: varies (`request-review` blocks writes; must `cd "$WT"` + `--mode auto --sandbox`) |

## Pre-Flight & Host-Specific Notes

- **Universal:** Start in a **fresh thread** (persist settled rationale in project docs first); keep **one writer per worktree** on an agreed run branch (consolidate stale branches first; never push unreviewed commits to `main`/shared branches or commit bulky raw artifacts to Git); verify permissions, cluster access, and peer CLI auth before leaving.
- **Codex (`Persistent` / `/goal`):** Select **Persistent** in the UI (or prefix `/goal `; never describe the mode inside the brief). Include explicit **validity-checked stop-loss** AND **immediate early exit once settled and reviewed** so `<persistent_mode>` neither grinds falsified routes nor idles for hours waiting on a fixed wrap-up timestamp. Avoid *"stop after v1 for review"* when autonomous iteration is wanted.
- **Claude Code (`/goal`):** Enforce wall-clock inside the executor loop and require posting the final dashboard, review verdicts, and GO/NO-GO call in chat:

  ```text
  /goal Follow the brief at the top of <progress-file> until you post in chat the final ASCII delivery dashboard with verified evidence paths, visible heterogeneous review verdicts, and the final GO/NO-GO call — or until <HH:MM timezone>, posting the current dashboard and open items. Do not violate any frozen contract in the brief.
  ```

- **Antigravity (`/goal`):** Keep the pasted brief extra lean (stop hook re-injects it every continuation); query `agy models` live rather than hardcoding model IDs; always `cd` into the target worktree before headless `agy -p` (`--add-dir` does not change `cwd`).
