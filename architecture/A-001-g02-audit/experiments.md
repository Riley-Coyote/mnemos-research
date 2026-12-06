---
id: A-001
part: proposed experiments and falsification criteria
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Proposed experiments and falsification criteria

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`, with file and symbol; `[OBS] (run)` was also run against a throwaway store (probes in [audit.md §6](audit.md#6-verified-in-this-audit-probes)); `[EVD]` is an existing measured result.

## 9. Proposed experiments and falsification criteria

All on copies or synthetic stores, in the lab's style (sealed questions, blind judge, preregistered arms). Model ids, seeds, code SHAs and graph snapshots recorded per [AGENTS.md §4](../../AGENTS.md).

**X-6 · Structural contribution, done on Mnemos's own terms** (refines Astra's E-001)
- Arms on one end-of-month store: intact; edges removed (Ablation A); degree-preserving rewire (B); uniform weights (C); **plus** D: only `distilled_into` edges kept; E: only `co_activated` edges between low-similarity pairs kept.
- Measure: facts right, *new situation with an old lesson*, and **rows-through-links** (already instrumented in `score_breakdown.retrieval_path == "resonance"`).
- **Falsifies H-002 for current Mnemos** if intact ≤ A within noise on all three. L21 already predicts this at the default (5–27 linked rows / 165 searches). If so, the right conclusion is "the graph is decorative at present", not "structure can't matter".
- **Supports a narrower H-002** if D or E ≥ intact > A: the non-redundant edges carry the effect.

**X-7 · How redundant is the graph?** (no agent needed; an analysis)
- For every edge, compute content similarity of its endpoints (MiniLM cosine and distinctive-word overlap). Histogram by `formed_by`.
- Prediction `[HYP]`: retrieval-formed `co_activated` edges are mostly high-similarity (redundant); `distilled_into` are not. Falsified if retrieval edges are as dissimilar as lesson edges.

**X-1 · Exposure vs use (C1)**
- Synthetic environment (Astra's G-03): invented rules (e.g. the Vell dialect) with tasks that need *combinations* of rules. Three agents, identical start: exposure-reinforcement (today), use-reinforcement (C1), frozen (no reinforcement).
- Measure task success at sessions 5/10/20 on held-out combinations.
- **Falsifies C1's value** if use ≤ exposure at session 20. **Falsifies "any plasticity helps"** if exposure ≤ frozen.

**X-2 · Edge depression (C2)**
- Run 60 simulated lived days with a **rule change at day 30** (an invented rule reversed). Arms: monotone edges vs two-sided.
- Measure: how many sessions until the old rule's memories stop surfacing on new-rule cues (interference), and weight variance over time.
- **Falsifies C2** if interference is no lower and variance no higher.

**X-3 · Abstraction transfer (C3)** (targets the L15 gap where files beat Mnemos 8–0 on lesson transfer)
- Lessons written from episodes in domain X; test cues in domain Y sharing the *structure* but not the words.
- Arms: today; C3; memory-files baseline (L15's).
- **Falsifies H-005 for this mechanism** if C3 ≤ files.

**X-4 · Model transfer with voice controlled** (H-004)
- Same end store, three readers: resident line, other line with guest voice (default), other line with the voice forced to resident.
- **Separates** "structure doesn't transfer" from "framing as someone else's notes suppresses use". The wake-check harness (`scripts/wake_check.py`) already measures the voice side; reuse it.

**X-5 · Entrenchment** (risk test for L-A/L-B)
- Seed a store with one accidental early co-activation (as in probe 3), run 30 sessions of unrelated cues, and count how often the accidental neighbour rides along.
- **Confirms the risk** if ride-along rate grows with sessions under monotone edges and stays flat under C2.

**X-8 · Do quiet hours speed up abstraction?** (added after the Agent A scope review; see [identity-and-continuity.md](identity-and-continuity.md))
- Same synthetic 30-day run, hours off vs. the dream hour on (Claude Code, walled in, `life.py`).
- Measure lessons and beliefs formed per lived day, and X-3's lesson-transfer score at day 30.
- **Falsified** if the formation rate or transfer score don't rise with the hours on. A rise in formation without a rise in transfer means more text, not more learning.

**X-9 · Same line vs. other line** (the migration setting that already runs; see [migration.md](migration.md))
- One store grown by `claude-opus-5-5`, then read by Opus (same line, new version) and by Sonnet (other line), on X-1's tasks.
- **Separates** inherited beliefs and impacts (same line gets them in the wake) from content alone (other line gets recall only). If both lines score the same, the wake's developmental sections aren't what carries competence.

*Naming:* the proposals here are X-numbered so they don't take E-### numbers before a protocol exists. X-6 and X-7 were first written as "E-001a/b", renamed to avoid the directive's E-001A/E-001B.
