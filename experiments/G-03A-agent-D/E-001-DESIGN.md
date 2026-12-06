---
title: "E-001: conditions, baselines and confound controls"
id: G-03A / E-001-DESIGN
author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see README.md, "What I was told and what I read")
status: draft design, not preregistered
---

# E-001 · design

**Question.** Does a learned memory graph make a frozen model better at
problems it has not seen, and if so, does the advantage come from *which*
records the graph brings back (E-001A) or from the relational information
itself, when the records are held fixed (E-001B)?

E-001 is a **fixed-experience** experiment: memory is built once per world,
frozen, and then read by every condition. Interactive experiments, where the
memory changes while it is being evaluated, are a different design (§6) and
belong to E-002.

![E-001 pipeline](assets/e001-pipeline.svg)

---

## 1. The build: one snapshot per world and order

For each test world `w` and acquisition order `o ∈ {0, 1}`:

1. **Acquisition.** The system under test ingests the stream of SPEC §4.1
   through its normal write path, driven by builder model `M_b`. Per episode,
   `M_b` sees the rendered episode plus whatever the system recalls for it,
   and writes records in its own words. Then 20 practice items with feedback
   (SPEC §4.2) let outcome-driven mechanisms act, if the system has any.
2. **Provenance.** The adapter tags every record with the episode or practice
   item it was written from. The system never sees the schema; the harness
   uses provenance only to build oracle conditions and to compute coverage.
3. **Snapshot.** The harness exports `S(w,o) = (R, G)`: records `R` (id,
   text, created-at, provenance) and graph `G` (directed or undirected edges
   with weight and, if the system has them, relation labels). It also keeps
   the raw history `H` and computes a checksum of all three.
4. **Procedural memory.** In a separate call, `M_b` reads `H` (and the
   practice feedback) and writes "how this world works" in at most `2B`
   tokens. This is the source of condition C3. Its compute is logged as build
   compute.

`[INF]` Every condition from C2 to C9 below reads the *same* records `R`.
Differences between them can therefore only come from selection (E-001A) or
from relational information (E-001B), never from what was written.

`[DEC-proposed]` One snapshot per (world, order). Ablations are derived from
the snapshot deterministically with seeds `ablate|<world>|<order>|<cond>`.

---

## 2. Conditions and baselines

### 2.1 E-001A · retrieval-mediated

The graph decides *which* records enter the prompt. The prompt shows
**records only**, rendered identically in every condition and sorted by
creation time, so the condition can change membership and nothing else.

| ID | Condition | How it is built from the snapshot | Separates |
| --- | --- | --- | --- |
| C0 | No memory | empty memory block | anything vs nothing |
| C0-SC | No memory, compute-matched | C0 sampled `k` times at T>0, majority vote; `k` chosen so total tokens ≈ C4's | memory vs more inference compute |
| C1 | Raw history | BM25 over rendered episodes of `H`, whole episodes until the budget, last cut at a line | the agent's own words vs the transcript |
| C2 | Vector retrieval | top records of `R` by cosine similarity to the task text, same embedding model as everywhere else | graph vs a standard store |
| C3 | Natural-language procedural memory | the procedural document, cut to budget at a sentence | structure vs a written-out rulebook |
| C4 | **Intact learned graph** | the system's own recall over `S` | — |
| C5 | Flattened graph | `S` with every edge removed; same recall | edges vs none |
| C6 | Degree-preserving rewired | Maslov–Sneppen double-edge swaps, 10 × \|E\| attempts, within relation label, preserving in- and out-degree, no self-loops or duplicates; weights travel with edge slots | which edges vs how many |
| C7 | Standardized weights | every weight set to the snapshot's mean weight | weights vs existence |
| C8a | Relations unlabeled | every label replaced by one generic label | label presence |
| C8b | Relations permuted | labels shuffled among edges, multiset preserved | label correctness |
| C9 | Oracle retrieval | greedy set cover of the item's needed atoms by records' provenance atoms, then fill by C2 | ceiling of selection |
| C10 | Rule-text oracle | the true rules written out by a template | ceiling of the model's use of rules |
| C11 | Mismatched memory | C4 run on the snapshot of a different, unrelated test world | having memory-shaped text in context |

Notes on construction:

- `[DEC-proposed]` **Retrieval implementation.** C4–C8 use the system's own
  recall function on the transformed snapshot (*native*). As a
  system-independent check, they are also run with a *reference graph
  retriever* (seed by C2's top 3, spread activation two hops with edge weight
  × 0.5 per hop, score = 0.5·similarity + 0.5·activation). Native is primary.
- **Non-distinct conditions.** Before any model call, the harness compares
  each ablation's retrieved sets with C4's. If they are identical on every
  item, the ablation is reported as *retrieval-blind to that property* (for
  example, a recall that ignores labels makes C8a ≡ C4) and is not run. This
  is a result in itself and saves its compute. Per-item Jaccard overlap with
  C4 is always reported.
- `[OBS]` Not yet known: whether the system under test has relation labels or
  directed edges at all. Conditions that do not apply are marked N/A, never
  approximated. `[Open question]`
- **Rewiring sanity.** A rewired graph must differ from the original in at
  least 90% of edges, else report and draw again with the next seed.

![The graph ablations, drawn on one small graph](assets/e001-ablations.svg)

### 2.2 E-001B · direct structural

Same records, same order, same budget; only the relational information that
accompanies them changes.

**Selection.** Fixed per item, independent of the graph: C2's selection
(*primary*) and C9's selection (*secondary*, "the right records are
present"). The records block is byte-identical across E-001B conditions.

