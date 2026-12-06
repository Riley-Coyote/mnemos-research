---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-06
blind: no
status: provisional; no compositional experiment run
---

# A-005 · Compositional Cognitive Development v0.1

Companion to A-002 and A-004; H-005, H-006, H-011; E-003. This is a bounded theoretical and experimental proposal, not a revision of R-002 or a production specification.

## 1. Thesis, and the correction it requires

[HYP] Development may be accelerated when experience yields reusable, scoped abstractions that reduce the cost of solving subsequent problems or of acquiring subsequent abstractions. Graphs, flat text, and executable libraries are candidate implementations. A graph community is not necessarily a concept; a concept is not necessarily a valid operation.

[INF] Composing a library does not automatically expand formal computational expressivity. If every acquired operator is definable in the original primitives and both systems have unlimited search, the set of computable outputs need not change. What changes is the effective repertoire reachable under finite search, time, tokens and experience. A larger library can also *increase* search branching and interfere with selection. Counting possible compositions is not evidence of useful development.

[HYP] The structural bottleneck is therefore conditional: when the underlying reasoner can solve tasks but inefficiently rediscovers recurring structure, reusable abstraction can be the limiting mechanism. It may not help when the main bottleneck is missing evidence, incorrect feedback, inadequate primitive capabilities, or selection of the right operator.

## 2. Targeted literature and algorithm leads

[OBS] Consulted publication records/abstracts and accessible text on 2026-12-06, not a systematic full-text review. Quantitative results not adopted.

- Ellis et al., DreamCoder (PLDI 2021; expanded 2023 publication), https://doi.org/10.1145/3453483.3454080 and https://pubmed.ncbi.nlm.nih.gov/37271169/. Library induction and search/recognition co-adaptation through wake-sleep. Borrow reusable typed programs, compression and replay; do not import the neural training component when testing frozen models. The original result does not show that a frozen LLM plus a graph can replicate it.
- Sutton, Precup & Singh (1999), Between MDPs and semi-MDPs, Artificial Intelligence, https://www.sciencedirect.com/science/article/pii/S0004370299000521. Options provide temporally extended policies with initiation and termination conditions. Borrow applicability contracts and reusable action sequences; their setting is not natural language inference.
- Lake & Baroni (2023), Nature, https://doi.org/10.1038/s41586-023-06668-3. Meta-training can promote systematic compositional generalization. Use held-out combinations and lexical permutations, but distinguish parameter-level training from our frozen-model hypothesis.
- Park et al. (2023), Generative Agents, https://doi.org/10.1145/3586183.3606763. Higher-level reflections are an existing non-executable abstraction approach; use text rules as a competitor.
- ReasoningBank, ExpeL, Voyager, ACE, HippoRAG, and prior G-01B literature remain relevant precedents. Inspect original methods before claiming novelty or numerical advantage.
- Algorithm leads for a full review: anti-unification, version-space induction, minimum description length, frequent subtree mining, grammar induction, e-graphs, hierarchical reinforcement learning, and cognitive chunking. No specific efficiency or novelty claim about these without further source review.

## 3. Minimal representation

An operator record o = (inputs, output, preconditions, body, evidence, exceptions, cost, version). Its body initially uses a finite, inert domain-specific language (DSL), not arbitrary code execution. Composition o2 after o1 is admissible only where o1's output satisfies o2's input contract and preconditions. If a precondition is unknown, abstain or obtain evidence. Include counterexamples, scope and source episode IDs.

Separate four objects:
1. Episode: immutable evidence of an observed input, action, output and context.
2. Schema: a reusable pattern with variables and domain constraints.
3. Operator: a schema that can be applied with independently checked outcomes.
4. Library: an indexed collection of operators and dependency/provenance records.

[HYP] The core operation can be candidate induction followed by external validation and versioned adoption. No mandatory graph. A graph may index dependencies and retrieve compatible operators, but a flat library with a type index can represent the same dependencies.

## 4. Cost and minimality

Let L be a library of operators, C_build(L) its construction/validation cost, C_solve(x,L) measured solving cost, and loss(x,L) objective failure. Choose a library on validation tasks by minimizing

J(L) = C_build(L)/N + E_val[C_solve(x,L)] + alpha E_val[loss(x,L)] + beta bytes(L) + gamma forgetting(L),

where N is a prespecified amortization horizon. Use a vector/Pareto report if costs cannot be commensurately weighted. Do not tune on the final test.

