---
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no
source: index; written at filing
---

# Literature

Papers, annotations and related research (track **G-01**).

One file per paper or tight cluster, named `L-###-short-slug.md`, holding:
citation, clean link, **verification level**, what the paper actually shows
(with page or section), how it bears on which hypothesis, and what
differentiates Mnemos from it. Summarize from the paper, never from another
model's summary of it.

## Verification levels

Every entry says how far it has been checked. Literature found by a chat model
can name papers that do not exist, or misstate what real ones say.

| Level | Meaning |
| --- | --- |
| `unverified` | Cited by someone; nobody has opened the link |
| `exists` | The link resolves to a paper with this title and these authors |
| `abstract` | The abstract has been read and the summary matches it |
| `read` | The paper has been read; claims here cite sections |
| `assessed` | Read critically: methods, controls, limits noted |

Only `read` or `assessed` entries may be cited as `[EVD]` in a hypothesis.

## Index

| ID | Paper | Year | Level | Bears on |
| --- | --- | --- | --- | --- |
| L-001 | Mark et al., *Transferring structural knowledge across cognitive maps in humans and models* | 2020 | exists | H-002, H-005, H-008 |
| L-002 | Tablan et al., *Learning on the Job: Continual Learning from Deployment Feedback for Frozen-Weights Agents* | 2026 | exists | H-001, H-004 |
| L-003 | Hu et al., *When Continual Learning Moves to Memory* | 2026 | exists | H-001, H-005 |
| L-004 | Li et al., *Memory-Centric Continual Learning for AI Agents* | 2026 | exists | H-001, framing |
| L-005 | Gupta et al., *Long-Term Agent Memory through Complementary Curation and Consolidation* | 2026 | exists | H-002, differentiation |

Details: [`seed-papers.md`](seed-papers.md).

Also here:

- [`coordinator-bibliography.md`](coordinator-bibliography.md) · ChatGPT's starting bibliography from the master directive §8. All `unverified`. Withheld from Agent C until its report is recorded.
- `G-01B-agent-C/` · Agent C's independent literature and novelty report, written without the bibliography or the seed papers.

## G-01 plan

*Superseded in part by the master directive: G-01B (Agent C) is the independent review; field reviews follow it.*

Several independent reviews, each in one field, then one synthesis into a
research map: machine learning (continual learning, memory-augmented agents,
retrieval), neuroscience (consolidation, cognitive maps, plasticity), cognitive
science (schemas, transfer), dynamical systems (stability, attractors), graph
theory (network growth, null models for rewiring). Each review lands as
`literature/reviews/<field>.md`, signed per `AGENTS.md`.
