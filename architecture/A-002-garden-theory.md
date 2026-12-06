---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-06
blind: no
status: provisional; not empirical evidence
---

# A-002 · Garden Theory v0.1
## A formal framework for model-external cognitive development

Independent proposal for review after blind reports are preserved. Related: H-001–H-008, G-03, G-04. This is not a description of current Mnemos code, a decision record, a claim of novelty, or a claim about consciousness.

## 1. Thesis and scope

[HYP] A composite cognitive system with fixed foundation-model parameters may acquire durable, generalizable competence through changes in persistent external state. A sufficiently small set of developmental operations might support cumulative acquisition, differentiation and reuse of structure. Whether a graph is necessary, or superior to a text library, is an empirical question.

[INF] The phrase "beyond pretrained parameters" means beyond the performance of the same frozen model under a matched baseline harness, not that its intrinsic parameterized abilities, information-theoretic limits or consciousness have changed. External state, tools and compute are part of the composite system. The garden metaphor is a design heuristic: rules specify conditions of development, not an intended final cognitive phenotype.

## 2. Formal objects

Define a system S = (M_theta, K, G_0, A, B, V). M_theta is a fixed stochastic inference policy; K a persistent-state update rule; G_0 the initial external state; A a read/activation operator; B a bounded renderer/interface converting retrieved state to model context; V an independent evaluator. Let G_t = (N_t, E_t, W_t, Q_t, L_t) contain nodes, typed directed relations, weights, node/edge metadata and provenance respectively. G can be replaced by a non-graph state in competing systems. Procedures can be nodes or separately indexed objects. Parameters phi of K/A/B are fixed for first-order experiments.

For input x_t, environment state z_t and available budget b:

c_t = B(A(G_t, x_t), b)
u_t ~ M_theta(. | x_t, c_t)
y_t = Env(z_t, u_t)
r_t = V(x_t, u_t, y_t)
G_(t+1) = K(G_t, x_t, u_t, y_t, r_t)

The model cannot see hidden simulator state or held-out answers. Evaluation is read-only unless expressly designated acquisition. Distinguish observable feedback from reward and from truth; high reward on a task is not evidence that every retrieved belief is true. Record actual retrieved/executed objects, versions and budgets.

[HYP] For a held-out task distribution D and matched resources b, define competence C_theta(G,D,b)=E[score(M_theta,B(A(G,x),b),x)]. Developmental gain is C(G_t)-C(G_0), evaluated without test writes and over independent histories. Learning requires gain on unseen instances after session reset, not merely answer replay. Retention is the corresponding change on old task families; plasticity is gain after rule changes. Report both, not only averages.

## 3. Distinguishable orders of development

[HYP] L0 retention: new information remains available. L1 generalization: external updates improve performance on unseen related tasks. L2 procedural development: reusable operations improve multiple tasks and can compose in new ways. L3 meta-learning: prior experience reduces the acquisition cost on new families under fixed rules of evaluation. L4 bounded recursive improvement: a validated change to a learning operator itself improves subsequent learning, including on untouched families. These are operational categories, not necessary stages or biological equivalents. L3 is possible with a fixed kernel; L4 requires an actual change to the mechanism and evidence of its recursive effect, not merely repeated updates. Do not implement L4 in live systems; any later test uses isolated, reversible candidate configurations with external acceptance criteria.

Measure learning curves over exposure n and resource budget b. Compare area under the curve over a prespecified horizon and exposure-to-threshold (censored if not reached). A higher asymptote is distinct from a faster learning rate. Improvement in one family must not conceal regressions elsewhere.

## 4. Candidate generative primitives

[HYP] Four operations may be sufficient for a useful bounded class of tasks: preserve observations; activate/compose relevant structures; update their utility or connectivity from evidence; consolidate recurring patterns into reusable abstractions. Regulation is a constraint on each operation, not necessarily a fifth module. Test the following ladder rather than assume sufficiency:

- K0: immutable episode store with raw retrieval.
- K1: fixed graph generated from content, no learning updates.
- K2: incremental co-use or feedback-modulated relation updates.
- K3: evidence-dependent formation and pruning of links/nodes.
- K4: proposed abstractions, checked against separate validation data and retained with provenance.

Compare a flat procedural rule library at every rung. Do not discard source episodes when deriving an abstraction. Use explicit scope, counterexamples and uncertainty for rules; contradictory evidence is not erased.

[INF] A candidate activation operator is personalized PageRank: a=(1-d)s+d P^T a, where 0<=d<1, s is a probability vector and P row-stochastic with dangling rows replaced by s. The mapping is an L1 contraction by at most d, so the fixed point is unique for a fixed finite graph and seed. This does not prove stability of the coupled adaptive graph or cognitive competence. In fact uniform scaling of all outgoing weights leaves P unchanged; absolute confidence cannot be inferred from normalized flow alone.

