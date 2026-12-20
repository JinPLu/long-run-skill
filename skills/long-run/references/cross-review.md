# Cross-CLI Blind Review & Delegated Execution (Claude Code · Codex · Antigravity)

Use a peer CLI across **Claude Code (`claude`)**, **Codex (`codex`)**, and **Antigravity (`agy`)** for two distinct jobs:
- **Mode A — Blind Read-Only Review:** catch correlated same-family blind spots, bugs, or rival explanations directly in primary files.
- **Mode B — Isolated Delegated Execution:** hand a self-contained implementation or experiment slice to another harness in its own worktree.

Never mix the two permissions profiles. Verify current flags and model IDs with `--help` or `agy models` before use.

## 1. Heterogeneous Pairing Matrix & Iron Laws

| Primary Host (Caller) | Valid Heterogeneous Peer(s) | Avoid (Same-Family Trap) |
| --- | --- | --- |
| **Codex** (OpenAI) | `claude` (Claude) or `agy` (`gemini-*`) | `codex` |
| **Claude Code** (Claude) | `codex` (OpenAI) or `agy` (`gemini-*`) | `claude` **and** `agy --model claude-*` |
| **Antigravity** (Gemini) | `codex` (OpenAI) or `claude` (Claude) | `agy` (`gemini-*`) |

**Five iron laws:**
1. **Main-session only (no nesting):** Call peer CLIs directly from the main session, never inside a subagent.
2. **Respect sandbox/network walls:** Peer CLIs require network/auth access. Inside a network-isolated sandbox (e.g., default Codex sandbox), never loop or work around blocks — report `blocked` or invoke from a permitted main session.
3. **Subscription auth by default:** `unset` provider API key env vars before invoking (`ANTHROPIC_API_KEY` / `OPENAI_API_KEY` / `GOOGLE_API_KEY` / `GEMINI_API_KEY`) so local subscription auth is used instead of metered APIs (verify effective auth if custom providers or managed configs are set).
4. **Single-writer isolation:** Read-only reviews point directly at `$EVIDENCE_DIR`. Delegated execution **must** run in a separate `--worktree` or disjoint directory — never two writers in one worktree.
5. **Verify primary outputs yourself:** Treat every review claim or delegated patch as unverified until checked against raw files, diffs, and tests.

## 2. Mode A — Blind Read-Only Cross-Review

- **When:** Two default checkpoints — (1) before locking a main route or launching large compute, and (2) before the final GO/NO-GO verdict. Add a mid-run check only on major contradictions.
- **Blind brief (`question.md`):** Include only the neutral question and primary artifact paths (code, configs, logs, trajectories, rendered strips) — **zero** tentative verdict, draft conclusion, or leaning. Ask for the strongest counter-evidence and smallest discriminating check.
- **Primary-file access:** Give the reviewer read-only file tools; piping only your own summary turns review into summary nitpicking.
- **Realistic timeouts:** Match reasoning effort — **3–5 min** for targeted checks, **10–20 min** for deep `xhigh` multi-file audits (never pair `xhigh` with a 180s timeout that kills deep audits mid-read).
- **Record in progress file:** Log CLI, model, timestamp, verified findings, and any timeout/unchecked items.

