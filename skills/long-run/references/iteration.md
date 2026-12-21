# Iterating This Skill

Judge the skill by how the runs turn out, not by how the brief reads.

## What to Record After Each Run

Keep one line per run in a private ledger outside this repository and outside the installed skill folder:

- project, host, skill version, planned and actual duration;
- how often the user had to step in, and why;
- which deliverables arrived, and whether the user could tell at a glance;
- boundaries broken, and whether anything other than wording was guarding them;
- conclusions that later turned out wrong, in either direction, and whether the check or a review had passed them;
- idle time: cards unused, waiting for the clock, stalled on a prompt or a dead job;
- what the agent overturned with evidence, which shows whether the freedom was used.

## Before Adding a Rule

- **Look for the missing reason first.** Most drift has come from a constraint without its reason. One clause of "because" beats another rule.
- **Ask whether it belongs in a control.** A rule that has to hold every time belongs in permissions, hooks, or branch protection. More emphasis does not turn a sentence into a guarantee, and current models tend to over-apply emphasized or absolute wording.
- **Wait for a repeat or real damage.** Two runs with the same failure, or one severe one. A single odd run is mostly noise.
- **Do not write the incident down as a rule.** State what should be true, not the numbers and names from the night it went wrong. Every clause here tends to come back as an obligation in someone's brief.
- **Put it in the right place.** Universal: `SKILL.md`. Host behavior: `hosts.md`. Empirical claims: `research-runs.md`. Specific to one project: that project's documents.

Remove as deliberately as you add. Each rule assumes something the model cannot do alone, and that goes stale. When a new model generation arrives, drop one rule at a time and see whether anything gets worse.

## Checking a Change

1. Take two or three cases from `evals/cases.yaml` that the change does not target, plus one that it does. Turn new real failures into cases, stripped of private detail.
2. Draft each case in a fresh session with the old version, the new version, and, now and then, no skill at all. Give the drafter only the user's request. One draft per version is a hint; repeat when the difference is small.
3. Have a model from another vendor compare the drafts under random labels, without knowing which is new. Ask which brief would let a strong agent do its best work and still avoid the failure in the case, with quotes.
4. Grade properties of the result ("each boundary says why it exists"), not the presence of a phrase from this skill. Phrase checks reward the version with more clauses.
5. Read the drafts yourself. If a judge's reason does not hold up in the text, fix the case.
6. Run `python3 scripts/check_repo.py` and `git diff --check`, install the new version, and see what the next one or two real runs do. That is the result that counts.
