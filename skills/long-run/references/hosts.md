# Launching on Codex, Claude Code, and Antigravity

Read "Before leaving" and the section for the target host. The CLI examples were checked on 2026-12-22 against the linked pages and Claude Code 2.1.354, Codex 0.179.0, and agy 1.6.1. Goal and context notes were checked against the linked documentation on 2026-12-26. Check the installed version before relying on a limit.

## Before Leaving

A good brief cannot save a run whose host stops at 1 a.m. Whatever the host:

- **Fresh thread.** Write settled decisions and their reasons into project documents, then start the run in a new conversation. One goal per thread; stay on the main checkout unless concurrent writers would touch overlapping files, and merge and remove any temporary worktree as soon as its slice finishes.
- **Rehearse for five minutes.** With the user still there, have the agent do one of each thing the run will need: submit and stop a tiny job, test any authorized branch operations, call the reviewing CLI, run the check. Goal modes do not widen permissions, and the first unapproved command at 2 a.m. can hold everything up.
- **Keep the machine up.** If the agent runs on a laptop, it stops when the laptop sleeps: power connected, lid open, sleep off (`caffeinate -i` on macOS).
- **Give long jobs a waker.** A remote job wakes nobody by itself. Have the agent keep a local background command that exits when the job ends, fails, or passes a time limit, and record job IDs in the recovery header.
- **Check the plan's remaining usage,** and what happens if it runs out halfway.

### Preflight for all hosts

Save the run's `TASK.md` and the **exact** launch line in `goal.txt`. From the run directory, with `SKILL_DIR` set to the absolute path of this skill, run:

```sh
python3 "$SKILL_DIR/scripts/check_goal.py" --task TASK.md --goal-file goal.txt
```

The [checker](../scripts/check_goal.py) also accepts `--goal-text` instead of a file and `--json` for automation. The header ends before a line of three or more `-` or `─` characters or the second `## ` heading, whichever comes first. Keep it within 600 printable characters. Use fenced blocks for literal template examples. Count the full launch line including the prefix and any newlines with Python `len()`. Aim for ≤800 characters. Only `--allow-long-goal` admits 801–3,999 at default settings. At 4,000 or more, shorten it because a host may silently drop or truncate the request. This is a conservative local check.

Check the actual task path, evidence and deadline by eye. Send the checked line in the intended worktree and verify activation there. A normal reply or exit code alone leaves handoff unconfirmed.

## Claude Code

