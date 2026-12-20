# Contributing

Contributions, sanitized failure reports, and concise improvements are welcome.

## Design Principles

1. **Delegation, not a construction checklist:** Keep `skills/long-run/SKILL.md` short, high-freedom, and reason-backed. Every extra clause becomes an obligation host `/goal` loops audit; subtract before adding.
2. **Add rules only for repeated or severe failures:** Single-run anomalies are usually noise. Fix project rationale in project docs, engine specifics in `references/hosts.md`, and cross-engine issues only in `SKILL.md`.
3. **Platform- and domain-neutral English:** Instructions stay concise, English, and free of hardcoded model names, vendor lock-in, or machine paths while following the user's language at runtime.
4. **Open-source privacy hygiene:** Never commit unpublished manuscripts, private session transcripts, credentials, or personal paths.

## Pre-Commit Checks

```sh
python3 scripts/check_repo.py
git diff --check
```
