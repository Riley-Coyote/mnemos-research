# State

*Where the research stands, and what happens next. Update it in the same pull
request as any work that changes it.*

**Updated:** 2026-12-06 · **Phase:** I, Foundations · **By:** Claude Code (claude-opus-5-5)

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
| ◐ | G-02 | Conduct read-only Mnemos architecture audit | In progress (Claude Code, separate session) → [architecture/A-001-g02-audit](architecture/A-001-g02-audit/) |
| ○ | G-03 | Design and preregister geometry experiment | Waiting on G-01 and G-02. [Sketch](experiments/E-001/) |
| ○ | G-04 | Establish minimal plasticity sandbox | Open. [Ladder v0–v5](sandbox/) |
| ○ | E-001 | Run initial structural contribution experiment | Waiting on G-03 |
| ○ | R-001 | Conduct independent scientific review | Waiting on first results |
| ○ | R-002 | Synthesize first research findings | Waiting on G-01, G-02 |

The milestones are GitHub issues in the **Phase I · Foundations** milestone.

## What we know

Nothing yet beyond the literature's existence. `[OBS]` On 2026-12-06 the five
seed papers were confirmed to exist as cited; none has been read. Every
hypothesis is open.

## Next actions

1. **G-02** · finish the read-only audit; land it in `architecture/A-001-g02-audit/`.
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
- Does Mnemos form edges by co-use, by similarity, or both? (G-02; decides how
  strong E-001's Baseline arm is.)
- Which models take part in E-001, and on whose account and budget?
