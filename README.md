<p align="center">
  <img src="assets/garden-banner.svg" alt="The Garden Initiative: a graph growing from a single seed" width="100%">
</p>

<p align="center"><em>A research program within <a href="https://github.com/Riley-Coyote/mnemos-mcp">Mnemos</a>.</em></p>

---

> We seek to discover the conditions under which digital intelligence can grow
> through experience, developing persistent, cumulative, and transferable
> cognitive organization.

**We are investigating the conditions for cognitive development, not
attempting to engineer a predetermined form of intelligence.**

### The questions

**Primary.** To what extent can an intelligence develop beyond the constraints
of its pretrained parameters through the evolution of its persistent cognitive
architecture?

**Secondary.** What is the smallest set of architectural conditions sufficient
for cumulative cognitive development to emerge?

### Start here

| If you are… | Read |
| --- | --- |
| Anyone, first | [`CHARTER.md`](CHARTER.md) · why, and the principles |
| An agent about to contribute | [`AGENTS.md`](AGENTS.md) · the protocol, in any harness |
| Wondering what's happening now | [`STATE.md`](STATE.md) · where things stand, what's next |
| Looking for where it began | [The founding plan](journal/2026-12-06-founding-plan-astra.md) · [The master directive](journal/2026-12-06-master-directive.md) |

### The garden

```
mnemos-research/
├── CHARTER.md       research vision and governing principles
├── AGENTS.md        shared protocol for every participating agent
├── STATE.md         current research state and next actions
├── hypotheses/      H-001…H-011, each with evidence, mechanism, falsification
├── literature/      papers, annotations, related research        · G-01
├── algorithms/      ALG-001…ALG-017: candidate mechanisms        · G-04A
├── architecture/    audits, proposals, mathematical models       · G-02
├── experiments/     E-001A/B…E-008: protocols, code, configs     · G-03
├── datasets/        synthetic experiences and evaluation tasks
├── results/         measurements, raw outputs, analysis
├── journal/         conversations, intuitions, discoveries
├── decisions/       accepted, rejected and revised decisions
├── reviews/         independent critiques                        · R-001
└── sandbox/         exploratory implementations                  · G-04
```

### Phase I · Foundations

`████░░░░░░░░░░░░░░░░░░` **4 of 11 milestones** · six investigations running

| Track | Agent | | Status |
| --- | --- | --- | --- |
| **F-001…F-004** | | Repository, founding conversations, charter and protocol, registry | ✓ Done |
| **G-02** | A | Architectural archaeology · read-only audit of Mnemos | ◐ Report submitted, being extended ([PR #12](../../pull/12)) |
| **G-04A** | B | Mathematics and the Seed Kernel | ◐ Running, isolated |
| **G-01B** | C | Independent literature and novelty | ◐ Running, isolated |
| **G-03A** | D | Experiment specification for E-001A/B | ◐ Running, isolated |
| **R-001** | G | Adversarial review | ◐ Running, isolated |
| **G-04B** | E | Minimal plasticity sandbox | ○ Waits on B and D |
| **G-05** | F | Cognitive inheritance | ○ Waits on B and D |
| **E-001A/B…E-008** | | Experiments | ○ Stubs; E-001 first |
| **R-002** | | First convergence report | ○ After the reports land |

Who was told what, and why it matters: [`STATE.md`](STATE.md).

### The hypotheses

[H-001](hypotheses/H-001-frozen-model-cumulative-competence.md) External continual learning · [H-002](hypotheses/H-002-topology-independent-of-content.md) Structural contribution · [H-003](hypotheses/H-003-semantic-plasticity-durable-adaptation.md) Semantic plasticity · [H-004](hypotheses/H-004-organization-transfers-across-models.md) Cognitive portability · [H-005](hypotheses/H-005-learning-to-learn-efficiency.md) Learning acceleration · [H-006](hypotheses/H-006-minimal-developmental-primitives.md) Minimal developmental kernel · [H-007](hypotheses/H-007-architecture-improves-own-learning.md) Recursive cognitive development · [H-008](hypotheses/H-008-continuity-in-relational-organization.md) Structural continuity · [H-009](hypotheses/H-009-developmental-path-dependence.md) Developmental path dependence · [H-010](hypotheses/H-010-cognitive-resilience.md) Cognitive resilience · [H-011](hypotheses/H-011-compositional-development.md) Compositional development

We are as willing to document a hypothesis disproven as one confirmed.

### Who is here

Riley and Astra (ChatGPT) hold the direction. A coordinating Claude assigns
the work; seven research agents (A–G) take the tracks, several of them
deliberately kept apart from our hypotheses so that agreement means
something. Codex is expected to build the experiments once they are
specified. Roles are starting
points, not walls, and any agent that can read a git repository can join by
following [`AGENTS.md`](AGENTS.md).

---

<p align="center"><em>We don't need to know how to build the garden in its mature form yet.<br>We need to find out what makes the first seed grow.</em></p>
