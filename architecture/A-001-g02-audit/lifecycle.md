---
id: A-001
part: complete memory lifecycle
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · One memory, birth to archive

Tags follow [AGENTS.md §1](../../AGENTS.md). Every step is `[OBS]` at `mnemos-mcp@c54faa8` unless tagged otherwise. Steps marked **(run)** were seen in probes. The default install is assumed: no model configured, meaning search on if the embeddings extra is installed.

1. **Formation.** The agent calls `mnemos_capture(content, impact?, standing?)` → `simple_runtime.py: MnemosRuntime.capture`. Lexical classification (`_classify_kind`, `_classify_domain`, `_simple_tags`). `encoder.py: Encoder.prepare`: confidence from `importance`; structural novelty (`_structural_novelty`, ≤ 0.6) raises strength and stability; encode-time links `co_activated` to memories sharing distinctive words (`_discover_connections`). **(run)** Lands near strength 0.7, stability 0.3, accessibility 0.5.
2. **Pairing.** `sqlite_store.py: save_capture_pair` writes the memory (`engrams`) and its note (`hypomnema_entries`, `continuity`) in one transaction, signed with the author model and session; optional standing mark. `Encoder.finish` embeds it after commit.
3. **Upkeep is asked for.** `maintain(auto=True)` runs in a background process when the activity gate allows (`_maintain_later`).
4. **Linking.** Upkeep's discovery (`connection_discovery.py`) adds `co_activated` links to under-connected memories by meaning ≥ 0.7 or shared words ≥ 0.3.
5. **Waiting to be found.** The memory can be seeded by words (bm25, its own and its lesson's), by meaning (cosine ≥ 0.35), or lit through links (2 hops, top 5). Recall, the cue and the wake's query section use the same retriever.
6. **Offered** (cue). Up to 3 lines per message if it clears the cue's gate. Nothing changes.
7. **Shown** (recall). `reactive.py: reinforce` → `reconsolidate`, once per session: strength +0.05, stability up, accessibility ≥ 0.8, links to the first 15 shown with it. **(run)**
8. **Questioned about its impact.** If it has no impact, `_enqueue_impact_reflections` may ask the agent what it changed (≤ 1 ask per wake).
9. **Fading.** Each cycle `decay.py: _decay_engram` lowers accessibility by `e^(−0.01·e^(−3·stability)·(1−conn)·lived_hours)`, strength by a tenth of that; floors for recent, foundational and active-project memories; stability grows if degree ≥ 3. Standing memories skip this.
10. **Asked what it taught.** As it fades, `softening.py: run_softening_pass` queues "what did it teach?" (or, for a fact, "is it still true?"). The agent's answer becomes a **lesson** memory linked `distilled_into`, or reinforces an existing lesson that says the same thing.
11. **Corrected or let go** (any time). `mnemos_correct` replaces note and memory together, keeping a version; `forget` archives both. A retired belief stays with its history.
12. **Dormant** below accessibility 0.05: seeded only among ≤ 10 dormant seeds, relays nothing, can be lit; a return wakes it.
13. **Archived** below 0.01: out of recall unless `include_archived=true`; a row in `archive` keeps its final accessibility and reason.
14. **Promoted** (notes only). A note the agent revised and recalled in two sessions becomes a memory (`_promote_candidates`).
15. **Ideas and beliefs.** Across memories, impact lines that return in 3 sessions on 3 days become an "idea" in the wake and an ask; a "hold" forms a **belief** at 0.4, re-asked every 30 lived days (±0.05 or retired).
16. **Between sessions** (opt-in). Quiet hours hand the agent its fading memories, returning ideas, new memories, "rhymes" (an older memory at similarity 0.45–0.85) and every belief, to answer in its own session (`life.py`, `_dream_material`).

`[INF]` Steps 7, 9 and 12–13 are automatic. Steps 8, 10, 11, 14 (revision) and 15–16 run through the agent. The automatic part decides **what stays findable**. The agent's part decides **what is concluded**.
