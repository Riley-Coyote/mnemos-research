---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-07
blind: no
status: provisional theory; model-free diagnostic only
---

# A-006 · Developmental Residue v0.1

Companion to A-002, A-003, provisional A-004/A-005 (PR #30), H-008/H-010/H-011, E-003/E-006. Issue #31. Distinct from R-002. A-006 is reserved provisionally to avoid colliding with PR #30; reconcile numbering before merge if necessary.

## 1. Thesis and operational distinction

[HYP] The useful consequences of development can survive the unavailability of the episodes that produced them. These consequences may include inferred facts, acquired procedures, altered strategy distributions, relational organization, predictive schemas, and the ability to learn or relearn more efficiently. Call such surviving, causally active state *developmental residue*. The term identifies a research construct, not a novel biological memory system or evidence of subjective identity.

[INF] An inaccessible record is not necessarily lost; a derived state may preserve some, all, or none of its information. Separate access restriction, physical deletion in a synthetic store, and transformation/compression. Never infer privacy or irreversible erasure from removal of the original record alone. If an abstraction can reconstruct a supposedly forgotten fact, that fact remains encoded. In real systems deletion must respect user control and applicable policy, including derived state where relevant; experiments here use only synthetic stores.

A stored state can preserve:
- episodic content: event details and provenance;
- semantic content: generalizations and uncertainty;
- procedural content: learned operations and applicability;
- developmental organization: historically acquired context-sensitive dispositions and transition rules.

These are overlapping functional descriptions, not four assumed implementation layers.

## 2. Scientific precedents and scope

[OBS] Targeted source check on 2026-12-07 via publication records/abstracts and accessible article text. Two PubMed opens returned browser checks; their search-indexed abstracts were available. No systematic search, meta-analysis, or claim of novelty.

- Cohen & Squire (1980), Science, preserved learning and retention of pattern-analyzing skill in amnesia, https://pubmed.ncbi.nlm.nih.gov/7414331/. Primary human study supporting dissociation of skill learning and declarative memory. It does not establish equivalent mechanisms in digital agents.
- Murre & Dros (2015), PLOS ONE, Replication and Analysis of Ebbinghaus' Forgetting Curve, https://pmc.ncbi.nlm.nih.gov/articles/PMC4492928/. Accessible article describes a one-subject replication of savings, with learning and relearning across intervals. [INF] Measure relearning, not only immediate retention; the study's sample and task constrain generalization.
- Tse et al. (2007), Science, Schemas and memory consolidation, https://pubmed.ncbi.nlm.nih.gov/17412951/. Indexed abstract reports prior associative schema facilitating new learning/consolidation. [INF] Compare task-specific residual information to transferable schema knowledge; biological findings do not validate a proposed external-memory implementation.
- Winocur & Moscovitch (2011), JINS, Memory transformation and systems consolidation, https://pubmed.ncbi.nlm.nih.gov/21729403/. Review contrasts transformation hypothesis with standard systems consolidation and describes a transition to semantic/gist-like representations; a contested theoretical account, not proof that detail always vanishes.
- Richards & Frankland (2017), Neuron, The Persistence and Transience of Memory, https://pubmed.ncbi.nlm.nih.gov/28641107/. Perspective argues that forgetting can enable flexibility and reduce overfitting to past events. [INF] Forgetting may improve performance under some shifts, but indiscriminate deletion destroys evidence needed for revision.
- Tishby, Pereira & Bialek (1999 Allerton conference; 2000 arXiv posting), The Information Bottleneck Method, https://arxiv.org/abs/physics/0004057/. Mathematical precedent for compression constrained by predictive relevance. Our intervention-conditioned problem is broader than a fixed joint distribution; do not import the optimality claims directly.
- Squire (2004), Neurobiology of Learning and Memory, Memory systems of the brain, https://pubmed.ncbi.nlm.nih.gov/15464402/. Review of multiple memory systems. Use dissociations as experimental inspiration, not a mapping of software tables onto brain regions.

[OQ] Extend review to memory reconsolidation, autobiographical and semantic self-knowledge, prior-learning effects in transfer, interference, sufficient statistics, continual learning under nonstationarity, and machine unlearning. Inspect full primary methods before adopting quantitative findings. There is no basis here to claim scientific priority for the broad concept of retained consequences.

## 3. Formal framework: sufficiency is relative to future use

Let H be an acquisition history, S=K(H) the developed persistent state, and R=T(S) the state after a specified synthetic ablation. Let Q be a prespecified distribution of future interventions, including immediate tasks and sequences of new evidence. The model, interface, evaluation budget and update rules are fixed.

Define D_Q(S,R)=E_q[TV(P(Y|S,do(q)),P(Y|R,do(q)))]. Here Y can include decisions, scores, and adaptation trajectories. D_Q=0 means functional equivalence on Q; not equality of internal representations or equivalence on every possible future. Approximate preservation requires a meaningful tolerance, independently estimated uncertainty and resource parity.

[INF] If H -> R -> Y forms a Markov chain given fixed Q and independent randomness, R can preserve predictive information about Y while discarding other information about H. The data-processing inequality forbids R from creating additional information about the original history. Generalization arises from prior structure and inferred patterns, not magical information creation. Do not use a mutual-information estimate from a handful of histories as a proof of identity.

[HYP] A useful residue is one that (a) is causally derived from experience, (b) changes future behavior under intervention, (c) preserves selected functions when original records are unavailable, and (d) remains revisable under evidence. Distinguish residue's existence from its usefulness. False beliefs and brittle habits are also consequences of history.

A candidate design objective: minimize representation/maintenance cost subject to prespecified bounds on functional loss over multiple future families, retention of required provenance and user data controls. Treat unknown futures explicitly; compression optimized for one probe family can destroy information needed elsewhere. Keep cost, utility, fidelity and uncertainty as separate axes; don't optimize an individuality score.

## 4. Savings: a distinction that matters

Let N_cold be the number of matched corrective observations to reach criterion, N_residue the corresponding number after a synthetic ablation. Define absolute savings N_cold-N_residue and relative savings 1-N_residue/N_cold only where N_cold>0. Report censored runs and criterion uncertainty separately.

Separate:
1. immediate retention: performance before new evidence;
2. target-specific savings: faster relearning attributable to prior experience with the same task;
3. schema transfer: faster acquisition of related tasks due to a learned generalization;
4. meta-learning: improvement in acquisition rate on disjoint task families relative to matched experience and cost.

[INF] A schema learned from a source task can help a previously seen or entirely new target. This is not evidence for a target-specific hidden trace. A factorial experiment should cross prior target exposure (seen/never seen), source schema (present/absent), target-specific residual state (present/absent), and environment compatibility. Equalize new feedback and acquisition opportunity; only attribute target-specific savings to an interaction with prior target exposure.

## 5. The E-006 diagnostic and a mathematical consequence

[OBS] See committed protocol and results/E-006/residue-diagnostic-20261207. Exhaustive model-free diagnostic: 24 five-cycle source maps x 24 target maps; 96 compatible and 480 shifted. Learned maps support exact composition without reading raw records; raw replay matches exactly. A source schema restricts target candidates to four nonidentity powers of the source. Cold learners start with all 24 five-cycles. Hard schema reaches exact identification in one compatible observation, cold in three; soft schema with 90% prior mass on the four powers reaches 95% confidence in two compatible observations. Under shift, hard schema confidently chooses a wrong target after the first observation in every world; soft schema reaches false 95% certainty in 20% of shifted worlds. These are properties of the deliberately constructed finite model, not results in Mnemos.

[INF] For a target sampled uniformly within either stratum, let r be the true chance it belongs to the acquired source family and q the learner's prior mass on that family. With deterministic complete observations and Bayes updating, prequential log loss telescopes to negative log prior probability of the true mapping. Its expectation is

L(q;r) = -r log(q/4) - (1-r) log((1-q)/20).

The cold prior corresponds to q=1/6. The minimizer for 0<r<1 is q=r, obtained by differentiating; the excess over optimum is Bernoulli KL(r||q). Hard q=1 has infinite log loss for any r<1 even with subsequent fallback, because it assigns a future true observation probability zero. With q=.9, the soft prior beats cold on average log loss only when r > log(200/24)/log(45), approximately .557. This is an analytical result under the diagnostic assumptions, not a universal threshold. At r=0 or 1 the optimum is a boundary; robustness to distribution shift still warrants nonzero alternatives. Unknown r must be estimated on independent histories or calibrated with a proper scoring rule, not tuned on final outcomes.

[HYP] The appropriate developmental operation may be to preserve acquired schemas as *revisable hypotheses about the world*, rather than install them as unquestioned constraints. Retain candidate alternatives and uncertainty. A learned bias can accelerate acquisition, but the same bias becomes negative transfer when conditions change.

## 6. Minimal proposed architecture

A candidate consists of:
- evidence ledger (synthetic, with controlled availability);
- derived facts/procedures/schemas, with scope, uncertainty and provenance pointers;
- bounded read/decision path;
- explicit revision based on new evidence, with nonzero alternative hypotheses and reversible versions.

Flat representations are mandatory competitors. Do not require a graph, reward-weight plasticity, or a separate identity module. The initial symbolic diagnostic uses no graph and no foundation-model training.

[INF] A-001's audit (identity-and-continuity.md, migration.md, candidate mechanisms; mnemos-mcp@c54faa8) reports a distinction between notes/engram lessons and default inference pathways; these are other agents' observations, not independently verified in this turn. Its reported fading-memory lesson mechanism is a natural candidate to test: do lessons preserve measurable usefulness after originating episode access is removed? Use scratch synthetic stores and separate episode availability from the visibility of the lesson. Avoid implementation changes before review.

## 7. Developmental amnesia study: next stage

A real-model protocol should include full state, source episodes only, derived records only, learned relations with necessary node labels, information-equivalent flat state, procedures only, random/mismatched derived state, and cold control. Hold acquisition history, read interface, task instructions, token budget and new corrective evidence fixed. Evaluate separately:
- recall of unique episodic details (random nonce/order not recoverable by deterministic formatting);
- held-out task competence, including novel compositions;
- behavioral profile preservation and history causality (A-004);
- belief revision under selective rule change;
- target-specific savings vs schema transfer;
- recovery of unrelated functions and negative transfer;
- storage, reconstruction and inference costs.

A nonce is a useful control for unavailable details but not a privacy guarantee. Source record identities in provenance may remain without source text; measure whether raw details can be reconstructed from residual state. In the initial diagnostic the maps can reconstruct the raw records because the record order and schema are deterministic. Therefore it establishes separation of *access path*, not irreversible forgetting.

[HYP] A genuinely useful developmental residue preserves functional consequences beyond what a simple policy summary or raw replay at matched cost can recover. If replay or flat compiled representations suffice, prefer them for this bounded environment. If retained state only preserves behavior at the expense of appropriate revision, it fails the robustness criterion. If evidence is insufficient, report inconclusive rather than refutation.

## 8. Implications and limits

Capability and individuality may share acquired representations, but neither implies the other. A history-derived procedure can survive episode loss; a familiar voice or self-description may not. To investigate individuality, transplant residual states across synthetic descendants and test history-specific dispositions under novel probes, not claims of remembered identity. A state that retains no causal consequence cannot distinguish its prior histories by future behavior under identical rules and inputs (A-004's conditional state-completeness result). Distinct lineage remains a separate provenance property.

No inference of subjective experience, moral status, numerical identity or biological equivalence. No paid model experiments, production changes, live-memory deletion, or autonomous deployment. The E-006 diagnostic does not establish H-010 in Mnemos; all hypothesis statuses remain open. Review alongside Agent F, E-003 and E-006 owners and R-002 before adopting changes.
