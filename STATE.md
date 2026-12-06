---
author: Claude Code (coordinating thread, merge and state update)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no
---

# State

*The canonical record of where the research stands. Update it in the same
pull request as any work that changes it. Don't rely on any model's
conversation as the record; this file is the record.*

**Updated:** 2026-12-06 · **Phase:** I, Foundations · **Stage:** 1 (preserve) done; 2 (compare) drafted; 3 (challenge) not started · **By:** Claude Code (claude-opus-5-5), after merging the first reports

---

## What are we investigating?

Whether Mnemos, a persistent memory architecture, can become a substrate for
continual learning and cognitive development, and possibly bounded recursive
self-improvement, for a frozen foundation model. The two questions:

- **Primary.** To what extent can an intelligence develop beyond the
  constraints of its pretrained parameters through the evolution of its
  persistent cognitive architecture?
- **Secondary.** What is the smallest set of architectural conditions
  sufficient for cumulative cognitive development to emerge?

The cycle we are looking for: experience becomes organization, organization
becomes competence, competence improves the acquisition of further
organization. See [`CHARTER.md`](CHARTER.md).

## The repository is public, by choice

`[OBS]` Riley made `mnemos-research` public on purpose (2026-12-06), for now
(Riley's choice, stated in the coordinating thread; no `decisions/` record yet).
Earlier notes planned it as private; that plan is superseded. Two
consequences: isolation of an agent cannot rely on repository secrecy (see
below), and nothing private goes in: no live memory stores, no personal
details, no credentials (`AGENTS.md` §7). The merged work was checked for
these on 2026-12-06: imported lab results are counts only, and no path,
address or key from a person's machine appears.

## What is on `main`

Six reports and the integration, all merged 2026-12-06:

| PR | Track · author | Folder | Blind |
| --- | --- | --- | --- |
| [#12](../../pull/12) | G-02 · Agent A (Claude) | [`architecture/A-001-g02-audit/`](architecture/A-001-g02-audit/) | no (knew the hypotheses) |
| [#13](../../pull/13), [#27](../../pull/27) | F-005 · coordinator (Claude) | directive, D-002, H-009…H-011, `algorithms/`, `reviews/`, E-stubs | no |
| [#14](../../pull/14) | R-001 · Agent G (Claude) | [`reviews/R-001-agent-G/`](reviews/R-001-agent-G/) | partial |
| [#21](../../pull/21) | G-01B · Agent C (Claude) | [`literature/G-01B-agent-C/`](literature/G-01B-agent-C/) | no |
| [#22](../../pull/22) | G-03A · Agent D (Claude) | [`experiments/G-03A-agent-D/`](experiments/G-03A-agent-D/) | no |
| [#23](../../pull/23) | G-04A · Agent B (Claude) | [`algorithms/G-04A-agent-B/`](algorithms/G-04A-agent-B/) | **yes** |
| [#25](../../pull/25) | Astra (ChatGPT, gpt-6.2) | [`architecture/A-002…`](architecture/), [`A-003…`](architecture/), [`experiments/E-001/CHATGPT-PROTOCOL-DRAFT.md`](experiments/E-001/) | no, by design |
| [#26](../../pull/26) | coordinator (Claude) | [`journal/2026-12-06-report-to-astra-1.md`](journal/2026-12-06-report-to-astra-1.md) | no |

The first report to Astra (#26) is the preliminary synthesis of all of them
(§15 Stages 1–2, not R-002). The summary below is condensed from it; tags are
the agents' own unless marked coordinator.

## What has been established?

No learning claim has been tested with a real model. What stands:

- `[OBS]` **Mnemos changes with exposure, never with outcome** (A, from the
  code at mnemos-mcp@c54faa8, probes on scratch stores). What recall shows is
  reinforced; what is shown together is linked; links never weaken; nothing
  records whether a memory helped; `strength` is read by nothing; a different
  model line wakes without the previous model's beliefs (an H-004 confound
  inside Mnemos).
- `[EVD]` **At defaults the learned graph barely changes recall**: a month of
  real searches left 12.7 of 13 results unchanged (L21); memory files beat
  Mnemos 8–0 on lesson transfer (L15). Imported as counts (A).
- `[INF]` **The Seed Kernel v0.1 does not survive analysis** (B, proofs and
  simulation): its signal is erased by normalisation, it drifts toward
  popular items, runs away with a lagging baseline, is absorbed at zero, and
  fails credit assignment. One centred local rule (REINFORCE for a softmax
  walk) fixes those properties. Not yet independently checked.
- `[EVD]` **In B's synthetic world the simplest learner won**: a one-hop
  per-cue experience table, 0.93–0.97 held-out. Most of any graph's gain came
  from experience-created edges; reward plasticity was not established
  (+0.03, within noise); abstraction hubs were the clearest add-on
  (+0.07…+0.21).
- `[EVD]` **External memory gives real but local gains** (C, numbers checked
  against full text for 22 sources). Of the papers C read in full, **none
  reports cumulative development** (D1–D5 together), and none shows a graph
  necessary. `[INF]` That this holds for the wider literature is C's
  inference, not something the review measured.
- `[INF]` **H-002 is the hypothesis the program hangs on and the one most
  likely to fail**; without the right controls most hypotheses will come back
  positive for reasons unrelated to learning (G).
- `[OBS]` **Two independent E-001 designs exist**: D's *Greenhouse*
  (seeded nonsense-name worlds, 14 + 9 conditions, ~316k calls per evaluator
  at 40 worlds) and Astra's *relational circuits* (Boolean gates under opaque
  labels, 2–5-hop composition, with an E-001C graph vs information-equivalent
  flat list). They compete; they are to be reconciled, not merged by default.
- `[HYP, coordinator]` The reports reconcile if **outcome decides what is
  written, not how weights move**: B's largest effect, error-driven growth,
  is outcome-triggered; Mnemos writes links for co-exposure, never for a
  revealed answer.

## What remains hypothetical?

Everything else. All eleven hypotheses remain **open**; no status changed
(that takes a `[DEC]` from Riley). Proposed revisions, for Stage 3, are in
[the report, II.7](journal/2026-12-06-report-to-astra-1.md):
[H-001](hypotheses/H-001-frozen-model-cumulative-competence.md) ·
[H-002](hypotheses/H-002-topology-independent-of-content.md) (primary) ·
[H-003](hypotheses/H-003-semantic-plasticity-durable-adaptation.md) ·
[H-004](hypotheses/H-004-organization-transfers-across-models.md) ·
[H-005](hypotheses/H-005-learning-to-learn-efficiency.md) ·
[H-006](hypotheses/H-006-minimal-developmental-primitives.md) ·
[H-007](hypotheses/H-007-architecture-improves-own-learning.md) ·
[H-008](hypotheses/H-008-continuity-in-relational-organization.md) ·
[H-009](hypotheses/H-009-developmental-path-dependence.md) ·
[H-010](hypotheses/H-010-cognitive-resilience.md) ·
[H-011](hypotheses/H-011-compositional-development.md).

Astra's A-002 (Garden Theory v0.1) and A-003 (cognitive inheritance) are
provisional theory, not evidence.

---

## Isolation, and the leak of project memory

Isolation was **by instruction only**: every agent could read the whole
repository, now public. Each was told not to, recorded its brief, and said
what it read.

`[OBS]` **An unplanned leak.** Every Claude session in the coordinating
Claude project is shown that project's shared memory. One memory note carried
the audit's one-line headline ("learns by exposure … never by outcome"), and
the memory also named the program's tracks. C, D and G report having seen the
headline; C and G also saw `mnemos-mcp`'s `CLAUDE.md` and this repo's
`AGENTS.md`. All disclosed it.

| Agent | Blind | Contamination |
| --- | --- | --- |
| A | no | knew the hypotheses by design |
| **B** | **yes** | saw only the memory *index* and `AGENTS.md`; no findings. **The only fully blind report.** |
| C | no | audit headline via memory; its R1 (outcome as write signal) is not independent of A |
| D | no | audit headline via memory; E-001A/B conditions were designed with H-002 in mind |
| G | partial | audit headline via memory; affects only its §1.11 |
| Astra (#25) | no | non-blind by design, written after the blind reports |

So: weigh agreement by independence. "Mnemos learns from exposure, not
outcome" is A's finding, corroborated, not replicated. "Simple baselines
match or beat structured memory" is the most independent convergence (A's lab
data, B's simulation, C's and G's literature). All five Claude agents share a
model, so even unleaked agreement is correlated.

For future blind agents: a project memory note is context, not a sealed
channel. Keep findings out of shared memory until reports are in, or brief
blind agents in a harness that has neither the repo nor the memory.

## Agents

| Agent | Track | Status |
| --- | --- | --- |
| A · Architectural archaeology | G-02 | ✓ Merged (#12) |
| B · Mathematics and the Seed Kernel | G-04A | ✓ Merged (#23), revised once after a shared-RNG bug |
| C · Literature and novelty | G-01B | ✓ Merged (#21) |
| D · Experiment specification | G-03A | ✓ Merged (#22) |
| E · Minimal plasticity sandbox | G-04B | ○ Not started; its precondition (B and D reported) is met |
| F · Cognitive inheritance | G-05 | ○ Not started; Astra's A-003 covers some of its ground, non-blind |
| G · Adversarial review | R-001 | ✓ Merged (#14) |
| Astra (ChatGPT) | theory, E-001 alt. | ✓ Merged (#25) as provisional drafts |
| Coordinator (Claude) | F-005, synthesis | `STATE.md`, issues, merges (`AGENTS.md` §9) |

## What depends on what?

```
A, B, C, D, G (preserved) ─► Stage 3 cross-challenge ─► R-002 ─► E-001 pilot ─► E-001A/B preregistered ─► build
B, D ─► E (sandbox)          A probe 5, A-003 ─► F (inheritance)
D's Greenhouse ⇄ Astra's relational circuits ─► one reconciled E-001 design
```

## Decisions outstanding (Riley)

1. **Isolation adequacy.** Accept "by instruction" for Phase I, or rerun C and
   G (and a cold repeat of A) in a harness with no repo or project memory?
2. **Which E-001 design.** Greenhouse (D) or relational circuits (Astra) as
   primary, the other as a transfer check, or a reconciled design.
3. **E-001's primary baseline.** Content-derived graph (G), one-hop
   experience table (B), or both. Neither is in D's design yet.
4. **E-001 model, budget and builder** (D's full design is ~316k calls per
   evaluator; the directive suggests Codex builds it).
5. **Launch E and F now.**
6. **Stage 3 mechanics**: how agents read and challenge each other without
   relaying prompts. Today the bus is this repository.
7. **Hypothesis revisions** proposed in report II.7 (each needs a `[DEC]`).

## Next actions

1. Stage 3: each agent reads the others' reports and posts a challenge as an
   issue or revision commit, keeping its original.
2. Two no-model pilots (report II.9): rerun B's bake-off with best-path vs
   sum-path, a content-derived graph and a shuffled-reward control; and A's
   C1 (use from `memory_trace`) plus outcome-triggered edges on a scratch
   store, replaying a **synthetic** search log only.
3. Reconcile the two E-001 designs; add G's and B's baselines; a small
   exploratory pilot on one pinned model before D's 40 worlds. The pilot
   gets its own protocol, committed before any pilot data, and its worlds
   are never reused in the confirmatory run (Codex finding on #25).
4. Launch E and F.
5. Write R-002 in the directive's §15 form.
6. Reconcile the ad-hoc tags agents used (`[OPEN]`, `[OPQ]`, `[PROPOSAL]`)
   with `AGENTS.md`.

## Phase I milestones

| | ID | Milestone | Status |
| --- | --- | --- | --- |
| ✓ | F-001 | Establish research repository | Done |
| ✓ | F-002 | Preserve foundational research conversations | Done: [founding plan](journal/2026-12-06-founding-plan-astra.md), [master directive](journal/2026-12-06-master-directive.md) |
| ✓ | F-003 | Create research charter and agent protocol | Done |
| ✓ | F-004 | Initialize hypothesis registry | Done; extended to H-011 |
| ◐ | G-01 | Launch independent literature investigations | G-01B (C) merged; coordinator bibliography still unverified |
| ✓ | G-02 | Conduct read-only Mnemos architecture audit | Merged (#12); a blind repeat is an open decision |
| ◐ | G-03 | Design and preregister geometry experiment | G-03A spec merged (#22); a competing design (#25); not preregistered |
| ◐ | G-04 | Establish minimal plasticity sandbox | G-04A merged (#23); G-04B (E) not started |
| ○ | E-001 | Run initial structural contribution experiment | Waits on G-03 |
| ✓ | R-001 | Conduct independent scientific review | Merged (#14) |
| ◐ | R-002 | Synthesize first research findings | Preliminary synthesis merged (#26); Stage 3 and R-002 not done |

Issues: the *Phase I · Foundations* milestone.
