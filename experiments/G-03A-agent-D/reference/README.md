---
author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see ../README.md)
---

# Reference code for G-03A

Small, standard-library code that makes the specification checkable. It is
**not** the E-001 harness; [`../CODEX-BRIEF.md`](../CODEX-BRIEF.md) says how
that gets built, and the harness must reproduce this code's golden outputs.

| File | What it does |
| --- | --- |
| `greenhouse.py` | world generator, isomorphs, simulator, BFS planner, atom bookkeeping, item generator, scorer, renderer, S-TAB learners; `--selftest`, `--example <seed>` |
| `sample_efficiency.py` | S-TAB-kind accuracy by number of acquisition episodes |
| `power_sim.py` | power by simulation for the primary contrasts (numpy) |
| `compute_estimate.py` | calls and tokens for E-001; edit the parameters and rerun |
| `make_figures.py` | draws `../assets/*.svg` |

`[OBS]` Selftest output at this commit (Python 3.13.18):

```
determinism              ok
isomorph equivalence     ok
isomorph shares no names ok   (200 worlds, collisions: 0)
items unique per world   ok   (duplicates: 0)

exact-match accuracy on Predict items, 12 dev worlds
split            n  identity  S-TAB-inst  S-TAB-kind
rep            480      0.00        1.00        1.00
near           480      0.00        1.00        1.00
far            480      0.00        0.23        0.95
unsupported     96      0.00        0.20        0.34
plan items: n=240, mean optimal length 2.60

golden digest dev-0      868b61367c5e7207   (greenhouse-ref-0.1)
```
