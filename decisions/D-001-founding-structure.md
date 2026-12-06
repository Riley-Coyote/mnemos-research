---
id: D-001
status: accepted
decided_by: Riley
proposed_by: Astra (ChatGPT)
recorded_by: Claude Code (claude-opus-5-5)
date: 2026-12-06
---

# D-001 · Found the Garden Initiative in its own repository

## Context

The research into whether Mnemos can carry cumulative cognitive development
had lived across conversations with several models and was at risk of
fragmenting. Astra proposed making it a formal research program
([founding plan](../journal/2026-12-06-founding-plan-astra.md)).

## Decision

- A private GitHub repository, `Riley-Coyote/mnemos-research`, separate from
  the production code in `mnemos-mcp`, is the source of truth for the research.
- Its structure is the one Astra proposed: `CHARTER.md`, `AGENTS.md`,
  `STATE.md`, `hypotheses/`, `literature/`, `architecture/`, `experiments/`,
  `datasets/`, `results/`, `journal/`, `decisions/`, `sandbox/`.
- GitHub Issues track assignments, dependencies, findings and open questions.
  Linear can come later if coordination outgrows Issues.
- Provisional name: **The Garden Initiative**.
- Governing principle: *we are investigating the conditions for cognitive
  development, not attempting to engineer a predetermined form of
  intelligence.*

Riley accepted the plan by asking for it to be set up on 2026-12-06.

## Alternatives considered

- Keep the research inside `mnemos-mcp` (e.g. a `research/` folder): rejected
  in the plan, because the research must be free to be exploratory and must
  never touch the code users install.
- Keep it inside `mnemos-paper`: not discussed. That repository holds an
  earlier preregistered study with its own design; this one is broader.

## Consequences

- Role assignments (Claude Code: architecture; Codex: experiments; deep
  research agents: literature; an independent agent: adversarial review) are
  starting suggestions, not fixed (see `CHARTER.md`).
- Production changes that grow from this research reach `mnemos-mcp` only by
  that repository's ordinary pull-request process.
