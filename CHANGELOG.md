# Changelog

**English** | [简体中文](CHANGELOG_ZH.md)

User-facing release notes for **Long Run (`long-run`)** — an agent skill that helps you delegate 8–24 hour unattended coding and research runs without micromanaging or waking up to drifted work.

## [v0.6.0] — 2026-12-26

Each run now has a `TASK.md` with a replaceable recovery header of up to 600 visible characters above the frozen brief and dashboard. On resume, check the commit, processes and artifact versions. Repeat checks only for missing, stale or suspect evidence.

- Keep the task path, proof and cutoff in a short `/goal` line. The [preflight script](skills/long-run/scripts/check_goal.py) checks placeholders and lengths, defaults to 800 characters and blocks 4,000 or more. Confirm the goal actually activated after launch.
- Designers propose independently and critique each other's ideas before you choose. Code delegation uses a separate worktree. Both blind reviews judge each claim separately. After 2–3 consecutive `FIX` rounds on the same evaluator or premise flaw, stop patching and review the common cause once.
- Compare the finished product with accepted and known-bad examples in real use before scaling up. Use uncalibrated proxy scores for diagnosis only.

**Testing.** `python3 scripts/check_repo.py`, `git diff --check` and the positive and negative cases in `python3 evals/test_check_goal.py` passed. No new overnight statistics are available for this release.

## [v0.5.0] — 2026-12-25

Overnight research runs were delivering careful engineering and no better idea. Briefs carried only the next test, so the agent spent the night on it. This version keeps the purpose in the brief and lets results change the idea. The reasons are in [docs/design.md](docs/design.md).

- **Starts from what people get.** The first reply, the brief, and the dashboard say what someone can use afterwards, who uses it, and which contribution it serves. Contributions this run leaves alone are named too.
- **Results move the idea.** The brief lists the few claims the idea rests on, the one it dies without first. When a result settles one, the agent writes what that does to the idea before starting more work, then spends on the most important claim still open.
- **A fallen main claim is a reason to rethink.** On research runs the agent stops tuning and does not save the claim by narrowing it. It puts its raw results, the field's open questions, and the needs of real use side by side, writes two or three replacements, has them attacked by a fresh reviewer, and tests the best one within your budget. The problem, the contributions, and your criteria stay as you set them, and the new wording reaches you as a proposal.
- **Debriefs lead with the idea:** which claims moved, how it should read now, and whether the hours went to the claim that matters most.
- **Works with the claims table** in the mainline file of [Mainline Skill](https://github.com/JinPLu/mainline-skill) v0.2.0. Older files still work.

**How far this was tested.** Two brief-writing moments from a real project were replayed on Claude Opus 5.6 and graded blind. On a brief written from a mainline file, v0.4.0 met 4 of 7 statements and this version 5. On an open-ended goal, v0.4.0 met 5 of 7, and this version 4 and 6.5 in two runs, which is a tie. Known gap: briefs still do not promise a public benchmark score for the run unless you ask for one. No overnight run has been done with this version yet, so whether it brings back better ideas is unknown.

## [v0.4.0] — 2026-12-22

Redesigned after checking the skill against real runs, Anthropic's and OpenAI's guidance on long-running agents, and the three CLIs themselves. The reasons are in [docs/design.md](docs/design.md).

- **Fixed: the installer deleted your files.** Reinstalling wiped anything else stored in the installed `long-run` folder, such as private notes. Those files are now kept, and `--link` stops instead of replacing them. Run `git pull` before you reinstall, so that the fixed installer is the one that runs.
- **Fixed: peer CLI commands.** The Codex delegation command always failed because of two conflicting flags. The Antigravity review could report success with an empty answer. Worktree cleanup could discard work that had not been merged. Every review now has to contain a verdict before it counts.
- **New: a check the agent can run itself.** If none exists, building one is the first deliverable. This replaces discovering problems in the morning.
- **New: nobody will answer at 3 a.m.** Briefs say what the agent does with a decision that is really yours, and what really ends the run.
- **New: guardrails that hold.** Costly boundaries come with a control such as branch protection or file permissions, not only a sentence.
- **New: what stops a run overnight.** Launch notes for each host cover permission pauses, sleeping laptops, jobs that finish unnoticed, and usage limits, with links to the sources.
- **Works with a mainline file:** if the project keeps its main direction in one file, briefs take their purpose, drop condition, and ruled-out directions from it. Scouting runs bring back candidates, and you choose.
- **Simpler:** plain prose instead of fixed sections and codes, three review verdicts instead of five, research-only rules moved out of the core, and far less bold text. `exploratory-runs.md` is now part of `research-runs.md`.

## [v0.3.0] — 2026-12-22

Streamlined from first principles (~27% leaner overall) to stop false stops from broken setups, catch made-up settings before launch, and eliminate wasted idle hours.

- **Stops false stops from broken testbeds:** Before declaring an idea dead, agents now check native model configs, interface polarity, raw visual/sample outputs, and whether the change actually fired — fixing pipeline bugs first instead of discarding good ideas (and peer reviewers check both shortcuts and broken setups).
- **Evidence-first alignment (no guessing & no premature runs):** Checks recent neighbor work before proposing hyperparameters or designs, shows a clear contribution vs. reuse breakdown, and recommends a quick check first when a thesis isn't ready for an overnight run.
- **No more end-of-window idling:** Authorizes immediate wrap-up and exit once all active routes are validly settled and reviewed, rather than sitting idle to burn the clock.
- **Cleaner Git & shorter briefs:** Keeps bulky raw logs, images, videos, and large tables out of Git history, consolidates stale experiment branches first, and removes prose-vs-dashboard repetition so even complex multi-stage briefs stay compact and readable.

## [v0.2.0] — 2026-12-21

Built so overnight runs stay on target even after 10+ context resets — without cutting corners, wasting hours on dead ends, or cluttering your main branch.

- **~50% shorter, cleaner prompts:** Cuts boilerplate and stops repeating deliverables twice between the brief and the morning ASCII delivery map.
- **Stops silent shortcuts & sunk-cost loops:** Prevents agents from downgrading your real model or benchmark into an easy toy, tests simple baselines early, and cuts losing branches instead of grinding them all night.
- **Cross-model reviews that actually catch drift:** Peer reviews across Claude Code, Codex, and Antigravity now check your full repo against your original goal (not cherry-picked snippets), save readable verdicts, and block unverified conclusions from locking in.
- **Safe multi-CLI collaboration & clean Git branches:** Clearly separates read-only reviews from isolated code-editing tasks across all three tools, and keeps overnight experiments off `main` and shared team branches.
- **Smarter open-ended exploration:** Samples multiple directions first before going deep on one, avoiding hours wasted on the first easy idea.

## [v0.1.0] — 2026-12-21

Initial open-source release of **Long Run (`long-run`)** for Codex, Claude Code, and Antigravity.

- **Align first, delegate cleanly:** Clarifies goals, plain-language deliverables, and GPU/compute budgets before launching an autonomous run.
- **Morning-ready ASCII delivery map:** Tracks progress, decisions, and evidence in one plain-text view that survives context resets and lets you verify results in seconds.
- **Zero-dependency install:** One-command setup across major local coding-agent platforms.
