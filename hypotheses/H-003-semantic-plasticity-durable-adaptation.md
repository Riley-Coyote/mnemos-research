---
id: H-003
name: Semantic plasticity
status: Untested in Mnemos
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06; restated by the master directive
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-003 · Semantic plasticity

## Definition

`[HYP]` Experience-dependent changes to the accessibility, relationships, and organization of semantic memory can produce durable changes in subsequent reasoning and behavior.

## Proposed mechanism

`[SPC]` Plasticity here means change in what a memory *means* to the system (its links, its accessibility, its revised wording, its answer to "is this still true?"), not only whether it is present. If such changes alter which memories surface for later prompts, behaviour shifts and stays shifted. Mnemos's corrections, softening (`mnemos/consolidation/softening.py`) and decay are candidates; A-001 says what each actually changes.

## Supporting literature

None recorded yet.

## Contradictory literature

None recorded yet.

## Alternative explanations

- Adaptation is shallow: behaviour changes only while the revised memory is in context.
- "Durable" is an artefact of standing memories, which never fade, rather than of plasticity.
- Simpler procedural rule updates (ALG-017) produce the same change (E-002's last arm).

## Operational measurements

- Rate of the adapted behaviour on later prompts that do not mention the triggering experience, vs control, across sessions.
- Persistence: sessions until the effect decays to baseline.

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted if, after a scripted adaptation episode, the adapted behaviour is not observed in a later session on prompts that do not mention it at a rate above control, or decays to baseline within a preregistered number of sessions.

If simple procedural rule updates (ALG-017) match graph adaptation, that does not refute H-003; it says the graph is not needed for it (H-006, E-008).

## Associated experiments

E-002

## Current evidential status

**Untested in Mnemos.**

*Evidence in Mnemos* (kept apart from published precedent; a related capability in another architecture never confirms this hypothesis):

None recorded yet.

## Unresolved questions

- Which of Mnemos's changes (accessibility, links, wording) does behaviour actually track?

## Revision history

- 2026-12-06 · Removed parity with procedural rule updates as a refutation; recorded as a minimality finding instead (same reasoning as the Codex review of H-011 on PR #13).
- 2026-12-06 · Sections expanded to the directive's list (§6); definition restated in the directive's words. The founding plan's wording was: *Semantic plasticity can produce durable behavioral adaptation.* By Claude Code (claude-opus-5-5).
- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, alternatives and falsification draft written by Claude Code at filing; all `[SPC]` or draft until challenged.
