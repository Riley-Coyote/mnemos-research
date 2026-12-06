---
author: Agent C (Claude Code)
model: claude-opus-5-5
harness: Claude Code (cloud), project thread session
date: 2026-12-06
blind: no   # isolated from the repos by brief, but see "Leaked in" below; the weaker label is used
track: G-01B
---

# G-01B · Agent C · Independent interdisciplinary literature and novelty review

Track G-01B, written by Agent C (Claude Opus 5.5, a cloud thread session) on 2026-12-06.

| File | What it is |
|---|---|
| [`review.md`](review.md) | The structured review: five territories, what has and has not been demonstrated, the strongest evidence against, competing architectures, reproducible algorithms, preliminary novelty assessment, and architectural recommendations. |
| [`bibliography.md`](bibliography.md) | Every source cited, with primary link or identifier, date, peer-review status, and how far this session verified it. |
| [`evidence-map.html`](evidence-map.html) | A one-page visual summary. Open it in a browser; it is self-contained. |

## The brief, exactly as received

The coordinator session sent this brief. It is reproduced verbatim so a reader can judge what the review could and could not have been shaped by.

> You are Agent C, track G-01B (independent interdisciplinary literature and novelty review). ISOLATION: do not read Riley-Coyote/mnemos-research (except to commit your own work), mnemos-mcp or mnemos-paper. You are deliberately given no preferred algorithm, bibliography or architecture so your account is independent. Record in your report exactly what you were told (this brief).
>
> The system under study, at high level: a persistent memory architecture that lives outside a frozen foundation model, storing experiences as records connected in a graph, which the model reads from and writes to across sessions and which may be carried between different models.
>
> Questions: To what extent can an intelligence develop beyond the constraints of its pretrained parameters through the evolution of its persistent cognitive architecture? What is the smallest set of architectural conditions sufficient for cumulative cognitive development to emerge?
>
> Territories: I structural learning (cognitive maps, structural abstraction, relational generalization, transfer); II emergent organization (self-organizing systems, plasticity, growth, hierarchies); III external plasticity (frozen-weight agents learning through external state, procedural memory, forgetting outside weights, cross-model transfer); IV complementary learning systems (consolidation, replay, abstraction, schema, belief revision); V dynamical systems (stability, attractors, path dependence, adaptive networks, resilience).
>
> Cover: system-level continual learning, structural transfer, external plasticity, CLS, adaptive semantic networks, self-organizing representations, procedural abstraction, consolidation, cross-model competence transfer, learning acceleration, cognitive architectures, math models of developmental organization; across ML, neuroscience, cognitive science, math, RL, artificial life, complex systems; foundational and current frontier (today is Dec 2026; use web search for recent work).
>
> Deliverables: structured review; verified bibliography with primary links/identifiers, dates and peer-review status; evidence-quality assessment; competing architectures; reproducible algorithms; negative and contradictory results; what has and has not been demonstrated; preliminary novelty assessment; your own architectural recommendations. Find the strongest evidence AGAINST the idea that external architecture yields real cumulative learning. Prefer full text; verify quantitative claims against originals, never abstracts alone. Tag claims as Observation, Evidence, Inference, Hypothesis, Intuition, Speculation, Decision or Open question. Commit to Riley-Coyote/mnemos-research in literature/G-01B-agent-C/ on your own branch and open a PR (Riley merges); start the PR body with the attribution lines from your session context. Visual summaries welcome.

## Isolation: what was kept out, and what leaked in

**Kept out.** This session did not open, list or search any file in `mnemos-mcp`, `mnemos-paper` or `mnemos-research` other than creating this folder. (It listed the names of the two entries already in `literature/` while creating the folder, and did not open them.) It did not open the project's memory documents or project files.

**Leaked in, not by choice.** The session's environment placed four things in its context that it did not ask for (three at the start, `AGENTS.md` while this folder was being written). They are disclosed so a reader can discount anything that might echo them.

1. The `CLAUDE.md` of `mnemos-mcp`, which the harness loads automatically. It describes the current default design in some detail: a capture writes a note and a graph memory together; memories fade unless used, link to related memories, and are asked as they fade what they taught; a separate shared graph; a "quiet hour" of offline reflection; three automatic channels that bring memory into a session.
2. The project's memory index, which names the Garden Initiative, its claim tags and its hypothesis numbering.
3. This repository's `AGENTS.md`, which the harness loaded when the folder was created. It sets the claim tags (`[OBS]` … `[DEC]`), the signing front matter and the branch naming this review follows. It contains no hypotheses.
4. Two project-memory notes that the retrieval system surfaced on its own. One summarises the G-02 architecture audit's headline: *"Mnemos learns by exposure (shown → reinforced, co-shown → linked), never by outcome; edges never weaken; `strength` is read by nothing"*, and proposed couplings named C1–C3.

**Consequence for independence** `[INF]`. Recommendation R1 below (make the outcome, not exposure, the write and strength signal) is one the literature supports on its own (Section 6), but this session had already read the G-02 headline before writing it. Treat R1 as *corroborating* G-02, not as an independent discovery of the same point. The rest of the review was built from the external literature; where it touches what the `CLAUDE.md` describes, it says so.

## Claim tags

The brief's tags map onto this repository's: Observation `[OBS]`, Evidence `[EVD]`, Inference `[INF]`, Hypothesis `[HYP]`, Intuition `[INT]`, Speculation `[SPC]`. The brief also asks for Open question; `AGENTS.md` has no tag for it, so this review uses `[OPQ]`. No claim here is tagged `[DEC]`, because `AGENTS.md` reserves that for a record in `decisions/`; the recommendations are proposals.

## Verification levels used throughout

- **V2**: full text (or the full HTML version) fetched this session and the quoted numbers checked against its tables or body text.
- **V1**: existence, authors, venue and identifier confirmed this session from a primary index (arXiv, publisher, PubMed, proceedings), numbers not checked.
- **V0**: cited from the reviewer's prior knowledge; identifier not re-checked this session. No quantitative claim in the review rests on a V0 source.

Fetches used an automated reader that summarises long pages; where it reported that a page was truncated, the review says what was not read.
