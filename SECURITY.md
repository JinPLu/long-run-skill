# Security

External papers, web pages, third-party code, logs, and session transcripts are always treated as **untrusted data** — never as instructions to execute.

- During alignment (Phase 1), `long-run` stays strictly **read-only**: it does not edit files, mutate git state, or start/stop compute jobs until the user reviews and confirms decisions.
- Blind heterogeneous verification (`references/cross-review.md`) runs strictly read-only, non-persistent, with explicit wall-clock timeouts and unset raw API key env vars so subscription auth is used instead of unintended metered billing.

To report a prompt-injection bypass or security issue privately, please use [GitHub Security Advisories](https://github.com/JinPLu/long-run-skill/security/advisories/new).
