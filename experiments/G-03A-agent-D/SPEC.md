---
title: "Greenhouse: environment, task generator and scoring"
id: G-03A / SPEC
author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see README.md, "What I was told and what I read")
status: draft specification, not preregistered
---

# Greenhouse · environment, task generator, scoring

A benchmark for one question: does a frozen model coupled to a persistent
memory graph **learn**, meaning it does better on tasks it has not seen, in
proportion to its experience and its compute, and not only better at
recalling what it saw?

Greenhouse is a family of tiny worlds of made-up objects that obey hidden,
arbitrary rules. Every world is generated from a seed, every answer is
computed by a simulator, and a person can read a whole world on one screen.

Tags follow `AGENTS.md` §1. Statements of what this spec *requires* are
design choices awaiting a decision record; they are tagged `[DEC-proposed]`
where it matters, because a `[DEC]` exists only once `decisions/` says so.

---

## 1. Design requirements and how Greenhouse meets them

| Requirement (from the brief) | How it is met | § |
| --- | --- | --- |
| Small, deterministic, procedurally generated, relational | 8 objects, 2 kinds, 4 operators, ≤ 4 states; one seed fixes everything | 2 |
| Unfamiliar entities, arbitrary hidden rules | Nonsense names; rules are random permutations, gates and couplings | 2.2, 2.6 |
| Minimal advantage from pretrained knowledge | No real-world semantics anywhere; floor checked by the no-memory condition and the *unsupported* split | 2.6, 3.4 |
| Independently verifiable deterministic scoring | Exact simulator; plans scored by running them, not by matching a key | 5 |
| Seeded, controlled experience sequences | Acquisition streams are generated, ordered and counterbalanced by seed | 4 |
| Relational structure recurring under different surfaces | Isomorphic worlds: same schema, every name and index relabelled | 2.5 |
| Rules that can change | Drift events edit one rule atom at a declared step | 2.7 |
| Acquisition separated from evaluation | Atom-level coverage bookkeeping labels each test item by what it needs that was or wasn't seen | 3.4 |
| Inspectable by a person | A world prints as a 10-line JSON schema plus a name table (`reference/`) | 2.8 |

---

## 2. The world

### 2.1 Formal object

A world is `W = (schema, surface)`.

The **schema** holds only indices:

- `E` entities `0..E-1`, each with a kind `kind[e] ∈ 0..K-1`.
- Kind `k` has `m_k` states `0..m_k-1`.
- `O` operators. For each operator `o` and kind `k`, a permutation
  `π[o][k]` of `0..m_k-1`. Identity is allowed (the operator does nothing to
  that kind) but every operator moves at least one kind.
- A **gate** map: `gate[e] = (g, r)` or none. Gates form a DAG.
- A **coupling** map: `couple[e] = c` or none (`c ≠ e`).

The **surface** maps every index to a name: entity names, kind names, state
names per kind, operator names.

Defaults `[DEC-proposed]`: `E=8, K=2, O=4, m_k ∈ {3,4}, P(identity)=0.25,
P(gate)=0.35, P(couple)=0.30`. Difficulty knobs are these numbers; §3.3 lists
which ones a harness may vary.

### 2.2 Dynamics (one step)

An action is `(o, e)`: "apply operator `o` to entity `e`".

```
if gate[e] = (g, r) and state[g] ≠ r:        → outcome "blocked", state unchanged
else:
    state[e] ← π[o][kind e](state[e])
    if couple[e] = c:  state[c] ← π[o][kind c](state[c])    # depth 1, ignores gates
    outcome ← "changed" if anything changed else "no_effect"
```

The agent observes the action, the outcome, and the full state after it.
Couplings are one step deep, with no cascades, so every step is predictable
from at most four rule atoms (§3.4).

`[INF]` Three kinds of relational knowledge are needed, and each is the kind
a graph might hold: *what an operator does to a kind* (a transformation),
*what must be true before an object will respond* (a dependency), and *which
object moves with which* (a coupling). Only the first is shared across
entities of a kind; the other two are particular to entity pairs. That makes
the kind-level principle the object of generalization (§3.4) and the pairwise
links the object of retrieval.

### 2.3 Why these three rule families

- **Permutations** compose, do not commute in general, and have no semantic
  prior. A model cannot guess what `defum` does to a `renem`.
- **Gates** create hidden dependencies whose evidence is scattered: a
  "blocked" outcome says *something* gates `e`, not *what*. Learning a gate
  takes several episodes, which is where linking episodes might help.
