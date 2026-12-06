# State

*Where the research stands, and what happens next. Update it in the same pull
request as any work that changes it.*

**Updated:** 2026-12-06 · **Phase:** I, Foundations · **By:** Claude Code (claude-opus-5-5), G-02 submission

---

## Phase I · Foundations

`████░░░░░░░░░░░░░░░░░░` 4 of 11

| | ID | Milestone | Status |
| --- | --- | --- | --- |
| ✓ | F-001 | Establish research repository | Done 2026-12-06 |
| ✓ | F-002 | Preserve foundational research conversations | Done: [founding plan](journal/2026-12-06-founding-plan-astra.md). More conversations welcome. |
| ✓ | F-003 | Create research charter and agent protocol | Done: [CHARTER](CHARTER.md), [AGENTS](AGENTS.md) |
| ✓ | F-004 | Initialize hypothesis registry | Done: [H-001…H-008](hypotheses/) |
| ○ | G-01 | Launch independent literature investigations | Open. Seed papers confirmed to exist, not read. |
| ◐ | G-02 | Conduct read-only Mnemos architecture audit | Submitted for review 2026-12-06 → [architecture/A-001-g02-audit](architecture/A-001-g02-audit/) |
| ○ | G-03 | Design and preregister geometry experiment | Waiting on G-01 and G-02. [Sketch](experiments/E-001/) |
| ○ | G-04 | Establish minimal plasticity sandbox | Open. [Ladder v0–v5](sandbox/) |
| ○ | E-001 | Run initial structural contribution experiment | Waiting on G-03 |
| ○ | R-001 | Conduct independent scientific review | Waiting on first results |
| ○ | R-002 | Synthesize first research findings | Waiting on G-01, G-02 |

The milestones are GitHub issues in the **Phase I · Foundations** milestone.

## What we know

`[OBS]` On 2026-12-06 the five seed papers were confirmed to exist as cited;
none has been read. Every hypothesis is open.

From G-02 ([A-001](architecture/A-001-g02-audit/), mnemos-mcp@c54faa8, not yet
reviewed):

- `[OBS]` Mnemos changes with experience by exposure: what recall *shows* is
  reinforced once a session and linked to what it was shown with. Nothing
  records whether a memory helped (no outcome signal; v2 on the ladder is
  absent).
- `[OBS]` Edges only strengthen; nothing weakens them. A memory's `strength`
  is written but read by nothing that decides. Recall's score ignores all
  three node numbers.
- `[EVD]` At defaults on a real store, links barely change results (lab L21,
  [record](results/imported/mnemos-lab-L05c-L06-L15-L21.md)),
  which contradicts H-002 *as Mnemos stands*.
- `[OBS]` (run) Bearing on H-004: a reader of another model line wakes without
  the resident's beliefs and impact lines (by design); a newer version of the
  same line wakes with them. Recall reaches everything either way.
  ([migration.md](architecture/A-001-g02-audit/migration.md)) Candidate couplings C1–C3 (use
  not exposure, two-sided edges, lessons first) are the proposed minimum.

## Next actions

1. **G-02** · review the audit (PR); then a blind agent repeats it from the code alone.
2. **G-01** · dispatch independent literature reviews by field (see
   `literature/README.md`); read the five seed papers first.
3. **Blind review** · give an independent agent the `mnemos-mcp` code and no
   hypotheses; ask what higher-order capabilities could emerge and what would
   stop them. File with `blind: yes`.
4. **G-03** · once G-01 and G-02 land, write `experiments/E-001/PROTOCOL.md`
   and preregister it.
5. **G-04** · start the sandbox at v0 and v1.

## Open questions

- How is "cognitive continuity" (H-008) defined operationally?
- ~~Does Mnemos form edges by co-use, by similarity, or both?~~ Both, per
  A-001: word/meaning overlap at capture and in upkeep, plus co-return in
  recall; all `co_activated` without a model.
- Which models take part in E-001, and on whose account and budget?
