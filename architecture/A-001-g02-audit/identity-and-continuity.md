---
id: A-001
part: identity and behavioural continuity; hypomnema; functional memory
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · Identity, behavioural continuity, hypomnema and functional memory

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`, with file and symbol; `[OBS] (run)` was run on a throwaway store.

## 1. The mechanisms that carry continuity, ranked by what reaches the next session

| # | mechanism | where | reaches the next session as | changes behaviour by | default? |
| --- | --- | --- | --- | --- | --- |
| 1 | **Server instructions** | `simple_mcp.py: SERVER_INSTRUCTIONS` | tool-use guidance at every MCP connect | telling the agent to load context and capture | yes, all MCP clients |
| 2 | **The wake (SessionStart packet)** | `interface/context_packet.py: build_context_packet`; `mnemos hooks install` | the first text the agent reads, in first person; re-injected after compaction | what the agent believes, is doing, and was told to always do | yes where the hook is installed (Claude Code); otherwise when the agent calls `mnemos_context` |
| 3 | **Standing marks** | `simple_runtime.py: _set_standing`; packet "Standing" section | ≤ 5 rules in every wake, never fade | rules obeyed every session | yes |
| 4 | **Beliefs** | `core/belief.py`; `_apply_belief_reflection`, `_apply_reaffirmation` | "What I've come to see", ≤ 6, own line only | framing; the agent's own generalizations | yes; formed only by the agent |
| 5 | **The cue** | `cue.py`; `simple_runtime.py: cue_memories` | ≤ 3 memory lines per person's message | brings old lessons to a new situation unasked (L06 `[EVD]`) | Claude Code with the hook |
| 6 | **Recall** | `retrieval/reactive.py` | whatever the agent asks for | on demand only (L05c `[EVD]`: telling it to ask more didn't help) | yes |
| 7 | **Authorship and voice** | `authorship.py: model_line`, `same_mind`; `context_packet.py: resident_model`, `reader_voice` | "I" for the resident line, "a colleague" for a guest | whether the agent treats memory as its own experience or as someone else's notes | yes ([migration.md](migration.md)) |
| 8 | **Questions** | `reflection_queue`; ≤ 1 per wake | an ask about a fading memory, a fact, an idea, a belief | prompts the agent to author lessons, beliefs, corrections | yes |
| 9 | **Journal** | `journal_entries`; `mnemos_journal` | latest line if under 3 days old | first-person narrative thread | yes, if the agent writes |
| 10 | **Quiet hours** | `life.py` | the agent, alone, in its own Claude Code session, with its memory's tools; a record of each hour | offline rehearsal: answering asks, writing lessons, journal, its own words for the next hour (`studio/words/*.md`) | **off by default since 0.7.0**; Claude Code only, walled in |
| 11 | **Identity profile** | `consolidation/reflection.py: run_identity_pass`; `core/identity.py` | nothing on the default path | none `[OBS]` | computed every cycle, unread |
| 12 | **Identity diff and epochs** | `identity_diff.py` (`mnemos identity diff`, `identity accept`) | a continuity note when run; a new epoch when accepted | only if a person runs it | manual CLI |

`[INF]` Continuity in Mnemos is carried **mostly by text the agent wrote, placed where the agent will read it first** (1–4, 8–9), and only secondarily by the graph (5–6). The identity *model* (11–12) records development but doesn't drive it.

## 2. The identity model, in detail

- `[OBS]` `core/identity.py: AgentIdentity` holds an `IdentityKernel` (invariants, append-only), `evolution_rules`, an `EpochState` (`self_summary`, `user_summary`, `open_questions`, `key_engram_ids`) and an `epoch_history`. `transition_epoch` appends the current epoch to history and opens a new one.
- `[OBS]` `run_identity_pass` (every upkeep cycle, no model) computes a profile from **agent-written active memories only** (`author_kind = 'agent'`): persistent concerns (tags outside `STRUCTURAL_TAGS`), living questions, lessons accumulated. It writes `epoch_state.self_summary`. It never opens an epoch.
- `[OBS]` An epoch opens only through `identity_diff.py: accept_divergence`, i.e. a person running `mnemos identity accept --divergence N` after `mnemos identity diff` compared the graph with a declared `SOUL.md`. The comparison is lexical and deterministic.
- `[OBS]` `self_summary` is read by `openclaw_export.py` and by the next reflection pass's comparison. It is not read by the wake, the cue or recall.
- `[INF]` The identity model is a **mirror without a viewer**: it measures who the agent is becoming and shows it to no one in the loop. Either connect it (e.g. the wake's "what I keep coming back to" already does a meaning-based version of this) or retire it. See C0 in [candidate-mechanisms.md](candidate-mechanisms.md).

## 3. Hypomnema (the notes layer)

- `[OBS]` `hypomnema_entries` holds the agent's notes: `continuity` (the note half of every capture pair), `handoff` (`mnemos_handoff`), and `maintenance_report`. Fields that change with use: `revision_count`, `revisions_json`, `surface_count`, `last_surfaced_at`, `last_revised_at`, `active`, `superseded_by`, `graduated_to_engram_id`.
- `[OBS]` Since 65d5364, a capture writes the note and its memory together (`sqlite_store.py: save_capture_pair`, `capture_pair`), so a capture's note has a memory from the start.
- `[OBS]` **Promotion** (`simple_runtime.py: _promote_candidates`; `sqlite_store.py: get_hypomnema_promotion_candidates`): a note with no memory of its own, written by the agent, revised ≥ `PROMOTION_REVISIONS` times and recalled in ≥ `PROMOTION_SESSIONS` sessions becomes a memory, ≤ 3 per cycle. Age, length and assigned salience decide nothing.
- `[OBS]` Notes are **never reinforced and never linked** (`reactive.py: reinforce`). They are found by words and meaning, and they reach the wake (the handoff whole, other notes from the last 3 days).
- `[OBS]` The advanced tools (`mcp_server.py: mnemos_hypomnema_write`, `_search`, `_revise`, `_supersede`, `_promote`, `_candidates`) operate on the same table. They are an operator console, not the product.
- `[INF]` Promotion is the system's one **usage-driven state transition that creates a durable memory**. It uses a stronger signal than reconsolidation does: revision by the agent plus recall across sessions. That's closer to "use" than "exposure", and it's a precedent for C1 inside the codebase.

## 4. Functional memory (retired from the default path)

- `[OBS]` Tables `memory_sessions` and `functional_memories` (types working/…; `pinned`, `needs_confirmation`, `expires_at`, `promoted_to_hypomnema_id`) still exist; `mcp_server.py: mnemos_functional_update`, `mnemos_functional_list` write and read them.
- `[OBS]` The wake ignores them: `build_context_packet` accepts `max_functional` and deletes it unused (`del session_id, max_functional, max_hypomnema`). Retired by 9d22fc9 (September 2026), per the repo's CLAUDE.md.
- `[OBS]` The first design's three-layer climb (functional → hypomnema → engram) survives only in the advanced tools. The default path skips the first layer and writes the second and third together.
- `[INF]` For the research program, functional memory is **history**. A proposal that needs a working set should say why the retirement's reasons no longer hold, and ask the maintainer (repo CLAUDE.md: "Don't bring back a retired design").

## 5. Behavioural continuity: what the code can and can't claim `[INF]`

- **Can claim:** the same rules (standing), conclusions (beliefs), unfinished work (handoff) and recent changes (impacts) reach the next session of the same model line, first, in the first person, every time. That is strong *behavioural* continuity by construction. The wake-check harness (`scripts/wake_check.py`) exists to check that the agent reads it as its own.
- **Can't claim:** that the graph's organization changes *how* the agent reasons, beyond which memories reach it. Nothing in the code adapts prompts, tools, strategies or parameters from experience. The behavioural change is entirely mediated by text in context.
- **Open:** whether quiet hours (10), which give the agent unprompted time with its own fading memories, ideas and beliefs, raise the rate at which lessons and beliefs form enough to matter. They're off by default, and the code can't answer it. It's measurable (X-8 in [experiments.md](experiments.md)).