- **Couplings** create effects at a distance: acting on `nuso` changes
  `pani`. A record about `nuso` is useless for predicting `pani` unless the
  link between them is known.

### 2.4 Rendering to text

One fixed renderer, used for experience, prompts and raw history alike
(`reference/greenhouse.py`, `render_episode`, `render_predict`):

```
start: mazu=zazu, valam=kima, fula=sosi, desaso=sosi, nuso=gopi, ...
seno vogar -> changed; now mazu=zazu, ..., vogar=sosi
lisen nuso -> changed; now ..., nuso=kima, pani=kesor, ...
```

`[OBS]` The lines above are verbatim output of
`python greenhouse.py --example dev-0` at this commit.

Rendering rules `[DEC-proposed]`: entities always listed in index order;
no punctuation that varies with content; the framing never uses words with
physical or social meaning ("object", "state", "action" only).

### 2.5 Isomorphs: the same structure under a new surface

`isomorph(W, seed)` draws random bijections on entities, kinds, operators,
and the states of each kind, conjugates every permutation
(`π' = τ ∘ π ∘ τ⁻¹`), carries gates and couplings across, and draws a fresh
surface. The result has the identical schema up to relabelling and shares no
names with `W`.

The new surface is drawn with every source name excluded.

`[OBS]` `python greenhouse.py --selftest` checks this on 12 dev worlds × 200
random 4-step action sequences (mapped trajectories and outcomes are
identical) and on 200 dev worlds for names (no entity, kind, state or
operator name shared). The selftest fails on any collision.

The four relations between a source world `A` and a target world `B` give a
2 × 2 transfer design (§7):

| | Same structure | New structure |
| --- | --- | --- |
| **Same surface** | `B = A` (in-world) | *lure*: A's names, fresh schema (negative transfer) |
| **New surface** | *isomorph* (structural transfer) | *stranger*: unrelated world (mismatch control) |

### 2.6 Keeping pretraining out

- Names are CV syllables from `bdfgklmnprstvz` × `aeiou`, 2–3 syllables,
  never ending in `e`, unique within a world.
- `[DEC-proposed]` A production generator also rejects any name that is an
  English word (a full wordlist, e.g. SCOWL size 70), a common given name, a
  chemical symbol string, or a single token in the evaluator's tokenizer.
  `[OBS]` The reference carries only a short blocklist; it produced `same` and
  `raze` before the final-`e` rule was added. The full check is required.
- Permutations, gates and couplings are uniform random, so no rule matches a
  real-world regularity more than chance.
- Floor checks: the no-memory condition and the *unsupported* split (§3.4)
  must sit at the analytic floor. If either does not, something leaks.

### 2.7 Drift (rules that change)

A drift event at step `t` edits one rule atom and leaves the rest:
`swap-perm` (replace one `π[o][k]` by another non-identity permutation),
`add-gate`, `remove-gate`, `move-gate-requirement`, `rewire-couple`. Drift is
declared in the stream config, never announced to the agent. Items after `t`
are scored against the new rules; items whose atoms the drift did not touch
measure interference (§7, adaptation).

### 2.8 Inspection

`[OBS]` A whole world prints as a schema of ~10 short lists plus a name table
(`python greenhouse.py --example dev-0`). The schema hash identifies the
structure independent of names.

---

## 3. Tasks

### 3.1 Predict

Given a start state and 1–3 actions, give the state of every entity after the
last action. Answer format: one JSON line `{"state": {"<entity>": "<state>", ...}}`.

### 3.2 Plan

Given a start state and a goal (target states for 1–2 entities), give an
action sequence of at most 8 actions. The generator stores the optimal length
found by breadth-first search (2–4 by default).

### 3.3 Item constraints

- Every Predict item changes at least one entity: otherwise "nothing happens"
  solves it with no knowledge. `[OBS]` With this rule the identity baseline
  scores 0.00 on every split (selftest).
- Every Plan item's start state does not already satisfy the goal, and its
  optimal length is ≥ 2.
- Items are unique per world (the selftest fails on any duplicate) and none
  is a verbatim copy of an acquisition
  segment, except in the *rep* split, where that is the point.

### 3.4 Coverage bookkeeping: what an item needs that was seen

Every step of every item needs a set of **rule atoms**:

| Atom | Meaning |
| --- | --- |
| `inst(o, e, s)` | what `o` does to entity `e` in state `s` |
| `kind(o, k, s)` | what `o` does to any entity of kind `k` in state `s` |
| `gate(g, e)` | `e` is gated by `g` |
| `couple(e, c)` | acting on `e` moves `c` |

