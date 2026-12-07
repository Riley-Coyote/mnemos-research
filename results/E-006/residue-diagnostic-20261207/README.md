---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-07
blind: no
status: executed model-free diagnostic; not evidence of Mnemos performance
---

# E-006 companion · Developmental residue diagnostic

[OBS] Protocol committed before execution at 63d7f4b57d8fd8d8b04719a46fe53a71a63d171a; code at 4e72d3e9e5cda7765205d3459a1bfdb01ca05d1d. Executed in ChatGPT's JavaScript tool environment; no model inference or paid compute. Exhaustive deterministic enumeration (no seed). Reexecuted the committed source and verified exact agreement with committed summary; lossless raw-data dictionary encoding verified by round trip.

## Reproduction
Run `node diagnostic.js > regenerated.json` from this directory. The program emits the full summary and per-world traces. `summary.json` preserves the original summary with metadata. `raw.json` preserves all 576 world traces using a four-entry dictionary of exactly repeated arm results; world rows' arm_index indexes arms_dictionary. Every acquisition map is encoded by the source/target permutation strings, with observations in canonical order 0..4. No model prompts or output transcripts exist. The evaluator retains ground truth; the restricted learner's prediction uses only its declared prior and the new observation prefix.

## Results
[OBS] Both full ordered replay and compiled-map states solved all 5,760 novel composition queries (576 worlds x 2 orderings x 5 inputs); empty uniform-guess baseline expected accuracy .2 (analytical, not sampled). JSON representations: 431 bytes raw records vs 43 bytes compiled maps, 33 bytes schema (ASCII, therefore UTF-8 byte count equals string length). The 90% reduction is encoding-specific; maps retain all task-relevant atomic mappings, and the deterministic record formatting/order makes original raw rows reconstructible. No irreversible forgetting or privacy property demonstrated.

| Stratum / learner | Observations to true target posterior >= .95 | Wrong >= .95 before true threshold | Mean prequential log loss per world |
| --- | ---: | ---: | ---: |
| Compatible (96): cold | 3 | 0% | 3.17805 |
| Compatible: hard schema | 1 | 0% | 1.38629 |
| Compatible: soft schema | 2 | 0% | 1.49165 |
| Shifted (480): cold | 3 | 0% | 3.17805 |
| Shifted: hard schema | 3 | 100% | infinity |
| Shifted: soft schema | 3 | 20% | 5.29832 |

Source-only raw replay reconstructs the hard schema exactly and matches all its metrics. Hard schema fallback occurs in all 480 shifted worlds and none of the compatible worlds. Each shifted world has one zero-probability prediction before fallback. Infinity is represented as null plus explicit zero count in machine-readable files, not silently clipped. Soft schema preserves nonzero mass on all 24 hypotheses.

[OBS] After one new correction, mean predictive probability of correct output on unobserved inputs: compatible cold .3333, hard 1.0, soft .92; shifted cold .3333, hard .20, soft .216. After three corrections, every learner has identified the true map in every world.

[INF] Immediate composition success is retained knowledge, not acquired novel operators: the composition interpreter is supplied. Savings in compatible worlds are transfer of an inferred source-family prior, not target-specific savings, because the residual schema depends only on the source map. Every learner has the same predeclared family grammar; none discovers group theory. If the prior remains available but no original source records are in the learner path, schema transfer still works. Raw replay is equally effective when source records remain available.

[INF] A hard prior turns useful structure into brittle confidence. Soft priors reduce but do not eliminate false certainty; they must be calibrated and revised. See A-006 for the analytical break-even on expected log loss. The compatible/shifted proportions are determined by the exhaustive design, not a natural environment distribution.

[OQ] Next diagnostic should add genuinely non-reconstructible episodic details, a prior-target-exposure factorial, and a learned (not hand-set) schema confidence estimator evaluated on fresh task families. A real frozen-model study requires an independently reviewed and separately committed protocol, explicit budget, and no live stores.

No hypothesis status or Phase I milestone changes. No p-values or confidence intervals for the complete finite universe. No claim of identity, consciousness, RSI, or a specialized Mnemos advantage.
