# Three-Harness Execution Guide (Codex · Claude Code · Antigravity)

Verified 2026-12-21 against live CLIs (`codex`, `claude`, `agy`), raw compaction logs, and official docs (items marked *paraphrased* come from source/docs inspection — verify before relying on exact constants). Read the comparison table and the target engine's section before emitting a launch block.

## Quick Comparison Matrix

| Dimension | Codex (`Persistent` / `/goal`) | Claude Code (`/goal`) | Antigravity (`/goal`) |
| --- | --- | --- | --- |
| **Interactive launch** | Select **Persistent** and paste brief, or `/goal <brief>` | Full brief at top of progress file; `/goal <short condition>` | `/goal <brief>` (optionally `/plan` or `/grill-me` first) |
| **Completion & persistence bias** | Audits every stated obligation against authoritative evidence; `<persistent_mode>` instructs *"diminishing returns are not sufficient reasons to stop"* — **brief must explicitly authorize stop-loss pivots** | Lightweight judge reads **dialogue content only** (cannot call tools, read files, or check wall-clock); pauses while bg tasks run (re-checks at 30m) | Stop hook intercepts finish, re-injects elapsed time, continuation count, and **original prompt**; requires deliverables matched to real output |
| **Unattended permissions** | Configure approval/sandbox before launch (`/goal` does not alter policy; network-isolated sandboxes block peer CLIs) | Run in `auto` permission mode (`/goal` does not alter policy) | Use `auto` mode (personal accounts w/ local sandbox) or pre-approved `/permissions` rules |
| **Hard limits** | 24h wall-clock (waits count; compaction does not reset clock); *paraphrased:* ~4,000-char goal text cap | 4,000-char `/goal` condition cap; optional `or stop after N turns` | No turn cap; re-injecting long prompts every turn wastes context — keep brief extra tight |
| **Compaction reality (~every 35–45m)** | Preserves verbatim first user prompt, `AGENTS.md`, `<persistent_mode>`, plus summary + disk state — top ASCII map re-anchors every wake-up | Progress file + ASCII map (optional `SessionStart` hook `matcher: compact`); *paraphrased:* skills keep first ~5k tokens | Progress file + ASCII map doubles as the stop-hook deliverable ledger |
| **Headless CLI execution** | `codex exec` (**defaults to `read-only` & no network**; needs `-s workspace-write --approve-for-me --worktree` to edit) | `claude -p` (**defaults to `manual`**, denies unapproved tools; needs `--permission-mode` / `--allowedTools`; supports `--bg`) | `agy -p` (**defaults to `request-review`**; needs `cd "$WT"` + `--mode auto` or `--settings` allow-rules + `--sandbox`) |

## Universal Pre-Flight Rules

- **Always start in a fresh thread.** Write settled decisions, reasons, and ruled-out paths to project docs first; never attach `/goal` onto a thread already carrying hundreds of turns.
- **One mission per worktree on a dedicated branch (`exp/<run-id>`).** Never let two autonomous sessions edit the same worktree, and **never commit or push unreviewed overnight exploration commits/scripts directly onto `main` or the user's active shared branch** (`origin/<shared-branch>`). Quarantine disposable probe scripts in one run subfolder.
- **Configure permissions before walking away.** Enabling Persistent or `/goal` never upgrades approval, network, or sandbox policies on any harness.

## Codex (`Persistent` / `/goal` & `codex exec`)

- **Entry:** On supported models, select **Persistent** in the UI and paste the brief directly, or prefix `/goal ` otherwise (pick one; never describe the mode inside the brief). Use `/plan` first if direction is unclear.
- **Counteracting `<persistent_mode>` sunk-cost bias:** Codex's native Persistent developer prompt explicitly tells the model not to stop on diminishing returns and to act as if the user replied *"keep going."* Because your initial prompt survives every compaction verbatim, include explicit **capability-floor**, **early simple-rival**, and **stop-loss pivot / clean-negative wrap-up** rules in the brief so stopping a falsified branch is recognized as fulfilling — not abandoning — the goal.
- **Fallback `/goal`:** If Persistent is unavailable and legacy `/goal` runs without native wall-clock limits, keep the wall-clock deadline and wrap-up buffer inside the brief and progress file. Avoid *"stop after v1 for review"* when you want autonomous iteration; state what to optimize or pivot to next and where to wrap up.
- **Non-interactive CLI (`codex exec`):** Defaults to `-s read-only` and no network. See [cross-review.md](cross-review.md) for verified read-only review and `--worktree` execution commands.

## Claude Code (`/goal` & `claude -p`)

- **Judge constraint:** Because the stop judge sees **chat messages only** (and cannot query the clock itself), enforce wall-clock deadlines inside the executor's loop and require posting the final ASCII map, visible peer-review verdicts, and GO/NO-GO call directly in chat:

  ```text
  /goal Follow the brief at the top of <progress-file> until you post in chat the final ASCII delivery map with verified evidence paths, visible heterogeneous review verdicts, and the final GO/NO-GO call — or until <HH:MM timezone>, posting the current map and open items. Do not violate any frozen contract in the brief.
  ```

- **Unattended mode & CLI (`claude -p`):** Use `auto` permission mode for unattended `/goal`. In `claude -p`, unapproved tools are auto-denied unless granted via `--permission-mode` and/or `--allowedTools`. Long delegated runs support `--bg` (`claude logs <id>` / `claude stop <id>`). See [cross-review.md](cross-review.md).

## Antigravity (`/goal` & `agy -p`)

- **Entry:** Align direction first with `/plan` or `/grill-me`, then start a fresh thread with `/goal <brief>`. Because the stop hook re-injects your original prompt on every continuation, keep the brief lean and store background rationale in project docs. Optionally pair with `/schedule` for periodic status updates.
- **Model & Swarm routing:** If splitting routine execution vs. verification across model tiers or Swarm roles, state the division in one plain sentence and query `agy models` live rather than hardcoding model IDs.
- **Headless CLI (`agy -p`):** Defaults vary by config/account (`request-review` blocks unapproved writes/commands). Always `cd` into the target worktree first (`--add-dir` does not change `cwd`), and use `--mode auto --sandbox` (personal accounts w/ local sandbox) or explicit `--settings` allow-rules. See [cross-review.md](cross-review.md).
