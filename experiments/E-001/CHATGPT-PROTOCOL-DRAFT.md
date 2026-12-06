---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-06
blind: no
status: independent draft; NOT preregistered
---

# E-001 · Independent protocol proposal
## Structural contribution to cognitive competence

Tracks G-03 and G-04; H-002 primary, H-001 secondary. H-004 is reserved for a separately budgeted transfer extension. This is an alternative draft beside README.md, not the canonical PROTOCOL.md. It does not authorize collection of confirmatory data. Compare with the independent evaluation agent after its report is locked and after G-01/G-02.

## 1. Questions and causal contrasts

[HYP] E-001A: learned graph organization improves selection of useful experience compared with strong non-graph retrieval under matched input corpus, acquisition exposure and inference budgets.
[HYP] E-001B: relational information improves generalization when retrieved node text and order are held fixed.
[HYP] E-001C (secondary): a structured representation or graph computation adds value compared with an information-equivalent flat relation representation.

These are distinct. A graph contains information in its edges. A positive B result is not proof that topology helps independently of all stored information. A positive A result may establish useful retrieval, but not learning how to learn. C distinguishes computational/representational effects from mere presence of additional facts.

## 2. Small synthetic environment: relational circuits

Proposed first task family. All symbols are synthetic. A seeded generator creates a directed acyclic circuit with 8–16 nodes, bounded fan-in 1–2, and gates from a fixed published set (COPY, NOT, AND, XOR). Each gate type is consistently mapped to a fresh opaque token within a world. Inputs are Boolean. Training episodes expose selected local input/output cases and partial circuit observations, plus independently scored outcomes. Supply a deterministic interpreter as the evaluator, never as a solver tool for the model. Randomize surface node labels across worlds. Use opaque labels generated independently of graph structure; no answer encoded in IDs.

Example (illustrative, not held-out data): observed local transition "miv with input 1 returns 0"; a later task asks for the output at an unseen composition of two gates whose local behavior is inferable from acquisition examples. Ensure sufficient observations to disambiguate each gate's truth table under the specified hypothesis class. Present dependency edges in acquisition observations so the graph builder has no privileged access to the latent circuit. Do not expose simulator internals, truth tables not observed, or test outputs to any memory construction process.

Task generator:
1. Seed independently the world topology, label permutation, episode ordering and evaluation assignments.
2. Generate acquisition observations with full local gate identifiability (verify by enumerating candidate truth tables).
3. Construct held-out queries requiring 2–5-hop composition with new input assignments; reject duplicates of acquisition queries.
4. Generate a second family with permuted labels and structurally analogous circuits. Supply the minimal fresh grounding evidence needed to identify the new labels; keep it identical across arms.
5. Include a negative-control family where relations are irrelevant and direct lookup suffices.
6. Include rule-shift tasks as exploratory only, unless independently preregistered.

[INF] Synthetic tasks reduce memorization of answers, not prior knowledge of Boolean logic. Logic is deliberately part of the known task interface; the random mapping and unseen circuit instance must be acquired. If all necessary facts appear in the question, a cold model may solve it; if necessary facts are absent from all permissible acquisition records, the task is invalid. Check identifiability and cold-model difficulty in pilot data only.

## 3. Acquisition and state construction

All arms receive identical ordered episodes, including feedback, serialized in a canonical immutable log. No interaction-dependent differences in experience in the primary fixed-exposure experiment. Construct node texts once from the shared log and freeze them for the graph ablations. Record node provenance, IDs, encoder, builder prompts/calls and graph snapshots. Edges must be inferred from visible observations, not read from hidden simulator topology. A deterministic observed-edge graph can serve as an oracle-free positive control; label it separately from Mnemos.

G-02 must specify the actual pinned Mnemos graph builder and available weights/typed relations. If an implementation lacks a candidate component, mark that arm unavailable rather than invent it. Separate a learned graph from a content-derived graph built once: graph-based retrieval alone does not establish developmental plasticity.

## 4. Conditions

### A. Selection experiment

| Arm | Selector and stored state |
|---|---|
| A0 | No persistent memory; common task instructions |
| A1 | Raw history BM25 or lexical retrieval |
| A2 | Strong dense/hybrid retrieval over canonical nodes |
| A3 | Validated natural-language rules/procedural memory |
| A4 | Intact learned graph, graph retrieval |
| A5 | Identical nodes, no graph edges; same seed retrieval |
| A6 | Degree-preserving rewired graph; same seed retrieval |
| A7 | Identical topology, uniform weights |
| A8 | Fixed content-similarity graph (no developmental update) |

A4–A8 use the same seed scorer and node serialization, including no exposed edge text in the primary A contrast. Compare at matched context budget; account for graph building, embeddings, rule extraction and query-time operations separately and in amortized total. Tune all retrieval systems on development worlds with equal tuning opportunity. Include retrieval oracle on visible records as diagnostic upper bound, not a competing learner.

Rewiring: directed double-edge swaps within relation type where feasible, avoiding illegal self-loops and duplicates; preserve in/out degree by type, node count, edge count and weight distribution. Define weight reassignment explicitly, record number of successful swaps and residual overlap, use multiple independent rewirings. If graph constraints prevent meaningful rewiring, report this and choose a preregistered alternative perturbation. Avoid disconnected graph artifacts as sole explanation; report component structure and reachability.

### B. Fixed-context relation experiment

Select node IDs via a common frozen selector independent of condition; use the same texts, IDs, ordering and truncation in every arm. For each query, render:

- B0: node texts only.
- B1: node texts plus accurate learned relation triples among those nodes.
- B2: same number of perturbed triples with matched type/degree statistics.
- B3: same accurate triples with weights removed/standardized (if meaningful).
- B4: node texts plus a token-matched neutral control field with no task information.

