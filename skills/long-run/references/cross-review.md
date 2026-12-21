# Cross-CLI Review & Delegated Execution (Claude Code · Codex · Antigravity)

Use a peer CLI across **Claude Code (`claude`)**, **Codex (`codex`)**, and **Antigravity (`agy`)** for two distinct jobs (never mix their permission profiles; verify live flags/models via `--help` or `agy models`):
- **Mode A — Goal-Aware, Conclusion-Blind Read-Only Review:** audit the **full live worktree** against the **original user brief** to catch *both* false-positive shortcuts and false-negative testbed distortions before hours of compute are wasted.
- **Mode B — Isolated Delegated Execution:** hand a self-contained implementation slice to a peer CLI inside its own sibling git worktree.

## 1. Heterogeneous Pairing Matrix & Iron Laws

| Primary Host (Caller) | Valid Heterogeneous Peer(s) | Avoid (Same-Family Trap) |
| --- | --- | --- |
| **Codex** (OpenAI) | `claude` (Claude) or `agy` (`gemini-*`) | `codex` |
| **Claude Code** (Claude) | `codex` (OpenAI) or `agy` (`gemini-*`) | `claude` **and** `agy --model claude-*` |
| **Antigravity** (Gemini) | `codex` (OpenAI) or `claude` (Claude) | `agy` (`gemini-*`) |

