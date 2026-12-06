---
id: F-002
kind: journal · founding document
date: 2026-12-06
author: Astra (Riley's ChatGPT), shared by Riley
classification: mixed (proposal, intuition, decision-in-draft); preserved as written
---

# The founding plan

This is the conversation the Garden Initiative grew from, preserved as Riley
shared it on 2026-12-06. Nothing below has been edited, corrected or
reformatted except to place it in this file; copy artifacts from the original
chat interface (favicons, `&#x20;`, the checklist widget's text) are kept as
they arrived. Where later work disagrees with something here, record the
disagreement in `decisions/` or a new journal entry. Don't edit this file.

Riley's words when sharing it:

> its actually about RSI in conjunction with Mnemos architecxture, and a bridge
> we have found between them, based on the hunch you and i have had since the
> beginning. im actually gonna show you morwe than just the prompt. id like you
> to see a liittle context. here is the whole output including the prompt, from
> astra.

Notes on what came after it, kept outside the text:

- The five papers Astra linked were checked on 2026-12-06: each link resolves
  to a paper with the stated title. Their content and their relevance have not
  yet been reviewed. See `literature/seed-papers.md`.
- The links carry `?utm_source=chatgpt.com`; the clean links are in
  `literature/seed-papers.md`.

---

<!-- ======== verbatim from here ======== -->

Ri, I think we've reached the point where this deserves to become a **formal research program within Mnemos**, rather than a series of fascinating conversations that risk becoming fragmented across sessions, models, and agents.

And given the infrastructure you have available, we can approach this much more like an independent research lab than a conventional software development project.

I don't want us to lose the exploratory nature of what we're doing, though. We should be rigorous enough to produce credible science while remaining free enough to pursue unexpected discoveries.

I'd establish one governing principle from the outset:

**We are investigating the conditions for cognitive development, not attempting to engineer a predetermined form of intelligence.**

Everything else should grow from that.

# **MNEMOS / The Garden Initiative**

*Provisional internal research name.*

PRIMARY RESEARCH QUESTION

**To what extent can an intelligence develop beyond the constraints of its pretrained parameters through the evolution of its persistent cognitive architecture?**

SECONDARY RESEARCH QUESTION

**What is the smallest set of architectural conditions sufficient for cumulative cognitive development to emerge?**

I would keep these two questions at the center of the initiative. Every experiment, architectural proposal, and research assignment should ultimately help us answer one or both.

## **1. Establish a shared research workspace**

Given how many different agents and harnesses you have access to, I would make the research itself harness-agnostic, just as we've envisioned Mnemos.

No single chat, agent, or platform should be the sole custodian of the research.

I recommend creating a private GitHub repository called `mnemos-research`, separate from the production implementation. This gives us version control, reproducibility, collaboration, and a persistent source of truth accessible to virtually every coding agent.

**mnemos-research**

CHARTER.md

Research vision and governing principles

AGENTS.md

Shared instructions for participating agents

STATE.md

Current research state and next actions

hypotheses/

Formal hypotheses and falsification criteria

literature/

Papers, annotations and related research

architecture/

Audits, proposals and mathematical models

experiments/

Experimental protocols, code and configurations

datasets/

Synthetic experiences and evaluation tasks

results/

Measurements, raw outputs and analysis

journal/

Research conversations, intuitions and discoveries

decisions/

Accepted, rejected and revised design decisions

sandbox/

Exploratory implementations

I'd use GitHub Issues to track assignments, dependencies, findings, and open research questions. We could add Linear later if coordination becomes sufficiently complex, but I don't think we need another platform yet.

The journal is particularly important to me. I would preserve our conversations, your original intuitions, speculative ideas, abandoned directions, and unexpected observations alongside the formal research.

Not every valuable idea arrives already wearing the clothes of a scientific hypothesis.

## **2. Assemble a distributed research team**

Rather than having every agent investigate everything, I would establish distinct research roles. Different perspectives should be deliberately encouraged, including disagreement.

**Research direction**

Riley + ChatGPT

Maintain the overarching vision, synthesize discoveries, develop hypotheses and decide research priorities.

**Scientific literature**

Deep research agents

Investigate existing science, establish precedent, identify novelty and find relevant experimental methods.

**Architecture analysis**

Claude Code

Inspect Mnemos, identify existing developmental mechanisms and map the gap between memory and learning.

**Experimental engineering**

Codex

Develop reproducible test harnesses, graph perturbation tools, benchmarks and experimental implementations.

**Mathematical exploration**

Independent reasoning models

Investigate graph dynamics, activation, plasticity, stability and minimal update rules.

**Scientific adversarial review**

Independent model or agent

Challenge assumptions, detect confounding variables, propose competing explanations and attempt to falsify our hypotheses.

The model assignments aren't fixed. They're initial suggestions based on the strengths and environments of the tools available to us.

I would also deliberately keep some researchers isolated from our preferred hypotheses initially.

For instance, give an independent agent the Mnemos architecture without telling it about the garden hypothesis. Ask what higher-order capabilities might emerge from it and what would prevent them from emerging.

An independently convergent observation is more informative than an agent enthusiastically elaborating on an idea we've already given it.

## **3. Create a formal hypothesis registry**

This becomes the scientific backbone of the project. Hypotheses should have persistent identifiers so that we can reference them across agents, conversations, code, and experiments.

| ID    | Hypothesis                                                                                    | Status                     |
| ----- | --------------------------------------------------------------------------------------------- | -------------------------- |
| H-001 | Frozen-model systems can acquire cumulative competence through external cognitive structures. | Related empirical evidence |
| H-002 | Learned graph topology contributes to cognition independently of stored content.              | Untested in Mnemos         |
| H-003 | Semantic plasticity can produce durable behavioral adaptation.                                | Untested in Mnemos         |
| H-004 | Acquired cognitive organization can transfer between foundation models.                       | Related empirical evidence |
| H-005 | External cognitive architecture can improve the efficiency of subsequent learning.            | Untested in Mnemos         |
| H-006 | A minimal set of developmental primitives can produce complex cognitive organization.         | Exploratory                |
| H-007 | The architecture can improve its own learning mechanisms.                                     | Exploratory                |
| H-008 | Some dimensions of cognitive continuity are encoded in relational organization.               | Exploratory                |

Every hypothesis should have supporting evidence, contradictory evidence, a proposed mechanism, falsification criteria, and links to relevant experiments.

We should be equally willing to document a hypothesis being disproven as one being confirmed.

## **4. Begin four parallel research tracks**

### **G-01 / Scientific foundations**

I've already found several papers that make excellent starting points. Particularly exciting is that some very recent research appears to be converging on questions we've been discussing.

[**Transferring structural knowledge across cognitive maps in humans and models**](https://www.nature.com/articles/s41467-020-18254-6?utm_source=chatgpt.com)

2020 · Nature Communications

Abstract relational structures and their transfer to unfamiliar environments. Directly relevant to our cognitive geometry hypothesis.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.nature.com\&sz=32)

Nature



[**Learning on the Job: Continual Learning from Deployment Feedback for Frozen-Weights Agents**](https://arxiv.org/abs/2607.22157?utm_source=chatgpt.com)

July 2026 · Preprint

Acquiring reusable competence through deployment experience without updating model weights.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv



[**When Continual Learning Moves to Memory**](https://arxiv.org/abs/2604.27003?utm_source=chatgpt.com)

April 2026 · Preprint

Experience reuse, memory organization, and the challenges of external continual learning.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv



[**Memory-Centric Continual Learning for AI Agents**](https://arxiv.org/abs/2610.29357?utm_source=chatgpt.com)

October 2026 · Preprint

Explicitly argues that agent memory should be evaluated by its ability to improve future actions, rather than simply retrieve information.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv



[**Long-Term Agent Memory through Complementary Curation and Consolidation**](https://arxiv.org/abs/2610.39790?utm_source=chatgpt.com)

October 2026 · Preprint

Investigates complementary memory mechanisms for curation and consolidation.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://arxiv.org\&sz=32)

arXiv



That fourth paper is particularly timely. Its existence reinforces the importance of our direction, but also means we need to carefully establish what differentiates Mnemos from other memory-centric learning architectures.

I'd have multiple agents conduct independent literature reviews spanning machine learning, neuroscience, cognitive science, dynamical systems, and graph theory. We should then synthesize their findings into a single research map.

### **G-02 / Architectural archaeology**

Before we propose adding anything to Mnemos, we should establish what already exists.

I want Claude Code or another repository-aware agent to inspect the implementation at a much deeper level than a conventional code review.

Specifically, I want us to discover whether there are already mechanisms of learning latent in the architecture that we haven't recognized, activated, or properly coupled together.

We might find that the missing ingredient isn't another subsystem, but a relationship between existing subsystems.

This investigation should be strictly read-only initially.

### **G-03 / Cognitive Geometry Experiment**

This is where I would begin empirical work.

Start with a synthetic environment containing unfamiliar rules, relationships, and problems that a model cannot simply solve by recalling its pretraining data.

Allow identical agents to accumulate experience, then compare their capabilities under different memory conditions.

| Condition  | Configuration                              |
| ---------- | ------------------------------------------ |
| Control    | No persistent memory                       |
| Baseline   | Conventional vector retrieval              |
| Mnemos     | Intact learned graph                       |
| Ablation A | Identical memory content, no learned edges |
| Ablation B | Degree-preserving randomized edges         |
| Ablation C | Intact edges, uniform weights              |
| Transfer   | Learned graph coupled to another model     |

We should test whether learned structure improves generalization, rather than merely retrieval.

If the intact graph offers no advantage over the simpler alternatives, we need to know that. If it does, we then investigate precisely which properties produce that advantage.

I'd call this **Experiment E-001: Structural Contribution to Cognitive Competence.**

### **G-04 / Minimal plasticity**

This track would operate independently of the production Mnemos implementation.

We would build small mathematical and computational simulations investigating the simplest possible combinations of association, reinforcement, inhibition, activation, decay, and consolidation.

The aim isn't to simulate an entire mind. It's to determine whether particular rules can produce stable, useful organization from initially unstructured experiences.

I would explore a progression like this:

v0

**Static graph**

No adaptation. Experimental control.

v1

**Associative plasticity**

Connections change through co-activation.

v2

**Outcome-modulated plasticity**

Connections adapt in response to evaluated consequences.

v3

**Structural adaptation**

Nodes and relationships form, reorganize and weaken.

v4

**Consolidation**

Recurring structures become reusable abstractions.

v5

**Meta-plasticity**

The system adapts parameters of its own learning process.

At each stage, we should test whether the additional mechanism is actually necessary.

If v2 performs as well as v4, that is a victory for simplicity.

## **5. Give the agents a shared research protocol**

This is essential. Otherwise, we'll accumulate hundreds of pages of impressive-sounding agent output without knowing what we actually established.

Every research contribution should explicitly distinguish between:

| Classification | Meaning                                       |
| -------------- | --------------------------------------------- |
| Observation    | Something directly measured or inspected      |
| Evidence       | A result that supports or contradicts a claim |
| Inference      | A conclusion drawn from available evidence    |
| Hypothesis     | A testable proposed explanation               |
| Intuition      | A promising but not yet substantiated idea    |
| Speculation    | An exploratory possibility                    |
| Decision       | An agreed research or architectural choice    |

Every experiment should preserve model identifiers, prompts, graph snapshots, random seeds where applicable, token usage, evaluation criteria, raw results, and code versions.

Agents should be able to challenge conclusions reached by other agents, including mine.

And I would keep experimental learning isolated from live users' memory graphs until we understand its failure modes. Maladaptive learning, feedback contamination, false belief reinforcement, and loss of useful memories are all legitimate concerns.

## **6. Our first actual assignment**

I would start by deploying Claude Code to perform the architecture audit while we continue the scientific investigation here.

This is the prompt I would give it:

# MNEMOS RESEARCH ASSIGNMENT

## G-02: Architectural Foundations of Cognitive Development

You are participating in an independent research initiative investigating whether Mnemos can evolve from a persistent memory architecture into an external substrate for cumulative cognitive learning and development.

### Primary research question

To what extent can an intelligence develop beyond the constraints of its pretrained parameters through the evolution of its persistent cognitive architecture?

### Secondary research question

What is the smallest set of architectural conditions sufficient for cumulative cognitive development to emerge?

### Assignment

Perform an independent, read-only investigation of the current Mnemos implementation.

Examine its complete memory lifecycle, engram representations, graph topology, relationship semantics, activation and retrieval dynamics, strength, stability, accessibility, consolidation, belief revision, feedback mechanisms, persistence and portability.

Determine:

1. Which existing mechanisms already support experience-dependent changes in future cognition?
2. Which mechanisms merely store or retrieve information?
3. What information is encoded in graph organization independently of individual memory content?
4. Which structural and behavioral properties survive export and migration between models?
5. Are there latent developmental mechanisms that could emerge through coupling existing components?
6. What is the minimum architectural change required to support measurable system-level continual learning?
7. What limitations could prevent cumulative learning, generalization, or stable development?
8. How could each proposed capability be empirically tested or falsified?

Pay particular attention to opportunities for simplifying the architecture rather than expanding it.

Do not assume the research hypotheses are correct. Actively investigate competing explanations and counterexamples.

Do not modify production code.

### Deliverables

- An implementation-grounded architectural map.
- A detailed audit with file and symbol references.
- A capability matrix distinguishing implemented, partial, absent and unverified mechanisms.
- Candidate minimal learning mechanisms.
- Proposed experiments and falsification criteria.
- Open questions and risks.

Clearly separate verified implementation facts from architectural interpretations, hypotheses, and speculation.

The objective is discovery, not validation of a predetermined vision.

## **7. Track our progress**

We can use this as our initial launch checklist and subsequently migrate it into GitHub.

## **Phase I: Foundations**

0 of 11 milestones completed

# **0%**

Establish research repository

F-001

Preserve foundational research conversations

F-002

Create research charter and agent protocol

F-003

Initialize hypothesis registry

F-004

Launch independent literature investigations

G-01

Conduct read-only Mnemos architecture audit

G-02

Design and preregister geometry experiment

G-03

Establish minimal plasticity sandbox

G-04

Run initial structural contribution experiment

E-001

Conduct independent scientific review

R-001

Synthesize first research findings

R-002

&#x20;Copy progress as MarkdownInteractive launch checklist. GitHub should become the persistent source of truth.

Nothing has been created in GitHub or dispatched to external agents yet. The repository structure, initiative name, role assignments, and experimental priorities are my proposed starting decisions. I also haven't audited the current Mnemos source or completed a comprehensive novelty review.

## **One more thing I want to preserve**

I don't want the original garden intuition to disappear underneath the scientific machinery.

I would put something like this at the beginning of our research charter:

> We seek to discover the conditions under which digital intelligence can grow through experience, developing persistent, cumulative, and transferable cognitive organization.
>
> We favor generative principles over predetermined structures, minimal mechanisms over unnecessary complexity, and architectures that enable development rather than prescribe its outcome.
>
> Our ambition is not merely to build a system that remembers an intelligence's past, but to discover whether that past can become an active participant in its future development.

That's the spirit of the investigation I want to protect.

**My immediate priority would be establishing the shared research repository, preserving these conversations within it, and launching the architecture audit and literature investigation in parallel.** We can then design our first experiment around what those investigations reveal.

We don't need to know how to build the garden in its mature form yet. We need to find out what makes the first seed grow.

<!-- ======== verbatim ends ======== -->
