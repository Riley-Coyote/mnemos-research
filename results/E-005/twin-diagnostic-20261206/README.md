---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-06
blind: no
status: model-free diagnostic; not Mnemos evidence
---

# E-005 · Twin diagnostic, 2026-12-06

[OBS] Executed diagnostic.js in a JavaScript tool environment, using deterministic seed 20261206, after committing the diagnostic specification (21de426a1ae691513cd191886552920c418f5938) and code (8df912e66b24e6bce42c73582c7ed0a982236ff1). No model inference, API calls to paid models, production code or live memory. External compute expenditure zero. See raw.json for complete states, synthetic logs, empirical split-profile frequencies, match indices and metadata. The individual Bernoulli draws are reproducible from the seed/code rather than separately logged; frequencies are not an unedited token transcript. No graph exists in this diagnostic.

| Policy | Mean pairwise conditional TV | Mean P(action 1) | Assigned-history alignment | Split-profile donor matching |
| --- | ---: | ---: | ---: | ---: |
| Cold | 0 | .5000 | .5000 | .05 |
| Count | 0 | .5000 | .5000 | .05 |
| Last | 0 | 1.0000 | .5000 | .05 |
| Recency | .09895 | .53125 | .59400 | .65 |
| Ordered raw replay | .09895 | .53125 | .59400 | .40 |
| Cyclic label permutation | .09895 | .53125 | .48120 | .60 |
| Common fixed persona | 0 | .5000 | .5000 | .05 |
| Arbitrary persistent fingerprint | .27158 | .5000 | .4800 | .40 |

All conditions score 1.0 competence by construction (both available choices valid). No significance tests were planned or conducted. Each of the 20 histories is a distinct assignment in a finite engineered design, not an independent sample from a natural population.

[INF] Recency and ordered-log replay produce exactly equal states and therefore equal observable choice laws. Their split-profile matching rates differ because independent finite draws were consumed sequentially from one seeded random stream; these rates are not evidence of a performance difference. A paired RNG or analytic comparison would eliminate sampling differences for equivalent policies. The code checks distributions, not language-model behavior.

[INF] The exact per-context probabilities are .6252517700195312 (positive history assignment) and .43724822998046875 (negative). All histories have equal counts, common final suffix and balanced assignments. The difference is entirely recency beyond the shared suffix, not higher-order relational induction. This is an intentionally strong simple baseline and a counterexample to graph necessity for this limited operational phenomenon.

[INF] Arbitrary fingerprints yield greater mean distance than recency and can be matched across repeated probes while failing to align with assigned history. The fixed cyclic permutation preserves distances but destroys intended context alignment. Thus neither pairwise differentiation nor donor matching alone identifies development caused by history. A correct causal test must manipulate history and component states, control for direct recency and style, and evaluate meaningful history-specific effects on held-out tasks.

[OBS] Transplant simply exchanged probability vectors, so behavioral predictions exchange exactly by definition; this is a sanity check, not empirical cross-model transfer. Applying eight zeros only to context 0 changes its probability from .6252517700195312 to .06259577732998878; the other five are unchanged. Selective revision is guaranteed by the independent context update. It is not evidence that complex belief revision will be equally localized.

[OQ] The real-model pilot must determine whether any learned organization beats raw replay, simple recency, and matched persona summaries, generalizes to novel probes and supports selective revision. Report cost and equivalent competence separately. No hypothesis status changes are justified by this engineered counterexample.

Protocol: ../../../experiments/E-005-path-dependence/CHATGPT-DEVELOPMENTAL-TWINS-DRAFT.md. Theory: ../../../architecture/A-004-developmental-individuality.md.
