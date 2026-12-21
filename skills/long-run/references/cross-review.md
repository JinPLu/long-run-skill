# Outside Review and Delegation Across CLIs

Contents: [why and when](#why-and-when) · [the question file](#the-question-file) · [handling the verdict](#handling-the-verdict) · [review commands](#review-commands) · [delegating a slice of work](#delegating-a-slice-of-work)

## Why and When

Agents grade their own work generously. A reader with a fresh context, who sees the files and not the author's reasoning, catches what the author talked itself into. A model from another vendor also brings different blind spots, so prefer one:

- Running in Codex: use `claude`, or `agy` with a `gemini-*` model.
- Running in Claude Code: use `codex`, or `agy` with a `gemini-*` model (`agy` also serves Claude models, which would not be an outside view).
- Running in Antigravity on Gemini: use `codex` or `claude`.

If no other vendor is reachable, use a fresh session of the same family and label it so. If nothing works, mark the result `UNREVIEWED`, carry on with work that does not depend on it, and leave the final call to the user as provisional. Do not retry past a network-isolated sandbox.

Review twice: before most of the budget goes into one route (when choosing between directions, over the whole set of candidates), and over the results the final conclusion rests on. A deciding result that arrives after the last review is unreviewed. Call the reviewer from the main session, where the decision gets made.

## The Question File

Write `question.md` in a visible `reviews/<round>/` folder. Include:

1. The original brief, word for word. The reviewer should know the goal.
2. Absolute paths to the worktree, key files, raw logs, and raw numbers. The reviewer may have no shell to search with, and it should judge the code and artifacts, not a write-up of them.
3. No verdict, preferred explanation, or praise of your own. The reviewer should not know what you hope to hear.
4. The questions:

```text
Read the files yourself. Do not edit, run experiments, or delegate.
1. Does the work answer the brief, or an easier version of it? Look for a smaller
   model or task, a changed benchmark, baselines given less, or a gamed metric.
2. Could any negative result come from a broken setup? Look for a wrong configuration,
   flipped polarity, a change that never took effect, or a faulty checker.
3. What is the strongest other explanation, and the smallest check that would settle it?
Report only what would change the conclusion or break the brief, each with file:line.
Skip style. Say what you could not open.
Last line: VERDICT: PASS (conclusion holds), FIX (setup or evidence is broken; say what),
or REJECT (evidence does not support the conclusion).
```

The "only what would change the conclusion" line matters: a reviewer asked to find problems always finds some, and fixing all of them bloats the work.

## Handling the Verdict

First make sure there was a review. A CLI can exit 0 with an empty answer, so check that the file contains a `VERDICT:` line, and rerun it if not.

Then treat each finding as a claim to check in the primary files. `FIX` means repair and rerun before drawing any conclusion, a negative one included. After `FIX` or `REJECT`, the claim stays open until it is fixed or answered in the same folder with first-hand evidence; argument alone does not close it. If you and the reviewer still disagree, run the smallest deciding experiment, or put the disagreement under "For you" in the dashboard. Keep the question, raw answer, model name, and time together, and link the folder from the dashboard.

## Review Commands

Checked on 2026-12-22 with Claude Code 2.1.354, Codex 0.179.0, and agy 1.6.1. Flags change, so confirm with `--help`. Older macOS has no `timeout`; use `gtimeout` from coreutils. All three give the reviewer read access only. `env -u` keeps the call on the subscription login instead of a metered key, for that command only. Large repositories have needed more than 15 minutes; listing key paths in the question helps more than a longer timeout.

```bash
# Absolute paths: REVIEW=<...>/reviews/r1  WORKTREE=<...>  RAW_LOGS=<...>
cd "$WORKTREE"

# Claude Code: file tools only, user and project settings ignored
env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u ANTHROPIC_BASE_URL \
timeout 1200 claude -p --model "$CLAUDE_MODEL" --effort high --restricted \
  --permission-mode dontAsk --permission-prompts none \
  --tools Read,Glob,Grep --allowedTools Read,Glob,Grep \
  --disable-slash-commands --no-session-persistence --strict-mcp-config \
  --add-dir "$WORKTREE" --add-dir "$RAW_LOGS" \
  < "$REVIEW/question.md" > "$REVIEW/claude.md"

# Codex: read-only sandbox enforced by the operating system
env -u OPENAI_API_KEY \
timeout 1200 codex exec -s read-only -m "$OPENAI_MODEL" -C "$WORKTREE" \
  --skip-git-repo-check --ephemeral --no-subagents \
  -o "$REVIEW/codex.md" - < "$REVIEW/question.md"

# Antigravity: choose a gemini-* model from `agy models`.
# Keep "command(*)" under deny. Without it, a shell call the headless mode cannot
# prompt for can end the review with status SUCCESS and an empty answer.
env -u GOOGLE_API_KEY -u GEMINI_API_KEY \
timeout 1200 agy -p "$(cat "$REVIEW/question.md")" --model "$GEMINI_MODEL" \
  --sandbox --disable-slash-commands --print-timeout 19m \
  --add-dir "$WORKTREE" --add-dir "$RAW_LOGS" \
  --settings '{"permissions":{"allow":["read_file(*)"],"deny":["write_file(*)","command(*)","mcp(*)"]}}' \
  > "$REVIEW/agy.md"

# Did a review actually come back?
for f in "$REVIEW"/{claude,codex,agy}.md; do
  [ -e "$f" ] && { grep -q 'VERDICT:' "$f" || echo "no review in $f"; }
done
```

## Delegating a Slice of Work

Hand over only a self-contained slice with a clear file boundary and its own test. `task.md` states the scope, the acceptance test, the files that are off limits, and "do not commit". The peer works in its own worktree so that two writers never share files.

```bash
# Absolute paths: PEER=<...>/wt-slice  OUT=<...>/delegated/slice
git -C "$WORKTREE" worktree add "$PEER" -b exp/slice

# Codex (--approve-for-me already implies the workspace-write sandbox; adding -s is an error)
env -u OPENAI_API_KEY timeout 1200 codex exec --approve-for-me \
  -m "$OPENAI_MODEL" -C "$PEER" -o "$OUT/codex.md" - < "$OUT/task.md"

# Claude Code
( cd "$PEER" && env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u ANTHROPIC_BASE_URL \
  timeout 1200 claude -p --model "$CLAUDE_MODEL" --effort high \
  --permission-mode auto --permission-prompts none < "$OUT/task.md" > "$OUT/claude.md" )

# Antigravity (--add-dir does not change the working directory, so cd first)
( cd "$PEER" && env -u GOOGLE_API_KEY -u GEMINI_API_KEY \
  timeout 1200 agy -p "$(cat "$OUT/task.md")" --model "$GEMINI_MODEL" \
  --mode auto --sandbox --print-timeout 19m > "$OUT/agy.md" )
```

Read `git -C "$PEER" status --short` and the full diff, and run the acceptance test yourself. Then commit in the peer worktree and merge into the run branch. Clean up with `git worktree remove "$PEER"` and `git branch -d exp/slice`. Both refuse while work has not been taken over; look at why before reaching for a force option.
