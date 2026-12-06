---
id: A-001
part: open questions and risks
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Open questions and risks

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`, with file and symbol; `[OBS] (run)` was also run against a throwaway store (probes in [audit.md §6](audit.md#6-verified-in-this-audit-probes)); `[EVD]` is an existing measured result.

## 11. Open questions and risks

**Open**
- Q-1 Does the graph's influence grow with store age, or stay at L21's level? (L21 was one store, one month.)
- Q-2 What is the right unit of "use"? Citation, recall-by-id, a judge's verdict, task success? Each biases C1 differently.
- Q-3 Should edge depression run on lived time or on *opportunities* (cues where both endpoints could have co-fired)?
- Q-4 Does meaning search (absent from my probes) change the redundancy picture in E-001b?
- Q-5 How much of the wake's value is ordering and voice versus content? (Wake-check reports, if any were saved, would help; none found per project memory.)
- Q-6 Is the stability ratchet (degree → stability → 1.0) intended? It makes shown-and-linked memories effectively permanent within a month at the Mac's cycle rate.

**Risks**
- **Contaminating a live mind.** Every coupling here changes what a real agent remembers. Keep it to sandboxes and lab copies until each failure mode is measured ([AGENTS.md §7](../../AGENTS.md)).
- **Maladaptive reinforcement under C1.** An agent that cites its own beliefs could reinforce them into a closed loop. Needs a ceiling and an independent judge in experiments.
- **Measuring with the same retriever we're training.** Use held-out cues and a blind judge, as the lab already does.
- **Old designs reading as current.** Several hypotheses (typed edges, mood, substrate) map onto retired code. Don't revive them without the maintainer's call (repo CLAUDE.md).
- **Authorship.** Mnemos's integrity rule (only the agent's words in memory) constrains learning designs. C1–C3 respect it. Anything that *writes* content (e.g. auto-abstraction) would not.
