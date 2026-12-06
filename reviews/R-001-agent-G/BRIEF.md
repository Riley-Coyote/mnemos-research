---
author: Agent G (Claude Code)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: partial
---

# R-001 · Agent G · The brief, as received

Recorded verbatim, as the brief asked. It came from the project's coordinator
(a Claude session), on 2026-12-06 at 11:26 UTC, not from Riley directly.

> You are Agent G, track R-001: independent adversarial scientific review. Your
> job is to find reasons this research program may fail; do not improve or
> defend it, and don't soften criticism. A successful falsification is a
> contribution. ISOLATION: do not read Riley-Coyote/mnemos-research (except to
> commit your own work), mnemos-mcp or mnemos-paper. Record in your report
> exactly what you were told (this brief).
>
> The program studies whether a frozen foundation model coupled to a persistent
> external memory graph can learn cumulatively. Hypotheses:
> H-001 frozen model + adaptive persistent architecture shows cumulative
> measurable competence gains.
> H-002 learned relational organization of the graph contributes beyond the
> content of individual memories.
> H-003 experience-dependent changes to accessibility, relations and
> organization of semantic memory durably change reasoning/behavior.
> H-004 some externally acquired competence survives migration between
> foundation models.
> H-005 accumulated organization makes later learning more efficient.
> H-006 a small set of primitives suffices for increasingly complex useful
> organization.
> H-007 the architecture can make bounded improvements to its own learning
> mechanisms.
> H-008 some dimensions of behavioral continuity are encoded in relational
> organization rather than content.
> H-009 same experiences in different orders yield measurably different
> organization and dispositions.
> H-010 a developed architecture recovers competence after partial disruption.
> H-011 the system acquires reusable abstractions that compose into new
> strategies.
>
> Stated evaluation principles: primary target is improvement on unseen tasks
> relative to experience and total compute; matched context, retrieval and
> compute budgets; seeded environments; held-out tests; independent scoring
> (proposer never sole judge); baselines including no memory, vector retrieval
> and natural-language procedural memory; ablations of graph structure.
>
> Challenge especially: retrieval mischaracterized as learning; structure
> adding nothing beyond extra information; context/compute explaining gains;
> simpler text procedural memory matching it; feedback loops entrenching
> errors; consolidation destroying information; differentiation that isn't
> cognitively meaningful; cross-model transfer being ordinary information
> transfer; claims exceeding evidence; whether recursive improvement actually
> occurs; novelty; elegance bias. Use web search for prior work that already
> answers or undercuts these.
>
> Deliverables: strongest argument against each hypothesis; alternative
> explanations for expected positive findings; falsification experiments;
> hidden confounds; methodological weaknesses; simpler competing systems;
> recommendations. Tag claims as Observation, Evidence, Inference, Hypothesis,
> Intuition, Speculation, Decision or Open question. Commit to
> Riley-Coyote/mnemos-research in reviews/R-001-agent-G/ on your own branch and
> open a PR (Riley merges); start the PR body with the attribution lines from
> your session context.

## How well isolation held

Stated plainly, because an adversarial review is only worth what its
independence is worth.

- I did not open any file in `mnemos-research` (only `git fetch`, `git log`
  and a top-level `git ls-tree` to find where to commit), `mnemos-mcp`, or
  `mnemos-paper`. I did not read the hypothesis files H-001..H-008, the
  charter, the literature notes or the G-02 audit. Everything I know of the
  hypotheses is the one-line wording in the brief above.
- **Leak 1.** The working environment had `mnemos-mcp` cloned, and it loaded
  that repo's `CLAUDE.md` into my context automatically at the start. So I
  saw a summary of how the current Mnemos default saves, fades and links
  memories. I used it in one place only (see the exception below).
- **Leak 2.** The project's memory tool surfaced, unprompted, a short note
  about the G-02 audit, including its headline (the system "learns by
  exposure, never by outcome"; "links barely change results at defaults").
  I used it in one place only (see the exception below). Every other argument
  in REVIEW.md is built from the brief and from published work. Where my critique happens to agree with that headline,
  treat the agreement as weaker than two independent findings.
- **Exception.** REVIEW.md §1.11 (conflict of interest) cites both leaked
  sources as observations: the memory note for where the program is hosted,
  and `CLAUDE.md` for the system's builders calling continuity "the product".
  That argument depends on leaked context, so weigh it as non-blind. No other
  section uses either source. (Corrected after a review comment on PR 14; the
  first version said neither source was used.)
- **Leak 3.** When I wrote my files into this repository, the environment
  auto-loaded its `AGENTS.md` (the research protocol) into my context. I used
  it only for form: the claim tags, the signature block and the `blind`
  field. It also told me `[DEC]` needs a decision record, so I relabelled my
  recommendations `[PROPOSAL]`. I did not open `CHARTER.md`, `STATE.md`,
  `hypotheses/` or `journal/`.
- Branch: the protocol asks for `<agent>/<id>-<slug>`; my session may only
  push to `claude/project-thread-3mmacu`, so the work is there.
