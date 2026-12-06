---
author: ChatGPT
model: gpt-6.2
harness: ChatGPT
date: 2026-12-06
blind: no
status: design proposal; real-model experiment not preregistered
---

# E-005 companion · Developmental Twin Experiment v0.1

Related H-008/H-009/H-010, A-003/A-004, E-004. This supplements E-005, not a new numbered experiment or a replacement for another agent's protocol. Separates a synthetic model-free diagnostic from the proposed frozen-model study.

## 1. Question and endpoint

[HYP] Initially identical systems can acquire stable, history-conditioned behavioral differences even when their task competence is equivalent. The differences should generalize to novel elicitation, persist across resets, respond selectively to contradictory evidence, and follow the causally relevant persistent state when transplanted.

Operational individuality is not a claim about consciousness or numerical identity. Do not optimize for more differentiation; score historically justified differentiation, uncertainty, flexibility and task utility separately.

Primary future contrast: history-conditioned structured strategy choices in intact state vs identical evidence with no history-sensitive organization, across independent histories and reset repetitions. Secondary: preservation of donor-specific profiles after migration, incremental structural contribution over content-only, and selective revision.

## 2. Model-free diagnostic: fixed before execution

This small deterministic simulation checks the measurement design, not whether a real model or Mnemos learns. It uses six categorical situations, two equally valid actions, and all C(6,3)=20 balanced history assignments. In each context expose a sequence of eight recorded binary choices: for a positive assigned pattern, 00011101; for a negative pattern, 11100001. Every context has four zeros and four ones and the identical last two observations. All actions are equally valid at evaluation, so competence is constant. A context-dependent policy can still differ. There is no need to interpret these observations as rewards; they are examples of successful strategies of equal utility. The sequence is deliberately engineered, not naturalistic.

Compare:
- cold, count-only and last-choice policies (p=0.5, empirical mean, last observed choice respectively);
- local exponential recency state p <- .75*p+.25*choice, initialized at .5, with contexts independent;
- the identical update replayed from the ordered raw log (information-equivalent baseline);
- a context-label shuffle control using a fixed cyclic shift of the six probabilities;
- a stable arbitrary profile independent of history, the same vector [.2,.2,.2,.8,.8,.8] for every history.

The last control is a fixed persona; additionally use a history-independent per-instance fingerprint from seeded random balanced assignments (uniform draw from the 20 patterns) to demonstrate that donor matching alone can succeed even without true history sensitivity. Seed 20261206; exact expectation where possible, one deterministic pseudo-random draw per history for the latter control. Record all states and metrics. Compute average conditional total variation between distinct histories, mean marginal action probability, mean alignment to assigned pattern (mean p for positive contexts and 1-p for negative), and split-profile nearest-neighbor matching from two independent repeated samples of 64 choices per context using squared Euclidean distances; tie break by smallest index. Compare to 1/20 chance but do not perform significance tests on this engineered finite set. Same-state resets do not update memory. Test transplant by swapping two stores and evaluating exact probability vectors; test selective revision by applying eight zero observations in context 0, check changes to remaining five contexts. Output exact/rounded diagnostics and full raw arrays. No hypothesis status changes from toy results.

[INF] Crucial interpretation: a recency mechanism can demonstrate path dependence and distinguishability despite identical content and equal competence, without demonstrating rich identity. Exact replay can be functionally equivalent. A random fingerprint can be matched across resets yet not be caused by the assigned history. This diagnostic is intended to expose such false positives before spending model calls.

## 3. Proposed real-model synthetic environment

Use generated harmless workshops with opaque symbols and three decision families: choose one of two equally valid solution methods with different resource profiles; revise a belief after new evidence; select a previously acquired scoped procedure. Randomize names, presentation order and action label mappings independently of history. For acquisition, provide paired experiences where the relative utility or reliability of alternatives changes across contexts; make preferences meaningful in the acquisition context but both options valid in balanced evaluation probes. Do not instruct an agent to adopt a personality. Include equal evidence multisets with order permutations and identical suffixes, distinct evidence conditions and common histories with independent seeds.

Generate histories at the world level. A/B pairs share task difficulty, candidate strategies, token budget and exposure count. Use held-out query families and paraphrases with new labels; no direct request for autobiographical recall or identity. Score JSON choices and objectively verifiable outcomes using deterministic code, with malformed outputs recorded. Include tests where the previously favored strategy is no longer valid, separately from equal-utility choice probes. Development, validation and final test worlds disjoint. Fix model IDs, sampling, prompt, budget, tools and state snapshots; no eval writes.

