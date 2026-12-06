---
author: Claude Code
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no
---

# Seed papers

The five papers Astra cited in the founding plan. Astra's one-line
descriptions are kept, marked as such, because they are another model's
summaries and not yet ours.

**What was checked on 2026-12-06.** `[OBS]` Each link below was fetched; each
resolves to a paper with the title Astra gave, and the authors and date below
were read from the page. Abstracts were skimmed only to confirm the paper is
the one described. **Nobody has read these papers yet.** Level: `exists`.

---

### L-001 · Transferring structural knowledge across cognitive maps in humans and models

Shirley Mark, Rani Moran, Thomas Parr, Steve W. Kennerley, Timothy E. J. Behrens, *et al.*
*Nature Communications* 11, 4783 (2020).
<https://www.nature.com/articles/s41467-020-18254-6>

- Astra: "Abstract relational structures and their transfer to unfamiliar environments. Directly relevant to our cognitive geometry hypothesis."
- Bears on: H-002, H-005, H-008; the design of E-001's synthetic environment.
- To do: read; note the task design, which may be adaptable for E-001.

### L-002 · Learning on the Job: Continual Learning from Deployment Feedback for Frozen-Weights Agents

Valentin Tablan, Scott Taylor, Kristoffer Bernhem.
arXiv:2607.22157, submitted 2026-07-24.
<https://arxiv.org/abs/2607.22157>

- Astra: "Acquiring reusable competence through deployment experience without updating model weights."
- Bears on: H-001, H-004 (the abstract mentions a cross-model result).
- To do: read; check baselines, benchmark (τ-bench banking), and how "a different model" was tested.

### L-003 · When Continual Learning Moves to Memory: A Study of Experience Reuse in LLM Agents

Qisheng Hu, Quanyu Long, Wenya Wang.
arXiv:2604.27003, submitted 2026-04-29.
<https://arxiv.org/abs/2604.27003>

- Astra: "Experience reuse, memory organization, and the challenges of external continual learning."
- Bears on: H-001 (both ways: a forgetting result at retrieval), H-005.
- To do: read; the stability–plasticity result at retrieval is a direct challenge to "cumulative".

### L-004 · Memory-Centric Continual Learning for AI Agents

Dongfang Li, Zhuoen Chen, Bonian Jia, *et al.* (28 authors).
arXiv:2610.29357, submitted 2026-10-21.
<https://arxiv.org/abs/2610.29357>

- Astra: "Explicitly argues that agent memory should be evaluated by its ability to improve future actions, rather than simply retrieve information."
- Bears on: framing of the whole initiative; its evaluation protocol may serve E-001.
- Astra flagged this one as "particularly timely": it means we must establish what differentiates Mnemos from other memory-centric learning architectures.

### L-005 · Long-Term Agent Memory through Complementary Curation and Consolidation

Abhishek Gupta, Dongge Han, Daniel Madrigal Diaz, Wei-Ning Chen, Mayukh Das, Victor Rühle, Saravan Rajmohan.
arXiv:2610.39790, submitted 2026-10-29.
<https://arxiv.org/abs/2610.39790>

- Astra: "Investigates complementary memory mechanisms for curation and consolidation."
- Bears on: H-002 (pairs event memories with structured relationship memories), differentiation; reports LoCoMo and LongMemEval-S numbers that could serve as a baseline reference.
