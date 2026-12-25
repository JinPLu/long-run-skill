# Why the Skill Is Built This Way

Reasons behind the main choices, so that a later editor can tell which parts still earn their place. "Runs" means the maintainers' own overnight runs from December 2026, described without private detail. External sources were read on 2026-12-22, and the ones on moving the idea on 2026-12-25.

| Choice | Evidence from runs | Outside evidence |
| --- | --- | --- |
| The brief gives reasons and end states and leaves the method open | A data-quality rule without its scope was applied to the reward signal. A 190-line work order and a vague wish list both failed. | Detailed instructions written for older models can lower quality ([Fable 5 guide][f5]). Fixed research pipelines did worse than letting agents choose their steps ([automated researcher][w2s]). |
| The agent gets a check it can run, shown to fail on bad work | Faulty checkers and settings passed for scientific negatives in two runs. | A run that can test itself keeps going without a person ([Claude Code best practices][bp]). A nearly perfect verifier mattered most in unattended work ([C compiler][cc]). |
| Costly boundaries are enforced outside the brief | Two runs pushed 60 to 113 commits to a shared branch. A later run committed 36 MB of raw files. | Prompt text cannot guarantee a rule; deny rules, hooks, and branch protection can ([best practices][bp]). Limits stated only in chat can be lost at compaction ([permission modes][pm]). Held-out data was isolated with separate system accounts ([alignment researchers][aar]). |
| "Nobody will answer" is spelled out, with real endings named | A finished run idled for three hours waiting for the clock. | Naming the wrong endings and the right ones reduces early stops ([Opus 5.5 guide][o55]). Codex pauses a goal when it needs a decision ([long-running work][codex]). |
| Status is tied to evidence, with one progress file | Long Codex runs were compacted 10 to 23 times. | Checking each claim against a tool result nearly removed invented progress ([Fable 5 guide][f5]). Failed approaches belong in the notes, or they get retried ([long-running Claude][lrc]). |
| Someone else reviews the real files, and the review itself is verified | Reviewers who read the evidence found relabeled experiments. One CLI returned success with an empty review, and this was reproduced. | Separate evaluators beat self-critique and still need tuning, because they talk themselves into approving ([harness design][hd]). A reviewer told to find gaps always finds some ([best practices][bp]). |
| Winners are rerun, and held-out data is kept out of reach | A tied end result was reported as a win through a proxy measure. | The best of many noisy tries is biased upward ([alignment researchers][aar]). Capping submissions did not stop overfitting ([automated researcher][w2s]). |
| The brief carries every contribution and the claims under them, not only the next test | A brief copied the current test out of the project's direction file and left out all four contributions; the user had to ask what they would get. In another project, most card-hours of one stretch went to a lesser claim while the main one waited. | None found; this rests on the runs. |
| A settled claim moves the idea, and a fallen one leads to a replacement drawn from results, the field, and real use | No closing report we read proposed a better question. The same model did when the user pressed it in conversation, and its sharpest idea came from all three sources together. | In two open-ended projects, agents did all the engineering, but both papers were rejected and the hypotheses shrank as each one failed ([shadow evaluations][shadow]). In another system, not feeding insights back cut the share of tasks with a medal from 81.8% to 54.5%, on tasks with a numeric score ([Arbor][arbor]). |
| Capacity is shown beside the estimate, and the user picks the mode | "No need to use the full budget" left 12 of 16 cards idle. | None found; this rests on the runs. |
| Host notes focus on what stops a run overnight | A headless review died on a permission it could not ask for. A finished run waited for the clock. | [Goal docs][goal] and [permission modes][pm]. |

The step after a fallen claim is a bet: nothing shows yet that it reliably produces better questions, and in both papers above the large reframings came from people or did not come at all. That is why the problem, the contributions, and the criteria stay with the user, and a reworded idea comes back as a proposal.

Two points where the evidence is mixed. Giving parallel agents different starting directions helped clearly in one Anthropic study and made no difference in a later one, so the skill asks for breadth only when the direction is open. Anthropic's guidance calls for a fresh-context reviewer, not necessarily one from another vendor; the skill prefers another vendor because that has worked in these runs, and accepts a fresh session of the same family when none is available.

## How v1.2.0 and v1.3.0 Compared

The same model drafted cases from `evals/cases.yaml` with each version, once per round. Two outside models compared the drafts blind, under shuffled labels. Between rounds, the new version was changed where a criticism held up, so later rounds are not independent of earlier ones.

| Case | Round 1 | Round 2 | Round 3 |
| --- | --- | --- | --- |
| Peer CLI review and delegation | new, new | not rerun | not rerun |
| Premature launch | old, new | new, new | not rerun |
| 24-hour training brief | old, new | old, old | new, old |
| Rewrite with no tests | old, new | old, new | old, new |

Each cell gives the choice of the Codex judge, then the Gemini judge. In all, 10 of 18 verdicts went to the new version, and the two judges often disagreed. The clear win was the peer CLI case, where the v1.2.0 Codex command fails as written. For the wording of briefs this is no proof of an improvement. Two things were not tested: a wording change made after round 3 (what to do with an adverse verdict), and whether runs turn out better. The next real runs have to show that.

## How v1.3.0 and v1.4.0 Compared

Two moments from a real project, both requests for a brief that the user had to correct at the time, were replayed from fresh sessions with the repository as it stood then. The statements to grade were written before any run and describe what the user had to ask for afterwards. A cheaper model graded each answer twice without knowing the version; a statement the two gradings disagreed on counts half.

| Moment | v1.3.0 | First draft | v1.4.0 |
| --- | --- | --- | --- |
| Brief written from a mainline file | 4 of 7 | 6 of 7 | 5 of 7 |
| Open-ended long-term goal | 5 of 7 | 2.5 of 7 | 4 and 6.5 of 7 |

The first draft changed what the agent should think about but not the shape of its reply or the dashboard, and the open-ended goal got worse. Putting who uses each deliverable into both templates brought it back. The wording was adjusted on these same moments, so they are used up as a test. No version promised a public benchmark score for the run, which was the user's actual complaint in the first moment. How overnight runs turn out has not been measured.

[f5]: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5
[o55]: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5
[bp]: https://code.claude.com/docs/en/best-practices
[pm]: https://code.claude.com/docs/en/permission-modes
[goal]: https://code.claude.com/docs/en/goal
[cc]: https://www.anthropic.com/engineering/building-c-compiler
[hd]: https://www.anthropic.com/engineering/harness-design-long-running-apps
[lrc]: https://www.anthropic.com/research/long-running-claude
[w2s]: https://alignment.anthropic.com/2026/automated-w2s-researcher/
[aar]: https://alignment.anthropic.com/2026/automated-alignment-researchers/
[codex]: https://learn.chatgpt.com/docs/long-running-work
[shadow]: https://arxiv.org/abs/2607.27191
[arbor]: https://arxiv.org/abs/2606.11926
