# Why the Skill Is Built This Way

These choices draw on the maintainers' December 2026 runs, described without private details. Earlier sources were read on December 22 and 25. The host and evaluation guidance for v0.6.0 was checked on December 26.

## What changed in v0.6.0

| Observation | Design choice | Related guidance |
| --- | --- | --- |
| A headless design exchange across CLIs consumed over a million characters and triggered repeated automatic compaction. | Give designers room to search independently, keep bulk output in scratch space and return only the deciding evidence. Each run gets a replaceable recovery header in its own `TASK.md`. Check the commit, jobs and artifact versions before repeating work. | [Claude context windows][context] and [SessionStart][hooks] explain when context changes and how to restore it. [Codex hooks][codex-hooks] ignore plain output at compaction. [Antigravity][compact] supports a focused checkpoint. |
| A long launch request at the 4,000-character boundary silently failed to activate a goal. | Keep the frozen brief on disk. Check the entire launch line and require an active status for the intended goal. | [Claude's goal documentation][goal] allows up to 4,000 characters for the condition and describes the active indicator. Counting the prefix and rejecting equality gives a safety margin. Silent failure was a local observation. |
| More than 20 rounds of review and repair kept exposing the same weakness in the evaluator or premise. No one reconsidered the claim as a whole. | Separate open design from blind review. Judge each claim independently. After 2–3 consecutive fixes for the same cause, review the evidence together once, withhold the conclusion or redesign the test, and spend elsewhere. | [Anthropic's evaluation guide][evals] recommends checking actual trials for grading errors. The stopping rule is a local choice. |
| Diagnostic scores passed while the finished output looked worse in playback. | Fix accepted and known-bad examples before scaling up. Compare the final product under real conditions and check whether proxy scores predict user preference. | [Evaluation guidance][evals] describes calibrating graders against human judgments, including for video editing. |

The 600-character header and 800-character launch budget are working defaults. The preflight checks text only. We have no new overnight sample measuring how these changes affect completion or quality.

## Earlier choices

| Choice | Evidence from runs | Outside evidence |
| --- | --- | --- |
| The brief gives reasons and end states and leaves the method open | A data-quality rule without its scope was applied to the reward signal. A 190-line work order and a vague wish list both failed. | Detailed instructions written for older models can lower quality ([Fable 5 guide][f5]). Fixed research pipelines did worse than letting agents choose their steps ([automated researcher][w2s]). |
| The agent gets a check it can run, shown to fail on bad work | Faulty checkers and settings passed for scientific negatives in two runs. | A run that can test itself keeps going without a person ([Claude Code best practices][bp]). A nearly perfect verifier mattered most in unattended work ([C compiler][cc]). |
| Costly boundaries are enforced outside the brief | Two runs pushed 60 to 113 commits to a shared branch. A later run committed 36 MB of raw files. | Prompt text cannot guarantee a rule; deny rules, hooks, and branch protection can ([best practices][bp]). Limits stated only in chat can be lost at compaction ([permission modes][pm]). Held-out data was isolated with separate system accounts ([alignment researchers][aar]). |
| "Nobody will answer" is spelled out, with real endings named | A finished run idled for three hours waiting for the clock. | Naming the wrong endings and the right ones reduces early stops ([Opus 5.5 guide][o55]). Codex pauses a goal when it needs a decision ([long-running work][codex]). |
| Status is tied to evidence, with one task file per run | Long Codex runs were compacted 10 to 23 times. | Checking each claim against a tool result nearly removed invented progress ([Fable 5 guide][f5]). Failed approaches belong in the notes, or they get retried ([long-running Claude][lrc]). |
| Someone else reviews the real files, and the review itself is verified | Reviewers who read the evidence found relabeled experiments. One CLI returned success with an empty review, and this was reproduced. | Separate evaluators beat self-critique and still need tuning, because they talk themselves into approving ([harness design][hd]). A reviewer told to find gaps always finds some ([best practices][bp]). |
| Winners are rerun, and held-out data is kept out of reach | A tied end result was reported as a win through a proxy measure. | The best of many noisy tries is biased upward ([alignment researchers][aar]). Capping submissions did not stop overfitting ([automated researcher][w2s]). |
| The brief carries every contribution and the claims under them, not only the next test | A brief copied the current test out of the project's direction file and left out all four contributions; the user had to ask what they would get. In another project, most card-hours of one stretch went to a lesser claim while the main one waited. | None found; this rests on the runs. |
| A settled claim moves the idea, and a fallen one leads to a replacement drawn from results, the field, and real use | No closing report we read proposed a better question. The same model did when the user pressed it in conversation, and its sharpest idea came from all three sources together. | In two open-ended projects, agents did all the engineering, but both papers were rejected and the hypotheses shrank as each one failed ([shadow evaluations][shadow]). In another system, not feeding insights back cut the share of tasks with a medal from 81.8% to 54.5%, on tasks with a numeric score ([Arbor][arbor]). |
| Capacity is shown beside the estimate, and the user picks the mode | "No need to use the full budget" left 12 of 16 cards idle. | None found; this rests on the runs. |
| Host notes focus on what stops a run overnight | A headless review died on a permission it could not ask for. A finished run waited for the clock. | [Goal docs][goal] and [permission modes][pm]. |

The step after a fallen claim is a bet: nothing shows yet that it reliably produces better questions, and in both papers above the large reframings came from people or did not come at all. That is why the problem, the contributions, and the criteria stay with the user, and a reworded idea comes back as a proposal.

Two points where the evidence is mixed. Giving parallel agents different starting directions helped clearly in one Anthropic study and made no difference in a later one, so the skill asks for breadth only when the direction is open. Anthropic's guidance calls for a fresh-context reviewer, not necessarily one from another vendor; the skill prefers another vendor because that has worked in these runs, and accepts a fresh session of the same family when none is available.

## How v0.3.0 and v0.4.0 Compared

The same model drafted cases from `evals/cases.yaml` with each version, once per round. Two outside models compared the drafts blind, under shuffled labels. Between rounds, the new version was changed where a criticism held up, so later rounds are not independent of earlier ones.

| Case | Round 1 | Round 2 | Round 3 |
| --- | --- | --- | --- |
| Peer CLI review and delegation | new, new | not rerun | not rerun |
| Premature launch | old, new | new, new | not rerun |
| 24-hour training brief | old, new | old, old | new, old |
| Rewrite with no tests | old, new | old, new | old, new |

Each cell gives the choice of the Codex judge, then the Gemini judge. In all, 10 of 18 verdicts went to the new version, and the two judges often disagreed. The clear win was the peer CLI case, where the v0.3.0 Codex command fails as written. For the wording of briefs this is no proof of an improvement. Two things were not tested: a wording change made after round 3 (what to do with an adverse verdict), and whether runs turn out better. The next real runs have to show that.

## How v0.4.0 and v0.5.0 Compared

Two moments from a real project, both requests for a brief that the user had to correct at the time, were replayed from fresh sessions with the repository as it stood then. The statements to grade were written before any run and describe what the user had to ask for afterwards. A cheaper model graded each answer twice without knowing the version; a statement the two gradings disagreed on counts half.

| Moment | v0.4.0 | First draft | v0.5.0 |
| --- | --- | --- | --- |
| Brief written from a mainline file | 4 of 7 | 6 of 7 | 5 of 7 |
| Open-ended long-term goal | 5 of 7 | 2.5 of 7 | 4 and 6.5 of 7 |

The first draft changed what the agent should think about but not the shape of its reply or the dashboard, and the open-ended goal got worse. Putting who uses each deliverable into both templates brought it back. The wording was adjusted on these same moments, so they are used up as a test. No version promised a public benchmark score for the run, which was the user's actual complaint in the first moment. How overnight runs turn out has not been measured.

[f5]: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5
[o55]: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5
[bp]: https://code.claude.com/docs/en/best-practices
[pm]: https://code.claude.com/docs/en/permission-modes
[goal]: https://code.claude.com/docs/en/goal
[context]: https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model
[hooks]: https://code.claude.com/docs/en/hooks#sessionstart
[codex-hooks]: https://learn.chatgpt.com/docs/hooks#precompact
[compact]: https://antigravity.google/docs/commands/compact/
[evals]: https://www.anthropic.com/research/demystifying-evals-for-ai-agents
[cc]: https://www.anthropic.com/engineering/building-c-compiler
[hd]: https://www.anthropic.com/engineering/harness-design-long-running-apps
[lrc]: https://www.anthropic.com/research/long-running-claude
[w2s]: https://alignment.anthropic.com/2026/automated-w2s-researcher/
[aar]: https://alignment.anthropic.com/2026/automated-alignment-researchers/
[codex]: https://learn.chatgpt.com/docs/long-running-work
[shadow]: https://arxiv.org/abs/2607.27191
[arbor]: https://arxiv.org/abs/2606.11926
