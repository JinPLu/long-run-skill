# Cross-CLI Review & Delegated Execution (Claude Code · Codex · Antigravity)

Use a peer CLI across **Claude Code (`claude`)**, **Codex (`codex`)**, and **Antigravity (`agy`)** for two distinct jobs:
- **Mode A — Goal-Aware, Conclusion-Blind Read-Only Review:** inspect the **full live worktree** against the **user's original brief** to kill silent problem downgrades, unfair baselines, toy tunneling, or bugs *before* hours of compute are sunk.
- **Mode B — Isolated Delegated Execution:** hand a self-contained implementation or experiment slice to another harness in its own dedicated worktree.

Never mix the two permission profiles. Verify current flags and model IDs with `--help` or `agy models` before use.

## 1. Heterogeneous Pairing Matrix & Iron Laws

| Primary Host (Caller) | Valid Heterogeneous Peer(s) | Avoid (Same-Family Trap) |
| --- | --- | --- |
| **Codex** (OpenAI) | `claude` (Claude) or `agy` (`gemini-*`) | `codex` |
| **Claude Code** (Claude) | `codex` (OpenAI) or `agy` (`gemini-*`) | `claude` **and** `agy --model claude-*` |
| **Antigravity** (Gemini) | `codex` (OpenAI) or `claude` (Claude) | `agy` (`gemini-*`) |

**Five iron laws:**
1. **Main-session only (no nesting):** Call peer CLIs directly from the main session, never inside a subagent.
2. **Respect sandbox/network walls:** Peer CLIs require network/auth access. Inside a network-isolated sandbox (e.g., default Codex sandbox), never loop or work around blocks — report `blocked` or invoke from a permitted main session.
3. **Subscription auth by default:** `unset` provider API key env vars before invoking (`ANTHROPIC_API_KEY` / `OPENAI_API_KEY` / `GOOGLE_API_KEY` / `GEMINI_API_KEY`) and run a quick auth preflight (`claude auth status`, `codex login status`, `agy login --status`) so local subscription auth is used instead of metered APIs.
4. **Single-writer isolation:** Read-only reviews point directly at the live `$WORKTREE_DIR` (and raw log dir). Delegated execution **must** run in a dedicated sibling git worktree (`$PEER_WT`) — never two writers in one worktree.
5. **Visible audit trail & primary re-verification:** Save every review's `question.md`, raw peer response, model slug, and timestamp in a **visible run `reviews/` folder** (never buried only in `.gitignore`d `.venv/`, `.reviews/`, or `~/.codex/` temp folders), link its path + verdict (`PASS / HOLD / PIVOT / REJECT`) in the ASCII delivery map, and verify every load-bearing claim in primary files yourself.

## 2. Mode A — Goal-Aware, Conclusion-Blind Read-Only Cross-Review

Past overnight runs failed even after 10+ peer reviews when the executor **hid the user's original brief**, **copied only 5 selected files into a staging folder** (hiding benchmark/baseline edits), **used 240s timeouts** that forced 500-word micro-checks, or **ignored `REJECT ALL` verdicts**. Enforce all five rules below:

- **When:** (1) Before locking a main route or scaling compute (in exploratory runs: over the **entire cross-axis breadth menu**, never a single local probe), and (2) over the **final decisive experiments** before issuing GO/NO-GO. Any decisive experiment run *after* a review must be reviewed before locking (or explicitly labeled `UNREVIEWED`).
- **Conclusion-blind, NEVER goal-blind (`question.md` template):**
  1. **Paste the user's original mission brief & frozen contracts verbatim at the top** so the reviewer knows the true target and capability floor;
  2. **List neutral repo/log paths and raw run metrics** — **zero** self-praise, draft verdict, preferred hypothesis, or scope-gag rules (never write *"only training loss may change"* or *"answer in 500 words / 2 minutes"*);
  3. **Ask two mandatory questions in order:**
     - **Q1 — Thesis, Surrogate & Fairness Gate (Kill / Pivot Check):** *Against the original brief above, did the implementation silently downgrade the model/task class (e.g., substituting a tiny regressor/head for the core deliverable), rewrite or simplify public benchmarks, starve baselines of observations/helper tools, or tunnel into a narrow metric/toy quirk solved by normalization or a simple heuristic? Return `PASS`, `HOLD`, `PIVOT`, or `REJECT` with exact file:line evidence.*
     - **Q2 — Counter-Evidence & Discriminating Check:** *If Q1 passes, what is the strongest rival explanation, confounder, or bug in raw files, and what single minimal check settles it?*
- **Full live worktree access:** Point `--add-dir` / `-C` directly at the live `$WORKTREE_DIR` (plus `$RAW_LOG_DIR`) so the reviewer can freely `Glob`/`Grep`/`Read` *every* file in the checkout — **never** copy a cherry-picked subset into an isolated folder.
- **Realistic timeouts:** **10–20 min** (`timeout 900`–`1200` / `--print-timeout 15m`) for `xhigh` multi-file audits; **3–5 min** only for narrow follow-up spot checks.
- **Binding stop-loss gate:** When a reviewer returns **`HOLD / PIVOT / REJECT`**, do **not** lock the route or mark the main thesis complete until you either refute their specific counter-check with new reviewed primary evidence or pivot / report an honest negative verdict.

