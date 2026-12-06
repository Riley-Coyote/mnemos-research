---
id: A-001
part: architectural map
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Architectural map

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`, with file and symbol; `[OBS] (run)` was also run against a throwaway store (probes in [audit.md §6](audit.md#6-verified-in-this-audit-probes)); `[EVD]` is an existing measured result.

![Mnemos learning schematic](../../assets/A-001-learning-map.svg)

*Pink dashed arrows are proposals (C1–C3), not code. Hatched items are computed but have no effect on what the agent sees.*

## 3. Architectural map

The illustrated version is [`learning-map.html`](learning-map.html). Text version:

```
                        ┌──────────────── the agent (any model) ────────────────┐
                        │  reads the wake · is cued · recalls · captures ·      │
                        │  answers questions · corrects · marks standing        │
                        └───▲──────────▲───────────▲──────────────┬─────────────┘
         SessionStart hook  │   cue    │   recall  │   capture / reflect / correct
      (context_packet.py)   │ (cue.py) │(reactive) │              │
                            │          │           │              ▼
  ┌─────────────── WAKE ────┴──┐  ┌────┴───────────┴───┐   ┌──────────────── WRITE ───────────────┐
  │ beliefs · handoff · newest │  │ seeds: words(bm25) │   │ capture_pair: note + engram, 1 txn   │
  │ impacts · returning ideas ·│  │  + lessons' words  │   │ encode: tags, confidence, structural │
  │ standing · 1 question      │  │  + meaning (cos)   │   │   novelty→strength/stability         │
  │ (recency + agent marks;    │  │  RRF fuse 0.3/0.5  │   │ links at encoding: co_activated by   │
  │  no graph, no strength)    │  │ spread 2 hops, top │   │   shared distinctive words           │
  └────────────────────────────┘  │  5 links by weight │   └──────────────────┬───────────────────┘
                                  │ cue: gate ≤3 lines,│                      │
                                  │  NEVER reinforces  │                      ▼
                                  └─────────┬──────────┘     ┌──────── STORE (one SQLite / agent) ────────┐
                                            │ shown →        │ engrams (strength·stability·accessibility· │
                                            ▼                │   state·impact·author) · connections       │
                                 ┌── RECONSOLIDATE ──┐       │ (src,tgt,relation,strength) · notes ·      │
                                 │ once/session/mem  │──────▶│ beliefs · reflection_queue · memory_trace  │
                                 │ +str +stab acc≥.8 │       │ · lived_days · embeddings (rebuildable)    │
                                 │ first 15 co-linked│       └──────────────────────▲─────────────────────┘
                                 └───────────────────┘                              │
              ┌──────────────────────── UPKEEP (every 4h, 03:00; after captures) ───┴─────────┐
              │ 1 discovery: underconnected → co_activated by meaning ≥0.7 / word overlap ≥.3 │
              │ 2 decay: accessibility·strength fade on lived clock; stability & degree resist│
              │   → dormant <.05 → archived <.01 ; standing never fades                       │
              │ 3 identity: topology profile (persistent concerns, lessons count)             │
              │ 4 softening: fading memory → ask "what did it teach?" → lesson (distilled_into)│
              │ then: promotion (rare) · impact/lesson/still-true/belief/returning-idea asks  │
              │ (questions only; the AGENT answers via mnemos_reflect)                        │
              └───────────────────────────────────────────────────────────────────────────────┘
   QUIET HOURS (opt-in, Claude Code only, walled in): the agent thinks over its memory in its own session.
   SHARED GRAPH (opt-in): ~/.mnemos/shared-memory.db, ≤3 rows appended to recall, author-only edits.
```

**Loops that close** (state → future cognition) `[INF]`:

- L-A *exposure loop*: shown → reinforced → stays active → stays seedable/relaying → shown again.
- L-B *association loop*: co-shown → linked → spreads to each other → co-shown again. Self-reinforcing, with no depression term ([audit.md](audit.md), Q7).
- L-C *abstraction loop*: fades → agent writes lesson → lesson is a durable seed for future cues and recalls.
- L-D *conviction loop*: recurring impacts → agent holds belief → belief opens every wake → frames what the agent notices and writes next. The only loop that reaches the *prompt prefix* every session.

**Loops that are open** (computed, not read back): strength; encoding surprise (beyond its stability share); identity topology profile (written to `agent_identity.self_summary`; read only by the OpenClaw export, not by the wake); emotional bias; belief→retrieval; outcome→anything.
