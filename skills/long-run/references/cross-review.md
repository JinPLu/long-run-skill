# Working Across CLIs

Choose the mode by the question. Keep permissions separate. Use only approved tools, data sharing and spend. For a different vendor, pair Codex with Claude or Gemini, Claude with Codex or Gemini, and Gemini with Codex or Claude. Check the model behind the CLI, since Antigravity can also serve Claude.

## 1. Open Cross-Design

Use this when the choice of approach is open.

- **Round one.** Give each designer only the user's goal and paths to primary code, samples and data. Withhold preferred methods, candidate lists, prior conclusions and other designers' answers. Ask for independent proposals, evidence and uncertainties in their own format. No verdict template.
- **Access.** Keep the main project read-only. Give each designer a separate writable `scratch/` directory outside it. Allow search, subagents and read-only analysis scripts within the approved scope. Keep bulky notes there and return only decisive references and trade-offs. Reserve the restrictive review commands below for blind review.
- **Round two.** Exchange proposals only after independent drafts exist. Ask each designer to test the other's assumptions and identify blind spots. Open the deciding evidence yourself, summarize disagreements and recommend a choice for the user to decide. Design feedback does not count as either blind review.

## 2. Blind Review

Review twice from a fresh context, before committing most resources to a route (include all candidates) and before drawing final conclusions. Review new decisive results that arrive later. Prefer another vendor. If unavailable, label a fresh same-family review explicitly. If nobody can review, report the affected claims as provisional and continue independent work. Respect network isolation.

### Question and evidence

The main session prepares `reviews/<round>/question.md` with the frozen brief verbatim, neutral questions for each claim, and absolute paths to the worktree, decisive files, samples and raw results. Withhold the author's verdict, reasoning, live dashboard and earlier reviews. Use strictly read-only access. Ask:

```text
Read the primary files yourself. Do not edit, experiment or delegate.
For each claim, check the original scope, fair comparisons and whether the
setup and evaluator actually worked. What alternative explanation survives?
Give only findings that could change the answer and the smallest deciding check.
List files opened with file:line or sample IDs and say what you could not open.
End each claim with one line, choosing one status and giving its reason.
VERDICT: <claim ID> PASS | FIX | REJECT | UNVERIFIED — <evidence or gap>
```

### Decide per claim

Check coverage against the question. Verify that each decisive file was actually opened using read traces when available and specific observations checked against the source. A path list, successful exit or verdict line alone proves nothing. Retry an empty or incomplete review only if the obstacle can be resolved. Keep the question, raw reply, model, time and adjudication together and link them from the dashboard.

- `PASS` supports this claim within the tested scope.
- `FIX` identifies a repairable setup or evidence defect. Fix and rerun affected checks, or answer with primary evidence before relying on the result, even a negative one.
- `REJECT` means the evidence contradicts or fails to support the claim. Withdraw it unless contrary evidence resolves the finding.
- `UNVERIFIED` covers missing access, missing verdicts and unresolved evidence. Record the gap. Never transfer a pass to another claim.

**Meta-review.** After 2–3 consecutive `FIX` rounds on the same evaluator flaw or faulty premise, stop local patches. Compare the rounds once against the original question, raw cases and prior repairs. Explain the common cause, which results it invalidates and what evidence could settle it. Mark the claim `UNVERIFIED` or redesign the experiment within scope and require fresh evidence. Put any change to the user's question or criteria to them. Shift remaining budget to independent claims.

### Blind review commands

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
```

## 3. Delegating a Slice

Hand over only a self-contained slice with a clear file boundary and its own test. `task.md` states the purpose, claim, scope, acceptance test, off-limits files and "do not commit". When file boundaries are disjoint on a single-branch repo, run in the main checkout and commit only owned paths (`git commit -- <paths>`); create a temporary worktree only when concurrent writers could collide, and absorb and remove it immediately once the slice lands.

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

Read `git -C "$PEER" status --short` and the full diff, and run the acceptance test yourself. Commit in the peer worktree, merge back into the main branch at once, and remove both the worktree (`git worktree remove "$PEER"`) and temporary branch (`git branch -d exp/slice`) in the same step so extra worktrees and branches never accumulate. Both commands refuse while work is unmerged; inspect why before forcing.
