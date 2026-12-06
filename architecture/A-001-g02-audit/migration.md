---
id: A-001
part: model migration, export and import
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
mnemos-mcp: c54faa8 (0.7.0, main on 2026-12-06)
---

# A-001 · What survives model migration, export and import

Tags follow [AGENTS.md §1](../../AGENTS.md). `[OBS]` alone is read in the code at `mnemos-mcp@c54faa8`; `[OBS] (run)` was run on a throwaway store ([`probes/migrate.py`](probes/migrate.py), via `probes/run_all.sh`).

**In one paragraph.** Mnemos keeps everything when the model changes, but it doesn't hand everything to the new model. Recall and the cue reach every memory, whoever wrote it. The wake, the channel every session starts from, gives a reader of **another model line** the handoff but **not** the resident's beliefs or its "what's been changing" impact lines. A newer version of the same line (Opus 5.5 → Opus 6) wakes with all of it. So the system's most deliberate developmental products, beliefs and impacts, transfer *across versions* of a line and *not across lines*, by design. That matters directly for H-004.

## 1. Three kinds of migration

| migration | what happens | status |
| --- | --- | --- |
| **same line, new version** (claude-opus-5-5 → claude-opus-6) | `authorship.py: model_line` reads both as `opus`; `same_mind` is true; the reader wakes as the resident | `[OBS] (run)` |
| **other line, same store** (Opus → Sonnet, or → GPT) | `context_packet.py: reader_voice` → guest; `_beliefs_for` keeps only the guest's own line's beliefs; `_changing` reads the owner's impacts; returning ideas are shown only to `SELF` | `[OBS] (run)` |
| **store moved to another machine** | `backup.py`: verified SQLite copy and restore (`mnemos backup create/inspect/restore`), integrity-checked and read back | `[OBS]` |

## 2. Probe 5 (run)

Three memories with agent-written impacts, one handoff and one belief, all signed `claude-opus-5-5`. Then `build_context_packet(reader_model=…)`:

```
claude-opus-5-5    belief shown: True   impacts shown: True   handoff shown: True
claude-opus-6      belief shown: True   impacts shown: True   handoff shown: True
claude-sonnet-5-5  belief shown: False  impacts shown: False  handoff shown: True
gpt-5.1            belief shown: False  impacts shown: False  handoff shown: True
```

`[OBS]` Recall doesn't filter memories by author: `simple_runtime.py: _recall_own` reads the author only to label handoffs and journal lines. A guest can still *find* the resident's lessons and memories when it asks or is cued.

## 3. Residency can change hands

`[OBS]` `context_packet.py: resident_model` is a **plurality vote** over signed live notes and handoffs by model line; a tie means no resident. `[INF]` A new model line that writes more notes than the old one becomes the resident, and the old line's beliefs then drop out of *its* wake. Migration is gradual and authorship-weighted, not a switch. Nothing records when residency changed.

## 4. Property by property

| state ([inventory.md](inventory.md)) | other machine (backup/restore) | new version, same line | other line, same store | new embedding model |
| --- | --- | --- | --- | --- |
| memories: content, impact, lessons | ✓ | ✓ | ✓ by recall and cue; impacts **not** in the wake | ✓ (re-embedded) |
| node numbers, state, `lived_days` | ✓ | ✓ | ✓ | ✓ |
| links | ✓ | ✓ | ✓ | ✓ stored; links later found **by meaning** may differ `[HYP]` |
| beliefs | ✓ | ✓ in the wake | kept, **not shown** at wake (unless the guest's line signed them) | ✓ |
| returning ideas (`meta`) | ✓ | ✓ | **not shown** | recomputed by meaning `[HYP]` may differ |
| standing marks | ✓ | ✓ | ✓ (standing isn't filtered by author) `[OBS]` | ✓ |
| handoff, recent notes | ✓ | ✓ as own | ✓ labelled as a colleague's | ✓ |
| journal | ✓ | ✓ | placed as the resident's, i.e. someone else's | ✓ |
| reflection asks (`for_model`) | ✓ | ✓ | asks addressed to the resident wait for it `[OBS]` (`pending_reflections(reader_model=…)`) | ✓ |
| per-session reinforcement claims | ✓ (stale, harmless) | n/a | n/a | n/a |
| cue (`~/.mnemos/run`), studio, hours, config | only if copied by hand | ✓ | ✓ | cue meaning changes |
| embeddings | ✓ | ✓ | ✓ | rebuilt from text (`embedding_index.py`, keyed by `model_name`) |

## 5. Export and import

- `[OBS]` **Whole-store backup and restore** is the only full import path: `backup.py` (`check_database`, verified copy, restore that reads back and raises `RestoreDidNotHold` on a mismatch).
- `[OBS]` **`mnemos export`** (`cli.py: _cmd_export` → `interface/openclaw_export.py: OpenClawExporter.export_all`) writes OpenClaw workspace markdown: `MEMORY.md`, a daily log, `memory/beliefs.md`, identity summary. It's one-way and lossy: no links, no node numbers, no state. Nothing imports it back.
- `[OBS]` **The page export** (`companion/export.py`) reads memories *with their ties* and the life record, read-only, for the person's page. It's not an interchange format.
- `[OBS]` **Shared memory** (`shared_memory.py`, opt-in) moves memories between agents on one machine, author and model kept per row; at most three shared rows join a recall.
- `[INF]` There is **no export of graph structure in a model- or tool-neutral format**. A transfer experiment (H-004) has to move the SQLite file itself, or write its own exporter in `sandbox/`.

## 6. What this means for the research `[INF]`

1. **H-004 has a built-in confound and a built-in lever.** By default a different line wakes *without* the resident's beliefs and impacts, and reads its handoff as a colleague's. "Organization doesn't transfer" and "the wake withholds it" give the same result. Any transfer arm must report the reader's voice, or force it (X-4 in [experiments.md](experiments.md)).
2. **Content-level continuity is robust; developmental-level continuity is line-bound.** That's a deliberate authorship choice in Mnemos (only a mind's own conclusions are given back to it as its own), not an accident. Changing it is a values decision for the maintainer, not a bug fix.
3. **Version upgrades inherit everything.** For the same line, an upgraded model starts from all of its predecessor's beliefs. That is a natural, already-running transfer setting that could be measured without building anything.
