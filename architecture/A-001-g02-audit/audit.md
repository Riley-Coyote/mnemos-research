---
id: A-001
part: detailed audit
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Detailed audit

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`, with file and symbol; `[OBS] (run)` was also run against a throwaway store (probes in [audit.md §6](audit.md#6-verified-in-this-audit-probes)); `[EVD]` is an existing measured result.

## 4. Lifecycle audit, with file and symbol references

### 4.1 Capture and encoding
- `[OBS]` `simple_runtime.py: MnemosRuntime.capture` → `encoding/encoder.py: Encoder.prepare` → `store/sqlite_store.py: save_capture_pair` (note in `hypomnema_entries` + engram in one transaction). `capture_pair` (`sqlite_store.py:4395`) is the pairing rule.
- `[OBS]` Classification is lexical: `_classify_kind`, `_classify_domain`, `_simple_tags` (`simple_runtime.py:1242–1285`). `importance` maps to confidence/salience (`_importance_scores`).
- `[OBS]` **Impact** (what it changed) is only the agent's; empty stays empty and is asked later (`_enqueue_impact_reflections`). This is the system's richest learning signal: a first-person statement of consequence. It is used for lesson words and returning-idea detection, not for ranking.
- `[OBS]` **Surprise without a model** = structural novelty: `1 − max overlap coefficient` against the 12 nearest FTS neighbours, capped at 0.6, only once the store holds `_NOVELTY_MIN_STORE` memories (`Encoder._structural_novelty`). It raises `strength` (+0.15·s) and `stability` (+0.10·s) (`prepare`, l.331–335). Only the stability share has any downstream effect (slower decay).
- `[OBS]` (read and run) Encode-time links: `Encoder._discover_connections` writes `co_activated` (0.3 + 0.1·tag overlap, ≤0.8, `formed_by="encoding_no_llm"`) to FTS neighbours sharing distinctive words. With a model: typed relations. Same-session `TEMPORAL_AFTER` requires `encoding_context.session_id`, which `capture` never passes, so **it never forms** `[OBS]` (run).

### 4.2 Store
- `[OBS]` One SQLite per agent (`~/.mnemos/<agent>.db`). Tables (`sqlite_store.py:438–809`): `engrams`, `connections (source_id,target_id,relation,strength,formed_at,formed_by)`, `versions`, `session_reinforcements`, `beliefs`, `hypomnema_entries`, `reflection_queue`, `memory_trace`, `journal_entries`, `notes`, `lived_days`, `archive`, `consolidation_log`, `emotional_state_history`, `agent_identity`, `functional_memories` (legacy), `meta`. Embeddings are in a side index keyed by `(item_id, model_name, part)` and are rebuildable (`store/embedding_index.py`, `PASSAGE_SCHEME = 3`).
- `[OBS]` Scope is `agent_id / person_id / project_scope`, resolved only by `simple_scope.py: resolve_scope`.

### 4.3 Wake (the SessionStart packet)
- `[OBS]` `interface/context_packet.py: build_context_packet`. Sections: beliefs (≤6) → handoff whole → other notes (3 days) → newest impacts (≤5, `_changing`) → returning ideas (≤2) → standing marks (≤5) → one question → while-away → ids. ≤ 8,000 chars plus the handoff.
- `[INF]` The wake is selected by **recency and the agent's own marks**, not by graph structure or node strength. It is the strongest channel into future cognition (every session, prefix position) and the one least shaped by the dynamics. That matters for H-002/H-008: if relational organization carries continuity, it currently has no path into the wake.
- `[OBS]` It voices memory as "I" for the resident model line and as a colleague's for a guest (`resident_model`, `reader_voice`; `authorship.py: model_line`, `same_mind`). Opus 5.5 and Opus 6 are one mind; Sonnet is a guest.

### 4.4 Cue (UserPromptSubmit)
- `[OBS]` `cue.py` + `simple_runtime.py: cue_memories`. Recall's own ranking, top `CUE_POOL = 10`, gated by cosine ≥ `CUE_FLOOR = 0.40` (or ≥ 0.25 with a rare shared word), ≤3 lines, never twice a session. Optional external judge Jev, off by default (`jev.py`).
- `[OBS]` **The cue never reinforces** ("Shown is not used"). Recall-by-id afterwards does.
- `[EVD]` L06: the cue restored "new situations with an old lesson" from 25% to 50% (3/12 → 6/12, n small). Memory then reached the agent *without being asked*, which L05c showed instructions alone could not achieve.

### 4.5 Recall and resonance
- `[OBS]` `retrieval/reactive.py: ReactiveRetriever.retrieve`. Seeds: memory words (bm25, active + ≤10 dormant), lessons' words, notes' words, meaning (cosine ≥ `MEANING_FLOOR = 0.35`). RRF fusion (words 0.3, meaning 0.5, k=60). Seed activation = fused/best.
- `[OBS]` Resonance: ≤2 hops, each newly lit memory shares activation among its top-5 links (both directions) ∝ `strength × _RELATION_WEIGHTS[relation]`; arrivals summed before floor (`threshold·0.5`); dormant can be lit (and woken) but doesn't relay; a linked memory can match but never outrank the best seed.
- `[OBS]` Final score = activation (× emotional bias if a state exists). **No node variable enters the score.** Confidence floor 0.3 filters.
- `[OBS]` (run) probe 2: setting one result's strength/stability/accessibility to ~0 and another's to 1.0 left the order unchanged.

### 4.6 Reconsolidation (the plasticity rule)
- `[OBS]` `retrieval/reconsolidation.py: reconsolidate`. Once per (session, memory) (`claim_return`, `session_reinforcements`): `access_count++`, strength +0.05, stability + min(0.03, 0.01·(1+0.5·ln(1+n))) + min(0.01, 0.002·degree), accessibility ≥ 0.8, `co_activated` links to the first 15 co-returned. No version written.
- `[INF]` This is **exposure-Hebbian**: correlation of *being displayed together*, with a rate limit per session. It's well engineered against runaway (session cap, 15-cap from L21). It carries no information about relevance beyond what ranking already used to choose the list. It partly reinforces its own ranking (a feedback loop; see Q7).

### 4.7 Upkeep (`consolidation/daemon.py: ConsolidationDaemon.run_cycle`, via `simple_runtime.py: maintain`)
Runs every 4h and 03:00, and in the background after captures (gated). Shallow cycle, no model on the default install:
1. **Connection discovery** (`connection_discovery.py: run_connection_discovery`): up to 50 under-connected (< 10 links) active memories; candidates by meaning ≥ 0.7 and/or distinctive-word overlap ≥ 0.3; without a model, `co_activated` (0.3 + 0.1·tag overlap, ≤ 0.8), at most 5.
2. **Decay** (`decay.py: run_decay_pass`): `effective = 0.01·e^(−3·stability)·(1 − 0.5·min(1, 0.2+0.2·ln(1+deg)))`; accessibility ×= e^(−effective·h); strength loses 1/10 that; stability **grows** +min(0.005, 0.002·ln(1+deg)) per cycle for degree ≥ 3; floors for `foundational` (0.5), `active_project` (0.6), and recency (0.4 for 72 lived hours). Hours are **lived** hours (days the agent did anything), capped per cycle by time since the last one. Standing memories are skipped.
3. **Identity** (`reflection.py: run_identity_pass`): topology profile of agent-written memories → `agent_identity`. Not read by the wake.
4. **Softening** (`softening.py: run_softening_pass`): fading memories → ask the agent what it taught (or, for facts, "is it still true?", `_STILL_TRUE_QUESTION`); an answered impact → lesson engram (`procedural`, high stability) via `distilled_into`, merged with an existing lesson when they say the same thing (`_same_lesson`, `_same_words`).
5. Deep only (needs a model): reflection pass, which writes nothing.
Then: `_promote_candidates` (note revised by the agent and recalled in >1 session → memory, ≤3/cycle); enqueue impact, lesson, belief-reaffirmation and returning-idea questions (≤1 shown per wake).

- `[INF]` Stability growth by degree each cycle is a **structural consolidation rule**: topology → persistence. With exposure-Hebbian linking this makes "shown together often" ⇒ "never forgets". L21 `[EVD]`: linked shown memories went from median stability 0.16 → **1.0** in one month (33 cycles/lived day on that Mac; ~7 on a normal install).

### 4.8 Belief revision and correction
- `[OBS]` Beliefs (`core/belief.py`) form only from an agent "hold" verdict (0.4), move ±0.05 or retire on monthly reaffirmation, never by a model. `mnemos_correct` reaches note and memory together (`_replace_pair`, `_retire`); old content stays in `versions` / `content_at_encoding`. Lineage `supersedes` exists in the dataclass.
- `[INF]` Belief revision is **deliberative and sparse**: high integrity, low bandwidth (≤1 question a wake). It is the system's most explicit "learning about itself" mechanism, and it's entirely gated by the agent choosing to answer.

### 4.9 Persistence and portability
- `[OBS]` Everything that matters is text + scalars in one SQLite file; vectors rebuild from text under any embedding model. `backup.py` does verified backup/restore. `companion/export.py` reads memories *with their ties* (connections) read-only for the page. `interface/openclaw_export.py` exports beliefs, identity summary and emotional state as markdown. Shared memory (`shared_memory.py`) carries author model per row.
- `[OBS]` What does **not** carry: embeddings across embedding models (rebuilt, so meaning-neighbours and meaning-found links may differ); session-reinforcement claims (session ids); the cue's warm socket; quiet-hour schedules outside Claude Code/Hermes.
- `[INF]` Model migration is *by design* a change of **voice, not of content**: a different model line reads the same graph as a guest ("a colleague left this"). Whether behaviour transfers is therefore confounded by framing. That is a lever for H-004 experiments ([experiments.md](experiments.md), X-4), and a risk if ignored.

## 5. Answers to the eight questions

### Q1 · Which mechanisms already support experience-dependent change in future cognition?
| mechanism | changes | reaches future cognition via | status |
|---|---|---|---|
| reconsolidation (node) | strength, stability, accessibility, state | state only: active seeds/relays; dormant limited (≤10 seeds), archived out | **implemented** `[OBS]` (read and run) |
| co-activation linking (edge) | `co_activated` edges, +0.1/session | resonance in recall and cue | **implemented**; small effect at default (L21) `[OBS]` (read and run) `[EVD]` |
| encode-time + upkeep linking | `co_activated` by word/meaning overlap | resonance | **implemented** `[OBS]` (read and run) |
| degree → stability → slower decay | stability | what stays active | **implemented** `[OBS]` `[EVD]` |
| lived-clock decay → dormancy → archive | state | what can be found | **implemented** `[OBS]` |
| fading → lesson (`distilled_into`) | new procedural memory, edges | lesson words seed recall/cue | **implemented**, agent-gated `[OBS]` `[EVD]` |
| returning idea → belief → wake | beliefs | prefix of every session | **implemented**, agent-gated `[OBS]` |
| impacts → wake "what's been changing" | — | prefix of next sessions (newest 5) | **implemented** `[OBS]` |
| standing marks | standing flag | prefix of every session, never fades | **implemented** `[OBS]` |
| promotion (note → memory) | new memory | recall | **implemented**, rare `[OBS]` |
| corrections | content, versions, retirement | everything downstream | **implemented** `[OBS]` |

### Q2 · Which merely store or retrieve?
`[OBS]` The note store (`hypomnema_entries`), journal, handoffs ("a note is never reinforced and never linked"), `memory_trace`, `versions`, `consolidation_log`, the archive, embeddings. The cue *retrieves without changing anything*. The wake *reads without reinforcing* its own sections. `[INF]` Retrieval itself (seeding + fusion) is static: the same store gives the same seeds; only the spread step depends on learned state.

### Q3 · What is encoded in graph organization independently of content?
`[OBS]` Per edge: endpoints, relation (in default effectively one of {`co_activated`, `distilled_into`}), strength, `formed_by` (encoding / consolidation / retrieval / reflection, i.e. *how* the association arose), `formed_at`. Per node, from topology: degree (→ decay resistance and stability growth), lesson membership, identity profile.
`[INF]` The content-independent information is therefore **(a) a co-exposure history** (which memories were shown together, how many sessions, and when) and **(b) an abstraction map** (which episodes a lesson stands for). (a) is mostly redundant with content similarity, because the things shown together were chosen *by* content similarity. So the graph largely re-encodes the retriever's own past choices. (b) is genuinely non-redundant: the agent chose the grouping. `formed_by` is an unused provenance signal that could separate learned associations from lexical ones.
`[HYP]` The non-redundant part of graph structure is concentrated in `distilled_into` and in `co_activated` edges between memories with **low** content similarity (associations the retriever would not have made from words or meaning alone). That subset is measurable today ([experiments.md](experiments.md), X-7).

### Q4 · What survives export and migration between models?
*Corrected 2026-12-06 after probe 5; the first version of this table said beliefs and impacts survive a model change. They survive in the store, but a reader of another model line doesn't wake with them.* Full treatment: [migration.md](migration.md).

| property | new version, same line | other line, same store | store copied to a new machine | new embedding model |
|---|---|---|---|---|
| content, lessons (found by recall and cue) | ✓ | ✓ | ✓ | ✓ re-embedded |
| beliefs and impact lines **in the wake** | ✓ | ✗ not shown `[OBS] (run)` | ✓ | ✓ |
| standing marks in the wake, handoff | ✓ | ✓ (handoff labelled a colleague's) | ✓ | ✓ |
| links, node numbers, states, lived days | ✓ | ✓ | ✓ | ✓ stored; meaning-found links may differ (unverified) |
| first-person ownership in the wake | ✓ | ✗ by design: guest voice | ✓ | ✓ |
| cue | ✓ | ✓ | needs the embeddings extra and the hook | changes |

`[INF]` Structure survives migration mechanically. The developmental products the agent authored (beliefs, impacts) are handed back only to the same model line.

### Q5 · Latent developmental mechanisms that coupling could release
Ranked by expected value per line of change `[INF]`/`[HYP]`:

1. **Outcome channel (`memory_trace` × reconsolidation).** Every tool call already records `read_ids` and `written_ids` per session. A memory read and then followed, in the same session, by a capture citing it, a correction of it, or a recall-by-id after a cue offer *was used*. Coupling this to `reconsolidate` turns exposure-Hebbian into **use-Hebbian**: v1 → a weak form of v2, with no new store.
2. **Edge depression on the lived clock.** The decay pass already walks every active memory with its connections loaded. Letting `co_activated` strength decay when not renewed (and pruning below a floor) gives the graph *competition*. Without it, topology can only grow, and its weights converge to uniform.
3. **Lesson precedence.** Lessons are seeds already. Ranking a lesson above its own `distilled_into` children when both match would make retrieval return the abstraction first. That's the v4 consolidation property, already built, held one coupling short.
4. **Belief → cue.** Beliefs are the agent's own generalizations and open every wake, but never cue. A cue line for "a belief this message bears on" is the same gate with a different pool.
5. **Identity profile → wake.** The topology profile is computed every cycle and read by nothing in the product. Either surface it as a mirror ("what my memory says I keep returning to" already exists by meaning) or **retire it** (simplification).
6. **Surprise → something that's read.** Route structural novelty into `stability` only (drop the strength term), or into the question queue ("this didn't fit anything I hold") for the agent to judge.

### Q6 · Minimum change for measurable system-level continual learning
See [candidate-mechanisms.md](candidate-mechanisms.md). In brief: **C1 (use, not exposure)** is the one change that adds a missing *kind* of information. C2 and C3 make it legible in topology and ranking. All three reuse existing tables and passes. None needs a model.

### Q7 · Limitations that could prevent cumulative learning, generalization, or stable development
- **No credit assignment** ([README](README.md)). The system cannot distinguish a memory that helped from one that was merely nearby.
- **Self-reinforcing retrieval** (L-A + L-B): what ranks gets shown, what's shown gets reinforced and linked, what's linked gets lit. A rich-get-richer loop with exposure as its only input. Risk: early, accidental structure entrenches (path dependence), and lessons from rarely-cued domains starve.
- **Monotone edges → saturation → uniformity.** Structure stops carrying information as it matures.
- **Stability ratchet.** Degree-driven growth sends shown-and-linked memories to stability 1.0 (L21 `[EVD]`), i.e. they stop forgetting. Combined with no depression, the system tends toward a fixed core.
- **Agent-gated abstraction.** Lessons and beliefs need the agent to answer questions, ≤1 a wake. Cumulative abstraction is throttled by attention budget. L21: 66–122 lessons/month depending on how much fades `[EVD]`. (That's a principled choice: only the agent's words. But it bounds the rate.)
- **Generalization is lexical-semantic.** Seeds are bm25 and MiniLM cosine. A lesson transfers to a new situation only if its words or meaning match. L15 `[EVD]`: on lesson-transfer facts, plain memory files beat Mnemos 8–0 head-to-head. The structure did not carry lessons across situations better than flat text.
- **Wake ignores structure.** The highest-bandwidth channel is selected by recency and marks.
- **Scope silos.** Learning in one `project_scope` doesn't reach another except via the opt-in shared graph (≤3 rows, no questions/lessons/beliefs there).
- **Exposure ≠ use under evaluation**: any experiment that measures "recall improves" partly measures the reinforcement loop agreeing with itself.

### Q8 · How each capability can be tested or falsified
See [experiments.md](experiments.md).

## 6. Verified in this audit (probes)

Scratch stores under `/tmp/probe/*`, editable install of `c54faa8`, Python 3, **no meaning-search extra** (recall by words; meaning-dependent behaviour is not covered by these probes). Six captures (four facts about an invented dialect "Vell", one unrelated debugging note, one lesson with an impact), written in one process, recalled in another.

**Probe 1: one recall writes a clique.** `recall("Vell obligation suffix")` in session `s1` returned 5 memories. After it:
```
engrams (id, strength, stability, accessibility, access_count, state):
GNJXHS 0.75 0.313 0.8 1 active      022MFH 0.75 0.315 0.8 1 active
PDJK28 0.75 0.313 0.8 1 active      FGDH9J 0.75 0.319 0.8 1 active
XCQ2ES 0.70 0.300 0.5 0 active (not shown: untouched)
T13J72 0.84 0.377 0.8 1 active (the lesson; higher numbers, most likely from encoding novelty — not isolated)
edges: 20 directed co_activated, all formed_by=retrieval, strengths 0.3 or 0.4
       (0.4 = an encode-time co_activated edge reinforced +0.1)
emotional_state_history rows: 0   beliefs: 0
```
**Probe 2: node numbers don't rank** (`_recall_own(..., reinforce=False)`):
```
before:                         022MFH T13J72 FGDH9J GNJXHS PDJK28
022MFH→(0.01,0.0,0.06), PDJK28→(1,1,1):  022MFH T13J72 FGDH9J GNJXHS PDJK28
```
**Probe 3: edges do change what comes back.** Cue `"which days divisible by seven"` matches one memory by words:
```
learned edges : PDJK28[words] FGDH9J[linked] GNJXHS[linked] 022MFH[linked] T13J72[linked]
uniform (1.0) : PDJK28[words] GNJXHS[linked] 022MFH[linked] FGDH9J[linked] T13J72[linked]
no edges      : PDJK28[words]
```
One recall's co-activation clique was enough to bring four memories back on an unrelated cue next session. That's the association loop in miniature, and also the entrenchment risk: the stones-and-council fact now drags the grammar facts along.

**Probe 4: no temporal edges on the default path.** Fresh store, `CLAUDE_CODE_SESSION_ID=sess-A`, six captures: `[('co_activated','encoding_no_llm',6)]`; engrams whose `encoding_context` names the session: 0.

**Code facts checked by grep, not by run:** no `UPDATE/DELETE connections` outside repairs, correction and forgetting (`sqlite_store.py:2439, 2574, 2594, 2603`); `engram.strength` read only by display, its own decay, and the advanced shared pool.

## 10. Competing explanations I could not rule out

1. **Mnemos's measured gains are retrieval gains, not learning gains** `[INF]`. L10/L13/L15 measured fact recall over time. Nothing published so far separates "the system organized itself better" from "the system had the text and found it". The 22%→42% L15 headline is fully explained by having the text plus a decent retriever. Files got 43%.
2. **The graph's effect is the retriever's effect delayed** `[INF]`. Edges formed by co-return encode what the ranker already did. A "structure helps" result could be the ranker's past choices replayed.
3. **Beliefs/lessons help because they're *short and first-person*, not because they're structural** `[HYP]`. A flat list of the agent's impacts, newest first, might match them. Test by giving arm "impacts only" in X-3.
4. **The cue's L06 gain is a prompting effect** `[HYP]`. Any three relevant lines injected per message might do it; the graph may be incidental. Control: cue from bm25 only.
5. **"Development" may be the agent's, not the architecture's** `[SPC]`. Beliefs and lessons are written by a frontier model asked good questions. The architecture's contribution may be *when* it asks, not what it stores. That's still a real contribution, but it moves the research question toward "scheduling of reflection".

## Appendix A · Key constants (as of `c54faa8`)

| constant | value | where |
|---|---|---|
| default strength / stability / accessibility | 0.5 / 0.1 / 0.5 (capture lands ~0.7 / 0.3 / 0.5) | `core/types.py` (+ encoder adjustments) |
| reconsolidation Δstrength / Δstability / accessibility floor | +0.05 / +0.01–0.03 (+≤0.01 degree bonus) / 0.8 | `reconsolidation.py` |
| new co_activated edge / increment / cap | 0.3 / +0.1 / 1.0 | `reconsolidation.py`, `engram.add_connection` |
| linked together per return | 15 | `reactive.LINKED_TOGETHER` |
| spread hops / fan | 2 / 5 | `reactive.SPREAD_HOPS`, `SPREAD_FAN` |
| fusion weights / k | words 0.3, meaning 0.5 / 60 | `reactive.py` |
| meaning floor (recall / cue) | 0.35 / 0.40 | `reactive.MEANING_FLOOR`, `cue.CUE_FLOOR` |
| decay rate / stability factor | 0.01 / 3.0 | `decay.py` (config) |
| dormant / archive thresholds | 0.05 / 0.01 | `decay.py` (config) |
| recency floor | 0.4 for 72 lived hours | `decay.py` |
| stability growth (deg ≥ 3) | +min(0.005, 0.002·ln(1+deg)) per cycle | `decay.py` |
| discovery similarity / keyword overlap | 0.7 / 0.3 | `connection_discovery.py` |
| belief start / reaffirm step / interval | 0.4 / +0.05 / 30 lived days | `simple_runtime.py` |
| returning idea | ≥3 memories, sessions, days in 60 | `_IDEA_*` |
| questions per wake | 1 | `context_packet.PACKET_QUESTIONS` |

## Appendix B · Reproducing the probes

```bash
git -C mnemos-mcp checkout c54faa8
python3 -m venv /tmp/venv && /tmp/venv/bin/pip install -e mnemos-mcp
PYTHON=/tmp/venv/bin/python architecture/A-001-g02-audit/probes/run_all.sh
```
`run_all.sh` makes a fresh `HOME` with `mktemp -d` for probes 1–3 and another for probe 4. Probes 2 and 3 edit the runtime's own store (`db_path`), choose memories by their synthetic content, assert that each edit hit exactly one row, and restore the store afterwards. Re-run on 2026-12-06 after review: the same results as above, with different ids.

Lab evidence cited here is preserved, counts only, in [`results/imported/mnemos-lab-L05c-L06-L15-L21.md`](../../results/imported/mnemos-lab-L05c-L06-L15-L21.md).
