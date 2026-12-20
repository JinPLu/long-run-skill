# Host Entry & Engine Mechanics

Official mechanics verified 2026-12-20 (items marked *paraphrased* come from source/docs inspection — verify before relying on exact constants). Read only the section for the user's target engine.

## Universal Setup

- **Start in a fresh thread.** Write prior decisions, reasons, and ruled-out paths into project docs first; never attach `/goal` onto a thread already carrying hundreds of turns.
- **One mission per thread / worktree.** Never let two autonomous sessions edit the same files concurrently.
- **Permissions stay unchanged.** Enabling Persistent or `/goal` does not alter approval policies; unattended runs need matching permissions configured beforehand.

## Codex (Persistent or `/goal`)

- **Entry:** On supported models, selecting **Persistent** in the UI or running `/goal <brief>` enables Persistent mode — paste the brief directly in Persistent, or prefix `/goal ` otherwise (pick one; do not describe the mode inside the brief). Use `/plan` first if the direction is unclear.
- **Fallback `/goal`:** If Persistent is unavailable and legacy `/goal` runs without native time limits, keep wall-clock time limits and wrap-up buffers inside the brief and progress file.
- **Audit mechanics:** Continuation audits each stated obligation against authoritative evidence (weak/indirect evidence counts as incomplete), marks `blocked` only after 3 consecutive turns on the same blocker, and does not self-pause. Keep the brief focused strictly on end-states, decisions, and frozen contracts; put long rationale in linked project docs.
- **Limits & steering:** Single Persistent run caps at 24h (queueing and tool waits count; compaction does not reset the 24h clock). *Paraphrased:* goal text limit is ~4,000 chars — keep the brief under ~2,000 Chinese chars / ~900 English words. Strong models take defensive stop clauses literally; avoid *"stop after v1 for review"* when you want autonomous continuation, and state clearly what to explore next and where to wrap up.

## Claude Code (`/goal`)

- **Entry & stop judge:** After each turn, a lightweight judge model checks whether the `/goal` condition is satisfied using **dialogue content only** (it cannot call tools or read files). Conditions cap at 4,000 chars and work best with three items: measurable end-state, proof posted in chat, and what must not be changed (plus optional `or stop after N turns`). Background tasks pause evaluation and trigger a check after 30 minutes of waiting. Use `auto` permission mode for unattended runs.
- **Usage pattern:** Place the full long-run brief at the top of the progress file and keep `/goal` itself a compact judgeable condition pointing to that file:

  ```text
  /goal Follow the long-run brief at the top of <progress-file> until you post the final ASCII delivery map in chat with evidence paths for every deliverable — or until <HH:MM timezone>, posting the current map and open items. Do not violate any frozen contract in the brief.
  ```

- **Recovery:** The progress file + ASCII map is the sole recovery point across compaction (an optional `SessionStart` hook with `matcher: compact` can re-inject its path). *Paraphrased:* loaded skills keep only their first ~5,000 tokens after compaction.

## Antigravity (`/goal`)

- **Entry & stop hook:** When the agent attempts to finish, the stop hook intercepts and re-injects elapsed time, continuation count, and the original prompt, requiring deliverables matched against real outputs (the progress file's ASCII delivery map doubles as this ledger). No turn cap.
- **Usage pattern:** Align direction first with `/plan` or `/grill-me`, then start a fresh thread with `/goal <brief>`. Because the original prompt is re-injected on every continuation, keep it concise and store long rationale in project docs. Optionally pair with `/schedule` for periodic status updates.
- **Model routing:** If splitting routine execution vs. verification across model tiers or Swarm roles, state the division in one plain sentence and query `agy models` live rather than hardcoding model identifiers.
