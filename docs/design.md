# Why the Skill Is Built This Way

Reasons behind the main choices, so that a later editor can tell which parts still earn their place. "Runs" means the maintainers' own overnight runs from December 2026, described without private detail. External sources were read on 2026-12-22.

| Choice | Evidence from runs | Outside evidence |
| --- | --- | --- |
| The brief gives reasons and end states and leaves the method open | A data-quality rule without its scope was applied to the reward signal. A 190-line work order and a vague wish list both failed. | Detailed instructions written for older models can lower quality ([Fable 5 guide][f5]). Fixed research pipelines did worse than letting agents choose their steps ([automated researcher][w2s]). |
| The agent gets a check it can run, shown to fail on bad work | Faulty checkers and settings passed for scientific negatives in two runs. | A run that can test itself keeps going without a person ([Claude Code best practices][bp]). A nearly perfect verifier mattered most in unattended work ([C compiler][cc]). |
| Costly boundaries are enforced outside the brief | Two runs pushed 60 to 113 commits to a shared branch. A later run committed 36 MB of raw files. | Prompt text cannot guarantee a rule; deny rules, hooks, and branch protection can ([best practices][bp]). Limits stated only in chat can be lost at compaction ([permission modes][pm]). Held-out data was isolated with separate system accounts ([alignment researchers][aar]). |
| "Nobody will answer" is spelled out, with real endings named | A finished run idled for three hours waiting for the clock. | Naming the wrong endings and the right ones reduces early stops ([Opus 5.5 guide][o55]). Codex pauses a goal when it needs a decision ([long-running work][codex]). |
| Status is tied to evidence, with one progress file | Long Codex runs were compacted 10 to 23 times. | Checking each claim against a tool result nearly removed invented progress ([Fable 5 guide][f5]). Failed approaches belong in the notes, or they get retried ([long-running Claude][lrc]). |
| Someone else reviews the real files, and the review itself is verified | Reviewers who read the evidence found relabeled experiments. One CLI returned success with an empty review, and this was reproduced. | Separate evaluators beat self-critique and still need tuning, because they talk themselves into approving ([harness design][hd]). A reviewer told to find gaps always finds some ([best practices][bp]). |
| Winners are rerun, and held-out data is kept out of reach | A tied end result was reported as a win through a proxy measure. | The best of many noisy tries is biased upward ([alignment researchers][aar]). Capping submissions did not stop overfitting ([automated researcher][w2s]). |
| Capacity is shown beside the estimate, and the user picks the mode | "No need to use the full budget" left 12 of 16 cards idle. | None found; this rests on the runs. |
| Host notes focus on what stops a run overnight | A headless review died on a permission it could not ask for. A finished run waited for the clock. | [Goal docs][goal] and [permission modes][pm]. |

Two points where the evidence is mixed. Giving parallel agents different starting directions helped clearly in one Anthropic study and made no difference in a later one, so the skill asks for breadth only when the direction is open. Anthropic's guidance calls for a fresh-context reviewer, not necessarily one from another vendor; the skill prefers another vendor because that has worked in these runs, and accepts a fresh session of the same family when none is available.

## How v1.2.0 and This Version Compared

The same model drafted cases from `evals/cases.yaml` with each version, once per round. Two outside models compared the drafts blind, under shuffled labels. Between rounds, the new version was changed where a criticism held up, so later rounds are not independent of earlier ones.

| Case | Round 1 | Round 2 | Round 3 |
| --- | --- | --- | --- |
| Peer CLI review and delegation | new, new | not rerun | not rerun |
| Premature launch | old, new | new, new | not rerun |
| 24-hour training brief | old, new | old, old | new, old |
| Rewrite with no tests | old, new | old, new | old, new |

Each cell gives the choice of the Codex judge, then the Gemini judge. In all, 10 of 18 verdicts went to the new version, and the two judges often disagreed. The clear win was the peer CLI case, where the v1.2.0 Codex command fails as written. For the wording of briefs this is no proof of an improvement. Two things were not tested: a wording change made after round 3 (what to do with an adverse verdict), and whether runs turn out better. The next real runs have to show that.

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