[HYP] Compare bounded local utility learning to a simple independent estimate of each selected item's usefulness. For participating edges e, let q_e be a trace of actual inclusion or traversal, and update w_e <- clip(w_e+eta*(r-rhat)*q_e,0,1). Bound traces or normalize across candidates. Co-activation is not credit assignment. Compare random reinforcement, retrieval frequency alone, independent bandit-style estimates, and controlled edge interventions; if simpler methods match performance, remove this rule. Negative evidence should change utility/eligibility, not necessarily erase the semantic relation. Keep truth-confidence, selection utility, and recency separate unless experiments justify combining them.

[HYP] Consolidation is a candidate-generation and selection problem. An abstraction is accepted only if a separate validation suite estimates improved transfer or cost reduction without exceeding a preregistered retention-loss tolerance. Store support links, applicability conditions, version and failure evidence. Measure whether compression actually reduces total inference/storage cost including generation and validation. A model's self-approval is not sufficient.

## 5. Minimality as an empirical objective

[HYP] Define the candidate class before comparing it. Seek a Pareto frontier over held-out utility, retention, shift recovery, sample efficiency, storage bytes, inference calls, tokens and engineering complexity (count state variables and independently adjustable operations; report rather than pretend a universal scalar). A mechanism is dispensable for the tested distribution if a simpler candidate is noninferior within a prespecified practically meaningful margin, with adequate uncertainty bounds. Failure to reject a difference is not equivalence. Minimality is relative to tasks, budgets and candidate family, never a proof of universal minimality.

The meaningful alternative to a graph is not an intentionally weak memory system: raw logs, hybrid retrieval, and validated textual procedures must be strong competitors. A graph can store additional information in its edges; holding node text fixed is not holding total information fixed. E-001 therefore separates selection effects, relation-content effects and representation-format effects.

## 6. Predictions and falsifiers

[HYP] H-001: persistent external updates improve held-out performance over cold and static baselines. An adequately powered equivalence result against both bounds the effect for that task family.
[HYP] H-002: learned topology/semantics adds utility under fixed node text and budget. Degree-preserving rewiring, uniform weights and equivalent flat triples distinguish candidate explanations.
[HYP] H-003: feedback-dependent updates improve generalization or recovery relative to identical static state and shuffled feedback. Gains limited to lookup or extra calls do not establish adaptation.
[HYP] H-004: a recipient gains from donor-acquired state above content-only and cold controls; see A-003.
[HYP] H-005: matched new-family acquisition is faster with developed state; identical examples, exposure and evaluation budgets.
[HYP] H-006: a small candidate kernel matches more elaborate variants within noninferiority bounds. A failed minimal candidate is not a universal disproof.
[HYP] H-007: bounded change of learning rule improves future acquisition across separate families; require independent tests before accepting a change.
[HYP] H-008: some measurable behavioral invariants depend on persistent organization, not merely style or verbal identity claims. See A-003; no inference of subjective continuity.

[HYP] Path dependence is tested by permutations of an identical multiset of experiences (control timestamps, random seeds and budgets). Noncommuting state updates may yield distinct states; meaningful differentiation additionally requires reproducible differences on held-out behavior. Graph modularity or apparent attractors alone are not competence. Test perturbation recovery and reversal learning before interpreting stability as desirable.

## 7. Boundaries and failure modes

[INF] A persistent state can amplify error, leak test answers, accumulate conflicting instructions, privilege recent or frequently retrieved beliefs, or degrade old competencies. Bound memory and compute; maintain immutable evidence, scoped abstractions, reversible versioning, independent feedback and held-out tests. No live user or agent memory. No automatic production changes. Treat all memory text as data, never privileged instructions. Use synthetic tasks and inert procedures in initial studies.

[INF] A fixed model may be unable to interpret an abstraction or may respond differently across versions. Therefore the external graph is not a sufficient stand-alone intelligence, and the proposed theory makes no claim of limitless development, exponential RSI, subjective identity, or a universal measure of intelligence.

## 8. Research dependencies

Before any implementation claim, consult the pinned G-02 audit. Compare independently authored G-01 and G-04 findings only after they are locked. E-001 is the first discriminating experiment, not a test of the complete theory. Follow with outcome adaptation, consolidation, transplantation, and learning-efficiency experiments only where prior results justify them.

## 9. Literature leads (not a systematic review)

[SPC] Useful precedents to validate through G-01: Dayan (1993), successor representation; McClelland et al. (1995), complementary learning systems, https://pubmed.ncbi.nlm.nih.gov/7624455/; Fritzke (1994), Growing Neural Gas; Whittington et al. (2020), Tolman-Eichenbaum Machine; HippoRAG 2, https://proceedings.mlr.press/v267/gutierrez25a.html; DreamCoder, https://arxiv.org/abs/2006.08381; Reflexion, https://arxiv.org/abs/2303.11366. These are methodological leads, not verified quantitative evidence in this draft. No claims about the most recent literature or novelty are made. The independent review must establish source accuracy and scope.

## Review gate

This document is an exposed, non-blind theoretical proposal. Do not feed it to blind agents until independent outputs are sealed. No hypothesis status changes are warranted. No experiment has been run.
