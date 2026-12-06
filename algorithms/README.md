---
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no
source: index; written at filing
---

# Algorithms

A versioned registry of candidate algorithms and mechanisms. An algorithm does
not become a permanent part of any architecture because it is scientifically
interesting. Every additional mechanism must justify its existence, by
ablation (E-008).

| ID | Algorithm | Disposition | Hypotheses |
| --- | --- | --- | --- |
| [ALG-001](ALG-001-personalized-pagerank.md) | Personalized PageRank | Reference implementation | H-002, H-006 |
| [ALG-002](ALG-002-cosine-hybrid-retrieval.md) | Cosine similarity and hybrid retrieval | Mandatory baseline | H-001, H-002 |
| [ALG-003](ALG-003-reward-modulated-hebbian.md) | Reward-modulated Hebbian learning | Experimental | H-003, H-006, H-007 |
| [ALG-004](ALG-004-eligibility-traces.md) | Eligibility traces | Experimental | H-003 |
| [ALG-005](ALG-005-homeostatic-normalization.md) | Homeostatic normalization | Minimal candidate | H-006 |
| [ALG-006](ALG-006-growing-neural-gas.md) | Growing Neural Gas | Investigate growth principles | H-006 |
| [ALG-007](ALG-007-successor-representation.md) | Successor representation | Independent experiment | H-002, H-005 |
| [ALG-008](ALG-008-uniform-replay.md) | Uniform replay | Mandatory baseline | H-011 |
| [ALG-009](ALG-009-prioritized-replay.md) | Prioritized replay | Compare with uniform replay | H-003, H-011 |
| [ALG-010](ALG-010-minimum-description-length.md) | Minimum description length | Investigate | H-006, H-011 |
| [ALG-011](ALG-011-library-induction.md) | Library induction | Investigate | H-011 |
| [ALG-012](ALG-012-hopfield-dynamics.md) | Hopfield dynamics | Exploratory | H-008, H-010 |
| [ALG-013](ALG-013-graph-motif-discovery.md) | Graph motif discovery | Investigate | H-002, H-011 |
| [ALG-014](ALG-014-spectral-decomposition.md) | Spectral decomposition | Initially diagnostic | H-002, H-009 |
| [ALG-015](ALG-015-graph-neural-networks.md) | Graph neural networks | Deferred | — |
| [ALG-016](ALG-016-neural-cellular-automata.md) | Neural cellular automata | Conceptual precedent | H-006 |
| [ALG-017](ALG-017-nl-procedural-memory.md) | Natural-language procedural memory | Mandatory competing architecture | H-001, H-002, H-003, H-011 |

Two entries are **mandatory comparisons**, not candidates: ALG-002 (similarity
retrieval) and ALG-008 (uniform replay) are baselines, and ALG-017
(natural-language procedural memory) is the competing architecture every graph
mechanism must beat.

## Each entry documents

Mathematical formulation · scientific precedent · intended function ·
implementation complexity · computational complexity · dependencies · known
limitations · simpler alternatives · experimental evidence · ablation results ·
current disposition. Change a disposition with a decision record.

## Seed Kernel

The provisional Seed Kernel v0.1 (PPR activation, eligibility trace,
outcome-modulated weights, normalization, consolidation) is in the directive,
§7, Agent B. It combines ALG-001, -003, -004, -005 and -010/-011. Agent B's
independent analysis of it lands in `G-04A-agent-B/`.

## Folders

- `G-04A-agent-B/` · Agent B's report (mathematical foundations and the Seed Kernel). Written in isolation; see `STATE.md`.
