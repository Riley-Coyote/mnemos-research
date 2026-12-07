---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-07
blind: no
status: exploratory model-free protocol; not the E-006 confirmatory protocol
---
# Developmental amnesia / E-006 companion diagnostic

## Question
[HYP] Derived state can retain the functional consequences of inaccessible episodes, and an acquired schema can reduce relearning costs while increasing vulnerability to distribution shift. This is an engineered demonstration of possibility, not a test of Mnemos or an LLM.

## Design fixed before execution
Enumerate all permutations of five symbols that are single five-cycles (24). For each ordered pair of source and target cycles (576 worlds, exhaustive rather than sampled), acquisition supplies all five input/output observations for each operator. A compact compiled map is induced by copying these observations into indexed arrays. A schema is induced from the source map by enumerating its four nonidentity powers. This is a predeclared candidate grammar, not discovery of group theory. Every learner has the same primitive composition and permutation enumeration algorithms. A target is compatible if it belongs to the source powers (96 pairs), shifted otherwise (480). Report these strata separately; do not assume their frequencies represent a natural environment.

Retention diagnostic: evaluate both orderings of source/target composition on every input, not directly presented in acquisition. Compare full ordered episode replay (build maps on demand), compiled maps with zero episode records accessible, and empty memory with uniform expected accuracy 1/5. Count logical records separately from representation bytes; report canonical JSON UTF-8 lengths for raw records and maps, not actual storage cost. Exact replay can match the compiled state; neither is privileged. No claim that compiled maps cannot reconstruct observed input/output facts, only that the original records are absent from the evaluation path.

Savings diagnostic: erase target-specific map and all target observations from the learner state; keep only a derived source schema in the residue arms. Replay baseline has source observations only and reconstructs the same schema. Cold knows the target is a five-cycle (24 equally likely candidates); hard schema restricts to four powers, resetting to cold on a contradictory observation and replaying *new* observations; soft schema starts with mass 0.9 on the four powers and 0.1 on the other twenty (uniform within each). This mass is hand-set, not learned or tuned. Feed every arm the same sequence of target corrections for inputs 0,1,2,3,4. For each prefix, filter candidate permutations by observations and normalize. The hard schema fallback restores candidates consistent with all prefix observations, not just the last one. Prior zero probabilities in soft arm are prohibited. Every world is evaluated at prefixes 0..5.

Endpoints: mean probability assigned to the true target; mean predictive probability assigned to the correct output averaged across all five inputs (includes observed inputs; not a held-out score); mean predictive probability on unobserved inputs separately, undefined after all are observed; mean first exposure count at which true target reaches probability >=0.95; fraction of worlds in which any *wrong* target reaches >=0.95 before the true one; mean prequential negative log probability of each next observation (hard schema zero predictive probability recorded as count and infinity, not clipped). Composition accuracy is deterministic on new compositions with previously learned primitives, not acquisition of new primitives. Report all strata, all prefixes, raw per-world records and deterministic enumeration. No p-values: entire finite designed space. Test assertions for 24 cycles, 96 compatible worlds, normalized posterior and true target consistency where applicable, equal full and compiled output, and equality of source replay and derived schema. Include wrong-certainty and negative transfer as first-class outcomes.

[INF] The retained schema derives solely from source observations, not target-specific acquisition. Thus faster recovery also applies to a never-before-seen compatible target; it is schema transfer, not evidence of a target-specific hidden trace. A future diagnostic should distinguish target-specific savings from cross-task transfer by adding a never-trained matched target. No interpretation as biological amnesia or subjective continuity.

## Future real-model extension (not authorized to run)
Use synthetic histories with provenance, independently validated procedures, and controlled ablations: full, episodes-only, semantic/procedural-only, equal-information flat, graph structure with necessary node labels, shuffled state, empty. Freeze retrieval and model budget; evaluate held-out competence, causal behavioral profile, savings relative to cold and prior-matched learners, and changed-rule adaptation. Separate source-record availability from recall failure and privacy deletion. No live memory, no production modifications, no paid calls. Review and preregister separate PROTOCOL.md before any real-model collection.
