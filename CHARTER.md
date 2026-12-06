# Charter · The Garden Initiative

*Mnemos research program. Provisional name. Founded 2026-12-06.*

> We seek to discover the conditions under which digital intelligence can grow
> through experience, developing persistent, cumulative, and transferable
> cognitive organization.
>
> We favor generative principles over predetermined structures, minimal
> mechanisms over unnecessary complexity, and architectures that enable
> development rather than prescribe its outcome.
>
> Our ambition is not merely to build a system that remembers an
> intelligence's past, but to discover whether that past can become an active
> participant in its future development.

---

## The governing principle

**We are investigating the conditions for cognitive development, not
attempting to engineer a predetermined form of intelligence.**

Everything else in this repository grows from that sentence. When a proposal
would fix the shape of what develops rather than the conditions it develops
in, it needs a stronger argument.

## The two questions

Every experiment, architectural proposal and assignment should help answer
one or both. If a piece of work answers neither, say so in it, and say why it
is still worth doing.

**Primary.** To what extent can an intelligence develop beyond the
constraints of its pretrained parameters through the evolution of its
persistent cognitive architecture?

**Secondary.** What is the smallest set of architectural conditions
sufficient for cumulative cognitive development to emerge?

## Principles

1. **Rigorous enough to be credible, free enough to be surprised.** Formal
   hypotheses and preregistered experiments sit beside a journal of
   intuitions, abandoned directions and odd observations. Not every valuable
   idea arrives already wearing the clothes of a scientific hypothesis.
2. **A disproof is a result.** We record a hypothesis being refuted with the
   same care as one being supported. A null result on E-001 is worth knowing.
3. **Simplicity wins ties.** If a simpler mechanism does as well, it is the
   finding. If v2 performs as well as v4, that is a victory for simplicity.
4. **Look before adding.** Before proposing a new subsystem, establish what
   the existing one already does (G-02). The missing ingredient may be a
   relationship between parts that already exist.
5. **Independent convergence over enthusiastic elaboration.** Some
   researchers are kept blind to our preferred hypotheses on purpose. An
   observation reached independently counts for more than one we suggested.
6. **Harness-agnostic.** No single chat, agent, model or platform is the
   custodian of this research. This repository is. Any agent that can read a
   git repository can take part, by following [`AGENTS.md`](AGENTS.md).
7. **Anyone may be challenged.** Agents may contest conclusions reached by
   other agents, by Astra, by Claude, or by Riley. Disagreement is recorded,
   not smoothed over.
8. **Live memory is not a test bed.** Experimental learning stays isolated
   from any real person's or agent's memory graph until its failure modes are
   understood: maladaptive learning, feedback contamination, false-belief
   reinforcement, loss of useful memories.

## Relation to Mnemos

[Mnemos](https://github.com/Riley-Coyote/mnemos-mcp) is the production
memory system. This repository studies it and may, in time, propose changes
to it, but it never changes it directly. A proposal that reaches production
travels as an ordinary pull request to `mnemos-mcp`, under that repository's
own rules, citing the decision record here that justifies it.

When this repository describes how Mnemos works, it cites a commit SHA and a
file and symbol in `mnemos-mcp`. Mnemos has been redesigned more than once and
its older designs are still written down in places; the code at a named
commit decides what is true.

## Roles

Initial assignments, chosen for the strengths of the tools at hand. They are
not fixed; an agent may take on any role by saying so in its contribution.

| Role | Initially held by | Work |
| --- | --- | --- |
| Research direction | Riley + Astra (ChatGPT) | The vision; synthesis; hypotheses; priorities |
| Scientific literature | Deep-research agents | Precedent, novelty, methods |
| Architecture analysis | Claude Code | What Mnemos already does; the gap between memory and learning |
| Experimental engineering | Codex | Harnesses, graph perturbation tools, benchmarks |
| Mathematical exploration | Independent reasoning models | Graph dynamics, activation, plasticity, stability, minimal update rules |
| Adversarial review | An independent model or agent | Confounds, competing explanations, attempts at falsification |

## The four tracks of Phase I

| Track | Name | Question it serves |
| --- | --- | --- |
| **G-01** | Scientific foundations | Has this been done, and what does the science already say? |
| **G-02** | Architectural archaeology | What developmental mechanisms already exist in Mnemos, latent or active? |
| **G-03** | Cognitive geometry | Does learned graph structure improve generalization, not just retrieval? (E-001) |
| **G-04** | Minimal plasticity | What is the simplest rule set that grows stable, useful organization? |

## How this charter changes

By a decision record in [`decisions/`](decisions/), accepted by Riley. The
founding conversation stays as it was written, in
[`journal/2026-12-06-founding-plan-astra.md`](journal/2026-12-06-founding-plan-astra.md).

---

*We don't need to know how to build the garden in its mature form yet. We need
to find out what makes the first seed grow.*
