# Launching on Codex, Claude Code, and Antigravity

Read "Before leaving" and the section for the target host. Facts were checked on 2026-12-22 against the linked pages and Claude Code 2.1.354, Codex 0.179.0, and agy 1.6.1. Hosts change quickly, so open the linked page when a detail decides something.

## Before Leaving

A good brief cannot save a run whose host stops at 1 a.m. Whatever the host:

- **Fresh thread.** Write settled decisions and their reasons into project documents, then start the run in a new conversation. One goal per thread and one writer per worktree.
- **Rehearse for five minutes.** With the user still there, have the agent do one of each thing the run will need: submit and stop a tiny job, commit and push to the run branch, call the reviewing CLI, run the check. Goal modes do not widen permissions, and the first unapproved command at 2 a.m. can hold everything up.
- **Keep the machine up.** If the agent runs on a laptop, it stops when the laptop sleeps: power connected, lid open, sleep off (`caffeinate -i` on macOS).
- **Give long jobs a waker.** A remote job wakes nobody by itself. Have the agent keep a local background command that exits when the job ends, fails, or passes a time limit, and record job IDs in the progress file.
- **Check the plan's remaining usage,** and what happens if it runs out halfway.

## Claude Code

Docs: [goal](https://code.claude.com/docs/en/goal), [permission modes](https://code.claude.com/docs/en/permission-modes), [unattended runs](https://code.claude.com/docs/en/best-practices#let-claude-run-without-you).

Put the brief and dashboard at the top of the progress file and give `/goal` only a condition. After each turn a small model judges that condition from the conversation alone. It has no tools, files, or clock, so everything it needs must be posted in the chat, and the condition must be reachable when a review or a route fails:

```text
/goal Carry out the brief at the top of <progress-file>. Done when this chat shows the final dashboard with evidence for each deliverable (command output or path), the review verdicts or why a review could not run, and the answer to <the question the run settles>. Also done once `date` output posted here is past <HH:MM timezone>, with the current dashboard and open items. Throughout, <the one or two boundaries that matter most>.
```

- **Limits:** 4,000 characters. A condition judged impossible clears the goal, and so do errors such as an expired login or used-up credit.
- **Waiting:** while a background command runs, the goal is not evaluated. Interactive sessions check in after about 30 minutes, then 1 hour, then 2 hours, and then not again until the user writes. The background command that exits is what brings the agent back, so give it a time limit.
- **Usage limits:** an open interactive session on a subscription resumes by itself after a reset, up to three times.
- **Permissions:** run in auto mode. After three blocked actions in a row it asks; the first such prompt times out into a denial, and the next one waits for an answer. Allow the routine cluster and CLI commands beforehand. Auto mode does let the agent push to any branch of the repository, `main` included, so protect shared branches on the remote. A deny rule such as `Bash(git push *)` stops the ordinary form, not `git -C . push`. A limit stated only in chat can disappear at compaction.
- **After compaction,** a `SessionStart` hook with the `compact` matcher can print the top of the progress file back into context.
- **Effort:** `high` suits long unattended work. Go to `xhigh` only where it has measurably helped.
- **Headless:** `claude -p "/goal ..." --permission-mode auto --permission-prompts none --output-format stream-json --verbose` never waits on a prompt. Background commands there stop after 10 minutes by default and 2 hours at most, unless `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` are raised.

## Codex

Docs: [long-running work](https://learn.chatgpt.com/docs/long-running-work), [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning), [prompting guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).

Turn on Persistent and paste the brief, or send `/goal <brief>`. On models that support Persistent, both do the same. The text is the first prompt and also the completion criteria, so do not describe the mode in it.

- **Limits:** 24 hours of wall clock, counting time spent waiting; compaction does not renew it. The goal text is capped near 4,000 characters (from the client, not documented).
- **It keeps improving as long as it sees something to improve.** Say what settles the question and that finishing early is right. Leave out "stop after the first version for review" unless you want exactly that.
- **It pauses when it needs a decision,** so the brief's "nobody will answer" paragraph matters most here.
- **Permissions stay as they were.** Set sandbox and approvals first. A network-isolated sandbox also blocks reviewing CLIs and remote jobs.
- **Headless:** `codex exec` is read-only by default. `--approve-for-me` allows workspace writes and cannot be combined with `-s`.

## Antigravity

Docs: [goal](https://antigravity.google/docs/commands/goal/).

Send `/goal <brief>`; for an unsettled direction, use `/plan` or `/grill-me` first.

- **Each time the agent tries to finish,** a stop hook gives it the elapsed time, the continuation count, and the original request, and asks it to check deliverables against real output. The dashboard serves as that list. A long brief is paid for again each time, so keep it especially short.
- **There is no turn limit.** The brief has to say when the run is over. `/schedule` can add progress reports.
- **Permissions stay as they were.** Use `auto` with the sandbox, or approve commands ahead of time in `/permissions`.
- **Headless:** `cd` into the worktree before `agy -p`, because `--add-dir` does not change the working directory. Take model names from `agy models`.

## How Often Context Is Compacted

In local logs from December 2026, the median gap in busy Codex runs was roughly 25–45 minutes, about 10–23 compactions in a 7–14 hour run. Claude Code sessions had longer gaps, mostly over an hour. The exact number matters less than the consequence: anything that lives only in the conversation will be lost during the run.
