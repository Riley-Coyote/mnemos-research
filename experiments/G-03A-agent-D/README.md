---
title: "G-03A · Agent D · experimental methodology and benchmark specification"
author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud), Claude projects thread "Specify the first learning experiment"
date: 2026-12-06
blind: no (partial exposure, listed below)
status: proposal for review; nothing here is preregistered or decided
---

# G-03A · Agent D · how to tell learning from recall

A specification for the first experiment of the Garden Initiative, E-001, and
for the benchmark it runs on. It asks whether a frozen model coupled to a
persistent memory graph **learns**, meaning it improves on tasks it has not
seen relative to its experience and compute, and not only recalls better.

This is a specification, not the harness. A small reference generator is
included so that the claims about the environment can be checked, not
assumed.

![E-001 pipeline](assets/e001-pipeline.svg)

## The files

| File | What it holds |
| --- | --- |
| [`SPEC.md`](SPEC.md) | **Greenhouse**, the environment: worlds, rules, rendering, tasks, splits, experience streams, scoring, seeds, leakage checks, all evaluation dimensions |
| [`E-001-DESIGN.md`](E-001-DESIGN.md) | The build, the 14 E-001A conditions and 9 E-001B variants, the confound-control table, portability, fixed vs interactive |
| [`ANALYSIS-PLAN.md`](ANALYSIS-PLAN.md) | Units, four primary contrasts, SESOI and equivalence, power, secondary analyses, gates, pilot, interpretation matrix |
| [`PREREGISTRATION-TEMPLATE.md`](PREREGISTRATION-TEMPLATE.md) | The form `experiments/E-###/PROTOCOL.md` fills in before any test data |
| [`COMPUTE-AND-REPRO.md`](COMPUTE-AND-REPRO.md) | Calls and tokens, where to cut, what every run must record |
| [`CODEX-BRIEF.md`](CODEX-BRIEF.md) | Implementation brief for the engineering agent: layout, adapter interface, CLI, acceptance tests |
| [`reference/`](reference/) | `greenhouse.py` (generator, simulator, scorer, symbolic learners), `power_sim.py`, `compute_estimate.py`, `sample_efficiency.py`, `make_figures.py` |

## The design in one page

**Environment.** `[DEC-proposed]` Greenhouse worlds: 8 made-up objects of 2
kinds, 4 made-up operators. Each operator permutes the states of each kind
(arbitrary permutations), some objects are *gated* by another object's state,
some are *coupled* so acting on one moves another. Everything is generated
from a seed; a simulator scores every answer. Isomorphic worlds carry the same
structure under entirely new names, which makes structural transfer and
negative transfer measurable.

**Separating levels of learning.** Each test item is labelled by which *rule
atoms* it needs and whether acquisition showed them:

- *rep*: a verbatim piece of experience (remembering);
- *near*: every needed atom was seen (applying);
- *far*: an operator was never seen acting on this object, only on others of
  its kind (generalizing a principle);
- *xfer*: the same structure under new names (structural transfer);
- *neg*: the old names on new rules (negative transfer).

`[OBS]` Two symbolic learners that see exactly the same experience confirm the
split does what it claims: on *far*, the one that memorizes scores 0.23 and
the one that uses the kind principle scores 0.95; both score 1.00 on *near*
(`python reference/greenhouse.py --selftest`, 12 dev worlds, 480 items per
split).

**E-001 is fixed-experience.** One memory snapshot per world and order is
built by the system under test, frozen, then read under every condition. All
graph conditions read the *same records*.

- **E-001A, retrieval-mediated:** the condition decides which records enter
  the prompt (records only, same budget, same order rule).
- **E-001B, direct structural:** records, order and budget identical; only
  the relational information shown beside them varies.

**Primary contrasts** (Holm, world as the unit, 40 worlds): intact vs
flattened, intact vs rewired, intact vs vector retrieval (all on *far*), and
accurate vs shuffled relations in E-001B. `[OBS]` Simulated power ≈ 0.92 for
a 6-point difference (`reference/power_sim.py`; variance parameters are
guesses until the pilot).

**Gates before any test data:** the model must be able to use the true rules
when told them (C10), perfect selection must help (C9), the no-memory floor
must hold, no leakage, budgets matched.

**Compute.** `[OBS]` About 316k calls, 565 M input and 79 M output tokens for
one evaluator model at the proposed sizes (`reference/compute_estimate.py`);
a pilot is 3,360 calls. Cuts are listed in order.

## What this work established, by classification

- `[OBS]` The reference generator is deterministic (two builds byte-identical,
  golden digest printed by the selftest).
- `[OBS]` Isomorphs behave identically under the mapping on 12 worlds × 200
  random sequences, and share no names over 200 worlds.
- `[OBS]` Split semantics: table above. `[OBS]` S-TAB-kind reaches 0.90 on
  *far* after 5 episodes and 0.96 after 20 (`reference/sample_efficiency.py`).
- `[OBS]` The reference name filter is too weak alone: before adding a rule,
  it produced the English words `same` and `raze`. A full wordlist check is
  required in production (SPEC §2.6).
- `[OBS]` Requiring every Predict item to change something brings the
  no-change baseline to 0.00 on every split; without it, it scored 0.29–0.39
  (both observed in the selftest, before and after the change).
- `[INF]` E-001 is powered for 6 points (0.92), not 5 (0.77). Finer claims
  need more worlds, not more items, under the assumed variance structure.
