---
id: H-003
status: Untested in Mnemos
serves: Primary research question
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-003 · Semantic plasticity can produce durable behavioral adaptation.

> **Statement.** `[HYP]` Semantic plasticity can produce durable behavioral adaptation.

**Status:** Untested in Mnemos · **Serves:** Primary research question

## Supporting evidence

None recorded yet.

## Contradicting evidence

None recorded yet.

## Proposed mechanism

`[SPC]` Plasticity here means change in what a memory *means* to the system (its links, its strength, its revised wording, its answer to "is this still true?"), not only whether it is present. If a correction or a revision reaches both the note and the memory, and changes which memories surface for later prompts, behaviour shifts and stays shifted. Mnemos's corrections, softening (`mnemos/consolidation/softening.py`) and decay are candidates; G-02 will say what each actually changes.

## Competing explanations

- Adaptation is shallow: behaviour changes only while the revised memory is in context, and reverts when it is not retrieved.
- "Durable" is an artefact of standing memories, which never fade, rather than of plasticity.
- Revisions drift: repeated rewording loses information (a known risk for summarize-and-rewrite memories).

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted if, after a scripted correction episode, the adapted behaviour is not observed in a later session on prompts that do not mention the correction, at a rate above control, or if it decays to baseline within a preregistered number of sessions.

## Experiments

Not yet designed. Candidate: an E-002 correction-persistence study.

## Open questions

- *(add questions here)*

## History

- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, competing explanations and falsification draft written by Claude Code at filing; all of it is `[SPC]` or draft until challenged and revised.
