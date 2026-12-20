# Blind Heterogeneous Read-Only Review

**Purpose:** Have an independent model family inspect **primary evidence directly** to surface the strongest counter-evidence, hidden bugs, or alternative explanations. Reviews check evidence — they do not grade or rubber-stamp. Same-family subagents share correlated blind spots and cannot substitute for heterogeneous review; settle major disagreements with a zero-cost read-only probe or the smallest discriminating experiment.

**When to run:** Default to two checkpoints — (1) before locking a main route or launching large compute, and (2) before issuing the final GO/NO-GO verdict. Add a mid-run check only on major contradictions, not after every step.

**Protocol:**

- **Blind brief:** Put only the neutral question and primary artifact paths (code, configs, logs, trajectories, rendered strips) in `question.md` — **never** include your own conclusion, draft verdict, or leanings. Ask for the strongest counter-evidence and the smallest discriminating check.
- **Primary-file access:** Give the reviewer read-only tools to open source files and logs directly. Piping only your summary over stdin turns review into summary-level nitpicking; substantive bugs are caught only when the reviewer inspects raw files.
- **Strict safety & bounded wall-clock:** Run strictly read-only, high-reasoning, non-persistent (`--ephemeral` / `--no-session-persistence`), directly from the main session (never nested inside another subagent) with an explicit shell timeout (~180–240s; pass `< /dev/null` when needed). Unset raw API key env vars beforehand so subscription auth is used rather than metered paid APIs.
- **Verify and record:** Re-verify every load-bearing claim in primary source yourself (running a zero-cost local read-only probe when arithmetic or contract clashes are involved). Log the CLI, model, timestamp, verified findings, and any timeout/unchecked items in the progress file.

**CLI templates** (model names and flags evolve — verify with `--help` or `agy models` before use):

```bash
# Claude Code (strict read-only tools, non-persistent, subscription auth)
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN ANTHROPIC_BASE_URL
claude -p --model <top-tier-model> --effort xhigh --permission-mode dontAsk \
  --tools Read,Glob,Grep --allowedTools Read,Glob,Grep \
  --disable-slash-commands --no-session-persistence --strict-mcp-config \
  --add-dir "$EVIDENCE_DIR" < question.md

# Antigravity (check `agy models` first; allow read-only commands via --settings if headless)
unset GOOGLE_API_KEY GEMINI_API_KEY
agy --model <top-tier-model> --effort xhigh --mode plan --disable-slash-commands \
  --print-timeout 240s --add-dir "$EVIDENCE_DIR" -p "$(cat question.md)"

# Codex (OS-enforced read-only sandbox, ephemeral; close stdin with < /dev/null;
# add --skip-git-repo-check if $EVIDENCE_DIR is outside a trusted git repo)
unset OPENAI_API_KEY
codex exec -s read-only -m <top-tier-model> -c model_reasoning_effort=xhigh \
  -C "$EVIDENCE_DIR" --skip-git-repo-check --ephemeral --no-subagents \
  -o verdict.md "$(cat question.md)" < /dev/null
```