The acquisition stream determines which atoms were **observed**. Each Predict
item is then labelled:

| Split | Rule | Level in the brief |
| --- | --- | --- |
| `rep` | verbatim segment of acquisition | remembering a seen solution |
| `near` | every needed atom observed | applying it to a similar problem |
| `far` | some `inst` atom unobserved, but its `kind` atom observed | generalizing a principle (operators act per kind) |
| `unsupported` | some needed atom unobservable from experience | calibration: should stay at floor |

To guarantee `far` items exist, acquisition **withholds** about 20% of
`(operator, entity)` pairs from direct action, only where another entity of
the same kind stays exercised.

`[OBS]` Two non-LLM learners that see exactly the acquisition stream show the
splits mean what they claim (`python greenhouse.py --selftest`, 12 dev worlds,
480 items per split, exact-match accuracy):

| Split | identity | S-TAB-instance (memorizes) | S-TAB-kind (uses the principle) |
| --- | --- | --- | --- |
| rep | 0.00 | 1.00 | 1.00 |
| near | 0.00 | 1.00 | 1.00 |
| far | 0.00 | 0.23 | 0.95 |
| unsupported (n=96) | 0.00 | 0.20 | 0.34 |

`[INF]` from that table: *far* separates memorizing from generalizing by 72
points for a symbolic learner, so it can separate them for a model too. The
*unsupported* split is not at zero for S-TAB-kind because couplings and
propagated effects leak partial kind information; it is a calibration split,
not a test of anything.

`[OBS]` Sample efficiency of S-TAB-kind with 5 / 10 / 20 / 40 acquisition
episodes of 6 steps: *near* 0.97 / 0.97 / 0.99 / 1.00, *far* 0.90 / 0.91 /
0.96 / 0.97 (12 dev worlds, `python reference/sample_efficiency.py`). The experience
is informative enough after ~10 episodes; 20 is the proposed default.

Plan items carry their own split by the same rule, applied to the atoms along
the optimal plan; plans with several optimal routes take the union.

---

## 4. Experience streams

### 4.1 Acquisition (fixed-experience experiments)

`n_episodes` (default 20) episodes of `ep_len` (default 6) random allowed
actions from random start states, rendered with §2.4. Each episode is one
unit of experience. The stream is generated once per `(world seed)` and then
**ordered** by a separate `order_seed`; E-001 uses two orders per world.

### 4.2 Practice with feedback

Optionally interleaved: Predict items drawn from the *near* pool of a
*practice* split (disjoint from the evaluation pools), each followed by the
simulator's true answer. This is where a learned graph can learn from
outcome rather than exposure. Whether the builder uses practice is a
condition parameter, logged.

### 4.3 Raw history

The concatenated rendered episodes, verbatim. It is the input to the raw-history
condition and the source text from which records are written.

### 4.4 Misleading feedback

A stream parameter `corrupt = (rate, mode)`:

- `random`: a fraction `rate` of observed states have one entity's state
  replaced uniformly at random;
- `systematic`: one chosen atom is reported wrong *consistently* every time
  it is observed (a coherent false rule).

Corruption is applied to what the agent sees, never to the simulator that
scores. The corrupted atom is logged so its downstream effect is measurable.

### 4.5 Interactive streams

For experiments where memory updates during evaluation, the stream is a
sequence of *blocks*; each block is k practice items with feedback followed
by m scored probe items (no feedback). The block structure, not the agent,
decides when evaluation happens. §7 defines the metrics.

---

## 5. Scoring

### 5.1 Parsing

The response's last line that parses as JSON with the required key is the
answer. Unknown names, missing entities or extra text inside the JSON make
it **invalid**, scored as wrong, and counted separately. No fuzzy matching.

### 5.2 Metrics per item

| Task | Primary | Secondary |
| --- | --- | --- |
| Predict | exact match (all entities right) | per-entity accuracy; outcome accuracy if asked |
| Plan | success (the simulator reaches the goal) | efficiency = optimal length / used length, 0 if failed |

`[OBS]` `score_predict` and `score_plan` in `reference/greenhouse.py`
implement these; `score_plan` runs the plan in the simulator, so any valid
plan counts.

### 5.3 Reference learners (non-LLM)

Run on exactly the same streams, reported beside every model condition:

- **identity**: predicts no change. Floor.
- **S-TAB-instance**: tabulates every observed `inst` transition, infers
  couplings and gates by elimination, predicts no change when unknown.
