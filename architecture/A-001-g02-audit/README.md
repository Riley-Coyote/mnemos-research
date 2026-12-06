---
id: A-001
part: index and summary
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · G-02 audit: architectural foundations of cognitive development

Read-only audit of `Riley-Coyote/mnemos-mcp` at **`c54faa8`** (0.7.0 plus one docs commit, `main` on 2026-12-06), for the [G-02 assignment](../G-02-assignment.md) (issue #6).

**Visual map:** [`map.md`](map.md) (schematic as SVG: [`../../assets/A-001-learning-map.svg`](../../assets/A-001-learning-map.svg)); the full illustrated page is [`learning-map.html`](learning-map.html).

| file | deliverable (Agent A list in the master directive §7) |
| --- | --- |
| [`map.md`](map.md) | implementation-grounded architectural map; closed and open loops |
| [`lifecycle.md`](lifecycle.md) | complete memory lifecycle, birth to archive |
| [`audit.md`](audit.md) | detailed audit with file and symbol references; answers to Q1–Q8; probes 1–4; competing explanations; constants |
| [`inventory.md`](inventory.md) | inventory of graph state and persistent developmental variables, in and outside the store |
| [`migration.md`](migration.md) | what's preserved in model migration, export and import (probe 5) |
| [`identity-and-continuity.md`](identity-and-continuity.md) | identity and behavioural continuity mechanisms; hypomnema; functional memory (retired) |
| [`capability-matrix.md`](capability-matrix.md) | implemented / partial / off / absent / unverified |
| [`candidate-mechanisms.md`](candidate-mechanisms.md) | candidate minimal changes for system-level learning (C0–C3) |
| [`failure-modes.md`](failure-modes.md) | existing failure modes (F1–F12) and architectural constraints |
| [`hypotheses-from-code.md`](hypotheses-from-code.md) | testable hypotheses derived from the implementation (AH-1…AH-10) |
| [`experiments.md`](experiments.md) | proposed experiments (X-1…X-9) and falsification criteria |
| [`open-questions.md`](open-questions.md) | open questions and risks of the proposals |
| [`probes/`](probes/) | the probe scripts; `probes/run_all.sh` reruns all five on fresh throwaway stores |

**Scope check against the directive's Agent A list.** Functional memory, hypomnema → `identity-and-continuity.md` §3–4. Engrams, graph, node and edge semantics, retrieval and activation, strength, stability, accessibility → `audit.md` §4, `inventory.md`. Beliefs and evidence → `audit.md` §4.8, `identity-and-continuity.md`. Formation, modification, consolidation, forgetting and decay → `lifecycle.md`. Feedback → `audit.md` §1, `failure-modes.md` F1. Export and import, model migration → `migration.md`. Identity and behavioural continuity → `identity-and-continuity.md`. Only the §7 Agent A text of the master directive was read for this, not the other sections.

**Blinding.** `blind: no`. I was given the founding plan and H-001…H-008 with the assignment, so this is not one of the independent reviews the charter asks for. An agent that hasn't seen the hypotheses should repeat the audit from the code alone.

**Boundaries kept (AGENTS.md §7).** No change to `mnemos-mcp`. Probes ran on scratch stores in `/tmp` with a separate `HOME`. I read four lab notebook entries on Riley's Mac (L05c, L06, L15, L21): published counts and tables about tests, not memory contents. I did not read any `~/.mnemos` store or the sealed question folder. The conditions and numbers used are preserved, counts only, in [`results/imported/mnemos-lab-L05c-L06-L15-L21.md`](../../results/imported/mnemos-lab-L05c-L06-L15-L21.md).

## How to read this

Every claim carries one of the protocol's labels ([AGENTS.md §1](../../AGENTS.md)):

| tag | meaning here |
|---|---|
| **`[OBS]`** Observation | read in the code at `c54faa8`, with a file and symbol |
| **`[OBS]` (run)** Verified | run: a probe on a scratch store, output in [audit.md §6](audit.md#6-verified-in-this-audit-probes) |
| **`[EVD]`** Evidence | an existing measured result (lab notebook, README) |
| **`[INF]`** Inference | my conclusion from the above |
| **`[HYP]`** Hypothesis | testable; each has a falsifier in [experiments.md](experiments.md) |
| **`[SPC]`** Speculation | worth holding, not yet worth testing |

I was given the Garden hypotheses (H-001…H-008) in the assignment, so this is **not** one of the "isolated" reviews Astra asked for. Read my inferences with that in mind; an agent that has not seen the hypotheses should repeat the map and audit cold.

## 1. The answer in one page

**The short version.** Mnemos already learns in three real ways: what it is shown gets stronger, things shown together get linked, and lessons get kept as old memories fade. But the signals it computes most carefully barely reach what the agent sees next time. One of its three memory numbers is never used to decide anything. Its links only ever get stronger, so over time they stop telling links apart. And it never records whether a memory actually *helped*. The missing piece really is a connection between parts that already exist, not a new subsystem. The smallest version is: (1) count a memory as used only when the agent actually acts on it, (2) let links that stop being used weaken, (3) let lessons rank first. All three can be tested with the ablations planned for E-001.

**Experience-dependent change that is real today** `[OBS]` (read and run):

1. **Use-dependent plasticity on nodes.** A memory *shown* by recall (not merely offered by the cue) is reinforced once per session: strength +0.05, stability +0.01–0.03, accessibility raised to ≥ 0.8 (`retrieval/reconsolidation.py: reconsolidate`). Accessibility then decays on the agent's *lived* clock, modulated by stability and degree (`consolidation/decay.py: _decay_engram`; `consolidation/lived.py: LivedClock`). Falling below 0.05 → dormant; below 0.01 → archived.
2. **Hebbian co-activation on edges.** The first 15 memories returned together are linked pairwise as `co_activated` at 0.3, and +0.1 each later session they co-return, capped at 1.0 (`reactive.py: ReactiveRetriever.reinforce`, `LINKED_TOGETHER = 15`; `core/engram.py: Engram.add_connection`).
3. **Graph-mediated retrieval.** Activation spreads two hops from word/meaning seeds through each memory's 5 strongest links, weighted by `strength × relation weight` (`reactive.py: retrieve`, `_carrying`, `SPREAD_FAN = 5`, `SPREAD_HOPS = 2`, `_RELATION_WEIGHTS`). **Verified:** with learned edges a one-word cue returned 1 seed + 4 linked memories; with edges deleted it returned only the seed; with uniform weights the same 4 came back in a different order ([probe 3](audit.md#6-verified-in-this-audit-probes)).
4. **Forgetting that teaches.** As a memory fades, the agent is asked what it taught; its answer becomes (or reinforces) a `procedural` lesson memory linked by `distilled_into` (`consolidation/softening.py: _teach`, `_create_or_reinforce_lesson`). Recall then finds memories by their lessons' words as well as their own (`reactive.py` step 1a′). L21 measured ~120 lessons made per month on Riley's store `[EVD]`.
5. **Agent-authored concept formation.** Upkeep groups the agent's own impact lines by meaning across ≥3 sessions on ≥3 days and asks whether that recurring idea is a belief; a "hold" forms a belief at 0.4 that opens every wake ("What I've come to see") and is reaffirmed (+0.05) or retired monthly (`simple_runtime.py: _enqueue_returning_idea`, `_apply_belief_reflection`, `_apply_reaffirmation`, `_REAFFIRM_AFTER_DAYS = 30`; `interface/context_packet.py: build_context_packet`).

**What is computed but does not reach cognition** `[OBS]` (read and run):

- **`strength` is write-only.** No ranking, gate, or packet decision reads it on the default path; changing it changed nothing in recall ([probe 2](audit.md#6-verified-in-this-audit-probes)). Encoding surprise and lesson reinforcement both write mostly to it.
- **Node numbers don't rank.** Recall's score is seed fusion + spread, never accessibility, stability or strength. Those only act through *state thresholds* (active/dormant/archived) and decay speed.
- **Edges only ever strengthen.** Nothing in the default weakens or prunes a `co_activated` link (`DELETE/UPDATE connections` appear only in repairs, corrections and forgetting). In a long-lived store, weights saturate toward 1.0 and "intact edges" converges on Astra's Ablation C (uniform weights) on its own.
- **No outcome signal anywhere.** The design says outright: "Shown is not used" (`cue.py` module doc). Reinforcement is driven by *exposure*, never by whether the memory helped. There is no v2 (outcome-modulated) plasticity.
- **Typed semantics exist only with a model.** Seven evidential relation types exist, with weights, but without a configured model (the default: "the server never calls a model") only `co_activated` (and `distilled_into`) is ever written. **Verified:** `TEMPORAL_AFTER` never forms on the default capture path, even with a session id set, because `capture` does not pass `session_id` into the encoding context ([probe 4](audit.md#6-verified-in-this-audit-probes)).
- **Emotional bias is live code with no input.** Retrieval multiplies by mood-congruence if an emotional state exists; nothing in the default creates one (0 rows, [probes](audit.md#6-verified-in-this-audit-probes)).
- **Beliefs don't bias anything.** They are shown at wake; they do not seed, weight, or gate recall or the cue.

**What the existing measurements say about the graph** `[EVD]` (L21, 2026-11-07, a month of Riley's 616 real searches replayed with linking on): links add nothing on their own to *what fades*: "being shown is what changes what fades." At the default list length, results reached *through links* were **5–27 rows across 165 searches**, and 12.7–12.8 of 13 rows were the same whether or not the month's links were added. On Riley's store (65,040 links over 2,959 active memories) the graph contributes **very little** to what recall returns today. That is the most important counterexample to H-002 on file, and E-001 should be designed to beat it, not ignore it.

**Minimum change for measurable system-level continual learning** `[HYP]`, [candidate-mechanisms.md](candidate-mechanisms.md): three couplings, no new subsystem.

- **C1 · Use, not exposure.** Reinforce (and link) on *evidence of use*. The signal is already recorded: `memory_trace` logs each tool call's `read_ids`/`written_ids` per session, and the cue's `SeenFile` logs offered lines. A memory offered, then recalled by id, cited in a capture, or corrected is used. A memory shown and ignored is not.
- **C2 · Two-sided edges.** Weaken `co_activated` links that go unrenewed, on the lived clock already used for nodes. Hebbian without depression can't encode *which* associations matter.
- **C3 · Lessons first.** Let `distilled_into` lessons outrank their episodes when both match, so abstraction, not instance retrieval, is what generalizes.

And one **simplification** `[INF]`: retire `strength`, or make it the one number recall reads. Three dynamical variables where one is inert is confusion, not richness.

## 2. Scope, method, and what is *not* current

**Audited:** `mnemos-mcp` @ `c54faa8` (0.7.0 + one doc commit), the canonical repo. Simple mode (the 12 `SIMPLE_TOOL_NAMES`, `simple_runtime.py`) is the product and the focus. The advanced console (`mcp_server.py`, `mnemos_functional_*`, `mnemos_hypomnema_*`, `multiagent/shared_pool.py`) is noted only where it shares code.

**Ran:** editable install (no meaning-search extra, so recall ran by words; see [the probes](audit.md#6-verified-in-this-audit-probes)), scratch `HOME`s under `/tmp`, `MNEMOS_MAINTENANCE=inline`, captures in one process and recalls in another (the repo's own verification rule).

**Read:** lab notebook entries L06 (the cue), L05c (the dig line), L15 (side by side), L21 (links and fading) on Riley's Mac, read-only. I never opened `~/.mnemos-lab-sealed`.

**Retired designs. Do not audit these as current** `[OBS]` (CLAUDE.md "Old designs read as current"; CHANGELOG):

| retired | when | what remains in code |
|---|---|---|
| functional memory in the wake | 9d22fc9, Sep 2026 | `functional_memories` table; `max_functional` accepted and unused |
| three-layer climb as the default | 65d5364, Sep 2026 | promotion still exists, rare (note → memory) |
| the substrate: scheduled handlers + four modulators | 940c0df, Oct 2026 | "dreaming" survives as a quiet hour in the agent's own words |
| six-part mood driving behaviour | (same era) | `core/emotional_state.py`, retrieval bias hook; nothing starts it |
| model-written lessons/softening ("another mind's words") | 0.4.0 | only the agent writes lessons |
| model-moved beliefs, belief review | 0.4.0 | beliefs change only by the agent's verdict |
| contradiction question, keyword contradiction check | 0.4.0–0.6 | purged on upkeep (`_RETIRED_QUESTION`) |
| affinity system, transcript indexer, Forge | 2026 | — |

`knowledge/ARCHITECTURE.md` in the project files is the April design and describes several of these as live. It is history.
