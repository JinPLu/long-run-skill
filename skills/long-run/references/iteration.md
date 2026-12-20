# Iterating This Skill

Judge this skill by **downstream autonomous run outcomes**, not by how polished the brief prose looks.

## Evidence to Track Across Real Runs

Inspect each completed run's progress file (ASCII delivery map, progress notes, and closing ambiguity note) alongside mid-run user steering messages, tracking six concrete signals:
- Number of substantive mid-run user interventions;
- Idle authorized compute (cards left unused due to overly defensive phrasing or tiny caps);
- Contract violations caught in independent review;
- Whether the promised GO/NO-GO decision landed with full-denominator evidence;
- Deliverable legibility (whether the final ASCII map lets the owner verify outcomes at a glance);
- Whether the executor used its authority to question or overturn weak premises with primary evidence.

## Change Bar (Subtract Before Adding)

- **Check for a missing *why* first.** Most drift comes from bare conclusions without reasons; add the reason before adding a new rule.
- **Never turn single incidents into defensive rules.** Every new clause in a brief becomes an obligation the host audits; when the skill starts reading like a construction playbook, subtract first.
- **Require repetition or severity.** Change `SKILL.md` only for patterns seen across 2+ runs or one severe failure — single-run anomalies are usually noise.
- **Edit the right layer:** project-specific rationale → project docs; single-engine mechanics → `references/hosts.md`; cross-project, cross-engine failures only → `SKILL.md`.

## Verification

1. Select 2–3 unrelated regression cases from `evals/cases.yaml` plus the targeted failure case.
2. Draft once with the previous commit and once with the new version, giving each drafter only the case prompt and raw context (no expected answer or hints).
3. Have an independent model family blindly compare both outputs against the raw case materials: ask which brief better lets a strong executor use its judgment while avoiding the failure, requiring evidence rather than bare scores. Test **properties** (reasons given, methods left open, plain language, honest compute alignment) rather than checking whether a specific clause was echoed.
4. Run `python3 scripts/check_repo.py` and re-run `python3 scripts/install_skills.py` before committing. True validation comes from the next 1–2 live long runs.