1. **Main-session only:** invoke peer CLIs from the main session, never inside a subagent.
2. **Respect sandbox/network walls:** never loop or bypass network-isolated sandboxes; report `blocked` or invoke from a permitted session.
3. **Subscription auth by default:** `unset` metered API keys (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY`, `GEMINI_API_KEY`) and verify auth (`claude auth status`, `codex login status`, `agy login --status`).
4. **Single-writer isolation:** Mode A reads `$WORKTREE_DIR` (and `$RAW_LOG_DIR`) directly; Mode B runs strictly in a sibling worktree `$PEER_WT`.
5. **Visible audit trail & re-verification:** save `question.md`, raw peer output, model slug, and timestamp in a **visible `reviews/` folder** (never only `.gitignore`d temp dirs), link its path + verdict in the ASCII dashboard, and re-verify load-bearing claims in primary files yourself.

## 2. Mode A — Goal-Aware, Conclusion-Blind Read-Only Review

- **When:** (1) Before locking a main route or scaling compute (in exploratory runs: over the **entire cross-axis breadth menu**), and (2) over the **final decisive runs** before GO/NO-GO (any later decisive run must be re-reviewed or labeled `UNREVIEWED`).
- **`question.md` (conclusion-blind, NEVER goal-blind):**
  1. **Paste the user's original brief & frozen contracts verbatim at the top**;
  2. **List neutral repo/log/media paths and raw metrics** — zero draft verdicts, self-praise, preferred hypotheses, or artificial scope/word/time gags;
  3. **Ask two mandatory questions in order:**
     - **Q1 — Two-Sided Validity Gate (False-Positive & False-Negative Check):** *Against the original brief above, check BOTH directions with exact `file:line` or artifact evidence: (a) **False-positive shortcuts** — did the run silently downgrade the model/task class, simplify public benchmarks, starve baselines of inputs/tools, or chase a metric/normalization quirk? (b) **False-negative testbed distortions** — does any negative or zero-gain verdict stem from non-native model configs (resolution/schedule/history mismatch), inverted interface polarity, unactivated/dead penalty weights, collapsed demo diversity, or leaky verifiers? Return `PASS`, `FIX_TESTBED`, `HOLD`, `PIVOT`, or `REJECT`.*
     - **Q2 — Strongest Counter-Explanation & Single Check:** *What is the strongest rival explanation, confounder, or bug in raw files, and what minimal check settles it?*
- **Full live worktree + realistic timeouts:** point directly at `$WORKTREE_DIR` + `$RAW_LOG_DIR` (never a cherry-picked copy folder); budget **10–20 min** (`timeout 900`–`1200` / `--print-timeout 15m`) for full audits, 3–5 min only for narrow spot checks.
- **Binding gate:** `HOLD / PIVOT / REJECT` blocks locking the headline claim until refuted with new reviewed primary evidence or pivoted/closed negatively; `FIX_TESTBED` requires repairing the broken setup and re-testing before declaring scientific falsification.

```bash
# REVIEW_DIR="$RUN_LOG_DIR/reviews/r1" && mkdir -p "$REVIEW_DIR"
# QUESTION_FILE="$REVIEW_DIR/question.md"

# Claude Code — strict zero-shell read-only over full live worktree + raw logs
# Add --restricted to confine file tools; add Bash(git status:*) Bash(git diff:*) Bash(git log:*) if git inspection is needed.
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL
timeout 900 claude -p --model "$CLAUDE_MODEL" --effort xhigh \
  --permission-mode dontAsk --permission-prompts none \
  --tools Read,Glob,Grep --allowedTools Read,Glob,Grep \
  --disable-slash-commands --no-session-persistence --strict-mcp-config \
  --add-dir "$WORKTREE_DIR" --add-dir "$RAW_LOG_DIR" \
  < "$QUESTION_FILE" > "$REVIEW_DIR/claude.md"

# Codex — OS-enforced read-only sandbox, ephemeral, stdin (`-`); check `codex exec --help` for effort flag
unset OPENAI_API_KEY
timeout 900 codex exec -s read-only -m "$OPENAI_MODEL" \
  -C "$WORKTREE_DIR" --skip-git-repo-check --ephemeral --no-subagents \
  -o "$REVIEW_DIR/codex.md" - < "$QUESTION_FILE"

# Antigravity — pick a `gemini-*` slug via `agy models`; deny writes & MCP explicitly (mode plan alone is prompt-level)
# Clean saved runs via `agy conversations` (`agy` has no `--ephemeral` flag).
unset GOOGLE_API_KEY GEMINI_API_KEY
agy -p "$(cat "$QUESTION_FILE")" --model "$GEMINI_MODEL" --mode plan --sandbox \
  --disable-slash-commands --print-timeout 15m --output-format json \
  --add-dir "$WORKTREE_DIR" --add-dir "$RAW_LOG_DIR" \
  --settings '{"permissions":{"deny":["write_file(*)","mcp(*)"],"allow":["read_file(*)","command(git status)","command(git diff)","command(git log)"]}}' \
  > "$REVIEW_DIR/agy.json"
```

## 3. Mode B — Isolated Delegated Execution

Use only for self-contained slices with clear file/test boundaries. Put scope, acceptance tests, and forbidden paths in `$TASK_FILE`. Pre-create one sibling worktree `$PEER_WT` off your run branch, audit `git status --short`, `git diff --stat`, `git log -p`, and tests before cherry-picking onto your run branch (never `main`), then remove `$PEER_WT` and delete the temp branch.

```bash
# BASE_SHA="$(git -C "$WORKTREE_DIR" rev-parse HEAD)"
# PEER_WT="$(dirname "$WORKTREE_DIR")/wt-peer-slice"
# git -C "$WORKTREE_DIR" worktree add "$PEER_WT" -b exp/peer-slice "$BASE_SHA"

# Codex
unset OPENAI_API_KEY
timeout 1200 codex exec -s workspace-write --approve-for-me \
  -m "$OPENAI_MODEL" -C "$PEER_WT" -o "$PEER_WT/peer-result.md" - < "$TASK_FILE"

# Claude Code (cd into "$PEER_WT"; do not --add-dir back to caller)
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL
( cd "$PEER_WT" && timeout 1200 claude -p --model "$CLAUDE_MODEL" --effort high \
    --permission-mode auto < "$TASK_FILE" > peer-result.md )

# Antigravity (cd into "$PEER_WT"; `--add-dir` does not change cwd)
unset GOOGLE_API_KEY GEMINI_API_KEY
( cd "$PEER_WT" && agy -p "$(cat "$TASK_FILE")" --model "$GEMINI_MODEL" --mode auto \
    --sandbox --print-timeout 20m --output-format json > peer-result.json )

# Audit & cleanup:
# git -C "$PEER_WT" status --short && git -C "$PEER_WT" diff --stat "$BASE_SHA"
# git -C "$WORKTREE_DIR" worktree remove --force "$PEER_WT" && git -C "$WORKTREE_DIR" branch -D exp/peer-slice
```

## 4. Referencing Cross-CLI in a Brief (1–2 Lines Max)

- **Good:** *"Before scaling a route and over the final decisive runs, run goal-aware full-worktree read-only cross-review via local Claude Code / Antigravity Gemini (`question.md` includes this brief verbatim + neutral paths, 10–15m budget, saved in `reviews/` and linked in the dashboard; `HOLD/PIVOT/REJECT` blocks locking and `FIX_TESTBED` requires fixing broken setups first)."*