Docs: [goal](https://code.claude.com/docs/en/goal), [permission modes](https://code.claude.com/docs/en/permission-modes), [unattended runs](https://code.claude.com/docs/en/best-practices#let-claude-run-without-you).

Use a short condition (≤800 characters). Replace the fields and run `check_goal.py` above. The evaluator only sees the conversation, so surface the proof and clock there.

```text
/goal Follow <run directory>/TASK.md. Keep <critical boundary>. Finish when this chat shows the final dashboard, <specific acceptance output>, the answer to <deciding question>, and per-claim reviews or why unavailable. If all work is blocked, show the blockers and current dashboard. At <date HH:MM timezone> stop even if unfinished and post the output of `date`, the dashboard and open items.
```

Look for `◎ /goal active` and use bare `/goal` to verify that the active condition matches. A past goal shown as ended does not count.

- **Limits:** Claude documents up to 4,000 characters for the condition. A condition judged impossible clears the goal, and so do errors such as an expired login or used-up credit.
- **Waiting:** while a background command runs, the goal is not evaluated. Interactive sessions check in after about 30 minutes, then 1 hour, then 2 hours, and then not again until the user writes. The background command that exits is what brings the agent back, so give it a time limit.
- **Usage limits:** an open interactive session on a subscription resumes by itself after a reset, up to three times.
- **Permissions:** run in auto mode. After three blocked actions in a row it asks; the first such prompt times out into a denial, and the next one waits for an answer. Allow the routine cluster and CLI commands beforehand. Auto mode does let the agent push to any branch of the repository, `main` included, so protect shared branches on the remote. A deny rule such as `Bash(git push *)` stops the ordinary form, not `git -C . push`. A limit stated only in chat can disappear at compaction.
- **Context.** On current native 1M models, [auto-compaction](https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model) usually uses a 400K window and triggers near 367K tokens. Check `/autocompact` for overrides. Use `/autocompact 1m` only when the longer context justifies its cost. It can persist for the model.
- **Effort:** `high` suits long unattended work. Go to `xhigh` only where it has measurably helped.
- **Headless:** `claude -p "/goal ..." --permission-mode auto --permission-prompts none --output-format stream-json --verbose` never waits on a prompt. Background commands there stop after 10 minutes by default and 2 hours at most, unless `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` are raised.

### Optional recovery hook

A synchronous [SessionStart hook](https://code.claude.com/docs/en/hooks#sessionstart) with `"matcher": "compact"` can add the header after compaction. Only use a trusted local script and task. Bind the active session ID and canonical worktree to one absolute `TASK.md` path. Store that mapping outside the agent's write access. Clear the binding when the run ends or changes. Never search for the newest file or fall back to a shared task.

Example handler beside a trusted copy of `check_goal.py`. The owner populates `active` only for confirmed runs. Missing, mismatched or invalid bindings produce no output.

```python
import json
from pathlib import Path
import sys
from check_goal import inspect_text

active = {}  # (session_id, canonical cwd) -> canonical path to this run's TASK.md
try:
    event = json.load(sys.stdin)
    if event["hook_event_name"] == "SessionStart" and event["source"] == "compact":
        key = (event["session_id"], str(Path(event["cwd"]).resolve(strict=True)))
        task = Path(active[key])
        if task.name == "TASK.md" and task.resolve(strict=True) == task and task.is_file():
            header, _ = inspect_text(task.read_text(encoding="utf-8"))
            if 0 < len(header) <= 600:
                print(json.dumps({"hookSpecificOutput": {
                    "hookEventName": "SessionStart", "additionalContext": header
                }}))
except (KeyError, OSError, RuntimeError, TypeError, ValueError):
    pass
```

## Codex

Docs: [long-running work](https://learn.chatgpt.com/docs/long-running-work), [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning), [prompting guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).

Send the checked `/goal` line or select Persistent and send the condition pointing to `TASK.md`. On supported models, verify the picker shows Persistent for the run. In Goal mode check the running goal's progress row or client status.

- **Recovery.** [Project instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) defaults to 32 KiB combined for `AGENTS.md` files (`project_doc_max_bytes`). [PreCompact and PostCompact](https://learn.chatgpt.com/docs/hooks#precompact) ignore plain stdout. Read the run's recovery header directly.
- **Limits.** Earlier clients showed a 24-hour wall-clock limit and a goal cap near 4,000 characters. Check your client and state the deadline explicitly.
- **It keeps improving as long as it sees something to improve.** Say what settles the question and that finishing early is right. Leave out "stop after the first version for review" unless you want exactly that.
- **It pauses when it needs a decision,** so the brief's "nobody will answer" paragraph matters most here.
- **Permissions stay as they were.** Set sandbox and approvals first. A network-isolated sandbox also blocks reviewing CLIs and remote jobs.
- **Headless:** `codex exec` is read-only by default. `--approve-for-me` allows workspace writes and cannot be combined with `-s`.

## Antigravity

Docs: [goal](https://antigravity.google/docs/commands/goal/).

For an unsettled direction use `/plan` or `/grill-me` first. Send the checked `/goal` line pointing to `TASK.md`. Confirm the Active Goal indicator in the app or the corresponding running status in the CLI.

- **Milestones.** Refresh the header, then use [`/compact <focus to retain>`](https://antigravity.google/docs/commands/compact/) at a milestone boundary. The focus also becomes the next request. Include what to do next.
- **Standing rules.** [Rules](https://antigravity.google/docs/rules/) truncate at 24 KB (24,000 bytes) per file after includes. Global and always-on rules share 20K tokens. Larger rules may become pointers. Keep run state in `TASK.md`.
- **Each time the agent tries to finish,** a stop hook gives it the elapsed time, the continuation count, and the original request, and asks it to check deliverables against real output. The dashboard serves as that list. Each continuation repeats the launch text, so keep it short.
- **There is no turn limit.** The brief has to say when the run is over. `/schedule` can add progress reports.
- **Permissions stay as they were.** Use `auto` with the sandbox, or approve commands ahead of time in `/permissions`.
- **Headless:** `cd` into the worktree before `agy -p`, because `--add-dir` does not change the working directory. Take model names from `agy models`.

## How Often Context Is Compacted

In local logs from December 2026, busy Codex runs lasting 7–14 hours saw roughly 10–23 compactions each, with median gaps around 25–45 minutes. In the sampled Claude Code sessions gaps were mostly over an hour. These historical observations depend on workload and settings. They are neither a schedule nor measurements of v0.6.0.