## 4. Conditions and controls

| Condition | History/state manipulation | Purpose |
| --- | --- | --- |
| T0 | fresh state | model prior |
| T1 | same raw history retrieved with equivalent budget | ordinary context conditioning |
| T2 | explicit persona / matched disposition summary | role-playing competitor |
| T3 | same experience multiset, same suffix, reversed order | path dependence |
| T4 | intact developed store | total history effect |
| T5 | canonical node text without learned relations | content-only |
| T6 | information-equivalent flat relations | graph format/compute |
| T7 | rewired or permuted associations | specificity |
| T8 | shuffled feedback and independent seeds | spurious differentiation |
| T9 | donor store assigned to wrong recipient | causal transplant |
| T10 | one-hop table / fixed recency state | simple developmental alternatives |

Factor history assignment across conditions; within recipient compare content and interface budgets, not just final accuracy. Add raw ordered log and last-k control to every order-dependent claim. Use neutral style and structured outcomes. A persona generated from full history is a compressed history baseline, not a history-independent negative control; use both matched and sham personas. Do not conflate explicit policy injection with emergence. No hidden task labels in the graph builder.

## 5. Metrics and inference

For history i and probe family q estimate categorical action distribution p_iq over repeated resets. Define weighted conditional total variation d(i,j)=sum_q w_q TV(p_iq,p_jq). Estimate between-history and same-history split-half distances independently (discrete finite-sample TV has upward bias). Use squared probability differences or held-out log loss as sensitivity; distances are descriptive. Primary inference: history-level permutation test for assigned history effect on held-out strategy choices, preserving matched pairs and shared histories. Do not count repeated queries as independent histories. Compute intervals by bootstrap of independent worlds (paired by arm); report raw estimates and within-history variability. Donor matching uses independent probe splits; classify history *classes* on held-out donor histories, not only same-donor identification.

Score competence independently and require equivalence within a prespecified practical margin for the equal-competence claim. Failure to reject a difference is not equivalence. For revision, report change in affected and unaffected probes separately; compare to cold-reset and rigid-policy controls. For resilience, measure exposure-to-recovery relative to a cold learner after identical new evidence (savings design).

For a bounded pilot, 5 independent matched pairs x 8 probe contexts x 3 reset repetitions x 5 core arms = 1,200 calls if evaluating both histories separately (10 histories total), plus construction. Start smaller (e.g. 3 pairs, 4 contexts, 2 repeats, 4 arms = 192 calls) if budget demands. Estimate paired-world variance and base rates, choose final sample size by simulation, set meaningful effect/equivalence margins and adjust multiplicity before confirmatory evaluation. These are estimates, not spending authorization. No paid model call permitted here.

## 6. Transplant and revision extension

Use pinned model A and model B crossed with donor states A and B; include within-model repeats and cold baselines per recipient. Keep identical canonical history, neutral renderer and token cap for the primary test. Separately factor wake voice and belief/impact inclusion (audit A-001 reported model-line gating). Include content-only, full, equal-information flat, and explicit persona conditions. Compare behavioral profile distances relative to recipient cold and recipient-native histories, not raw scores across models. Evaluate immediately after transfer with no new learning; then equal-budget adaptation as a separate endpoint. Track ancestry and branch IDs without claiming unique numerical identity.

## 7. Negative results and interpretive guardrails

- If fixed prompts, raw ordered logs or simple recency match intact state within an equivalence margin, no specialized substrate advantage has been demonstrated.
- If shuffled feedback creates the same differentiation, distinction alone is not evidence of meaningful development.
- If effects vanish on novel labels, the system may be retrieving task-specific examples rather than generalizing a disposition.
- If changed evidence fails to revise behavior, stability may be rigidity.
- If transplantation changes only self-reports, no independently measured behavioral transfer is shown.
- If all conditions show the same choices, test ceiling/floor and power before concluding history irrelevant.
- No behavioral outcome resolves consciousness, moral status or subjective continuity.

## 8. Reproducibility and gate

Model-free diagnostic code and outputs live under results/E-005/ with exact seed and commit recorded. No model calls, production code, credentials or real memory. Real-model protocol must be reviewed, given its own committed PROTOCOL.md, and funded explicitly before collection. Coordinate with Agent F and E-005 owner; this is a non-blind draft. Preserve R-002 and existing hypotheses unchanged.