B2 measures sensitivity to misleading relations, not simply absence of useful information; report B1-B0 as well as B1-B2. Neutral padding may itself affect inference, so report both padded and unpadded controls. Fix the node-text budget separately from relation budget. No arm gets additional node text as a result of removing relations. Require same total cap and report actual token counts; use cost-matched comparisons where exact matching is infeasible.

### C. Information-equivalent representation contrast

Use identical node texts, edge endpoints, direction, type and weights, represented as a flat list of triples versus an adjacency list; deterministic serialization and randomized-but-paired ordering where possible. No graph-only extra facts or traversal results. Compare format at equal budgets; if the two formats differ in length, report performance/cost curves. In a separate graph-computation contrast, compare graph traversal to a flat relational implementation capable of equivalent joins under a bounded compute budget. The same information may be computationally easier to use; that is a valid but narrower result.

## 5. Resource and leakage controls

Pin model/API identifier, prompt template, decoding settings, max completion tokens and calls per trial. Primary trials use one inference call and no external tools. Equalize context cap in the recipient tokenizer; log input/output tokens, actual bytes and retrieval operations. Separate acquisition cost from test-time cost, report amortization horizon and latency. Do not compare unequal inference-call budgets as an architecture-only effect.

Use a development split for task tuning, thresholds, and architecture choices; a validation split for selection of hyperparameters; and a final held-out split generated with committed independent seeds. Store seed commitments and generator SHA before final test, reveal seeds after collection. Ensure no final queries, outputs, labels or scores reach builder, memory or tuning agents. Reset inference context per trial and freeze store during testing. Do not retry failures except under predefined transport-error policy. Treat malformed answers as incorrect; log API failures separately with counts and sensitivity analyses.

## 6. Endpoints and analysis

Primary endpoint: exact correctness on unseen 2–5-hop composition tasks, averaged per independent world. Primary contrasts: A4-A2 (strong hybrid baseline), A4-A5 (same content, no edges), B1-B0 (fixed node context). Use world-level paired differences, not individual queries as independent replicates. Randomize condition execution order within world to mitigate provider drift. Keep graph perturbations and acquisition histories paired.

Provisional minimum meaningful difference: 5 percentage points absolute accuracy. Final margin must be justified from pilot variability and scientific utility before final data. For three primary comparisons, control familywise error via Holm correction; provide paired world-cluster bootstrap intervals and effect sizes, and optionally a prespecified paired permutation test. Report all arm scores, no selective omission. Use a separate equivalence/noninferiority design if claiming dispensability: confidence interval must exclude effects exceeding the margin in the relevant direction. Inconclusive intervals are not disproof.

Sample size: begin with a development-only pilot of 12 independently generated worlds and 20 queries per world per condition. Estimate standard deviation of paired world-level differences. Approximate required confirmatory worlds by n = ((z_(1-alpha/2)+z_(1-beta))*sd_diff/margin)^2, with conservative alpha=0.05/3, target power 0.8; validate via simulation using pilot clustering and bounded outcomes. For illustration only, sd_diff=0.12 and margin=0.05 implies roughly 61 worlds before allowance for failures. Fix sample size, model selection, primary contrasts, exclusion rules and spending cap before confirmatory runs. If budget is inadequate, narrow the experiment or label as exploratory; no optional stopping based on favorable results.

Secondary metrics: accuracy by hop count, transfer to permuted worlds, negative-control performance, evidence recall/precision, token and call consumption, storage size, retrieval latency, construction cost, malformed response rate and negative transfer. Report cost-quality frontier. Do not treat secondary analyses as confirmatory without adjustment.

## 7. Interpretation matrix

| Outcome | Interpretation |
|---|---|
| A4 beats A2 and A5; B1 comparable to B0 | graph may help selection, direct relational contribution unresolved |
| B1 beats B0 but C formats comparable | relational information useful; no evidence for graph-specific representation advantage |
| A4 matches A8 | no demonstrated contribution from developmental updates |
| A6 matches A4 within equivalence margin | tested edge specificity may be unnecessary |
| A3 matches A4 at lower cost within margin | prefer simpler procedures for this domain |
| A4 underperforms baselines | investigate interference, irrelevant edges, budget and construction failure |
| all arms near ceiling/floor | benchmark invalid for differentiating these systems |
| wide intervals | inconclusive, not confirmation or falsification |

[INF] Generalization in one synthetic task family is bounded evidence, not proof of general intelligence, personal continuity or RSI. No inference of graph dynamics from a static ablation alone.

## 8. Engineering handoff

Minimal implementation: Python standard library plus a pinned numerical/statistical dependency only if needed. Modules: generator, immutable episode log, deterministic scorer, adapters for retrieval, canonical snapshot/ablation builder, model runner, manifest and analysis. Unit-test gate identifiability, deterministic seed reproduction, leakage prevention, exact node-text parity, degree preservation, fixed budgets and scorer correctness. Add a no-model simulated solver and randomized policy for end-to-end checks; neither counts as evidence about language models.

Required outputs under results/E-001/<run-id>/ per AGENTS.md: protocol SHA, model settings, acquisition and evaluation seeds, all prompts/outputs, graph snapshot hashes, retrieval traces, raw scores, token/cost ledgers and analysis code. Use synthetic data only. Public artifacts must exclude secrets and provider credentials.

## 9. Preregistration gate

Before writing canonical PROTOCOL.md: receive and reconcile G-01/G-02, independent benchmark design and adversarial review; confirm graph semantics and applicable arms; lock generator, pilot/validation split, sample size, exact models, budget and analysis; obtain Riley approval for paid runs. Preserve differences between this draft and final protocol. Do not conduct confirmatory experiments before that gate. No experimental data collected by the author.