```bash
# Set verified model variables and absolute paths first (never paste literal `<...>` placeholders):
# QUESTION_FILE="$(pwd)/question.md"

# Claude Code — strict zero-shell read-only, non-persistent, subscription auth
# Add --restricted to lock file tools to cwd/--add-dir. If git diff/log is needed,
# explicitly add Bash(git diff:*) Bash(git log:*) to --tools and --allowedTools.
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL
timeout 900 claude -p --model "$CLAUDE_MODEL" --effort xhigh \
  --permission-mode dontAsk --permission-prompts none \
  --tools Read,Glob,Grep --allowedTools Read,Glob,Grep \
  --disable-slash-commands --no-session-persistence --strict-mcp-config \
  --add-dir "$EVIDENCE_DIR" < "$QUESTION_FILE"

# Codex — OS-enforced read-only sandbox, ephemeral, prompt piped via stdin (`-`)
# Check `codex exec --help` for current reasoning-effort flag (`-c` is deprecated).
unset OPENAI_API_KEY
timeout 900 codex exec -s read-only -m "$OPENAI_MODEL" \
  -C "$EVIDENCE_DIR" --skip-git-repo-check --ephemeral --no-subagents \
  -o verdict.md - < "$QUESTION_FILE"

# Antigravity — run `agy models` first; pick a `gemini-*` slug (effort is often in
# the slug, e.g. gemini-4-neon-xhigh). `--mode plan` is prompt-level, NOT an OS
# read-only lock; `--sandbox` restricts terminal commands and headless defaults vary
# by config/account, so allow only safe read-only commands via `--settings`.
# `agy` has no `--ephemeral` flag (clean saved runs via `agy conversations`).
unset GOOGLE_API_KEY GEMINI_API_KEY
agy -p "$(cat "$QUESTION_FILE")" --model "$GEMINI_MODEL" --mode plan --sandbox \
  --disable-slash-commands --print-timeout 15m --output-format json \
  --add-dir "$EVIDENCE_DIR" \
  --settings '{"permissions":{"allow":["command(git status)","command(git diff)","command(git log)"]}}'
```

## 3. Mode B — Isolated Cross-CLI Delegated Execution

Use only when a slice genuinely benefits from a peer harness and has clean file/test boundaries. Put task scope, acceptance tests, and forbidden paths in `task.md`, run inside an isolated worktree, and before integrating audit the full worktree (`git status --short` + `git diff --stat` + commit log, catching untracked/staged/committed files outside scope), run tests yourself, cherry-pick/merge, and remove the peer worktree.

```bash
# Resolve absolute task file path and verified model slug first:
# TASK_FILE="$(pwd)/task.md"

# Codex — defaults to read-only & no network; pass -s workspace-write + --worktree
# (`.git/` stays read-only; `--approve-for-me` routes approvals automatically)
unset OPENAI_API_KEY
timeout 1200 codex exec -s workspace-write --approve-for-me --worktree \
  -m "$OPENAI_MODEL" -C "$REPO_DIR" -o result.md - < "$TASK_FILE"

# Claude Code — defaults to manual in -p; pass --permission-mode acceptEdits or auto
# with -w/--worktree (do NOT add --add-dir "$REPO_DIR", which weakens isolation).
# Add --bg for long slices (track via `claude logs` / `stop`).
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL
timeout 1200 claude -p --model "$CLAUDE_MODEL" --effort high \
  --permission-mode auto --worktree "peer-slice" < "$TASK_FILE"

# Antigravity — pre-create an isolated worktree AND `cd` into it before calling `agy`
# (`--add-dir` expands workspace without changing cwd!). `--mode auto` works on
# personal accounts with local sandbox; otherwise pass scoped `--settings` allow-rules.
# Reserve `--dangerously-skip-permissions` strictly for disposable containers.
git worktree add "$WORKTREE_DIR" -b peer/slice
unset GOOGLE_API_KEY GEMINI_API_KEY
(
  cd "$WORKTREE_DIR" || exit 1
  agy -p "$(cat "$TASK_FILE")" --model "$GEMINI_MODEL" --mode auto --sandbox \
    --print-timeout 20m --output-format json
)
```

## 4. How to Reference Cross-CLI in a Long-Run Brief (1–2 Lines Max)

Keep briefs lean — never paste flag essays into the goal text:

- **Good (review only):** *"Before locking the main route and before final GO/NO-GO, run a blind read-only review via local Claude Code over raw code, logs, and visuals (neutral paths-only `question.md`, subscription auth, 10–15m budget; see `long-run` cross-review protocol) and verify findings in primary files."*
- **Good (review + delegated slice):** *"Delegate the standalone evaluator refactor to an isolated Codex worktree (`workspace-write`), verify tests before merging, and run blind read-only Claude Code review before final GO/NO-GO."*
- **Bad (bloat):** Spelling out `unset ...`, `--no-session-persistence`, `--tools`, `180–240s`, and prompt-hygiene lectures inside the brief prose.