- `[HYP]` Level 6 of the brief (improving the learning mechanism itself) is
  measurable as a transplant of the update policy into an empty store
  (SPEC §7.1). Not part of E-001.

Everything tagged `[DEC-proposed]` is a proposal; none is a `[DEC]` until a
record in `decisions/` says so.

## Open questions

- What the system under test's graph is: directed or not, labelled or not,
  what a weight means, whether recall can run over an injected snapshot.
  Several conditions are N/A or not depending on this, and I was told not to
  read the code.
- Which models: builder, evaluator, and the second evaluator for
  portability. I recommend an open-weights model for the second.
- The budget holder and the ceiling (COMPUTE-AND-REPRO §1).
- Whether practice with feedback belongs in the build. It gives
  outcome-driven mechanisms something to act on; it also makes the build
  less "pure exposure". I included it, logged as a parameter.
- Whether 2 episodes in the prompt is the right amount of target-world
  evidence for *xfer* and *neg*. Tune on validation.

## What I was told and what I read

**The brief**, verbatim as I received it from the project's coordinating
session on 2026-12-06:

> You are Agent D, track G-03A (experimental methodology and benchmark
> specification). ISOLATION: do not read the architecture/, literature/,
> algorithms/, reviews/ or hypotheses/ content in Riley-Coyote/mnemos-research
> or other agents' branches; do not read mnemos-mcp code. Record in your report
> exactly what you were told (this brief). Write a specification, not a large
> implementation (a later engineering agent, e.g. Codex, will build it).
>
> Context: we're testing whether a frozen foundation model coupled to a
> persistent external memory graph (records plus learned weighted links) shows
> genuine learning, i.e. improvement on unseen tasks relative to experience and
> compute, not just better recall.
>
> Environment requirements: small, deterministic, procedurally generated
> relational-learning world; unfamiliar entities and arbitrary hidden rules
> (e.g. hidden dependencies, transformation rules, operation sequences with
> observable consequences); minimal advantage from pretrained knowledge;
> independently verifiable deterministic scoring; seeded; controlled experience
> sequences; relational structures recurring under different surface forms;
> rules that can change; acquisition experiences separated from held-out
> evaluation. Small enough that a person can inspect everything.
>
> Evaluation dimensions: retention, generalization, structural transfer,
> adaptation, forward/backward/negative transfer, sample efficiency,
> cross-model portability, compute efficiency, resistance to misleading
> feedback. Distinguish: remembering a seen solution; applying it to a similar
> problem; generalizing a principle to a novel problem; cross-domain structural
> transfer; faster subsequent learning; improving the learning mechanism
> itself.
>
> Control confounds: retrieval token budgets, total inference compute, extra
> model calls, sampling variability, prompts, tool access, context length,
> prior exposure, memory content, eval leakage, order effects, embedding model
> differences, graph size/density, information introduced during graph
> construction. Validation set for selection, separate held-out test;
> fixed-experience vs interactive experiments treated differently.
>
> First experiment E-001 has two parts. E-001A retrieval-mediated: graph
> conditions decide what's retrieved, budgets matched. E-001B direct
> structural: identical selected records in identical order and budget,
> varying whether accurate, absent or perturbed relational info accompanies
> them. Conditions: no memory; raw history retrieval; vector retrieval;
> natural-language procedural memory; intact learned graph; flattened graph;
> degree-preserving rewired; standardized weights; removed/disrupted relation
> semantics.
>
> Deliverables: environment spec, task generator spec, scoring protocol,
> baselines, conditions, statistical analysis plan, preregistration template,
> compute estimate, reproducibility requirements, implementation brief for
> Codex. Tag claims as Observation, Evidence, Inference, Hypothesis,
> Intuition, Speculation, Decision or Open question. Commit to
> Riley-Coyote/mnemos-research in experiments/G-03A-agent-D/ on your own
> branch and open a PR (Riley merges); start the PR body with the attribution
> lines from your session context. Diagrams welcome.

**What I read in this repository:** `README.md` (which lists the titles of
H-001…H-008), `AGENTS.md`, `STATE.md`, `experiments/README.md`,
`experiments/E-001/README.md` (the founding sketch, which names H-001, H-002,
H-004 and an earlier condition list), `datasets/README.md`, and the banner SVG
for its palette. I did **not** open `hypotheses/`, `literature/`,
`architecture/`, `journal/`, `CHARTER.md`, any other branch, or any
`mnemos-mcp` code.

**Exposure through project memory.** The project's shared notes, loaded
automatically at the start of my session, include a one-paragraph summary of
the G-02 architecture audit's headline: that the system under test forms links
by exposure (shown together → linked) rather than by outcome, that edges
never weaken, and that a `strength` field is read by nothing. I read it before
designing. It may have influenced two choices: adding practice items with
feedback to the build (so an outcome-driven mechanism, if one exists, has
something to act on) and the retrieval-identity check (so a property the
recall ignores shows up as a non-distinct condition instead of a null). I
believe both are right regardless, but this work is **not blind** to G-02 and
should be weighed that way.

## How to check it

```bash
cd experiments/G-03A-agent-D/reference
python3 greenhouse.py --selftest      # determinism, isomorphs, split table, golden digest
python3 greenhouse.py --example dev-0 # one world, one episode, one item, as text and JSON
python3 sample_efficiency.py          # S-TAB-kind by amount of experience
python3 power_sim.py                  # power table (needs numpy)
python3 compute_estimate.py           # calls and tokens
python3 make_figures.py               # redraws assets/
```

Python 3.10+; everything but `power_sim.py` is standard library.