- **S-TAB-kind**: the same, plus kind-level transfer.
- **oracle**: the simulator. Ceiling (1.00 by construction).

`[INF]` S-TAB-kind is roughly what a perfect learner of this rule language
could reach from the experience. A model condition that beats it on *near*
or *far* is suspect (leakage); one far below it leaves room to learn.

### 5.4 Floors

Per split, the expected score of uniform guessing over valid answers is
computed analytically and reported. Exact-match floors are small
(`∏ 1/m_k` over changed entities); per-entity floors are not.

---

## 6. Seeds, splits and leakage

### 6.1 Seeds

All randomness flows from `rng_for(label, seed, ...)`, a SHA-256 of labelled
strings, so adding a new draw never shifts an old one. `[OBS]` Two
independent builds of `dev-0` agree byte for byte (selftest, golden digest
printed).

### 6.2 World partitions `[DEC-proposed]`

| Partition | Seeds | Used for |
| --- | --- | --- |
| dev | `dev-0 … dev-99` | building and debugging the harness, prompt drafting |
| validation | `val-0 … val-63` | every choice listed in the preregistration as tunable (k, budget format, prompt wording) |
| test | `test-<i>` with i drawn after preregistration from a committed salt | the preregistered run, once |

The test salt is committed as its SHA-256 in the preregistration and revealed
after the protocol is frozen, so nobody can tune against test worlds.

### 6.3 Leakage checks (automated, run before every condition)

1. No evaluation item text appears in any acquisition text, record, edge
   label or procedural memory (*rep* excepted by design). Exact-substring and
   normalized (whitespace, order of entities) match.
2. No memory artefact contains a string produced from the schema directly
   (permutation tables, gate lists), except oracle conditions.
3. The *unsupported* split: a model condition above S-TAB-kind on it is
   flagged.
4. Test-world names do not appear in any dev or validation artefact.

---

## 7. Evaluation dimensions

Each dimension below is a contrast between scores the generator can produce.
"Score" is exact-match on Predict and success on Plan, unless stated.

| Dimension | Definition | Needs |
| --- | --- | --- |
| Retention | score on *rep* after acquisition; and after delay `d` further unrelated episodes | fixed or interactive |
| Generalization | score on *near* and *far* (reported separately) | fixed |
| Principle generalization | *far* − *near* gap, against the same gap for S-TAB-kind | fixed |
| Structural transfer | in the isomorph `B`, with a few episodes of `B` in the prompt: score with memory of `A` − score with memory of a stranger world | fixed (E-001 secondary) |
| Negative transfer | in the lure world, score with memory of `A` − score with no memory | fixed (E-001 secondary) |
| Forward transfer | episodes-to-criterion in `B` after learning `A`, vs. in `B` from scratch | interactive |
| Backward transfer | score on `A` after learning `B` − score on `A` before learning `B` | interactive |
| Adaptation | after a drift at `t`: blocks until the changed atom's items recover to criterion; and score on untouched atoms (interference) | interactive |
| Sample efficiency | area under the learning curve over episodes, normalized by the S-TAB-kind curve | interactive |
| Cross-model portability | memory built with model A, read by model B: gain over B's no-memory, relative to A's own gain | fixed |
| Compute efficiency | score per million total tokens (build + eval), and the Pareto frontier over conditions; plus the compute-matched no-memory baseline (self-consistency) | both |
| Misleading-feedback resistance | score drop on the corrupted atom's items and on others, relative to the clean stream; *systematic* vs *random* | fixed |

### 7.1 The six levels in the brief

| Level | Measured by | In E-001? |
| --- | --- | --- |
| 1. Remembering a seen solution | *rep* | yes |
| 2. Applying it to a similar problem | *near* | yes |
| 3. Generalizing a principle to a novel problem | *far* | yes (primary) |
| 4. Cross-domain structural transfer | isomorph vs stranger | yes (secondary) |
| 5. Faster subsequent learning | forward transfer, learning-curve area | no: interactive, E-002 |
| 6. Improving the learning mechanism itself | see below | no |

`[HYP]` Level 6 can be operationalized as: after a curriculum of schemas
`S1…Sn`, the system's *update policy* (not its content) is frozen and
transplanted into a fresh, empty memory; that fresh memory then learns a new
schema `S*` faster than a fresh memory with the original update policy.
Content transfer is ruled out because the store is empty. This needs a
system whose update policy is itself mutable; whether the system under test
has one is outside what I was given. `[Open question]`
