---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-06
blind: no
status: provisional; no experiments run
---

# A-003 · Cognitive inheritance v0.1
## Selective transplantation of acquired cognitive organization

Related: H-004, H-008, H-002, A-002, E-001. Proposed follow-on E-004; identifier subject to coordinator reconciliation. This document does not assert that any particular Mnemos export currently implements the proposed state representation.

## 1. Operational definition

[HYP] Cognitive inheritance is the preservation of measurable, experience-acquired competence or behavioral organization when a persistent external state is attached to a different inference model. A migration is a change of inference model with a defined state transport operator. A clone is a separate experimental instance. Neither establishes subjective identity or consciousness.

[INF] The useful scientific distinction is between the state that travels, the computations that interpret it, and the behavior that results. Byte-for-byte persistence is neither necessary nor sufficient for functional preservation. Two stores can be functionally equivalent despite different encodings; identical stores can produce different behavior with different models.

## 2. Decomposition of the candidate carrier

| Component | State | Candidate migration |
|---|---|---|
| Episodic content | observations, actions, outcomes | canonical synthetic records |
| Semantic content | propositions and uncertainty | typed text or structured propositions |
| Provenance | source IDs, evidence and contradiction links | stable IDs and immutable records |
| Structural organization | directed typed edges, motifs, neighborhoods | canonical adjacency records |
| Selection state | utility, accessibility, recency, weights | calibrated scalar metadata |
| Procedures | scoped rules, abstractions, inert action templates | versioned model-neutral representations |
| Developmental configuration | read and update rules, hyperparameters | explicit versioned configuration |
| Transient state | current activation, in-flight eligibility traces | reset for primary experiment; separate test |
| Model-bound state | tokenizer-dependent caches, embeddings, hidden activations | exclude or recompute; report separately |

[HYP] Informational, structural, and dynamical inheritance are useful experimental distinctions, not independent substances. Edges encode information; weights and activation rules jointly influence selection. A graph visualization's Euclidean coordinates are not an inheritance carrier unless the runtime actually consumes those coordinates. An embedding basis is not generally aligned across embedding models. Preserve canonical content and relation IDs, and either fix the encoder for both models or rebuild indexes symmetrically in a separate condition.

## 3. Transfer estimands

Let M_A and M_B denote pinned source and recipient models. Let S_A^n denote donor state after n fixed acquisition episodes. Let T_j be a transport operator retaining a specified component subset. Let C_B(S,D,b) be recipient expected score on independently held-out tasks D, with resource budget b and learning disabled.

Define:
- Absolute inheritance I_j = C_B(T_j(S_A^n),D,b) - C_B(S_empty,D,b).
- Incremental structural inheritance J = C_B(T_full(S_A^n),D,b) - C_B(T_content(S_A^n),D,b).
- Donor gain G_A = C_A(S_A^n,D,b) - C_A(S_empty,D,b).
- Recipient-native gain G_B = C_B(S_B^n,D,b) - C_B(S_empty,D,b), with the same acquisition evidence.
- Native-relative preservation P_j = I_j/G_B, reported only when G_B is positive and sufficiently separated from zero; provide interval estimates and raw absolute differences regardless.

[INF] Do not use raw recipient score divided by donor score as a retention percentage: the models may have different baseline abilities. A ratio above 1 may indicate complementarity or estimation noise; it is not a claim of enhanced identity. Negative transfer is a legitimate outcome.

[HYP] Measure retained competence before recipient adaptation (zero additional examples), then after an equal, explicitly budgeted adaptation period as a separate estimand. A recipient learning to read a donor's store is not equivalent to zero-shot portability.

## 4. Experiment matrix

Use a crossed donor/recipient model design A->A, A->B, B->A, B->B. Use independent acquisition histories and held-out task seeds; keep decoding settings, interface and total resources matched within each recipient comparison. Pin actual API model identifiers at execution, not marketing names.

