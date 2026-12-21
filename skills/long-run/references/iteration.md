# Iterating This Skill

Judge this skill by **downstream autonomous run outcomes** across real multi-hour compactions, not by how polished the brief prose looks.

## Evidence to Track Across Real Runs

Inspect each completed run's progress file (top ASCII delivery map and notes), visible `reviews/` peer-review records, git branch history, and raw session/experiment logs across eight concrete signals:
- Substantive mid-run user interventions required to rescue direction;
- **Silent problem/capability downgrades or benchmark template rewrites** (streetlight tunneling into fast toys, tiny surrogate heads, or unfair baseline input/tool asymmetry);
- **Post-falsification sunk-cost waste** (hours or GPU-hours spent grinding sweeps/exams after dev lost to a simple rival or triggered its falsifier);
- **Cross-review effectiveness** (whether `question.md` included the original user brief + full live worktree, saved visible verdicts in `reviews/`, covered the final decisive runs, and respected `HOLD/REJECT/PIVOT` calls);
- **Git branch hygiene** (zero unreviewed exploration commits pushed to `main` or shared active branches);
- Idle authorized compute (cards left unused due to passive throttling or arbitrary tiny caps);
- Whether the promised GO/NO-GO decision landed with full-denominator evidence (including clean negative results when falsified);
- Deliverable legibility (whether the final ASCII map lets the owner verify outcomes and review verdicts in seconds).

## Change Bar (Subtract Before Adding)

- **Design for the post-compaction cold-start agent.** Every ~35–45 minutes compaction wipes intermediate nuance while keeping the original user prompt, `AGENTS.md`, host persistence prompt, and disk state. Anchor capability floors, stop-loss triggers, and visible review paths there — never rely on unstated chat taste.
- **Check for a missing *why* first.** Most drift comes from bare conclusions without reasons; add the reason before adding a new rule.
- **Never bloat the brief with drafter boilerplate.** Keep drafter standards inside `SKILL.md` and CLI mechanics inside `references/`; only run-specific goals, capability floors, stop-loss rules, contracts, and resources belong in the pasted brief.
- **Require repetition or severity.** Change `SKILL.md` only for patterns seen across 2+ runs or one severe failure — single-run anomalies are usually noise.
- **Edit the right layer:** project-specific rationale → project docs; single-engine mechanics → `references/hosts.md`; cross-CLI protocol → `references/cross-review.md`; exploratory gates → `references/exploratory-runs.md`; universal cross-project invariants → `SKILL.md`.

## Verification

1. Select 2–3 regression cases from `evals/cases.yaml` plus the targeted failure case(s).
2. Draft once with the previous commit and once with the new version in isolated contexts, giving each drafter only its skill snapshot and the raw case prompt (zero hints).
3. Run independent heterogeneous model families (`codex` / `claude` / `agy`) strictly isolated inside a blind randomized `X/Y` packet directory (outside the skill repo so judges cannot read updated skill files) to compare outputs on signal-to-noise, freedom vs. capability-floor protection, stop-loss discipline, and technical CLI accuracy.
4. Run `python3 scripts/check_repo.py` and `git diff --check`, then sync local harness skill directories. True validation comes from the next 1–2 live long runs.
