---
title: "Implementation brief: the Greenhouse harness for E-001"
id: G-03A / CODEX-BRIEF
author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see README.md)
audience: an engineering agent (e.g. Codex) building the harness
---

# Implementation brief · Greenhouse harness

You are building the harness that runs E-001. The science is specified in
[`SPEC.md`](SPEC.md), [`E-001-DESIGN.md`](E-001-DESIGN.md) and
[`ANALYSIS-PLAN.md`](ANALYSIS-PLAN.md); read them in that order. Where this
brief and those files disagree, they win; open an issue.

A working **reference** of the generator, simulator, scorer and symbolic
learners is in [`reference/greenhouse.py`](reference/greenhouse.py)
(standard library, about 570 lines). Rebuild it as a package; do not import it.

## 1. Rules

- Read `AGENTS.md` first. Sign files; tag claims; branch
  `codex/E-001-harness`; Riley merges.
- Never touch `mnemos-mcp` or any `~/.mnemos/` store. Run the system under
  test only against throwaway stores in a temporary directory.
- No secrets in the repository. API keys come from the environment.
- Determinism everywhere except model calls (COMPUTE-AND-REPRO §2.3).
- No test-split world may be generated until `PROTOCOL.md` is committed.

## 2. Layout

```
experiments/E-001/harness/
  pyproject.toml            # python >= 3.10, pinned lock file
  greenhouse/
    world.py                # schema, surface, isomorph, lure, drift      SPEC §2
    names.py                # name generator + wordlist/tokenizer filter   SPEC §2.6
    sim.py                  # step, run, BFS planner                       SPEC §2.2
    atoms.py                # rule atoms, coverage, split labelling       SPEC §3.4
    streams.py              # acquisition, practice, corruption, blocks   SPEC §4
    tasks.py                # predict and plan items                       SPEC §3
    render.py               # the one text renderer                        SPEC §2.4
    score.py                # parsing and metrics                          SPEC §5
    learners.py             # identity, S-TAB-instance, S-TAB-kind         SPEC §5.3
    seeds.py                # rng_for, partitions, salt commit/reveal      SPEC §6
  memory/
    adapter.py              # MemoryAdapter protocol (below)
    snapshot.py             # Snapshot = records + graph + provenance; export, checksum
    ablate.py               # flatten, rewire, standardize, unlabel, permute, shuffle-targets
    retrieve.py             # BM25 (C1), vector (C2), oracle cover (C9), reference graph retriever
    budget.py               # tokenizer, fill rule, realized-token log
    adapters/mnemos.py      # the system under test, via its public tool interface only
  run/
    build.py                # build snapshots per (world, order)
    evaluate.py             # E-001A and E-001B conditions
    gates.py                # G1-G7
    leakage.py              # SPEC §6.3
    models.py               # provider clients; logs every call verbatim
  analysis/
    primary.py              # paired world-level tests, bootstrap, TOST, Holm
    secondary.py            # BH blocks, portability, compute efficiency
    power.py                # port of reference/power_sim.py
  tests/
```

## 3. The memory adapter

```python
class MemoryAdapter(Protocol):
    def reset(self, workdir: Path) -> None: ...
    def ingest_episode(self, episode_id: str, text: str, model: ModelClient) -> None:
        """Show the episode to the builder model through the system's normal
        write path. The adapter tags every record written with episode_id."""
    def practice(self, item_id: str, prompt: str, feedback: str, model: ModelClient) -> None: ...
    def snapshot(self) -> Snapshot:
        """Records (id, text, created_at, provenance), edges (src, dst, weight,
        label|None, directed: bool). Read-only export."""
    def recall(self, snapshot: Snapshot, query: str) -> list[str]:
        """Ranked record ids from the system's own recall, run over the given
        (possibly ablated) snapshot. Must not write anything."""
```

If the system cannot recall over an injected snapshot, write the ablated
snapshot back into a fresh throwaway store and recall there. Document which.
If the system has no labels or no weights, the conditions that need them are
N/A, never approximated.

## 4. Command line

```
greenhouse generate --partition dev --n 4                # worlds, streams, items
greenhouse build    --partition dev --worlds 0-3 --orders 0
greenhouse eval     --exp E-001A --conds C0,C2,C4 --partition dev
greenhouse gates    --partition validation
greenhouse score    --run results/E-001/<run-id>         # rescore from calls.jsonl
greenhouse analyse  --run results/E-001/<run-id>
greenhouse estimate                                      # calls and tokens before spending
```

Every command that calls a model prints its estimated calls and tokens first
and requires `--yes` above a threshold set in config.

## 5. Order of work

1. `greenhouse/` and its tests, until the golden checks in §6 pass.
2. `memory/ablate.py`, `budget.py`, `retrieve.py` with synthetic snapshots.
3. A fake adapter (a deterministic toy graph memory) so the whole pipeline
   runs end to end with a **fake model** that answers with S-TAB-kind. Every
   number in that run is then checkable against the reference learners.
4. The real adapter. Pilot on dev (ANALYSIS-PLAN §8).
5. Analysis scripts, run on the fake-model output first.

## 6. Acceptance tests

| Test | Pass condition |
| --- | --- |
| Determinism | two generations of the same seeds are byte-identical |
| Golden parity | for `dev-0 … dev-11` with the reference parameters, the S-TAB table of SPEC §3.4 is reproduced exactly (or any difference is explained by a documented, decided change, with new goldens) |
| Isomorph | mapped trajectories identical over 12 worlds × 200 sequences; zero shared names over 200 worlds |
| Uniqueness | no duplicate item within a world |
| Split semantics | S-TAB-instance ≤ 0.30 and S-TAB-kind ≥ 0.90 on *far*, both 1.00 on *near* (dev-0…11) |
| Ablation invariants | rewired: in/out-degree sequences equal, ≥ 90% edges changed, no self-loops or duplicates; standardized: topology identical, one weight value; permuted: label multiset equal; shuffled targets: edge count and out-degrees equal |
| Budget | no memory block exceeds `B`; realized-token report produced |
| Leakage | a planted leak (an eval item pasted into a record) is caught |
| Rescoring | `score` from `calls.jsonl` reproduces `scores.jsonl` byte for byte |
| Fake-model run | end-to-end on 4 dev worlds; C10 = 1.00 with a rule-applying fake model; C0 = 0.00 on Predict with an identity fake model |
| Read path is read-only | store checksum unchanged after every `recall` |

## 7. Out of scope

- Interactive experiments (E-002). Leave `streams.py` able to emit blocks.
- Level-6 experiments (learning-mechanism transplant).
- Any change to the system under test.
- Choosing models. The preregistration names them.

## 8. Questions to raise rather than guess

- The system's graph: directed or not, labels or not, what a weight means.
- Whether its recall can be run over an injected snapshot.
- Whether it writes anything on read (if so, the adapter must snapshot and
  restore around every recall, and say so).
