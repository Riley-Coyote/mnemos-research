---
id: A-001
part: candidate minimal learning mechanisms
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Candidate minimal learning mechanisms

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`, with file and symbol; `[OBS] (run)` was also run against a throwaway store (probes in [audit.md §6](audit.md#6-verified-in-this-audit-probes)); `[EVD]` is an existing measured result.

## 8. Candidate minimal learning mechanisms

Each is a **coupling of existing parts**. Ordered by how much new *information* it lets into the system, not by size. None is proposed for production yet; each first belongs in `sandbox/` or a lab harness, per the Charter's isolation rule.

### C1 · Use-dependent reinforcement (exposure → use)
- **Couples:** `memory_trace` (and the cue's `SeenFile`) → `reconsolidate`.
- **Rule `[HYP]`:** a memory is *used* in a session when, after it was read, the same session (a) recalls it by id, (b) writes a capture/handoff/correction whose text or `written_ids` cites it, or (c) answers a question about it. Used ⇒ full reinforcement + co-link with other used memories. Shown-only ⇒ accessibility floor only, no strength/stability/edge change.
- **Why minimal:** no schema change; one function reading a table that already exists.
- **Risk:** citation is gameable by the agent's habits; "used" may proxy "liked". Measure against an outcome judge in the lab, never on live stores first.

### C2 · Two-sided edge plasticity
- **Couples:** `decay.py` (already loads connections) → `connections.strength`.
- **Rule `[HYP]`:** `co_activated` strength decays on the lived clock with the same `e^(−k·h)` form, slower than accessibility. Renewal via C1 or plain co-return. Prune below ~0.1. Typed and `distilled_into` edges exempt.
- **Why minimal:** one loop over data the pass already holds.
- **Predicts:** weight variance stays high as the store ages; Ablation C stops being equivalent to "intact".

### C3 · Lesson precedence
- **Couples:** `distilled_into` edges → ranking in `retrieve`.
- **Rule `[HYP]`:** when a lesson and its children are both in the result set, the lesson takes the best child's score and the children drop by one rank. Or simpler: a lesson inherits activation from children *before* the cut.
- **Why minimal:** a post-processing step over results already computed.
- **Predicts:** improvement on *novel situation with an old lesson* (L06/L15 categories) without loss on fact recall.

### C0 · Simplify first
- `[INF]` Retire `strength` from the default model, or make it the single node number recall reads (e.g. as a tiebreaker or a small multiplicative prior). Retire or surface the identity profile. Pass `session_id` into encoding (or delete the temporal rule). Each removes a variable that looks like learning and isn't.

### Not recommended yet
- `[SPC]` Meta-plasticity (v5). Without C1 there is no error signal to adapt rates against.
- `[SPC]` Reintroducing model-typed relations by default. Retired for authorship reasons, and L21 suggests edge *type* isn't the bottleneck at current graph influence.
