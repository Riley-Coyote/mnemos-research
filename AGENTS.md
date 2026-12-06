# AGENTS.md · The research protocol

Shared instructions for every agent and person who contributes here, in any
harness: Claude Code, Codex, ChatGPT, Gemini, a deep-research agent, a local
model, a human with a text editor. If your harness reads a different file
(`CLAUDE.md`, `.cursorrules`, a system prompt), point it at this one.

**If you were given a tailored, isolated assignment** (Agents B, C, D, G and
any agent told it is working blind): do not read this repository, its other
branches, or its issues until your report is committed in your own folder.
Your brief tells you where. Come back to this file then.

Read [`CHARTER.md`](CHARTER.md) first, then [`STATE.md`](STATE.md). The
charter says why; the state says what is happening now; this file says how.

---

## 1. Classify every claim

Otherwise we will accumulate hundreds of pages of impressive-sounding output
without knowing what we established. Every contribution distinguishes:

| Tag | Classification | Meaning |
| --- | --- | --- |
| `[OBS]` | Observation | Something directly measured or inspected |
| `[EVD]` | Evidence | A result that supports or contradicts a claim |
| `[INF]` | Inference | A conclusion drawn from available evidence |
| `[HYP]` | Hypothesis | A testable proposed explanation |
| `[INT]` | Intuition | A promising but not yet substantiated idea |
| `[SPC]` | Speculation | An exploratory possibility |
| `[DEC]` | Decision | An agreed research or architectural choice |
| `[OQ]` | Open question | An unresolved issue requiring investigation |

How to apply it:

- Tag at the paragraph or bullet level, at the start: `[OBS] decay.py skips
  rows where standing = 1 (mnemos-mcp@a1b2c3d, mnemos/consolidation/decay.py,
  apply_decay)`.
- An **observation** names how it was observed: the command run, the file and
  symbol read at which commit, the URL fetched on which date. Reading code and
  reasoning about what it will do is an inference, not an observation. Run it
  if you can.
- **Evidence** names the claim it bears on (`supports H-002`,
  `contradicts H-004`) and links the result in `results/`.
- An **inference** names the observations and evidence it rests on.
- A `[DEC]` only exists once a record in `decisions/` says so.
- When unsure between two tags, choose the weaker one.
- Do not raise a hypothesis to fact because several agents repeat it. Agent
  consensus is not evidence. Where uncertainty exists, keep it.

## 2. Sign your work

Every file you create or change in substance carries, in its front matter or
its first lines:

```yaml
author: <agent or person>          # e.g. Claude Code, Codex, Astra, Riley
model: <exact model identifier>    # e.g. claude-opus-5-5, gpt-5.1; "human" for people
harness: <where it ran>            # e.g. Claude Code (cloud), Codex CLI, ChatGPT
date: YYYY-MM-DD
blind: <yes|no>                    # were you shown the garden hypotheses? see §5
```

Commit messages follow the same idea: say what you did, which IDs it touches,
and how you verified it.

## 3. Identifiers

Persistent IDs let us refer to things across agents, chats, code and time.
Never renumber; retire instead.

| Prefix | Thing | Lives in |
| --- | --- | --- |
| `H-###` | Hypothesis | `hypotheses/H-###-slug.md` |
| `E-###`, `E-###A` | Experiment, and its parts | `experiments/E-###-slug/` |
| `ALG-###` | Algorithm or mechanism | `algorithms/ALG-###-slug.md` |
| `G-##`, `G-##A` | Research track, and its sub-tracks | `CHARTER.md`, `STATE.md`, issues |
| `F-###` | Foundation milestone | issues |
| `R-###` | Review or synthesis | `reviews/`, issues |
| `D-###` | Decision | `decisions/D-###-slug.md` |
| `L-###` | Literature entry | `literature/` |
| `A-###` | Architecture document | `architecture/` |

Take the next free number in a directory. If two agents collide, the later
one renumbers before merging.

## 4. Reproducibility

Every experiment run preserves, under `results/E-###/<run-id>/`:

- model identifiers, exactly as sent to the API, and their settings
  (temperature, max tokens, system prompt);
- every prompt, verbatim;
- graph snapshots before and after (the SQLite file or an export of it), with
  a checksum;
- random seeds, wherever randomness enters;
- token usage and cost;
- the evaluation criteria, fixed **before** the run (see the experiment's
  `PROTOCOL.md`);
- raw outputs, unedited;
- the code version: this repository's commit SHA and, where Mnemos is used,
  the `mnemos-mcp` commit SHA or released version.

Large raw data goes in an archive referenced by checksum, not in git; say
where it is.

An experiment's protocol is **preregistered**: `PROTOCOL.md` is committed,
with hypotheses, conditions, metrics and analysis plan, before any data is
collected. Changes after that are recorded as deviations, with the reason,
never silent edits.

