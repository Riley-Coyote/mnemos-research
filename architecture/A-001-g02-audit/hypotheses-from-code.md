---
id: A-001
part: testable hypotheses derived from the implementation
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Testable hypotheses derived from the implementation

Each comes from something found in the code or a probe, not from the H-001…H-008 registry. I had seen the registry (`blind: no`), so independence is partial. They are numbered **AH-#** here; if accepted, each takes the next free `H-###` in `hypotheses/`. Each names the observation it grew from, its falsifier, and the experiment that tests it.

| id | hypothesis `[HYP]` | grew from | falsified if | test |
| --- | --- | --- | --- | --- |
| AH-1 | At defaults, a Mnemos graph's contribution to what recall returns is small and mostly redundant with content similarity. | L21 (5–27 linked rows); exposure-formed edges | links reached through resonance carry facts that word and meaning seeds alone miss, at a rate above the preregistered margin | X-6, X-7 |
| AH-2 | Edges between *dissimilar* memories, and `distilled_into` edges, carry most of the graph's non-redundant information. | probe 3; `softening._teach` | an arm keeping only those edges does no better than random edges of the same count | X-6 arms D, E |
| AH-3 | Reinforcing on use (from `memory_trace`) instead of exposure improves task success over 20 sessions on novel rule combinations. | F1; `memory_trace` unread | use ≤ exposure at session 20 | X-1 |
| AH-4 | With monotone edges, link-weight variance falls as a store ages; with two-sided edges it doesn't. | F3 | variance doesn't fall under monotone edges over 60 lived days | X-2 |
| AH-5 | Interference after a rule reversal lasts longer with monotone edges than with two-sided edges. | F3, F4 | no difference in sessions-to-recovery | X-2 |
| AH-6 | Ranking lessons above their episodes improves transfer to differently worded situations without hurting fact recall. | F7; lessons already seeds | lessons-first ≤ today on transfer, or worse on facts | X-3 |
| AH-7 | A different model line performs worse than the resident's next version on the same store, and the gap closes when the wake is forced to present the resident's beliefs and impacts as its own. | probe 5; `_beliefs_for`, `reader_voice` | no gap, or the gap persists with voice forced | X-4, X-9 |
| AH-8 | Retiring `strength` changes no measured behaviour. | probe 2; [inventory.md](inventory.md) | any metric moves beyond noise when it's frozen | trivial ablation in X-6's harness |
| AH-9 | Quiet hours raise the formation rate of lessons and beliefs; transfer rises with them only if lessons are also ranked first. | F6; `life.py` dream material | formation doesn't rise, or transfer rises without C3 | X-8 × X-3 |
| AH-10 | Exposure-driven co-activation entrenches accidental early associations. | probe 3; F2 | ride-along rate is flat over 30 sessions | X-5 |

**Competing explanations to carry into every test:** the gain is retrieval, not learning (more of the right text in context); the gain is prompt position or voice, not content; the gain is the frontier model's own reasoning over whatever text arrives. A test that can't separate these should say which it can't.
