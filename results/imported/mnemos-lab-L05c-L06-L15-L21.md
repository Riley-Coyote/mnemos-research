---
id: imported-lab-evidence
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud), Garden Initiative project thread
date: 2026-12-06
blind: no
source: mnemos-lab (Riley's private lab repo on his Mac, local only, no remote), notebook/ entries read read-only on 2026-12-06
---

# Imported evidence: mnemos-lab entries L05c, L06, L15, L21

A record of the measured results A-001 (G-02) relies on, so a reviewer can check the conditions and numbers without the lab machine. Everything below is copied or condensed from the lab's own notebook entries, which already publish **counts only**. No questions, answers, memory text or store contents were read or are reproduced here. The lab's sealed question folder was not opened.

**Where the originals are.** `~/Documents/Repositories/mnemos-lab/notebook/` on Riley's Mac, across branches (`git show <branch>:notebook/<file>`):

| entry | file | branch read from |
| --- | --- | --- |
| L05c | `2026-09-27-dig-line.md` | `l10-fair-four-ways` |
| L06 | `2026-09-27-the-cue.md` | `l10-fair-four-ways` |
| L15 | `2026-10-11-side-by-side-l15.md` | `l10-fair-four-ways` |
| L21 | `2026-11-07-recall-links-fading-l21.md` | `l20-recall-length` |

These are the lab's results, not this repo's. They were run before the Garden Initiative existed and weren't preregistered here. Weigh them as `[EVD]` from an outside source, and re-run them under an `E-###` protocol before leaning hard on them.

---

## L21 · Links and fading (2026-11-07)

**Conditions.** 616 real searches from 10 Oct to 7 Nov 2026, 113 sessions, replayed in their true order over 29 simulated days. Each arm ran on its own clone of one read-only copy of the store. Starting point: 2,959 active memories, 5,689 asleep, 1,211 archived, 65,040 links. Strengthening and linking were on, with the night pass as installed (33 cycles a lived day, deep once a day, no model). Code at `afc1a2b` (then-current) and `ce158f0` (the recall-length change). Meaning search was on for every runtime.

**Month (selected arms).**

| arm | links added | active faded | asleep woken | memories shown | lessons made |
| --- | --- | --- | --- | --- | --- |
| then-current code | 4,182 | 86 | 10 | 618 | 122 |
| 16 rows every time | 35,954 | 37 | 44 | 1,540 | 100 |
| 16 rows every time, no links | 972 | 36 | 42 | 1,547 | 111 |

- Of memories shown equally often, 16 rows with links vs. without changed whether **3 of 9,717** were awake.
- With links, shown memories with ≥ 3 links went from median stability **0.16 to 1.0**, against 0.22 without links.

**After the month** (165 lab searches + 12 pick-up questions on each end store, reinforcement off):

- Memory rows the same as the baseline: **12.7–12.8 of 13** at the default.
- Rows reached through links (165 searches): **5** (then-current code at 15 rows), **14** (at 16), **23–28** (other default-length arms), **257** only at 50 rows uncapped.

**Limits the entry states.** One store, one month, no new memories added during the replay, the searches were the store owner's own, 33 night passes a day (a normal install runs about 7), and the misses were read by the author, not blind.

## L15 · Side by side (2026-10-11)

**Conditions.** The same model on the same sealed questions, each setup with its whole toolset; 181 of 181 runs judged. Score = right + ½·partly.

| setup | score |
| --- | --- |
| Claude Code as it comes | 25.5 / 111 |
| Claude Code with memory files | 48.5 / 113 |
| Claude Code with Mnemos | 39.5 / 114 |

Head to head, files vs. Mnemos: files got 26 facts Mnemos missed, including **8 lesson-transfer**; Mnemos got 13 facts files missed, including **0 lesson-transfer**.

## L06 · The cue (2026-09-27)

Same code, with vs. without the `UserPromptSubmit` cue, 20 development tasks:

- "New situations with an old lesson": **D 25% (3/12) → D+cue 50% (6/12)**. That's 4 tasks, a small sample.
- Facts overall: 46% (40/87) → 52% (45/87). Blind, the two arms were about even (8 vs 10 wins, 2 ties).

## L05c · The dig line (2026-09-27)

An instruction telling the agent to recall past lessons before starting something new changed nothing measurable. "New situations with an old lesson" stayed at 6/12 and recall calls at about 3.7 a question. That is why the cue exists: memory has to arrive without being asked for.

---

## What A-001 uses these for

| claim in A-001 | rests on |
| --- | --- |
| `[EVD]` contradicts H-002 at defaults: links barely change results | L21 |
| stability ratchet: linked shown memories → 1.0 in a month | L21 |
| ~120 lessons a month from fading | L21 |
| files beat Mnemos on lesson transfer | L15 |
| proactive surfacing helps lesson use, instructions don't | L06, L05c |
