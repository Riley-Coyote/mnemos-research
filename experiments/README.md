# Experiments

Protocols, code and configurations. One folder per experiment: `E-###/`.

Each holds:

- `PROTOCOL.md` · **preregistered** before any data: hypotheses tested,
  conditions, task generator, metrics, sample size and seeds, analysis plan,
  stopping rules, what result would refute what. After the first run, changes
  go in a `## Deviations` section with dates and reasons, never as silent edits.
- `harness/` · the code that runs it, pinned to a `mnemos-mcp` version.
- `configs/` · one file per condition.

Results go to `results/E-###/`, not here. Reproducibility rules: `AGENTS.md` §4.

| ID | Name | Track | Hypotheses | Status |
| --- | --- | --- | --- | --- |
| [E-001](E-001/) | Structural Contribution to Cognitive Competence | G-03 | H-001, H-002, H-004 | Sketch; not preregistered |
