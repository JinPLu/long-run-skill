# Three-Harness Execution Guide (Codex · Claude Code · Antigravity)

Verified 2026-12-21 against live CLIs (`codex`, `claude`, `agy`) and official docs (items marked *paraphrased* come from source/docs inspection — verify before relying on exact constants). Read the comparison table and the target engine's section before emitting a launch block.

## Quick Comparison Matrix

| Dimension | Codex (`Persistent` / `/goal`) | Claude Code (`/goal`) | Antigravity (`/goal`) |
| --- | --- | --- | --- |
| **Interactive launch** | Select **Persistent** and paste brief, or `/goal <brief>` | Full brief at top of progress file; `/goal <short condition>` | `/goal <brief>` (optionally `/plan` or `/grill-me` first) |
| **Completion judge** | Audits every stated obligation against authoritative evidence; `blocked` after 3 identical failed turns; never self-pauses | Lightweight judge reads **dialogue content only** (cannot call tools or read files); pauses while bg tasks run (re-checks at 30m) | Stop hook intercepts finish, re-injects elapsed time, continuation count, and **original prompt**; requires deliverables matched to real output |
| **Unattended permissions** | Configure approval/sandbox before launch (`/goal` does not alter policy) | Run in `auto` permission mode (`/goal` does not alter policy) | Use `auto` mode (personal accounts w/ local sandbox) or pre-approved `/permissions` rules |
| **Hard limits** | 24h wall-clock (waits count; compaction does not reset clock); *paraphrased:* ~4,000-char goal text cap | 4,000-char `/goal` condition cap; optional `or stop after N turns` | No turn cap; re-injecting long prompts every turn wastes context — keep brief extra tight |
| **Compaction recovery** | Progress file + ASCII map at top | Progress file + ASCII map (optional `SessionStart` hook `matcher: compact`); *paraphrased:* skills keep first ~5k tokens | Progress file + ASCII map doubles as the stop-hook deliverable ledger |
| **Headless CLI execution** | `codex exec` (**defaults to `read-only`**; needs `-s workspace-write` + `--worktree` to edit) | `claude -p` (**defaults to `manual`**, denies unapproved tools; needs `--permission-mode` / `--allowedTools`; supports `--bg`) | `agy -p` (**defaults to `request-review`**; needs `--mode auto` or `--settings` allow-rules + `--sandbox`) |

## Universal Pre-Flight Rules

- **Always start in a fresh thread.** Write settled decisions, reasons, and ruled-out paths to project docs first; never attach `/goal` onto a thread already carrying hundreds of turns.
- **One mission per git worktree.** Never let two autonomous sessions (or cross-CLI workers) edit the same worktree concurrently.
- **Configure permissions before walking away.** Enabling Persistent or `/goal` never upgrades approval or sandbox policies on any of the three harnesses.

## Codex (`Persistent` / `/goal` & `codex exec`)

- **Entry:** On supported models, select **Persistent** in the UI and paste the brief directly, or prefix `/goal ` otherwise (pick one; never describe the mode inside the brief). Use `/plan` first if direction is unclear.
- **Fallback `/goal`:** If Persistent is unavailable and legacy `/goal` runs without native wall-clock limits, keep the wall-clock deadline and wrap-up buffer inside the brief and progress file.
- **Prompt discipline:** Every obligation in the goal text is audited strictly against real evidence (weak/indirect proof counts as incomplete). Strong models also take defensive stop clauses literally — never write *"stop after v1 for review"* when you want autonomous iteration; state what to optimize next and where to wrap up.
- **Non-interactive CLI (`codex exec`):** Defaults to `-s read-only` and no network. For read-only review use `-s read-only`; for delegated writes pass `-s workspace-write --approve-for-me --worktree` (note `.git/` stays read-only). See [cross-review.md](cross-review.md).

## Claude Code (`/goal` & `claude -p`)

- **Judge constraint:** Because the stop judge sees **chat messages only**, never leave the only proof on disk — require posting the final ASCII delivery map with evidence paths in chat.
- **Recommended launch pattern:** Put the full brief + initial ASCII map at the top of `<progress-file>` and launch `/goal` with a compact judgeable condition that explicitly surfaces the map, final decision, and peer-review status in chat (note: the stop judge cannot query wall-clock time on its own, so the executor must still check clock deadlines and bound subprocesses itself):

  ```text
  /goal Follow the brief at the top of <progress-file> until you post in chat the final ASCII delivery map with verified evidence paths, the heterogeneous cross-review outcome, and the final GO/NO-GO call — or until <HH:MM timezone>, posting the current map and open items. Do not violate any frozen contract in the brief.
  ```

- **Unattended mode & CLI (`claude -p`):** Use `auto` permission mode for unattended `/goal`. In non-interactive `claude -p`, unapproved tools are auto-denied unless granted via `--permission-mode` (`dontAsk`, `acceptEdits`, `auto`) and/or `--allowedTools`. Long delegated CLI runs support `--bg` (inspect via `claude logs <id>` / `claude stop <id>`). See [cross-review.md](cross-review.md).

## Antigravity (`/goal` & `agy -p`)

- **Entry:** Align direction first with `/plan` or `/grill-me`, then start a fresh thread with `/goal <brief>`. Because the stop hook re-injects your original prompt on every continuation, keep the brief especially lean and store background rationale in project docs. Optionally pair with `/schedule` for periodic status updates.
- **Model & Swarm routing:** If splitting routine execution vs. verification across model tiers or Swarm roles, state the division in one plain sentence and query `agy models` live rather than hardcoding model IDs.
- **Headless CLI (`agy -p`):** Defaults to `request-review` (commands/writes fail or block without pre-approval). `--mode auto` auto-approves safe workspace edits/commands only on personal accounts with the local terminal sandbox; on workspace/enterprise accounts or read-only checks, pass explicit `--settings '{"permissions":{"allow":[...]}}'` rules and `--sandbox`. See [cross-review.md](cross-review.md).