[INF] A candidate macro of length k replacing r repeated uses can reduce a simple code-length proxy by r(k-1) minus its definition and reference overhead. This is not a measure of understanding. A break-even for compute is N*(C_base-C_library) > C_build when error rates are matched. A macro may improve depth-limited search while adding branching; its utility depends on retrieval and selection. A deterministic oracle that supplies the right macro is only an upper bound.

[HYP] Acquired operators should be retained only when they improve independently evaluated task success or cost without unacceptable retention loss. Raw source remains available. Revision changes the operator version and invalidates dependent claims selectively. Avoid automatic expansion of tool permissions or executable capabilities.

## 5. E-003 proposed minimal experiment

Synthetic string or Boolean transformations with opaque operator names and a fixed public grammar. Construct acquisition episodes using known primitive operations; hold out compositions of familiar primitives and separately combinations of acquired macro-operators. Generate distinct parameter assignments, input values and label mappings. Verify all outcomes with a deterministic interpreter; the agent never sees held-out answers. Avoid duplicating exact input/output pairs and ensure tasks are identifiable from permitted observations. Use separate world and combination splits to test transfer rather than lexical similarity.

Fixed acquisition log for all arms, including corrective information. Preserve equivalent information in the raw baseline. Compare:

- raw episode retrieval;
- matched flat natural-language rules;
- deterministic anti-unification/typed macro induction without graph;
- explicit graph-based operator library with same content;
- identical library but no composition allowed;
- randomized or invalid abstractions (negative control, never executed outside DSL);
- oracle-valid macro library (diagnostic ceiling).

For graph-specific claims compare information-equivalent flat dependencies. For learned-vs-given claims compare a library of predeclared primitives and equal-budget search; do not give only the proposed learner a richer feedback channel.

Primary outcome: exact success on held-out combinations, with acquisition plus evaluation cost. Secondary: search expansions, inference tokens, storage bytes, reuse frequency, new operator acquisition exposures, retention, negative transfer and performance after rule changes. Record whether selected operators were actually applied, and perform a matched intervention deleting/replacing an operator to test its causal value. Attribution is not established by textual mention.

[HYP] H-011 receives bounded support if learned operators improve success or cost over strong raw and rule baselines on unseen combinations, and a composition ablation removes that benefit. If flat operators match graph organization within a prespecified equivalence margin, graph-specific claims are weakened; H-011 need not fail. H-005 requires faster acquisition on disjoint new families, not only faster execution of already learned skills.

## 6. Cheapest next pilot

Before any model experiment, implement a tiny symbolic enumerator over typed primitives with a depth/candidate budget. Generate repeated motifs through the acquisition stream, infer candidate macros by anti-unifying repeated subexpressions, validate on separate generated cases, then compare primitive-only search, flat macro library and graph-indexed library. Include exact raw replay and count all candidate enumeration and construction cost. This is a design, not a preregistered or executed result. Coordinate with Agent E/B and E-003 owner to avoid duplication.

Use a no-macro-benefit control where training motifs do not recur in test tasks. A second condition contains misleading correlations or changed operator semantics. A library that fails to revise can become worse than the raw baseline.

## 7. Relationship to individuality

[HYP] Different experiences may yield different operator libraries with equivalent competence but different strategy preferences and costs. That offers one candidate mechanism linking capability and individuality: the history determines which abstractions become familiar and which routes are preferred. This is not necessary; a fixed library may support history-dependent choice, and a common useful library may erase some behavioral distinctions.

A-004's lineage, functional profile, causal history effects and revisability should remain separate from success/cost metrics. Test matched-utility alternative compositions, history permutation, content-only and operator transplantation. Never treat uniqueness, complexity, or compression as a measure of selfhood.

## 8. Boundaries and next steps

[OQ] How much reusable structure can be induced without hand-designed grammar? When do self-authored abstractions help instead of hallucinating? How to validate in domains where no deterministic evaluator exists? Can useful dependencies survive model migration? Do abstraction hubs help through retrieval only or through actual composition?

[INF] The 2026-12-06 coordinator report and G-04A simulations favor simple experience tables and report a benefit from hubs in a synthetic task; neither establishes compositional operator induction. This document does not upgrade that finding. Compare original cross-challenges before changing Garden Theory or hypothesis status.

No paid inference, no live memory, no production modification, no unrestricted self-modification. No claim of recursive self-improvement; improved acquisition via a fixed library update is meta-learning in the bounded functional sense, not necessarily a change to the learning mechanism itself.
