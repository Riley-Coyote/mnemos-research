---
id: A-001
part: inventory of persistent developmental state
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Inventory of persistent state, and which of it is developmental

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`, with file and symbol; `[OBS] (run)` was also run against a throwaway store ([audit.md §6](audit.md#6-verified-in-this-audit-probes), [migration.md](migration.md)).

**What "developmental" means here.** State counts as developmental when (a) experience changes it after it is first written and (b) it is read back on a path that shapes a later session: the wake, the cue, recall, the questions, or upkeep's own choices. State that is written and never read back, or read only by people and tools, is a **record**, not development. This is my working definition `[INF]`. A blind reviewer may draw the line elsewhere.

## 1. Inside the store (one SQLite per agent, `~/.mnemos/<agent>.db`)

Schema: `mnemos/store/sqlite_store.py`, `_SCHEMA` and `_REFLECTION_QUEUE_TABLE` (l. 438–809).

| table · field | written by | changed later by experience? | read back into a later session by | verdict |
| --- | --- | --- | --- | --- |
| `engrams.content`, `content_at_encoding`, `impact` | capture (agent), correction, lesson | content: correction only; impact: agent answering an impact ask | recall/cue (words, meaning); wake "what's been changing" (impact) | **developmental via the agent**: changes only when the agent writes |
| `engrams.strength` | encode (+novelty), reconsolidate (+0.05), decay, lesson reinforce | yes | nothing that decides (display only) | **record** `[OBS] (run)` |
| `engrams.stability` | encode, reconsolidate, decay (degree growth) | yes | decay rate only | **developmental, indirect**: sets how long a memory stays findable |
| `engrams.accessibility` | encode, reconsolidate (≥ 0.8), decay | yes | state thresholds; softening picks the least accessible | **developmental, gated**: acts only through state |
| `engrams.state` (active / dormant / archived) | decay, return wakes, correction, forget | yes | recall seeding (≤ 10 dormant), relaying (active only), archive excluded | **developmental** |
| `engrams.access_count`, `reconsolidation_count`, `last_accessed` | reconsolidate | yes | stability step (count); decay age and recency floor (`last_accessed`) | **developmental, indirect** |
| `engrams.kind`, `tags`, `schema_refs` | encode (lexical classifier) | no (correction aside) | tag floors in decay (`foundational`, `active_project`); identity pass; mood bias (dormant) | **fixed at birth** |
| `engrams.encoding_context` | encode | no | nothing on the default path (`session_id` is never set, [probe 4](audit.md#6-verified-in-this-audit-probes)) | **record** |
| `engrams.source`, `lineage`, `author_*` | encode | no | confidence floor (0.3) in recall; author decides voice at wake | **fixed at birth**; authorship matters for migration |
| `engrams.standing`, `standing_*` | the agent's mark | only by the agent | opens every wake; exempt from decay | **developmental via the agent** |
| `engrams_fts` | capture, correction | as content | recall seeding | derived |
| `connections` (source, target, relation, strength, formed_by, formed_at) | encode, upkeep discovery, reconsolidation, softening (`distilled_into`) | grows and strengthens; never weakens | recall/cue resonance (top 5 links, 2 hops); degree → decay resistance and stability growth | **developmental** (see [audit.md](audit.md) on monotone edges) |
| `versions` | correction, softening (text change) | append only | nothing on the default path | **record** |
| `session_reinforcements` | reconsolidate | append only | gates reinforcement to once per session | **control**, not content |
| `beliefs` (content, confidence, revision_history, supporting ids, author) | the agent's "hold" verdict; reaffirm ±; retire | yes, only by verdict | wake "what I've come to see" (≤ 6); returning-idea filter; `_STILL_TRUE`/reaffirm asks | **developmental via the agent**; filtered by model line at wake ([migration.md](migration.md)) |
| `reflection_queue` (kind, prompt, answer, for_model) | upkeep (asks), agent (answers) | yes | wake (≤ 1 ask); dream material | **developmental channel**: how upkeep reaches the agent |
| `hypomnema_entries` (notes, handoffs; `revision_count`, `surface_count`, `graduated_to_engram_id`) | capture pair, handoff, advanced hypomnema tools, promotion | revisions, surfacing counts | wake (handoff, notes from 3 days); recall (notes searched by words and meaning); promotion rule | **developmental**: revision + recall in > 1 session → becomes a memory |
| `memory_sessions`, `functional_memories` | advanced `mnemos_functional_*` tools only | yes, if those tools are used | not by the wake (`max_functional` accepted, unused, `context_packet.py: build_context_packet`) | **retired from the default path** (9d22fc9) |
| `journal_entries` | the agent (`mnemos_journal`), in sessions and quiet hours | append only, never touched by a pass | wake (latest line if < 3 days); recall can find it | **developmental via the agent**, first-person, outside the graph |
| `notes` (agent ↔ person) | `mnemos_note`, the person (`mnemos remember`/page) | append, read marks | wake "while I was away" (≤ 3) | **channel**, not memory |
| `memory_trace` (tool, session, read_ids, written_ids, author_model) | every traced tool call | append only | nothing that decides | **record**: the unused input for C1 |
| `lived_days` | `mark_lived` on any activity | append | decay's clock, recency floor, softening age, belief re-ask interval | **developmental clock** |
| `emotional_state_history` | encoder on surprise, but only if a state already exists | no on the default path (0 rows, [probe 1](audit.md#6-verified-in-this-audit-probes)) | retrieval bias, if present | **dormant** |
| `agent_identity` (kernel, invariants, evolution_rules, epoch_state, epoch_history, memory_profile) | identity pass every cycle (`self_summary`); `mnemos identity accept` (epochs) | yes | OpenClaw export; `identity diff`; **not the wake** | **record of development**, not a cause ([identity-and-continuity.md](identity-and-continuity.md)) |
| `archive` | decay (< 0.01), forget | append | `mnemos_recall(…, include_archived=true)` only | **record** |
| `consolidation_log` | every upkeep cycle | append | `_hours_since_last_cycle` (decay ceiling), watchdog | **control** |
| `meta` (`session_counter`, `ideas_returning`, `ideas_noticed_at`, `first_capture`, `agent_model`, `onboarding_stage`, `empty_context_streak`, `recall_index`, `hours_told_sessions`, …) | runtime | yes | wake (returning ideas, first restart, onboarding), noticer cadence | **mixed**: `ideas_returning` is developmental, the rest is control |
| `host_mutations` | Hermes host protocol | append | idempotency | **control** |
| embeddings (`embedding_index.py`: item, model_name, part, scheme) | capture, upkeep, recall catch-up | rebuilt when text or model changes | meaning seeds; meaning-found links | **derived**, rebuildable from text |

## 2. Outside the store

| where | what | developmental? |
| --- | --- | --- |
| `~/.mnemos/config.json` | scope defaults, decay and discovery parameters, cue judge switch, life settings | **parameters**: fixed by the operator, never adapted (no meta-plasticity) |
| `~/.mnemos/run/` (cue `SeenFile` per session) | what the briefing and the cue showed, counts of answers by meaning or words, failures | **record** (session-scoped): the cue's "offered" log, a second unused input for C1 |
| `~/.mnemos/studio/<agent>/` (`life.py: studio_dir`) | what quiet hours make; `words/my-hour.md`, `our-hour.md`, `dream.md` (the agent's own framing of each hour) | **developmental via the agent**: the agent edits the words its next hour starts from |
| quiet-hour records (`hours.jsonl`, streams, prompts) | each hour's run | **record** |
| `~/.mnemos/shared-memory.db` (opt-in) | a shared graph: author agent + model per row | **developmental, shared**: decay and linking only, no questions or lessons |
| `SOUL.md` (agent workspace, outside Mnemos) | declared identity | **input** to `mnemos identity diff`; Mnemos never writes it |
| harness hooks (SessionStart, UserPromptSubmit) | how the packet and cue arrive | **channel**; without them the wake depends on the agent calling `mnemos_context` |

## 3. What this inventory says `[INF]`

1. **Most developmental state changes only when the agent writes.** Content, impacts, lessons, beliefs, standing marks, journal, studio words: the agent authors every change. The system's *automatic* developmental state is small: four numbers per memory (one of them inert), the link table, `state`, `lived_days`, and `ideas_returning`. That's by design (only the agent's words in memory). It also means development in Mnemos is mostly **scheduled self-authorship**, not autonomous plasticity.
2. **The richest unused state is a log.** `memory_trace` and the cue's `SeenFile` record, per session, what was shown, offered, read and written. Nothing reads them to decide anything. They're the cheapest route to an outcome signal (C1 in [candidate-mechanisms.md](candidate-mechanisms.md)).
3. **Two identity stores don't feed the wake.** `agent_identity` (computed every cycle) and the epoch history (moved only by `identity accept`) are records of development, not causes of it.
4. **Functional memory is still in the schema and the advanced tools,** and nothing on the default path reads it. Studying it is studying a retired design.
