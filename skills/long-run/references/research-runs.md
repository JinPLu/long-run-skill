# Runs That Make an Empirical Claim

For benchmark results, method comparisons, ablations, and research findings. Use the points that apply. In the brief, state them in the project's terms, one sentence each at most, and link a project document for the rest.

## Before the Run

- **Fix the references before scaling up.** For work people will watch or use, save accepted examples and known failures, why each was judged that way, and the actual playback or use conditions. Compare a pilot deliverable directly with both sets in those conditions. If references are missing, establish them before claiming an improvement.
- **Place the contribution.** Read the closest recent public work first-hand before proposing a design. Then show the user, in the alignment reply, one line per part of the work: which public work it reuses, or that it is the new part. For machine learning the parts are usually harness, model, training, and data and benchmark. Keep one new part, two at most, or nobody can tell which one worked. Write "unknown" where you could not check. Name variants as `base + what changed`.
- **Protect the question.** Name what must stay for the answer to matter: the model and task class, the public benchmark as published, a model that actually has the mechanism being tested. Probes and diagnostics inform the answer and do not replace it.
- **Scope the purity rules.** Say where each applies. "No simulator state at inference, because the real robot has none" leaves training rewards and offline diagnosis free to use it. "No simulator state" does not.
- **Put held-out data out of reach.** Use file permissions or another account, and give the run aggregate scores only. Capping the number of submissions slows overfitting without stopping it, and every look at held-out data uses some of it up.

## During the Run

- **Check the finished product.** Play the full output or perform the intended task alongside the fixed references under the same conditions. Record direct comparisons, including regressions. Until diagnostic or subtask scores agree with people's judgments on final outputs, use them only to locate problems. A higher frame score alone cannot show that a sequence looks better in motion.
- **Write the prediction down first.** Before a deciding experiment, commit what result would change the conclusion, so the method is not explained to fit the outcome.
- **Meet the simple rival early.** The strongest simple alternative, including a stronger model with no training, gets the same inputs, tools, retries, and compute. A tie or a loss is cheap to learn at the start.
- **Before believing a negative,** check the setup: official configuration, resolution, schedule, and sign conventions; raw samples or images looked at; the intervention measurably active; the checker right on a few known cases. Repair and rerun if any of these fail.
- **Before believing a positive,** look for the shortcut: leaked labels, picked seeds, a metric quirk, a baseline given less. The best of many noisy tries is biased upward, so rerun the winner with fresh seeds and on data or a model it was never tuned on, and report how many variants were tried. Lead with the end result and its counts; a significant proxy does not rescue a tie.
- **Stop cleanly.** When a sound setup shows a loss or a tie on development data, stop tuning that route, leave held-out data untouched, record why, and treat the claim as settled.

## When a Claim Is Settled

A run that only tunes ends with a smaller claim than it started with. Put the points below in the brief in a sentence or two, with the path to this file if the executor can read it.

- **After each deciding result,** write three lines before starting more work: what it shows, how the idea reads now, and which claim comes next and why. Charge engineering to the claim it serves. If two pieces in a row moved no claim, stop and choose again.
- **When the main claim falls on a sound setup,** do not tune on, and do not save it by narrowing the wording. Put three things side by side: what this run's raw results and failures show that the idea did not expect; what the field disagrees about or has left unanswered, read first-hand, closest work included; and what real use needs, reasoned from how the thing would be deployed and why today's approach has to fail there. A new question sits where they meet. One drawn only from the run's own failures usually repairs the setup.
- **Write two or three replacements,** each in one sentence with what people would get from it. Drop any worth less than the original and any that only fixes this setup. Have a fresh reviewer attack the rest and look for work that has already done it, then give the best one its cheapest real test within the remaining budget.
- **Leave the user's part alone.** The problem, the contributions, and the criteria stay as set. A reworded idea is reported as a proposal, beside the old wording and the result that felled it. "Found nothing worth putting in its place" is a valid ending.

## When the Direction Is Still Open

This is bounded scouting that ends in a choice for the user, not open-ended automated research. Four to eight hours is a sensible default, with a human choice before anything longer. If earlier scouting rounds already came back empty, more probing is unlikely to help; agree on one concrete bet with the user instead.

- **Anchor on value.** Look for themes where real use, the field's open questions, and results already in hand meet. Say who would care about the answer and where the best existing work falls short. "Best-paper level" cannot steer a decision. Leave the themes open and keep the model and task class fixed.
- **Go wide before deep.** Left alone, agents settle on the same familiar family of methods and dig into the first thing that works. Start several directions that really differ, give each the cheapest real test, and check past notes for ones already ruled out. Drop a direction for evidence, not because it reads as weak.
- **Review the whole set** before narrowing to one. Use [open cross-design](cross-review.md) to generate alternatives independently, then blind review to test the claims.
- **Then change something.** Once a gap looks real, test a small mechanism or training change on it; more read-outs of frozen models rarely settle a thesis.
- **Bring back candidates, not a decision.** A recommended direction with its evidence, the runner-up, what was ruled out and why, and the first experiment of the next run. "None of these is worth it" is a valid result. The user picks, and only then does the project's main-direction file change, if there is one.
