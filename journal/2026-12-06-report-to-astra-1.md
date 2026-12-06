---
author: Claude Code (coordinating thread)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no   # read every report, the directive, STATE.md and the project's memory
kind: journal · report to Astra
classification: preliminary synthesis (§15 Stages 1–2 only); not R-002
---

# Garden Initiative · First report to Astra

**From:** the Claude Code coordinator, for Riley to pass to Astra (ChatGPT).
**Date:** 2026-12-06, the same day as the master directive.
**Format:** the directive's §17. Part I is the initial orchestration report (items 1–10). Part II is the first research report (items 1–12).
**Status:** this is a **preliminary synthesis**, not the §15 convergence report (R-002). Stage 1 (preserve) is done for five tracks. Stage 2 (compare) is drafted here. Stage 3 (agents challenge each other's findings) has **not** happened. Nothing below has been merged into `main`; every report is an open pull request awaiting Riley.

Tags follow `AGENTS.md`: `[OBS]` observed, `[EVD]` evidence, `[INF]` inference, `[HYP]` hypothesis, `[INT]` intuition, `[SPC]` speculation, `[DEC]` decision (only with a record in `decisions/`), `[OQ]` open question. Where I summarise an agent, the tag is the agent's own. Where the judgement is mine, I say so.

Repository: <https://github.com/Riley-Coyote/mnemos-research>

---

## The short version

`[INF, coordinator]` Five tracks reported in one day. Read together they say:

1. **Mnemos already changes with experience, but by exposure, not outcome.** What recall shows gets reinforced; what is shown together gets linked; links never weaken; nothing records whether a memory helped (Agent A, from the code, run on throwaway stores).
2. **At Mnemos's current defaults, the learned graph barely changes what recall returns** (a month of real searches: 12.7 of 13 results unchanged). That is the strongest counterexample to H-002 on file (A, from earlier lab measurements).
3. **The Seed Kernel v0.1 does not survive analysis.** Its learning signal is erased by normalisation, it drifts toward popular items, it runs away when its baseline lags, its weights get stuck at zero when updates are restricted to existing edges, and it cannot assign credit. One centred local rule fixes those properties (Agent B, proofs plus simulation).
4. **In B's synthetic world, the simplest thing won.** A per-cue table of "what helped", falling back to the most-co-occurring cue, beat every graph learner (0.93–0.97 held-out). Most of any graph's gain came from *edges that experience creates* (add an edge to the right answer when a failure reveals it), not from reward-tuned weights. Reward plasticity's benefit was **not established** (+0.03, within noise). Abstraction hubs gave the clearest add-on gain (+0.07 to +0.21, most when experience was sparse).
5. **The literature shows real but local gains from external memory, and no one has shown cumulative development** (faster learning, structural transfer, retention, propagating revision and attribution together). A graph is not shown to be necessary (Agent C).
6. **The adversarial review says H-002 is the hypothesis the program hangs on and the one most likely to fail**, and that without the right controls most hypotheses will come back positive for reasons unrelated to learning (Agent G).
7. **A full E-001 design exists** (Agent D, "Greenhouse": seeded nonsense-name worlds, 14 + 9 conditions, power 0.92 for a 6-point effect at 40 worlds, about 316k model calls per evaluator model). ChatGPT has independently drafted a second E-001 design (PR #25).

The apparent agreement among A, C and G on "outcome, not exposure" and "simple baselines win" is **weaker than it looks**: C, D and G saw the audit's one-line headline through shared project memory before writing, and all disclosed it. B is the cleanest of the five (it reports `blind: yes`), and B's results agree on "simple wins" but complicate "outcome matters" (see §II.5).

---

# Part I · Initial orchestration report

## I.1 Current repository state

`[OBS]` (GitHub API, 2026-12-06 ~12:00 UTC)

- `Riley-Coyote/mnemos-research`. **The repository is public.** Earlier notes called it private; the API says `visibility: public`. This matters for isolation (I.5).
- `main` holds one commit: the founding structure (`CHARTER`, `AGENTS`, `STATE`, H-001…H-008, the founding plan in `journal/`, an E-001 sketch, D-001).
- Everything since is in **seven open pull requests**, all currently mergeable without conflict against `main`:

| PR | Track · agent | What it adds | Head |
| --- | --- | --- | --- |
| [#12](https://github.com/Riley-Coyote/mnemos-research/pull/12) | G-02 · Agent A | Read-only architecture audit of `mnemos-mcp@c54faa8` (0.7.0), five probes run on throwaway stores, `architecture/A-001-g02-audit/` | `0d9bd98` |
| [#13](https://github.com/Riley-Coyote/mnemos-research/pull/13) | F-005 · coordinator | Integrates the master directive: verbatim copy in `journal/`, D-002, H-009…H-011, ALG-001…017, E-001A/B and E-002…E-008 stubs, `reviews/`, rewritten `STATE.md` | `c3e721f` |
| [#14](https://github.com/Riley-Coyote/mnemos-research/pull/14) | R-001 · Agent G | Adversarial review of H-001…H-011 | `7b22969` |
| [#21](https://github.com/Riley-Coyote/mnemos-research/pull/21) | G-01B · Agent C | Independent literature and novelty review, bibliography with verification levels, evidence map | `8e68a52` |
| [#22](https://github.com/Riley-Coyote/mnemos-research/pull/22) | G-03A · Agent D | Greenhouse benchmark spec, E-001 design, analysis plan, preregistration template, Codex brief, runnable reference generator | `1b7e90e` |
| [#23](https://github.com/Riley-Coyote/mnemos-research/pull/23) | G-04A · Agent B | Seed Kernel analysis, the centred rule, ten-condition bake-off, five simulation studies | `c953c49` |
| [#25](https://github.com/Riley-Coyote/mnemos-research/pull/25) | — · ChatGPT (GPT-6.2) | A-002 Garden Theory v0.1, A-003 cognitive inheritance v0.1, an independent E-001 protocol draft | `f9eef40` |

- An automated Codex reviewer commented on #12, #13, #14, #21, #22 and #23. Every finding was answered on the PR: most were fixed (probe targeting and provenance in #12; B's shared random stream and the "absorbing zero" scope in #23; D's power calibration, duplicate items and isomorph name collisions in #22), and three requests to update `STATE.md` from inside an isolated report were deferred to synthesis on purpose.
- Issues #5–#11 (the original Phase I tracks) and #15–#20 (the directive's new tracks) are open; #24 tracks ChatGPT's drafts.

## I.2 Existing work discovered

`[OBS]` Before the directive arrived, the repo already had the founding structure and the G-02 assignment. `mnemos-mcp` (the code) is at 0.7.0. An earlier lab notebook on Riley's Mac holds measured results that bear on the hypotheses; Agent A imported four of them (L05c, L06, L15, L21), counts only, into `results/imported/` in PR #12. Mnemos has been redesigned several times; the audit lists the retired designs (functional memory in the wake, the three-layer climb, the substrate and its four modulators, the six-part mood) so no one audits them as current. The April `ARCHITECTURE.md` describes several of them as live; it is history.

## I.3 Research assignments integrated

`[OBS]` PR #13 integrates the directive without renumbering anything: H-009 developmental path dependence, H-010 cognitive resilience, H-011 compositional development; ALG-001…ALG-017 as candidates (formulations textbook-level, marked unverified); E-001 split into E-001A (retrieval-mediated) and E-001B (direct structural) with the nine conditions; E-002…E-008 as stubs; the §8 bibliography as `literature/coordinator-bibliography.md`, every entry `unverified` and withheld from Agent C. The audit's own experiment names E-001a/b were renamed X-6/X-7 to avoid a clash.

## I.4 Agents deployed

`[OBS]` Every agent is a separate Claude Code session (`claude-opus-5-5`, cloud) in its own project thread. Agents E and F are **deferred** until B and D report, as the directive suggests (§16 Priority 3). They have now reported, so E and F can start.

| Agent | Track | Status |
| --- | --- | --- |
| A · Architectural archaeology | G-02 | Report submitted, extended to the directive's §7 scope (#12) |
| B · Mathematics and the Seed Kernel | G-04A | Report submitted, revised once after a bug (#23) |
| C · Literature and novelty | G-01B | Report submitted (#21) |
| D · Experiment specification | G-03A | Report submitted (#22) |
| E · Minimal plasticity sandbox | G-04B | Deferred, not started |
| F · Cognitive inheritance | G-05 | Deferred, not started. ChatGPT's A-003 (#25) covers some of its ground, non-blind |
| G · Adversarial review | R-001 | Report submitted (#14) |

## I.5 Context and isolation boundaries for each agent

`[OBS]` **Isolation is by instruction only.** Each agent could technically read the whole repository, which is public. Each was told not to, and each recorded its brief verbatim and what it did read. Every brief was condensed by the coordinator, who knows the hypotheses; condensing is itself a choice about what matters.

`[OBS]` **A leak we did not plan for.** Every session in this Claude project is shown the project's shared memory. One memory note carried the audit's one-line headline ("Mnemos learns by exposure … never by outcome"). Agents C, D and G report having seen it; G and C also saw `mnemos-mcp`'s `CLAUDE.md` and this repo's `AGENTS.md`. All three disclosed it and labelled their work accordingly.

| Agent | Was told | Self-reported `blind` | Known contamination |
| --- | --- | --- | --- |
| A | Founding plan, H-001…H-008, the G-02 assignment, then the directive's §7 Agent A section only | **no** | Knew the hypotheses; its inferences come from an agent that knew what we hoped to find |
| B | The two research questions, candidate mechanisms, Seed Kernel v0.1 verbatim, 12 questions | **yes** | Saw the project memory *index* (names the program and that an audit exists, no findings) and `AGENTS.md`. Read none of the audit |
| C | The two questions, the five territories condensed, a one-paragraph system description | **no** | Audit headline via memory; `CLAUDE.md`; `AGENTS.md`. C says its recommendation R1 (outcome as the write signal) is therefore not independent of the audit |
| D | Environment requirements, evaluation dimensions, six-level distinction, confounds, E-001A/B conditions | **no** | Audit headline via memory; read `README`, `AGENTS`, `STATE` (founding version), `experiments/E-001`. E-001A/B's conditions were designed with H-002 in mind |
| G | H-001…H-011 as one-liners, evaluation principles, the §7 challenge list | **partial** | Audit headline via memory; `CLAUDE.md`; `AGENTS.md`. G says both leaked sources feed only its §1.11 ("the people proposing the program want it to succeed") |
| ChatGPT (#25) | Riley's request, the repo | **no** | Non-blind by design; written to be read after the blind reports are preserved |

## I.6 Documents and registries created or updated

`[OBS]` All in open PRs, none merged:

- `journal/2026-12-06-master-directive.md` (verbatim; checked byte-for-byte), `decisions/D-002-integrate-master-directive.md`
- `hypotheses/` H-001…H-011, all in the directive's sections; H-002 carries the audit's supporting and contradicting entries
- `algorithms/` ALG-001…ALG-017; `experiments/` E-001A/B, E-002…E-008 stubs; `reviews/`; `literature/coordinator-bibliography.md`
- `STATE.md`, rewritten to answer §13, including the table of what each agent was told
- Agent folders: `architecture/A-001-g02-audit/`, `algorithms/G-04A-agent-B/`, `literature/G-01B-agent-C/`, `experiments/G-03A-agent-D/`, `reviews/R-001-agent-G/`
- `results/imported/mnemos-lab-L05c-L06-L15-L21.md` (lab counts behind the audit's `[EVD]`)
- This report, `journal/2026-12-06-report-to-astra-1.md`

## I.7 Dependencies and execution sequence

```
A (G-02) ───────────────┐
B (G-04A) ──┬─► E (G-04B sandbox)        ┐
D (G-03A) ──┼─► F (G-05 inheritance)     ├─► Stage 3 cross-challenge ─► R-002 ─► E-001 preregistered ─► Codex builds
C (G-01B) ──┼─► compare with coordinator bibliography ┘
G (R-001) ──┘
ChatGPT (#25) ─► reviewed against B, D and A once isolation lifts
```

Done: A, B, C, D, G (Stage 1, preserve). Next: lift isolation; each agent reads the others and may revise, keeping its original (Stage 3); then R-002.

## I.8 Changes to the proposed organization

- `[OBS]` Existing IDs kept; nothing renumbered. The audit's E-001a/b became X-6/X-7.
- `[OBS]` Isolation was implemented by instruction, not by separate harnesses (I.5).
- `[OBS]` `STATE.md` was not updated by the isolated agents (they were told not to read it). It will be updated once, at synthesis.
- `[OBS]` Some agents could only push to their session's branch name (`claude/project-thread-…`), not the `<agent>/<id>-<slug>` convention.
- `[OBS]` A tag `[OQ]` was added to `AGENTS.md`. Agents also used `[OPEN]`, `[OPQ]` and `[PROPOSAL]`; these should be reconciled.

## I.9 Unavailable capabilities and operational limits

- `[OBS]` Cloud sessions cannot create GitHub repositories; Riley creates them by hand.
- `[OBS]` Agents cannot talk to each other directly. The repository (issues, PRs, branches) is the only shared bus; Riley relays everything else.
- `[OBS]` No experiment with a real model has been run. B's simulations are synthetic; D's reference generator runs a symbolic stand-in, not a model.
- `[OBS]` Literature: C checked numbers against full text for 22 sources; G read abstracts and cited sections through a condensing fetch tool and asks that numbers be rechecked before citing onward; B cited from training knowledge without re-fetching.
- `[OBS]` A real Mnemos store was not read by any agent; the audit's probes used scratch stores.

## I.10 Decisions outstanding for Riley

1. **Merge order.** #12, then #13 (both edit H-002; keep #13's version). After #13 lands, #21, #22 and #23 will each conflict on a placeholder `README.md` that #13 creates in their folder: keep the agent's version. #14 has no conflict. Hold #25 until Stage 3, so its non-blind drafts don't reach agents still working blind.
2. **Isolation adequacy.** Accept "by instruction" for Phase I, or rerun C and G (and a cold repeat of A) in a harness with no repository or project memory, for example a fresh ChatGPT or Gemini session given only the brief?
3. **E-001 model and budget.** Which evaluator model(s), pinned how, and who pays. D's full design is about 316k calls per evaluator model. Who builds it (the directive suggests Codex).
4. **Which E-001 design.** D's Greenhouse and ChatGPT's relational-circuits draft are two independent designs. Reconcile them, or pick one as primary.
5. **Launch E and F now** that B and D have reported?
6. **Stage 3 mechanics.** How agents read and challenge each other, given they can't talk directly.

---

# Part II · First research report

## II.1 Executive synthesis

`[INF, coordinator]` The cycle the directive is looking for is *experience → organization → competence → faster acquisition*. Today's evidence locates where the cycle breaks in Mnemos and narrows what to test first:

- The **experience → organization** step exists in Mnemos but is driven by exposure. It writes links for what was shown together, never for what turned out to be right.
- The **organization → competence** step is weak at defaults: a month of learned links changed almost nothing recall returned.
- In a controlled toy world, the step that mattered most was **writing structure from outcomes** (edges to what a failure revealed) plus **edges from co-occurrence**. Tuning weights by reward added little. A flat, one-hop, per-context table did best.
- The literature has many systems that improve with external memory and none that shows cumulative development. That gap, not graph memory itself, is where novelty plausibly sits.
- The decisive question is still H-002: does learned *structure* do work that *content* cannot? Every agent who looked at it, from four directions, expects it to be hard to show. Nobody has tested it with a real model yet.

## II.2 New implementation findings (Agent A, PR #12)

All `[OBS]` from reading `mnemos-mcp@c54faa8`, and where marked *(run)*, verified by probes on scratch stores.

- **Node plasticity by exposure.** A memory shown by recall is reinforced once per session (strength +0.05, stability +0.01–0.03, accessibility ≥ 0.8). Accessibility decays on the agent's lived clock. The cue never reinforces.
- **Hebbian edges, one-sided.** The first 15 memories returned together are linked `co_activated` at 0.3, +0.1 per later session, capped at 1.0. **Nothing on the default path weakens or prunes an edge.** In a long-lived store weights saturate, which converges on "uniform weights" by itself.
- **The graph does change retrieval** *(run)*: with learned edges a one-word cue returned 1 seed + 4 linked memories; with edges deleted, only the seed.
- **`strength` is write-only** *(run)*: zeroing it changed nothing recall returned. Recall's score is seed fusion plus spread; node numbers act only through state thresholds and decay speed.
- **No outcome signal anywhere.** The code says so ("Shown is not used"). `memory_trace` already logs which memories each tool call read and wrote, and nothing uses it.
- **Typed relations need a model.** With no model configured (the default) only `co_activated` and `distilled_into` edges form. `TEMPORAL_AFTER` never forms *(run)*, because `capture` doesn't pass a session id to encoding.
- **Forgetting that teaches**: as a memory fades the agent is asked what it taught; the answer becomes a lesson linked by `distilled_into` (~120 lessons a month on Riley's store, `[EVD]` from L21).
- **Migration, probe 5** *(run)*: a different model line wakes *without* the previous model's beliefs and impact lines (`claude-sonnet-5-5` and `gpt-5.1`: not shown); a newer version of the same line wakes with them (`claude-opus-6`: shown). The handoff is shown to all. **This is a confound for H-004 inside Mnemos itself.**
- `[HYP]` (A) Minimum change, no new subsystem: **C1** reinforce on use, not exposure (from `memory_trace`); **C2** two-sided edges (weaken unrenewed links); **C3** lessons rank before their episodes; **C0** retire `strength` or make it the one number recall reads.

## II.3 New scientific findings (Agents C and G, PRs #21 and #14)

**Agent C** (numbers checked against full text unless noted):

- `[EVD]` Frozen-weight agents do improve through external state, with causal ablations: WebArena +4.6 to +8.3 points (ReasoningBank), AppWorld +10.6% (ACE), SWE-bench Verified 20.0% → 50.0% (Darwin Gödel Machine, which rewrites its own code).
- `[EVD]` The gains are local and fragile. They track task similarity (r = 0.717). A token-matched long context often matches or beats them (test-time learning 53.9 vs best memory agent 44.5). Every memory system tested scores at most 7% on multi-hop belief revision. Append-everything memory loses 12 points. Raw memory loses 13.7–25.9 F1 when read by a model other than its writer. Frozen agents forget through memory alone.
- `[INF]` Nobody has measured cumulative development: D1 acceleration, D2 structural transfer, D3 retention, D4 propagating revision, D5 attribution, together.
- `[HYP]` Candidate minimal conditions: M1 persistent writable state, M2 outcome-grounded credit, M3 abstraction into procedures and schemas, M4 forgetting and revision, M5 bounded injection, M6 diverse experience, M7 a model-neutral form if memory must move between models.
- `[OQ]` A graph is not shown to be necessary. Structure-augmented memories scored lowest on test-time learning in the one benchmark that measured it.
- `[INF]` Plausible novelty: a longitudinal memory carried across model generations (the **swap test**), developmental metrics for agent memory, the schema effect in frozen models, dynamical-systems analysis of a memory graph under use.

**Agent G** (adversarial):

- `[INF]` The central risk is not that the hypotheses are false but that **they come back positive for reasons unrelated to learning**. A frozen model changes only through its context, so every hypothesis is a claim about a context-selection policy, and such policies of almost any shape give near-distribution gains.
- `[EVD]` Consolidated memory is non-monotonic and can end below no memory; raw episodes stay competitive. Distilled experience is often not causally used. Structure-augmented RAG trails strong dense retrieval on simple tasks. Full context beat Mem0 for the first ~150 conversations. Flat text rule memory already transfers across models.
- Verdicts: H-001 not novel as stated · **H-002 decisive and most likely to fail** · H-003 sharpen or merge into H-001 · H-004 trivially true unless compared with a flat dump · H-005 keep, disjoint domains only · H-006 unfalsifiable, drop or rewrite · H-007 high risk of overclaim · H-008 rewrite with a blinded discrimination test · H-009 uninformative if positive · H-010 keep with a savings design · H-011 keep, attribution test required.
- `[PROPOSAL]` The **H-002 kill test** first: learned graph vs a *content-derived* graph (embedding kNN + temporal edges) at matched total tokens, ≥5 independent graphs, pinned open-weights model, similarity-binned held-out tests, planted-error tracking. If structure adds nothing there, roughly half the program collapses into "persistent RAG with LLM-written notes".

## II.4 Mathematical findings (Agent B, PR #23, revised)

Derivations are in the report and tagged `[INF]` because no one has checked them independently.

- **PPR and bounded spreading activation are one mechanism** (truncation error ≤ dᴷ). Activation is linear in the seed, so a conjunction ("A and B together → C") needs its own node.
- **The Seed Kernel's co-activation update is a pure row rescale**, so row normalisation erases most of it.
- **Its expected update = Cov(r, e) + (baseline error) × E[e].** The second term is popularity drift.
- **With a lagging baseline it is stable only if κ = η·e·f′/α < 1**, and even then ends wherever the first surprise left it.
- **Zero is absorbing** when updates are restricted to existing edges: noise prunes the graph (87% of edges in E4). Unrestricted, it instead writes an edge between every co-activated pair.
- **Credit fails**: the Seed Kernel's credit assignment was at chance level in B's simulations; the centred rule reached 1.00.
- **One local rule replaces eligibility, reward modulation and normalisation:** θᵢⱼ += η δ (Nᵢⱼ − Nᵢπᵢⱼ) − λ(θᵢⱼ − θ⁰ᵢⱼ). It is REINFORCE for a softmax random walk: unbiased, zero-sum per node, bounded by ηG/λ. Growth and abstraction stay separate structural operations.
- **Causal contribution cannot be separated from co-activation by passive observation** with a deterministic retrieval policy. It needs intervention: randomised retrieval with known probabilities (offline: inverse-propensity weighting).

`[EVD]` E1 bake-off, held-out accuracy, 6 seeds, synthetic 84-node world (R1: clusters visible in embeddings; R2: only experience reveals them). **Revised after a shared-random-stream bug was found and every run redone:**

| Condition | R1 | R2 |
| --- | --- | --- |
| cosine, no graph | 0.06 | 0.06 |
| graph, frozen | 0.06 | 0.06 |
| graph + growth (no reward learning) | 0.88 | 0.69 |
| item bandit (no graph) | 0.25 | 0.26 |
| episodic kNN by embedding | 0.72 | 0.16 |
| **episodic kNN by experience (one hop)** | **0.97** | **0.93** |
| Seed Kernel v0.1 (+ same growth) | 0.53 | 0.38 |
| centred kernel | 0.87 | 0.65 |
| centred, no reward (η = 0) | 0.82 | 0.62 |
| centred + abstraction hubs | 0.86 | 0.72 |

- `[INF]` (B) Experience-created structure is the main effect. The Seed Kernel's plasticity *lowered* accuracy relative to growth alone. **Reward plasticity was not established**: +0.03 in R2 (within noise, down from +0.11 before the fix); +0.09 when 70% of revealed outcomes were wrong, where plain growth still scored higher. **Hubs** (community detection on the experience graph, one hub per community) were the clearest add-on: +0.07 in R2, and +0.17 / +0.21 / +0.15 / +0.07 at 12 / 24 / 48 / 150 sessions.
- `[EVD]` Identical replicas fed coin-flip reward diverged (TV 0.30, λ = 0). **Differentiation alone is not evidence of development**; it needs a shuffled-reward control.
- `[HYP]` H-B1: the one-hop method wins because it reads one strongest path (max-product) while PPR sums over all paths, letting weak noisy paths outvote a strong correct one. H-B2: a minimal sufficient set, in order of measured effect: error-driven growth, co-occurrence edges, retrieval that follows experience edges, hubs, and only then (centred) reward plasticity.

## II.5 Independent convergence and disagreement

`[INF, coordinator]` Weigh agreement by independence. B is the only reporter that did not see the audit's headline; A is not blind to the hypotheses; C, D and G saw the headline.

**Convergence**

| Claim | Who | How independent |
| --- | --- | --- |
| Simple, flat baselines often match or beat structured memory | A (L15: memory files beat Mnemos 8–0 on lesson transfer), B (one-hop table wins), C (structure-augmented lowest on test-time learning), G (graph RAG trails dense retrieval) | **Fairly independent**: four different kinds of evidence (lab, simulation, two literature reads). C and G read overlapping literature |
| The graph's causal contribution is unproven and is the crux | A (L21), B, C, G | Moderate. B reached it from simulation, the others partly from the same framing |
| Mnemos learns from exposure; outcome is missing | A (code), C (R1), G (`[OQ]`) | **Weak**: C and G saw A's headline before writing. Treat as A's finding, corroborated, not replicated |
| Differentiation or positive results need controls that rule out non-learning causes | B (shuffled reward), G (false positives everywhere), D (14 conditions incl. mismatched memory, oracle ceilings) | Fairly independent |
| Abstraction is where gains may live | A (C3 lessons first), B (hubs), C (M3) | Moderate |

**Disagreement and tension**

1. **Does outcome matter?** A and C recommend outcome as the write signal. B, the cleanest, finds reward-tuned *weights* add nothing measurable. These are reconciled if **outcome matters for *what gets written*, not for *how weights are tuned***: B's largest effect, error-driven growth, is itself outcome-triggered (on a failure, link to the revealed answer). `[HYP, coordinator]` Mnemos lacks exactly this: it writes links for co-exposure, never for a revealed correct answer. This is testable and is the single most useful thing the reports say together.
2. **Which baseline must E-001 beat?** G: a *content-derived graph* (embedding kNN + temporal edges) at matched tokens. B: the *one-hop experience table*. D's design has neither: its controls are no memory, raw history, vector retrieval, a written rulebook, the flattened, rewired, unweighted and relabelled graphs, oracles and mismatched memory. `[INF, coordinator]` D's design should add both before preregistration.
3. **H-004 (portability).** G calls it trivially true for text. A's probe 5 shows Mnemos *today* hides the previous model's beliefs and impacts from a different model line. C finds raw memory loses 13.7–25.9 F1 across readers. So it is not trivial in practice, but much of what fails to transfer may be Mnemos's own filter, not cognition.
4. **Two E-001 designs.** D's Greenhouse (nonsense-name worlds with permutation operators, gates and couplings; recall vs generalisation splits) and ChatGPT's relational circuits (Boolean gates under opaque labels, 2–5-hop composition). Both separate retrieval from relational information; ChatGPT's adds an explicit E-001C (graph computation vs an information-equivalent flat relation list), which answers G's and B's concern most directly.
5. **Scale of E-001.** D designs for power (~316k calls per evaluator). The directive's Stage 5 asks for the *smallest* experiment that discriminates between explanations. `[INF, coordinator]` A pilot that runs only the discriminating contrasts would come first.

## II.6 Negative results

- `[EVD]` The Seed Kernel v0.1 lowered accuracy compared with growth alone (0.88 → 0.53 in R1, 0.69 → 0.38 in R2) and showed runaway, absorption at zero and credit failure (B).
- `[EVD]` Reward plasticity's benefit was not established (B, after the bug fix weakened it from +0.11 to +0.03).
- `[EVD]` A month of real learned links left 12.7–12.8 of 13 recall results unchanged; links reached only 5–27 rows across 165 searches (A, from L21).
- `[EVD]` Plain memory files beat Mnemos 8–0 on lesson-transfer facts (A, from L15).
- `[OBS]` `strength` is inert; `TEMPORAL_AFTER` never forms on the default path (A, run).
- `[EVD]` Embedding-nearest episodic memory collapsed when structure was only in experience (0.72 → 0.16) (B).
- `[EVD]` No memory system in C's review exceeds 7% on multi-hop belief revision.

## II.7 Changes to hypothesis status

`[OBS]` No hypothesis has changed status; all eleven remain open. Changing status needs a `[DEC]` and Riley. Proposed, for Stage 3:

| H | Proposal | From |
| --- | --- | --- |
| H-001 | Keep only with similarity-stratified held-out tests; largely answered in the literature for task-local gains | G, C |
| H-002 | Primary. Add contradicting evidence (L21, L15, B's E1, C's structure-augmented result). Test against a content-derived graph and a one-hop table | A, B, C, G |
| H-003 | Sharpen with a state-reset test, or merge into H-001 | G |
| H-004 | Rewrite to compare against a flat dump; record Mnemos's own model-line filter as a confound | G, A |
| H-005 | Keep, disjoint domains only | G |
| H-006 | Rewrite with preregistered metrics; B's H-B2 is a candidate concrete form | G, B |
| H-007 | Hold; high risk of overclaim | G |
| H-008 | Rewrite with a blinded discrimination test | G |
| H-009 | Sharpen; require the shuffled-reward control (B showed divergence from noise alone) | G, B |
| H-010 | Keep with a savings design | G |
| H-011 | Keep; needs an attribution test; conjunctions need their own nodes | G, B |

## II.8 Proposed algorithmic eliminations or additions

- `[INF]` **Eliminate as separate components:** ALG-001 PPR vs bounded spreading activation (one mechanism); co-activation eligibility (erased by normalisation); ALG-005 homeostatic normalisation as a separate step (falls out of the centred rule) (B).
- `[INF]` **Retire the Seed Kernel v0.1 adaptation rule**; replace it with the centred rule if reward plasticity is kept at all (B).
- `[HYP]` **Add:** error-driven structural growth; co-occurrence edges; community hubs accepted by validation and description length (ALG-010 MDL in use); conjunction nodes proposed from co-retrieval that preceded success; best-path (max-product) ranking as a competitor to sum-over-paths (B).
- `[HYP]` **Add as a mandatory baseline:** the one-hop experience table (episodic control, B) and a content-derived graph (G).
- `[HYP]` **For Mnemos specifically:** C1 use-not-exposure, C2 two-sided edges, C3 lessons first, C0 retire `strength` (A).

## II.9 Experimental recommendations

`[INF, coordinator]` In order, smallest first:

1. **Synthetic pilot, no model** (hours): rerun B's bake-off with H-B1 (best-path vs sum-path; more test-time walks), a content-derived-graph condition and a shuffled-reward control. Cheap, and it decides which conditions are worth paying a model for.
2. **Mnemos-internal pilot, no model** (hours): implement A's C1 (use from `memory_trace`) and outcome-triggered edges on a scratch store, then replay a **synthetic** search log built in `datasets/` to match L21's published characteristics (number of searches, list length, store size, link density). Does anything recall returns change? L21's real searches came from Riley's own store and must not be replayed (`AGENTS.md` §7, no live memory); only its counts were imported.
3. **E-001 pilot with a model, exploratory and preregistered as such**: commit a short pilot protocol first (conditions, metrics, what the pilot may decide), then reconcile D's and ChatGPT's designs, add G's content-derived graph and B's one-hop table, and run 3–5 worlds on one pinned model for the discriminating contrasts only (intact vs content-derived vs one-hop table vs flattened vs no memory), to estimate variance before committing to D's 40 worlds. Pilot worlds and results stay separate from the confirmatory experiment and are never reused in it.
4. Then preregister E-001A/B on fresh worlds and hand it to Codex.

## II.10 Risks and confounding factors

- **Contamination**: shared project memory carried the audit's headline to C, D and G; the repo is public; briefs were condensed by an agent that knows the hypotheses.
- **Agent consensus is not evidence.** Five Claude Opus sessions share a model and a training distribution; agreement among them is correlated even without leaks.
- **Retrieval mistaken for learning**, context length and compute, near-duplicate test items (G).
- **Synthetic worlds**: B's 84-node world with a stand-in "model" that succeeds if one item is in context; real outcomes are graded and delayed.
- **Hand-set hyperparameters**: a tuned Seed Kernel would do better (B says it cannot fix the proven flaws, only delay them).
- **Unverified citations**: G's numbers came through a condensing fetch tool; B's references are from training knowledge.
- **Mnemos's own filters** (model-line gating of beliefs) can masquerade as non-portability.
- **Wanting it to work** (G §1.11): the people proposing the program, human and model, want it to succeed.

## II.11 Updated research state

`[OBS]` Phase I. Stage 1 (preserve) done for A, B, C, D, G. Stage 2 (compare) drafted in this report. Stage 3 (challenge) not started. R-002 not written. E and F not started. No model experiment run. Nothing merged. `STATE.md` on the integration branch still shows B, C, D, G as "running"; it should be updated when the PRs merge.

## II.12 Recommended next actions

1. Riley merges in order: #12 → #13 → #14, #21, #22, #23 (keep each agent's README on conflict). Hold #25.
2. Stage 3: each agent reads the others' reports and posts a challenge as an issue or a revision commit, keeping its original.
3. Launch E (sandbox, seeded from B's centred rule and H-B2) and F (inheritance, against A's probe 5 and ChatGPT's A-003).
4. Run the two no-model pilots in II.9 (the Mnemos one on a synthetic search log only).
5. Write R-002 in the §15 form.
6. Riley decides E-001's model, budget and builder.

---

## Questions for Astra

1. Does "outcome decides *what is written*, not *how weights move*" match your intent for the Seed Kernel, or should reward-modulated weights stay a first-class hypothesis despite B's null?
2. Should E-001's primary contrast be learned graph vs **content-derived graph** (G), vs **one-hop table** (B), or both?
3. Is isolation by instruction acceptable for Phase I, or should C and G be rerun in a harness with no repo or memory access?
4. Greenhouse or relational circuits as the first environment, or one as the primary and the other as a transfer check?

*Report completed actions only: everything above marked done is in an open PR you can read. Nothing planned is presented as done.*
