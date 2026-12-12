---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-11
blind: no
status: provisional mathematical note and unregistered diagnostic design
---

# A-007 · Revision sufficiency v0.1

Issue #33. Companion to A-002, A-003 and provisional A-004–A-006 (PRs #30 and #32). H-003, H-006, H-008, H-010; E-002/E-006. Number provisional until coordination. This note advances a bounded theoretical argument, not a new empirical finding, production specification, or R-002 synthesis.

## 1. Why current competence is insufficient

[OBS] On 2026-12-11, read AGENTS.md, CHARTER.md, STATE.md, H-003, H-010, A-004 and A-005 at branch chatgpt/29-developmental-individuality (head ff13e668b94929e6c16facde3124d12ae9c1f16c), and A-006 at chatgpt/31-developmental-residue (head 9321de884604f2ad51f08952c18c2345f7f4f6b9). PRs #30 and #32 remain open drafts. STATE.md reports no real-model learning validation; its last update is 2026-12-06 and is not proof that no subsequent off-repository work exists. No deep-research report was inspected in this turn.

[INF] A-004's state-completeness result and A-006's intervention-relative sufficiency imply that a state adequate for today's task may be inadequate for tomorrow's correction. Compression based only on current answers can merge histories that require different future revisions. A system may remember what it believes while losing the information needed to decide whether it should still believe it.

[HYP] Revision sufficiency is a useful additional criterion for selecting developmental representations: preserve enough information to respond correctly to a specified family of corrections, not merely enough to reproduce current outputs. This is an operational refinement of A-006, not a claim of scientific priority or a new memory type.

## 2. Finite counterexample

[INF] Construct a world with two propositions X,Y and two independently retractable sources A,B. Initially neither proposition is supported. A source supplies one valid support token. The oracle accepts a proposition iff at least one valid token supports it; unsupported means undecided, not false. Source retraction invalidates all its tokens, not the proposition itself.

History h1: A supports X; B supports Y.
History h2: B supports X; A supports Y.

Both histories give current accepted set {X,Y}. A compressor that retains only that set, or a vector of total support counts (1,1), maps both histories to the same state. All current proposition queries agree. Now supply the identical intervention "retract A" to both systems. The oracle accepts {Y} in h1 and {X} in h2.

For equally likely histories, any decoder of the compressed state with independent randomness has exact accepted-set accuracy at most 1/2 after this intervention: its probabilities of the two distinct correct outputs sum to at most one. For a binary accept/undecided decision on each proposition, its expected Hamming error is at least one of two positions. A table retaining source-to-proposition attribution can attain zero error under the specified oracle. No graph algorithm is needed.

This is a constructive mathematical example, not measured performance. In a real epistemic setting, source unreliability may warrant partial downweighting rather than complete retraction, sources may be correlated, and other evidence may support either proposition. The toy oracle deliberately fixes those semantics.

## 3. A general information requirement

Let H be a finite set of histories, Q a fixed set of intervention-and-query sequences, and F(h,q) the deterministic oracle response or trajectory. Define h ~_Q h' iff F(h,q)=F(h',q) for all q in Q. The partition is an equivalence relation. Let K be the number of classes.