| Arm | Transport | What it isolates |
|---|---|---|
| C0 | fresh state | recipient cold baseline |
| C1 | same raw episode corpus | experience content |
| C2 | same canonical nodes, no edges | distilled content |
| C3 | nodes and accurate typed triples serialized flat | relational information without graph traversal |
| C4 | nodes and topology, uniform weights | learned adjacency contribution |
| C5 | nodes, typed graph and learned weights | full learned structural state |
| C6 | validated procedures only | procedural transfer |
| C7 | full graph plus procedures | complementarity |
| C8 | C5 with degree-preserving rewiring or weight permutation | specificity of organization |
| C9 | recipient-native state learned on same episodes | adaptation under native model |

C3 and C4/C5 need matched information budgets; if C3 exposes weights, expose precisely the same values to its paired structured representation. If full content does not fit, use a prespecified common subset or compare quality-cost curves rather than silently truncate one arm. Use the same canonical graph for ablations and keep node text and provenance stable. Match donor history across arms; do not let the recipient choose its test condition.

[HYP] Two distinct effects are expected: transfer of explicit relation facts, and transfer of a selection policy implemented by graph activation. E-001A/B separates these before transplantation. Add a replay arm holding selected node IDs, order and text constant while varying relation display; add a matched edge-list versus adjacency serialization comparison to separate format from information content.

## 5. Behavioral continuity, beyond style

[HYP] A tractable operational definition of continuity is preservation of a preregistered profile of acquired behaviors across resets or model changes, under novel elicitation. Use synthetic agents with controlled developmental histories. Profile components:
- choices among equally permissible strategies where the training histories favor different validated approaches;
- uncertainty calibration and revisions after counterevidence;
- preference tradeoffs in harmless synthetic environments;
- reuse of learned procedures and relational generalizations.

Do not use autobiographical claims, a repeated boot phrase, stylistic mimicry, or judge impressions as the primary endpoint. If a style measure is studied, separate it from competence and behavioral organization. Establish within-model test-retest reliability before cross-model comparisons.

Define profile vector p(S,M) over held-out probes. Compare distance from a donor's repeat-run profile to recipient profiles with intact, content-only, and mismatched donor stores, using a prespecified metric and permutation test over independent histories. Include several synthetic donors to test discrimination rather than merely average similarity. Correct for recipient baseline tendencies. Blinded assessors are secondary; deterministic scoring where feasible.

[HYP] H-008 is supported in a bounded behavioral sense if intact relational state improves preservation of acquired profile relative to content-only and rewired controls, beyond test-retest variation. If all arms are equivalent within a meaningful margin, the structural continuity hypothesis is weakened for these probes. Neither outcome adjudicates personal identity or subjective experience.

## 6. Serialization and reproducibility

Proposed canonical export manifest: schema version; synthetic history ID; acquisition seed and model identifier; node and edge IDs; typed directed edges; explicit confidence/utility semantics; procedure version and scope; provenance references; activation configuration; timestamps in a fixed convention; source code SHA; SHA-256 checksums of canonical sorted records. Keep derived indexes in separately identified files. Round-trip validation checks record counts, hashes, foreign-key integrity, relation direction, numerical tolerances and deterministic retrieval on fixed queries.

[INF] A lossless export proves representation preservation only. Functional equivalence requires comparing retrieval distributions and held-out behavior. If the destination uses a different encoder, report the recalibration/reindexing method and its cost. Do not import executable instructions from arbitrary memory text. No credentials, real agent journals, user memory, or private data in exports.

## 7. Failure modes and alternative explanations

- Recipient model solves tasks without donor state (ceiling): choose pilot-calibrated tasks.
- Donor writes model-specific shorthand: compare canonical procedures and raw traces.
- Graph helps only by providing extra facts: flat-triples baseline.
- Apparent inheritance arises from more tokens, examples or calls: match budgets and log overhead.
- Rebuilding embeddings changes retrieval: fix shared encoder or explicitly factor it.
- Transfer harms adaptation after rule shifts: report negative transfer and recovery curves.
- A single donor/recipient pair is not general evidence: use reciprocal transfer and independent histories.

## 8. Dependencies and review gate

[SPC] The structural knowledge transfer literature and frozen-weight agent experience reuse are candidate precedents; independent G-01 must verify methods and quantitative findings before any evidence claim. G-02 must establish actual Mnemos export fields, graph semantics and version compatibility at a pinned code SHA. This is a proposed experiment framework, not a finding about the implementation. Compare after independent agent reports are preserved. No hypothesis status changes; no data collected.
