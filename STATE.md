# State

*The canonical record of where the research stands. Update it in the same
pull request as any work that changes it. Don't rely on any model's
conversation as the record; this file is the record.*

**Updated:** 2026-12-06 · **Phase:** I, Foundations · **By:** Claude Code (claude-opus-5-5), integrating the [master directive](journal/2026-12-06-master-directive.md)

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

## What has been established?

Implementation facts only, so far. No learning claim has been tested.

- `[OBS]` From the G-02 audit ([PR #12](../../pull/12), mnemos-mcp@c54faa8,
  not yet merged or reviewed): Mnemos already changes with use in five ways
  (use-dependent strengthening of memories, Hebbian co-activation links,
  two-hop spreading activation in recall, lessons distilled from fading
  memories, agent-authored beliefs). Learned links verifiably change what
  recall returns on a throwaway store. Links never weaken, nothing records
  whether a memory helped, and some computed signals never reach what the
  agent sees.
- `[EVD]` Imported lab results (via PR #12) bear *against* H-002 at Mnemos's
  defaults: replaying a month of real searches, the month's links left 12.7 of
  13 results unchanged (L21); plain memory files beat Mnemos 8–0 on
  lesson-transfer facts (L15).
- `[OBS]` The five seed papers exist as cited (2026-12-06). None has been read.

Nothing above has had independent review yet.

## What remains hypothetical?

Everything else. All eleven hypotheses are open:
[H-001](hypotheses/H-001-frozen-model-cumulative-competence.md) External continual learning ·
[H-002](hypotheses/H-002-topology-independent-of-content.md) Structural contribution ·
[H-003](hypotheses/H-003-semantic-plasticity-durable-adaptation.md) Semantic plasticity ·
[H-004](hypotheses/H-004-organization-transfers-across-models.md) Cognitive portability ·
[H-005](hypotheses/H-005-learning-to-learn-efficiency.md) Learning acceleration ·
[H-006](hypotheses/H-006-minimal-developmental-primitives.md) Minimal developmental kernel ·
[H-007](hypotheses/H-007-architecture-improves-own-learning.md) Recursive cognitive development ·
[H-008](hypotheses/H-008-continuity-in-relational-organization.md) Structural continuity ·
[H-009](hypotheses/H-009-developmental-path-dependence.md) Developmental path dependence ·
[H-010](hypotheses/H-010-cognitive-resilience.md) Cognitive resilience ·
[H-011](hypotheses/H-011-compositional-development.md) Compositional development.

The Seed Kernel v0.1 is a proposal for criticism, not a specification. The
algorithm registry ([`algorithms/`](algorithms/)) holds candidates, not
components.

---

## Who is working on what, and what each was told

Isolation in this table is **by instruction only**. Every agent runs in a
Claude Code thread with access to the whole repository; each was told not to
read it, nor other branches, until its own report is committed. We cannot
verify that it didn't. Each isolated agent records its brief at the top of its
report and says whether it stayed within it.

| Agent | Track | Status | Told (in a condensed brief from the coordinator, not the directive's text) | Not told | Report lands in |
| --- | --- | --- | --- | --- | --- |
| **A** · Architectural archaeology | G-02 | ◐ Report submitted ([PR #12](../../pull/12)); being extended to the directive's §7 list | The founding plan, H-001…H-008, the G-02 assignment; now the §7 Agent A brief | — (**not blind**: has seen the hypotheses; the audit says so itself) | `architecture/A-001-g02-audit/` |
| **B** · Mathematics and the Seed Kernel | G-04A | ◐ Running, isolated | The two research questions; the candidate mechanisms; **Seed Kernel v0.1 equations verbatim**; the 12 research questions and the deliverables | Mnemos code, the audit, hypotheses | `algorithms/G-04A-agent-B/` |
| **C** · Independent literature and novelty | G-01B | ◐ Running, isolated | The two research questions; the five territories (condensed); a one-paragraph description of a persistent, model-external cognitive architecture | Bibliography, seed papers, Seed Kernel, audit, hypotheses | `literature/G-01B-agent-C/` |
| **D** · Experiment specification | G-03A | ◐ Running, isolated | Environment requirements; evaluation dimensions; the six-level achievement distinction; the confounds; E-001A/B with the nine conditions | Audit, hypotheses | `experiments/G-03A-agent-D/` |
| **E** · Minimal plasticity sandbox | G-04B | ○ Deferred | — | — | `sandbox/G-04B-agent-E/` |
| **F** · Cognitive inheritance | G-05 | ○ Deferred | — | — | `architecture/` or a new folder, when briefed |
| **G** · Adversarial review | R-001 | ◐ Running, isolated | H-001…H-011 as paraphrased one-liners; the evaluation principles; the §7 challenge list | Seed Kernel, audit, hypothesis files | `reviews/R-001-agent-G/` |
| Coordinator (Claude) | — | Running | Everything | — | `STATE.md`, issues |
| This integration (Claude Code) | F-005 | This PR | Everything, including the audit's summary | — | — |

Each agent chooses its own branch name and opens its own pull request. Riley
merges.

### Which investigations are independent?

- **B, C, D, G** are independent of each other and of the audit, by
  instruction. Agreement among them counts for more than agreement with A.
- **A is not independent** of the hypotheses. Its implementation facts stand
  on the code; its interpretations should be weighed as coming from an agent
  that knew what we hoped to find. A cold repeat of the map by an agent that
  hasn't seen the hypotheses is still wanted (see open decisions).
- **Known cross-contamination**, recorded as required (directive §4):
  - The coordinator condensed every brief; condensing is a choice about what
    matters, made by an agent that knows the hypotheses.
  - D's brief includes E-001A/B's conditions, which were designed with H-002
    in mind.
  - G received paraphrases of the hypotheses, not the files.
  - `main` now holds audit findings inside `hypotheses/H-002…` (from this PR
    and PR #12). An isolated agent that broke instruction and read the repo
    would see them.

## What depends on what?

```
A (G-02) ───────────────┐
B (G-04A) ──┬─► E (G-04B sandbox)        ┐
D (G-03A) ──┼─► F (G-05 inheritance)     ├─► R-002 convergence ─► E-001A/B preregistered ─► Codex builds
C (G-01B) ──┼─► compare with coordinator bibliography ┘
G (R-001) ──┘
```

- E and F wait for B's and D's reports, so as not to commit to an unvalidated
  kernel or design.
- C sees the coordinator bibliography only after its report is recorded.
- E-001A/B's protocols wait on D's specification and the audit.
- R-002 (first convergence report) waits on A, B, C, D and G.

## Current blockers

- None blocking work. Merges wait on Riley.
- PR #12 and this PR both change `hypotheses/H-002…`. This PR carries the
  audit's H-002 entries over unchanged, so the conflict resolves by keeping
  this PR's version. Merge #12 first.
- Naming collision: the audit's own proposed experiments are called
  `E-001a`/`E-001b`, which differ from the directive's E-001A/E-001B. The
  audit thread has been asked to rename them.

## Decisions outstanding (Riley)

1. Merge order: PR #12, then this one.
2. Accept isolation by instruction only, or require truly separate agents
   (e.g. a harness without repository access, such as a ChatGPT or Gemini
   session given the brief as text) for C and G?
3. Should a second agent repeat the architecture map **blind**?
4. When to launch E and F (proposed: once B and D have reported).
5. Which models and budget E-001 will use, and who builds it (the directive
   suggests Codex).
6. How agents should collaborate without Riley relaying prompts. Today the
   shared bus is this repository: issues, branches, pull requests. A later
   step could be scheduled agents that watch issues; not set up.

## Next actions

1. A, B, C, D, G finish and commit reports to their folders (stage 1, *Preserve*).
2. Then lift isolation: each agent reads the others' reports (stages 2–3).
3. R-002: the first convergence report, in the directive's §15 form.
4. Turn E-001A/B into preregistered protocols for implementation.
5. Launch E and F.

## Phase I milestones

| | ID | Milestone | Status |
| --- | --- | --- | --- |
| ✓ | F-001 | Establish research repository | Done |
| ✓ | F-002 | Preserve foundational research conversations | Done: [founding plan](journal/2026-12-06-founding-plan-astra.md), [master directive](journal/2026-12-06-master-directive.md) |
| ✓ | F-003 | Create research charter and agent protocol | Done |
| ✓ | F-004 | Initialize hypothesis registry | Done; extended to H-011 |
| ◐ | G-01 | Launch independent literature investigations | G-01B (C) running |
| ◐ | G-02 | Conduct read-only Mnemos architecture audit | Submitted, being extended |
| ◐ | G-03 | Design and preregister geometry experiment | G-03A (D) running |
| ◐ | G-04 | Establish minimal plasticity sandbox | G-04A (B) running; G-04B (E) deferred |
| ○ | E-001 | Run initial structural contribution experiment | Waits on G-03 |
| ◐ | R-001 | Conduct independent scientific review | G running |
| ○ | R-002 | Synthesize first research findings | Waits on all reports |

Issues: the *Phase I · Foundations* milestone.