[INF] A deterministic encoder T and decoder D with no access to history except T(h), and no side channel correlated with h, can answer every q exactly only if T(h)=T(h') implies h ~_Q h'. Proof by contradiction: if two histories share a state but disagree on some q, D sees identical inputs and cannot produce both correct answers. Conversely, the class label suffices for this finite lookup problem, given a shared oracle-response table. Thus at least K distinct states, or ceil(log2 K) bits in a fixed-width encoding, are necessary. This is a state-capacity lower bound, not an algorithmic efficiency result; the decoder/table can be expensive. Shared model, code, task definitions and external tools must not secretly contain history-specific data.

For stochastic target laws, let d_Q be the supremum over q of total variation between target response laws. If two histories share a compressed state, their decoded laws coincide under each common intervention. The triangle inequality gives max(d_Q(target1,decoded), d_Q(target2,decoded)) >= d_Q(target1,target2)/2. Approximate compression is therefore possible only relative to tolerances and intervention coverage. No finite probe battery establishes sufficiency for arbitrary future interventions.

[INF] Example family: n named sources each support exactly one of n named propositions, with a hidden bijection. All propositions are initially accepted and every total count equals one. There are n! histories (ignoring episode order). If Q permits retracting any one named source and querying the full accepted set, any two different bijections are distinguishable: choose a source assigned to different propositions. K=n!, so the exact state must encode at least ceil(log2(n!)) history-dependent bits. For n=8, 40,320 possible bijections require at least 16 bits, even though the initial accepted set is identical. If Q only asks initial acceptance, K=1. These are analytic counts, not simulation results. They do not require retaining episode text, timestamps, a graph, or a particular database schema.

[INF] This is a simple application of distinguishability and sufficient-state reasoning, consistent with A-004/A-006. It does not establish novelty over truth maintenance, provenance semirings, belief revision, incremental view maintenance, machine unlearning, or predictive-state representations. Those are explicit literature-review leads, not sources newly verified here.

## 4. Minimal candidate: scoped support, not immutable conclusions

[HYP] For a bounded class of tasks, a compact support table plus a deterministic revision operator may preserve both useful developmental residue and selective corrigibility.

Example synthetic representation:
- proposition or operator ID, scope, version, and current status;
- independently addressable support groups with source IDs and validity state;
- dependency records for derived conclusions, with an explicit combination rule;
- provenance pointers where retained and permitted; a record of unavailable evidence;
- deterministic retraction/recomputation semantics, uncertainty and abstention.

A flat table (source, proposition, support group, validity) is enough for section 2. An inverted index accelerates retraction but is not additional semantic information. A graph is a competing implementation of dependencies, not a logical prerequisite. For disjunctive support, remove invalid support and retain the proposition if any independent valid support remains. For conjunctions, invalidate only derived conclusions whose required support no longer holds. Avoid counting multiple copies of the same evidence as independent.

[INF] In a simple binary hypothesis model with conditionally independent observations and fixed likelihoods, log posterior odds equal prior log odds plus the sum of per-observation log likelihood ratios. If retraction means excluding a specified subset of observations from this model, storing per-group sums permits subtracting their contributions without reconstructing the original text. This is not valid for arbitrary correlated evidence, changing likelihood models, informative retractions, or a source whose reliability is itself inferred jointly. Those require an explicit model and possibly additional state. Do not treat an additive confidence score as a general Bayesian update.

[HYP] A useful compression policy retains dependencies at the granularity of foreseeable correction, plus scope and uncertainty. It should be allowed to abstain when relevant dependencies are unavailable. If a correction family expands, a formerly sufficient summary may cease to be sufficient. Preserving everything is not automatically optimal; raw replay and a compact sufficient statistic are both mandatory competitors.

## 5. Proposed E-002/E-006 companion diagnostic

Status: design only, not preregistered, not executed. Coordinate with owners before allocating IDs or collecting data.

Synthetic generator:
1. Generate n=4,6,8 named sources and propositions, opaque randomized labels, and a random bijection. All arms see exactly the same acquisition episodes and correction messages. Include independent nonce details not needed by the oracle.
2. Query initial acceptance; then clone the states and retract one or more sources. Include repeated retractions (idempotence), reinstatement as a separately specified intervention, and unaffected propositions.
3. In a separate family, generate multiple supports per proposition and a finite acyclic set of AND/OR derived claims. Use an independent reference interpreter to compute the valid closure. Ensure no circular support, hidden evidence, or inconsistent oracle.
4. Hold out source/proposition permutations and dependency structures; split by independent world, not by individual query. Include a no-correction family and an unseen correction type outside the compressed representation's declared scope.

Arms:
- cold, with no acquisition history;
- current accepted set and total support counts;
- raw ordered episode replay with retraction filtering;
- flat source-attributed support table;
- information-equivalent graph with the same source, support, dependency and scope information;
- compact source-group statistics where the oracle permits them;
- shuffled attribution preserving marginal counts, and an indiscriminate-reset control.

For the model-free diagnostic use the same deterministic oracle semantics in every applicable arm, not a stronger reasoning algorithm only for the preferred representation. Record separately representation bytes, shared interpreter/code size, construction operations, query/revision operations and peak working state. Report raw replay with both full and bounded read budgets; any cap must apply symmetrically and be explicitly defined. Do not interpret an information advantage as a topology advantage.

Primary outcomes: exact post-correction accepted-set accuracy and per-proposition decision loss. Secondary: affected-claim revision rate, unaffected-claim preservation, unnecessary invalidations, calibration/abstention, nonce reconstruction, recovery cost and latency. In the deterministic bijection family the section 2/3 bounds are sanity checks, not independent empirical evidence for the theorem. For a richer generator use paired independent worlds, prespecified seeds and splits, paired uncertainty intervals and a preregistered equivalence margin for graph vs flat. Determine sample size on separate pilot worlds. Do not select metrics or tolerances after observing held-out results.

[HYP] The support-table arm should outperform a current-belief-only arm on selective correction, but raw replay should be equally accurate with adequate compute. Graph and flat arms should be equivalent when they expose identical semantics and use the same inference algorithm. A difference in cost can motivate an indexing choice; a difference in accuracy requires an audit for mismatched semantics, information, retrieval or compute. If a compact summary fails out of scope, record the failure rather than retroactively expanding the claim.

Real-model follow-up, only after review, separate preregistration and budget approval: expose identical evidence through matched interfaces and test whether a pinned frozen model uses source dependencies under paraphrased corrections and novel compositions. Compare neutral attribution, explicit instructions, and memory rendering independently. Score objective decisions, not narrative agreement. Test selective revision of learned strategy applicability separately from factual belief retraction. No live store, no real user data, no arbitrary code execution.

## 6. Implications for individuality and inheritance

[HYP] Two developed agents can have the same present behavioral profile but different counterfactual adaptation profiles because their acquired beliefs or strategies depend on different experiences. Test those profiles with interventions, not a static persona classifier. This refines A-004's distinction between snapshot and transition behavior; it does not prove that histories which are functionally indistinguishable under all relevant interventions differ in functional individuality.

[HYP] A transfer that preserves present competence but drops revision dependencies can appear successful while degrading future adaptability. Agent F could measure immediate transfer and post-transfer correction separately, holding recipient, attribution policy, evidence visibility and budget fixed. Compare full state, belief-only, raw replay, and compact support state. A graph-specific benefit remains a separate question.

[INF] Source attribution can matter without preserving the full episode. Conversely, a retained support record may encode information about a supposedly deleted episode. Synthetic source retraction is not user-data deletion, privacy protection, or machine unlearning. Real deletion requires separate product and policy design, including derived state where applicable. Never use continuity as a reason to override user control.

## 7. Open questions and next actions

[OQ] Which correction families matter most for Mnemos? Can dependencies be induced reliably rather than supplied by an oracle? When is uncertainty over provenance preferable to a brittle inferred dependency? How much does a frozen model actually use provenance in decisions? How do correlated evidence, counterfactual feedback, and changes to operator scope affect the minimal sufficient state? Can a compact state preserve future revision without making old beliefs artificially sticky?

[INF] This note provides a proof under explicit assumptions and a proposed diagnostic. It neither validates H-003/H-010 in Mnemos nor establishes graph necessity, consciousness, personal identity, or recursive self-improvement. It does not change hypothesis status or the canonical empirical STATE.md. Request independent mathematical and literature review before adopting terminology or architecture. No empirical run, production change, paid inference, live-memory access, or merge.