**Relations block.** Rendered after the records, one line per edge of the
snapshot's induced subgraph on the selected records, sorted by source id then
target id:

```
Links between the notes above:
[n03] -> [n11]  weight 0.62  label <label>
```

| ID | Variant | Block |
| --- | --- | --- |
| B0 | Absent | no block (tokens not matched) |
| B1 | Absent, padded | one line per node, `[n03] (no link information)`; realized tokens reported |
| B2 | **Accurate** | the learned edges, weights and labels |
| B3 | Perturbed: shuffled targets | each edge keeps its source; targets reassigned among the selected nodes, no self-loops or duplicates; edge count and out-degree exact, so tokens match to ±1% |
| B3g | Perturbed: rewired graph | C6's rewired snapshot, induced on the same selection (edge count may differ) |
| B4 | Standardized weights | as B2, weights = snapshot mean |
| B5 | Unlabeled | as B2, one generic label |
| B6 | Permuted labels | as B2, labels shuffled within the block |
| B7 | Oracle relations | edges between records whose provenance shares a rule atom, labelled only with the atom *type* (`same gate`, `same coupling`, `same operator on same kind`), never its content |

`[DEC-proposed]` The E-001B primary analysis uses items whose induced
subgraph has at least one edge; items with none are identical across
variants and are reported separately. The share of such items is itself a
result about how connected retrieval is.

**Manipulation check.** On 10% of items, a separate call shows the same
memory block and asks "Which notes are linked to [nX]?". It verifies that the
model reads the block. Not part of any primary analysis.

---

## 3. Splits used

| Split | E-001A | E-001B |
| --- | --- | --- |
| rep (20 / world / order) | all conditions | — |
| near (40) | all | all |
| far (40) | all (**primary**) | all (**primary**, pooled with near) |
| plan (20) | all | all |
| xfer: isomorph with 2 of its episodes in the prompt (20) | C0, C2, C4, C5, C6, C9, C11 | — |
| neg: lure with 2 of its episodes in the prompt (20) | same | — |

In xfer and neg, the two target-world episodes sit outside the memory block
and are identical across conditions.

---

## 4. Confounds and how each is controlled

| Confound | Control |
| --- | --- |
| Retrieval token budget | One budget `B` (proposed 1,500) counted with one pinned reference tokenizer; whole records added in rank order until the next would exceed `B`; realized tokens logged per item; gate: mean realized tokens within ±5% across E-001A memory conditions, else rebalance on validation |
| Total inference compute | Every condition uses exactly one evaluator call per item; C0-SC matches C4's total tokens with extra samples; all results also reported per million tokens |
| Extra model calls | No query rewriting, reranking or tool use at evaluation; build-time calls (records, procedural memory, practice) counted per condition as build compute |
| Sampling variability | Greedy or temperature 0 where the API allows; seed recorded; 20% of items run twice to estimate within-item noise |
| Prompts | One template, frozen in the preregistration; the memory block is the only part that varies; 3 paraphrases tested on validation only |
| Tool access | None at evaluation |
| Context length | Total prompt length logged; conditions differ only by the memory block, itself budget-matched |
| Prior exposure | Nonsense surface; C0 and the unsupported split must sit at floor (gate G4) |
| Memory content | C2–C9 read identical records; C1 and C3 differ on purpose and are labelled as different content |
| Evaluation leakage | Automated checks of SPEC §6.3 before each condition; test seeds from a salt committed in advance |
| Order effects | Two acquisition orders per world; records rendered by creation time in every condition; order as a factor in the model |
| Embedding model differences | One pinned embedding model for C2, C4–C9 seeding and any similarity the system uses; a second embedding model as a validation-only sensitivity check |
| Graph size and density | Nodes, edges, density, degree and weight distributions reported per snapshot; C6–C8 preserve edge count by construction; density as a covariate in exploratory analysis |
| Information introduced during construction | Builder never sees the schema; oracle conditions are the only ones that touch it and are labelled ceilings; any text the system adds to edges counts as memory content and is token-counted |

---

## 5. Cross-model portability (secondary)

The snapshot built with `M_b = M_A` is read by evaluator `M_A` (primary) and
by `M_B`, preferably an open-weights model from a different family, on C0,
C2, C4, C5, C6 and C9.

```
portability(A → B) = (score_B[C4] − score_B[C0]) / (score_A[C4] − score_A[C0])
```

with a world-cluster bootstrap interval. A value near 1 says the structure
helps a foreign reader as much as its author; near 0, that it only helps the
model that wrote it. `[Open question]` A full design also builds with `M_B`
(a 2 × 2 of builder × reader); E-001 leaves that out for cost.

---

## 6. Fixed-experience versus interactive experiments

| | Fixed experience (E-001) | Interactive (E-002, specified only) |
| --- | --- | --- |
| Memory during eval | frozen | updated after every block |
| Unit compared | one shared snapshot, many read conditions | independent runs per condition |
| Where ablations apply | to the snapshot, once | at read time on every retrieval (*read-path ablation*) or to every write (*write-path ablation*), which are different questions and are never mixed |
| Variance | items within snapshot | whole trajectories; needs more worlds, fewer items |
| Metrics | accuracy by split | learning curves, area under curve, episodes to criterion, recovery after drift, backward transfer |
| Compute accounting | build + one call per item | cumulative tokens to criterion |
| Order effects | counterbalanced | curriculum order is a manipulated factor |

`[INF]` A fixed-experience result cannot show faster learning, adaptation or
learning to learn, because nothing learns during evaluation. It can show
that a graph *already learned* holds something a frozen model uses beyond
its records. That is a precondition for the interactive claims, which is why
E-001 comes first.