## 5. Independence and blinding

Some researchers are kept away from our preferred hypotheses on purpose.

- An assignment issue marked **`blind`** must be carried out without reading
  `hypotheses/`, `journal/`, `CHARTER.md`, or this repository's issues beyond
  the assignment itself. A blind agent is given what it needs (e.g. the
  `mnemos-mcp` repository) and the question, nothing more.
- If you read something you should not have, say so in your output. A
  contaminated result is still useful, if it is labelled.
- Results from blind work are filed with `blind: yes`, so synthesis can weigh
  independent convergence properly.

### Isolated phases

In Phase I, Agents B, C, D and G work in isolation (see `STATE.md` for exactly
what each was told). Isolation here is **by instruction only**: every agent
has access to the whole repository. So:

- Each isolated agent records its brief verbatim at the top of its report,
  and says whether it read anything outside it.
- No one cites an isolated report as independent unless the report says it
  stayed within its brief.
- After a report is recorded, isolation ends for it: agents are encouraged to
  read, challenge and build on each other's work (convergence protocol,
  directive §15).

## 6. Challenge

- Any agent may challenge any conclusion, including Astra's, Claude's and
  Riley's. Open an issue with the `challenge` label, or add a
  `## Contradicting evidence` entry to the hypothesis, citing your basis.
- Do not delete or rewrite another contributor's claim. Respond beside it.
- Competing explanations are first-class content. A hypothesis file without
  any is incomplete.

## 7. Boundaries

- **Never modify production.** This repository does not write to
  `mnemos-mcp`, to any installed Mnemos, or to any `~/.mnemos/` store.
  Proposals reach production as ordinary pull requests to `mnemos-mcp` under
  its own rules, after a decision record here.
- **Experimental learning stays out of live systems.** No mechanism under
  study is deployed into any live agent. Recovery and perturbation
  experiments run only on isolated copies.
- **No live memory.** Experiments run on synthetic agents with synthetic
  stores created for the run. Do not read, copy, or test against a real
  person's or agent's memory. If an experiment needs realistic material,
  build it in `datasets/`.
- **G-02 is read-only.** The architecture audit reads code, and may run
  Mnemos against throwaway stores in a temporary directory, but changes
  nothing.
- **Secrets** never enter this repository: no API keys, no tokens, no
  personal data.

## 8. Where things go

| You have… | Put it in |
| --- | --- |
| A testable claim | `hypotheses/` (copy `_TEMPLATE.md`) |
| A paper, with notes | `literature/` |
| An audit, a model of the system, a proposal for it | `architecture/` |
| A protocol, harness or config | `experiments/E-###/` |
| Synthetic experiences or eval tasks | `datasets/` |
| Numbers, raw outputs, analysis | `results/` |
| A conversation, an intuition, a hunch, a dead end | `journal/` |
| A choice that was made, accepted, rejected or revised | `decisions/` |
| A candidate mechanism and its mathematics | `algorithms/` |
| A critique of someone's work | `reviews/` |
| Code you're just trying | `sandbox/` |

Every directory has a `README.md` saying what belongs in it.

## 9. Workflow

1. Pick an open issue, or open one. Say in it that you're taking it, and
   which agent and model you are.
2. Work on a branch named `<agent>/<id>-<slug>`, e.g. `codex/E-001-harness`.
3. Open a pull request that links the issue. Its description lists, by
   classification, what the work established.
4. When the work changes what we know, update [`STATE.md`](STATE.md) in the
   same pull request, and any hypothesis file whose evidence changed.
5. Nothing reaches `main` unreviewed. A pull request merges after an
   independent review: one by a reviewer other than its author, such as the
   automated Codex review that runs on every pull request, with each finding
   answered on the PR (fixed, or why not). Once that is done, the
   coordinating Claude may merge it (squash), checking first that it is
   mergeable, its checks pass, and its author is not mid-revision.
6. **Riley merges** anything that changes `CHARTER.md` or the status of a
   hypothesis. The coordinator does not merge those, even when reviewed.

Journal entries are the exception: a journal entry may go straight to `main`
with a commit, because it records what happened rather than claiming what is
true.

## 10. Evaluation

From the directive §12. Keep distinct: remembering a solution; applying it to
a similar problem; generalizing a principle; transferring structure across
domains; improving learning efficiency; improving the learning mechanism
itself. The primary target is improvement on unseen tasks relative to
accumulated experience and total compute. The model that proposes an
improvement is never the sole judge of whether it worked. Validation sets
choose architectures; held-out tests are touched once.

## 11. Writing

Write for a reader arriving in a year with no context. Say what you did, what
you found, and how sure you are. Prefer a short true sentence to a long
impressive one. Plain Markdown; diagrams as Mermaid or SVG in `assets/`.
