---
title: "E-001: compute estimate and reproducibility requirements"
id: G-03A / COMPUTE-AND-REPRO
author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see README.md)
status: draft
---

# E-001 · compute and reproducibility

## 1. Compute estimate

`[OBS]` Output of `python reference/compute_estimate.py` at this commit
(40 worlds × 2 orders, 20% replicated calls, per-call sizes assumed:
system 350, task 150, memory 1,500, output 250 tokens):

| Part | Calls | Input Mtok | Output Mtok |
| --- | --- | --- | --- |
| E-001A, 13 conditions + C0-SC | 224,640 | 367.7 | 56.2 |
| E-001B, 9 variants | 86,400 | 188.2 | 21.6 |
| Build (records, practice, feedback, procedural) | 4,880 | 9.0 | 1.4 |
| **Total, one evaluator model** | **315,920** | **564.8** | **79.2** |

At **illustrative** rates of $1/$5 per million input/output tokens the total
is about $960; at $5/$25, about $4,800. `[SPC]` These rates are placeholders,
not quotes: check current pricing on the day and rerun the script. Prompt
caching of the shared system prefix lowers input cost; batch APIs, where
available, lower it further.

Portability (second evaluator on 6 conditions, E-001A only) adds about 35% of
the E-001A line. The pilot is 3,360 calls (≈ 1% of the main run).

Local compute is small: generation, simulation, scoring and graph ablations
run in seconds per world (`[OBS]` the selftest builds and scores 12 worlds in
0.3 s); embeddings for ~200 records per snapshot × 80 snapshots are
negligible.

### Where to cut if the budget is tight

In this order, each cut stated in the preregistration:

1. Drop the 20% replicates (−14% of calls), estimating sampling noise on the pilot.
2. Drop C0-SC to k = 3 (−6%).
3. Run E-001B on *far* and *plan* only (−11%).
4. Drop C1 and C8a (−7%).
5. Fewer worlds: 32 keeps power ≈ 0.82 at 8 pp (ANALYSIS-PLAN §4).

Never cut C0, C4, C5, C6, C2, B2, B3 or the gate conditions C9 and C10.

## 2. Reproducibility requirements

These extend `AGENTS.md` §4.

### 2.1 Pinned

- This repository's commit SHA; the system-under-test's commit SHA or
  release; the generator version string (`greenhouse-ref-0.1` in the
  reference) and its golden digests.
- Model identifiers exactly as sent, with every decoding parameter
  (temperature, top-p, max tokens, seed if supported, reasoning or thinking
  settings), and the API date.
- Embedding model id and version; reference tokenizer id and version.
- Python version and a lock file for the harness.

### 2.2 Recorded per run (`results/E-001/<run-id>/`)

| File | Content |
| --- | --- |
| `manifest.json` | everything in §2.1, the preregistration commit, the revealed test salt, run start and end times |
| `worlds/<seed>.json` | schema, surface, schema hash |
| `streams/<seed>-<order>.jsonl` | acquisition, practice, and any corruption or drift |
| `snapshots/<seed>-<order>/` | the system's store as exported, its SHA-256, and the graph export (nodes, edges, weights, labels, provenance) |
| `ablations/<seed>-<order>/<cond>.json` | the transformed graph and the seed used |
| `calls.jsonl` | one line per model call: condition, item id, full prompt, raw response, parsed answer, tokens in/out, latency, retries |
| `scores.jsonl` | one line per item × condition: every metric |
| `checks.json` | leakage checks, gate results, retrieval overlap, realized budgets |
| `analysis/` | the analysis notebook or script output, unedited |

Large files go to an archive referenced by checksum (`AGENTS.md` §4).

### 2.3 Determinism

- The generator, ablations, retrieval fill, scoring and analysis are
  deterministic given seeds: a second run from the manifest must reproduce
  `worlds/`, `streams/`, `ablations/` and `scores.jsonl` byte for byte from
  the same `calls.jsonl`.
- Model calls are not assumed deterministic. Replicates (§ANALYSIS-PLAN 5)
  measure how far they are not.
- Rescoring from `calls.jsonl` alone must reproduce every reported number.
  This is an acceptance test of the harness (CODEX-BRIEF §6).

### 2.4 Independence

The person or agent who runs the test split must not change any frozen file
afterwards. Deviations go in `PROTOCOL.md` under `## Deviations` with date
and reason.
