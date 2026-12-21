# Changelog

**English** | [简体中文](CHANGELOG_ZH.md)

User-facing release notes for **Long Run (`long-run`)** — an agent skill that helps you delegate 8–24 hour unattended coding and research runs without micromanaging or waking up to drifted work.

## [v1.1.0] — 2026-12-21

Built so overnight runs stay on target even after 10+ context resets — without cutting corners, wasting hours on dead ends, or cluttering your main branch.

- **~50% shorter, cleaner prompts:** Cuts boilerplate and stops repeating deliverables twice between the brief and the morning ASCII delivery map.
- **Stops silent shortcuts & sunk-cost loops:** Prevents agents from downgrading your real model or benchmark into an easy toy, tests simple baselines early, and cuts losing branches instead of grinding them all night.
- **Cross-model reviews that actually catch drift:** Peer reviews across Claude Code, Codex, and Antigravity now check your full repo against your original goal (not cherry-picked snippets), save readable verdicts, and block unverified conclusions from locking in.
- **Safe multi-CLI teamwork & clean Git branches:** Clearly separates read-only reviews from isolated code-editing tasks across all three tools, and keeps overnight experiments off `main` and shared team branches.
- **Smarter open-ended exploration:** Samples multiple directions first before going deep on one, avoiding hours wasted on the first easy idea.

## [v1.0.0] — 2026-12-21

Initial open-source release of **Long Run (`long-run`)** for Codex, Claude Code, and Antigravity.

- **Align first, delegate cleanly:** Clarifies goals, plain-language deliverables, and GPU/compute budgets before launching an autonomous run.
- **Morning-ready ASCII delivery map:** Tracks progress, decisions, and evidence in one plain-text view that survives context resets and lets you verify results in seconds.
- **Zero-dependency install:** One-command setup across major local coding-agent platforms.
