# Runs That Make an Empirical Claim

For benchmark results, method comparisons, ablations, and research findings. Use the points that apply. In the brief, state them in the project's terms, one sentence each at most, and link a project document for the rest.

## Before the Run

- **Place the contribution.** Read the closest recent public work first-hand before proposing a design. Then show the user, in the alignment reply, one line per part of the work: which public work it reuses, or that it is the new part. For machine learning the parts are usually harness, model, training, and data and benchmark. Keep one new part, two at most, or nobody can tell which one worked. Write "unknown" where you could not check. Name variants as `base + what changed`.
- **Protect the question.** Name what must stay for the answer to matter: the model and task class, the public benchmark as published, a model that actually has the mechanism being tested. Probes and diagnostics inform the answer and do not replace it.
- **Scope the purity rules.** Say where each applies. "No simulator state at inference, because the real robot has none" leaves training rewards and offline diagnosis free to use it. "No simulator state" does not.
- **Put held-out data out of reach.** Use file permissions or another account, and give the run aggregate scores only. Capping the number of submissions slows overfitting without stopping it, and every look at held-out data uses some of it up.

## During the Run

- **Write the prediction down first.** Before a deciding experiment, commit what result would change the conclusion, so the method is not explained to fit the outcome.
- **Meet the simple rival early.** The strongest simple alternative, including a stronger model with no training, gets the same inputs, tools, retries, and compute. A tie or a loss is cheap to learn at the start.
- **Before believing a negative,** check the setup: official configuration, resolution, schedule, and sign conventions; raw samples or images looked at; the intervention measurably active; the checker right on a few known cases. Repair and rerun if any of these fail.
- **Before believing a positive,** look for the shortcut: leaked labels, picked seeds, a metric quirk, a baseline given less. The best of many noisy tries is biased upward, so rerun the winner with fresh seeds and on data or a model it was never tuned on, and report how many variants were tried. Lead with the end result and its counts; a significant proxy does not rescue a tie.
- **Stop cleanly.** When a sound setup shows a loss or a tie on development data, stop tuning that route, leave held-out data untouched, record why, and move to the next idea or report the negative.

## When the Direction Is Still Open

This is bounded scouting that ends in a choice for the user, not open-ended automated research. Four to eight hours is a sensible default, with a human choice before anything longer. If earlier scouting rounds already came back empty, more probing is unlikely to help; agree on one concrete bet with the user instead.

- **Anchor on value.** Say who would care about the answer and where the best existing work falls short. "Best-paper level" cannot steer a decision. Leave the themes open and keep the model and task class fixed.
- **Go wide before deep.** Left alone, agents settle on the same familiar family of methods and dig into the first thing that works. Start several directions that really differ, give each the cheapest real test, and check past notes for ones already ruled out. Drop a direction for evidence, not because it reads as weak.
- **Review the whole set** ([cross-review.md](cross-review.md)) before narrowing to one.
- **Then change something.** Once a gap looks real, test a small mechanism or training change on it; more read-outs of frozen models rarely settle a thesis.
- **Bring back candidates, not a decision.** A recommended direction with its evidence, the runner-up, what was ruled out and why, and the first experiment of the next run. "None of these is worth it" is a valid result. The user picks, and only then does the project's main-direction file change, if there is one.
