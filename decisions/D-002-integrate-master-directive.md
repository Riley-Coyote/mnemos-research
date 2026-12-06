---
id: D-002
status: proposed (accepted on merge)
decided_by: Riley (on merge)
proposed_by: Riley and ChatGPT (master directive); integrated by Claude Code (claude-opus-5-5)
date: 2026-12-06
---

# D-002 · Integrate the master orchestration directive

## Context

Riley and ChatGPT issued a [master directive](../journal/2026-12-06-master-directive.md)
for running Phase I as a distributed program with isolated agents, a larger
hypothesis registry, an algorithm registry and an experimental roadmap. The
repository already existed (D-001) and the G-02 audit was in review (PR #12).

## Decision

Integrate the directive into the existing structure rather than rebuild it:

- Keep every existing file and ID. Hypothesis files keep their filenames;
  their definitions take the directive's wording, with the founding plan's
  wording kept in each file's history.
- Add H-009…H-011; give every hypothesis the directive's eleven sections;
  keep evidence in Mnemos apart from published precedent.
- Add `algorithms/` (ALG-001…ALG-017) and `reviews/`.
- Split E-001 into E-001A (retrieval-mediated) and E-001B (direct
  structural); add E-002…E-008 as stubs. The founding sketch's Transfer arm
  moves to E-004.
- Add the open-question tag `[OQ]` to the classification.
- Reserve a folder for each isolated agent's report: `algorithms/G-04A-agent-B/`,
  `literature/G-01B-agent-C/`, `experiments/G-03A-agent-D/`, `reviews/R-001-agent-G/`.
- Record in `STATE.md` what each agent was told, and that isolation is by
  instruction only.

## Changes from the directive's proposed organization

- No separate `G-05/` top-level folder: Agent F is deferred; its folder is
  chosen when it is briefed.
- ChatGPT's §8 bibliography is kept as `literature/coordinator-bibliography.md`,
  all entries `unverified`, rather than merged into the L-### index, because
  Agent C must not see it first and none of it has been checked.
- Algorithm formulations were filled in at a textbook level at filing, marked
  as unchecked, rather than left empty.

## Consequences

PR #12 and this change both edit H-002; this change carries the audit's
entries over unchanged, so #12 should merge first and the conflict resolves to
this version.
