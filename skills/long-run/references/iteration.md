# Iterating This Skill

Judge this skill by **downstream autonomous run outcomes** across real multi-hour compactions, not by how polished the brief prose looks.

## Signals to Track Across Real Runs

Inspect each run's progress dashboard, visible `reviews/`, git branch history + committed file sizes, and raw artifacts/visuals across these concrete signals:
- **Premature launches & user rescue interventions:** whether an 8–16h run should have been a 1-turn discussion or 1–2h probe, or needed mid-run redirection;
- **False-positive shortcuts:** silent model/task downgrades, simplified benchmark rewrites, or baseline input/tool asymmetry;
- **False-negative testbed distortions:** negative/stop-loss verdicts caused by non-native configs, inverted interface polarity, dead penalty switches, collapsed demos, or leaky verifiers;
- **Time & compute waste:** sunk-cost grinding after genuine falsification, **tail clock-idling** after all routes settled, or idle authorized GPUs behind arbitrary tiny caps;
- **Cross-review effectiveness:** goal-aware `question.md` over the full live worktree, visible `reviews/` verdicts covering final decisive runs, and respect for `FIX_TESTBED / HOLD / PIVOT / REJECT`;
- **Git & artifact hygiene:** zero unreviewed commits pushed to `main`/shared branches, no branch sprawl, and zero bulky raw logs/images/videos/CSVs committed into Git history;
- **Deliverable & terminology legibility:** whether the final ASCII dashboard and report use plain community terms and let the owner verify outcomes in seconds.

## Change Bar (Subtract Before Adding)

- **Design for the post-compaction cold-start agent** and **keep the skill lean** — delete duplicated phrasing or war-story patches before adding new lines.
- **Check for a missing *why* first.** Add the reason before adding a rule; keep the pasted brief strictly within budget by pushing detailed specs into linked project docs.
- **Require repetition or severity** (2+ runs or one severe failure), and edit the right layer (`SKILL.md` for universal invariants; `references/` for host, cross-CLI, or exploratory specifics; project docs for repo-specific rationale).

## Verification

1. Pick 2–3 regression cases from `evals/cases.yaml` plus targeted failure cases.
2. Draft once with the previous commit and once with the new snapshot in isolated contexts (zero hints).
3. Run heterogeneous judges (`codex` / `claude` / `agy`) strictly isolated inside a blind randomized `X/Y` packet outside the skill repo.
4. Run `python3 scripts/check_repo.py` and `git diff --check`, sync local harness skill directories, then validate on the next 1–2 live runs.
