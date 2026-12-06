---
id: H-001
status: Related empirical evidence
serves: Primary research question
proposed_by: Astra (ChatGPT), founding plan, 2026-12-06
filed_by: Claude Code (claude-opus-5-5), 2026-12-06
blind: no
---

# H-001 · Frozen-model systems can acquire cumulative competence through external cognitive structures.

> **Statement.** `[HYP]` Frozen-model systems can acquire cumulative competence through external cognitive structures.

**Status:** Related empirical evidence · **Serves:** Primary research question

## Supporting evidence

- `[EVD]` *Learning on the Job* (L-002, arXiv:2607.22157, July 2026) reports that deployment feedback stored as plain-language rules in an external memory roughly doubled task success on τ-bench banking over a retrieval baseline, with weights frozen. **Status of this entry:** the paper exists and its abstract says this (fetched 2026-12-06); the paper has not been read or assessed. Moves to supporting evidence once someone has.
- `[EVD]` *When Continual Learning Moves to Memory* (L-003, arXiv:2604.27003) reports that abstract procedural memories transfer more reliably than detailed trajectories. Same status: abstract only.

## Contradicting evidence

- `[EVD]` L-003's abstract also reports that the stability–plasticity tradeoff reappears at retrieval: limited context makes old and new experience compete, and finer-grained memory can cause severe forgetting. This bounds "cumulative". Abstract only.

## Proposed mechanism

`[SPC]` Competence accumulates when experience is stored in a form the model can *act on* (rules, procedures, relations) rather than only recall, and when what is stored is selected by outcome. In Mnemos terms the candidates are the note-and-memory pair a capture writes, the question asked of a fading memory ("what did this teach?"), and promotion of notes recalled across sessions. G-02 will say which of these actually change what the agent does next.

## Competing explanations

- **Mnemos-specific competitor:** the gain comes from the *content* the agent wrote, and any store with the same text would do as well (tested by E-001's Baseline and Ablation A).
- The gain is context priming within a session, not accumulation across sessions.
- The gain plateaus quickly: memory fills context, and more experience stops helping or starts hurting.

## Falsification criteria

`[HYP]` Draft, to be fixed in a protocol before any data is collected.

Refuted for Mnemos if, on a task family whose rules are absent from pretraining (`datasets/`), an agent with a frozen model and a Mnemos store shows **no monotone improvement** across ≥ 5 sessions of experience over the no-memory control, with the effect size and run count fixed in E-001's protocol before data collection.

## Experiments

E-001 (Control vs Mnemos arms)

## Open questions

- *(add questions here)*

## History

- 2026-12-06 · Proposed in the founding plan ([journal](../journal/2026-12-06-founding-plan-astra.md)). Mechanism, competing explanations and falsification draft written by Claude Code at filing; all of it is `[SPC]` or draft until challenged and revised.
