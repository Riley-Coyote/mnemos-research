---
author: Claude Code (agent B, track G-04A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: yes
---

# G-04A · Agent B

Independent (blind) analysis of the minimal plasticity mathematics for a
persistent semantic graph coupled to a frozen model.

- [`REPORT.md`](REPORT.md) — the findings, tagged by claim type, and the brief verbatim.
- `sim/` — the synthetic world, every learner, and the run scripts (numpy, networkx, matplotlib).
- `results/` — raw JSON and the printed summaries of every run; `results/snapshots/` holds each E1 run's initial graph and every learner's final state (`.npz`, checksums in `SHA256SUMS`).
- `figures/` — the plots, rendered from `results/` by `sim/plots.py`.

Placement note: the brief asked for `algorithms/G-04A-agent-B/`, so the
experiments, results and figures live here together rather than under
`experiments/` and `results/`. The runs were exploratory (no preregistered
`PROTOCOL.md`); treat them as pilot evidence that a preregistered experiment
should confirm.