```bash
# Set verified model variables and visible review paths first (never paste literal `<...>`):
# REVIEW_DIR="$RUN_LOG_DIR/reviews/r1" && mkdir -p "$REVIEW_DIR"
# QUESTION_FILE="$REVIEW_DIR/question.md"

# Claude Code — strict zero-shell read-only over full live worktree + raw logs
# Add --restricted to confine file tools to cwd/--add-dir. If git status/diff/log is needed,
# explicitly add Bash(git status:*) Bash(git diff:*) Bash(git log:*) to --tools/--allowedTools.
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL
timeout 900 claude -p --model "$CLAUDE_MODEL" --effort xhigh \
  --permission-mode dontAsk --permission-prompts none \
  --tools Read,Glob,Grep --allowedTools Read,Glob,Grep \
  --disable-slash-commands --no-session-persistence --strict-mcp-config \
  --add-dir "$WORKTREE_DIR" --add-dir "$RAW_LOG_DIR" \
  < "$QUESTION_FILE" > "$REVIEW_DIR/claude.md"

# Codex — OS-enforced read-only sandbox over full live worktree, ephemeral, stdin (`-`)
# Check `codex exec --help` for current reasoning-effort flag (`-c` is deprecated).
unset OPENAI_API_KEY
timeout 900 codex exec -s read-only -m "$OPENAI_MODEL" \
  -C "$WORKTREE_DIR" --skip-git-repo-check --ephemeral --no-subagents \
  -o "$REVIEW_DIR/codex.md" - < "$QUESTION_FILE"

# Antigravity — run `agy models` first; pick a `gemini-*` slug (effort is often in
# the slug, e.g. gemini-4-neon-xhigh). `--mode plan` is prompt-level, NOT an OS
# read-only lock: explicitly deny `write_file(*)` and `mcp(*)` via --settings while
# allowing `read_file(*)` and read-only git commands inside `--sandbox`.
# `agy` has no `--ephemeral` flag (clean saved runs via `agy conversations`).
unset GOOGLE_API_KEY GEMINI_API_KEY
agy -p "$(cat "$QUESTION_FILE")" --model "$GEMINI_MODEL" --mode plan --sandbox \
  --disable-slash-commands --print-timeout 15m --output-format json \
  --add-dir "$WORKTREE_DIR" --add-dir "$RAW_LOG_DIR" \
  --settings '{"permissions":{"deny":["write_file(*)","mcp(*)"],"allow":["read_file(*)","command(git status)","command(git diff)","command(git log)"]}}' \
  > "$REVIEW_DIR/agy.json"
```

## 3. Mode B — Isolated Cross-CLI Delegated Execution

Use only when a slice genuinely benefits from a peer harness and has clean file/test boundaries. Put task scope, acceptance tests, and forbidden paths in `task.md`. Pre-create one explicit sibling worktree `$PEER_WT` off your run branch for **all three** CLIs so the audit path is deterministic, verify `git status --short` + `git diff --stat` + `git log -p` + tests yourself before cherry-picking onto your run branch (never `main`), then remove `$PEER_WT` and delete the temporary branch (`git branch -D`).

```bash
# Pre-create one deterministic isolated peer worktree off your active run branch:
# BASE_SHA="$(git -C "$WORKTREE_DIR" rev-parse HEAD)"
# PEER_WT="$(dirname "$WORKTREE_DIR")/wt-peer-slice"
# git -C "$WORKTREE_DIR" worktree add "$PEER_WT" -b exp/peer-slice "$BASE_SHA"
# TASK_FILE="$WORKTREE_DIR/runs/peer-task.md"

# Codex — defaults to read-only & no network; pass -s workspace-write -C "$PEER_WT"
unset OPENAI_API_KEY
timeout 1200 codex exec -s workspace-write --approve-for-me \
  -m "$OPENAI_MODEL" -C "$PEER_WT" -o "$PEER_WT/peer-result.md" - < "$TASK_FILE"

# Claude Code — defaults to manual in -p; cd into "$PEER_WT" (no --add-dir back to caller)
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL
(
  cd "$PEER_WT" || exit 1
  timeout 1200 claude -p --model "$CLAUDE_MODEL" --effort high \
    --permission-mode auto < "$TASK_FILE" > peer-result.md
)

# Antigravity — cd into "$PEER_WT" (`--add-dir` does not change cwd!)
unset GOOGLE_API_KEY GEMINI_API_KEY
(
  cd "$PEER_WT" || exit 1
  agy -p "$(cat "$TASK_FILE")" --model "$GEMINI_MODEL" --mode auto --sandbox \
    --print-timeout 20m --output-format json > peer-result.json
)

# Post-delegation scope audit & cleanup (identical for all three CLIs):
# git -C "$PEER_WT" status --short && git -C "$PEER_WT" diff --stat "$BASE_SHA"
# (run acceptance tests in "$PEER_WT", cherry-pick verified commit onto your exp/* branch)
# git -C "$WORKTREE_DIR" worktree remove --force "$PEER_WT" && git -C "$WORKTREE_DIR" branch -D exp/peer-slice
```

## 4. How to Reference Cross-CLI in a Long-Run Brief (1–2 Lines Max)

Keep briefs lean — never paste flag essays into the goal text:

- **Good:** *"Before scaling a route and over the final decisive runs before GO/NO-GO, run goal-aware read-only cross-review via local Claude Code / Antigravity Gemini over the full live worktree (original brief + neutral paths in `question.md`, 10–15m budget, saved to `reviews/` and linked in the map; `HOLD/REJECT` blocks locking — see `long-run` cross-review protocol)."*
- **Bad:** Omitting the original brief from `question.md`, copying a few files into `.venv/`, imposing a 240s / 500-word cap, or dumping raw CLI flags into the brief prose.
