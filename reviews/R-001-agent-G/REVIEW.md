---
author: Agent G (Claude Code)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: partial  # shown only the one-line hypotheses in the brief; see BRIEF.md for three context leaks
---

# R-001 · Agent G · Adversarial review of the Garden hypotheses

Reviewer: Agent G, 2026-12-06. The brief I was given, and how well isolation
held, are in [BRIEF.md](BRIEF.md). I was asked to find reasons the program may
fail, not to defend or improve it. Where I propose experiments, they are
designed to kill hypotheses, not to rescue them.

Claim tags follow `AGENTS.md` §1: **[OBS]**, **[EVD]**, **[INF]**, **[HYP]**,
**[INT]**, **[SPC]**. Two additions: **[OQ]** marks an open question, and
**[PROPOSAL]** marks what the brief called a Decision. `AGENTS.md` says a
`[DEC]` exists only once a record in `decisions/` says so, so every
recommendation here is a proposal awaiting one. Sources are numbered and
listed at the end; I read abstracts and the sections cited, not every paper in
full. All [EVD] items are evidence from outside work bearing on the named
hypothesis; none comes from this program's own `results/`.

---

## 0. The verdict in one page

**[INF]** The program's central risk is not that the hypotheses are false. It
is that most of them will come back *positive* for reasons that have nothing
to do with learning, and the program, as briefed, has no control that can
tell the difference. A frozen model's behavior can change only through what
enters its context. Every hypothesis therefore reduces to a claim about a
*context-selection policy*, and the published record already shows that
context-selection policies of almost any shape produce gains on near-
distribution tasks, that the gains are often non-monotonic, and that simple
flat text memories match or beat structured ones much of the time.

| | Strongest objection | Most likely false-positive cause | Prior work that already bites | My call |
|---|---|---|---|---|
| H-001 | Gains are retrieval coverage, not competence | Near-duplicate test items; more tokens | ExpeL, CLIN, DC, ReasoningBank [5–8]; non-monotonic decay [1] | **Not novel as stated.** Keep only with similarity-stratified held-out tests |
| H-002 | Edges are recomputable from content and time | Graph is a second retrieval channel adding tokens | Graph RAG trails dense retrievers on simple tasks [9,10]; Mem0 > Mem0-graph [12] | **The decisive hypothesis.** Most likely to fail |
| H-003 | "Changes reasoning" = changes premises | Same reasoning over different context | Condensed experience often not causally used [3] | **Sharpen** or merge into H-001 |
| H-004 | Text is portable by construction | Ordinary information transfer | Text rule memory transfers across models [13]; optimized prompts don't [14] | **Trivially true** unless compared to a flat dump |
| H-005 | Later tasks are closer to stored ones | Coverage grows with store size | Overwriting and forgetting grow with horizon [2] | **Keep**, but only with a disjoint-domain design |
| H-006 | Unfalsifiable as worded | Graph complexity grows from noise | Preferential attachment needs no learning [INF] | **Drop or rewrite** with pre-registered metrics |
| H-007 | Bounded proxy can rise while true score falls | Hyperparameter search on the test | DGM objective hacking [15]; formal limits [16,17] | **High risk of overclaim** |
| H-008 | "Continuity" is undefined and the builders want it | Persona text in content, not structure | none direct [OQ] | **Rewrite** with a blinded discrimination test |
| H-009 | True of any stateful bounded system | Seed noise and LLM nondeterminism | Order effects already documented [2] | **Uninformative if positive.** Sharpen or drop |
| H-010 | Recovery = surviving redundant copies, or base model never needed it | Ceiling effects | none direct [OQ] | **Keep** with a savings design |
| H-011 | The LLM composes; the graph only fetches | Compositions already stored as text | Voyager-style skill libraries [INF]; overgeneralization [1] | **Keep**, attribution test required |

**[PROPOSAL]** If the program runs one experiment first, it should be the H-002
kill test in §3, because H-002, H-008 and much of H-005, H-006 and H-011
depend on the graph's *structure* doing work its *content* cannot. If
structure adds nothing against a content-derived graph at matched tokens,
roughly half the program collapses into "persistent RAG with LLM-written
notes", which is already well studied.

---

## 1. Cross-cutting objections

### 1.1 Retrieval will be mistaken for learning

**[INF]** With weights frozen, "the system learned X" can only mean "the
system now places into context something that makes the model do X". That is
retrieval plus curation. It becomes learning in any interesting sense only if
the *mapping* from new situations to useful context improves on situations the
store has never seen, i.e. it generalizes rather than looks up.

**[EVD]** Published memory agents already show sizable gains of the lookup
kind: Dynamic Cheatsheet took GPT-4o on Game of 24 from 10% to 99% by reusing
one stored Python solver [7]; ExpeL, CLIN and ReasoningBank report gains from
stored insights and trajectories [5,6,8]. These are real gains and none of
them requires a graph.

**[PROPOSAL]** Every competence result must be stratified by the test item's
maximum similarity to anything in the store (embedding cosine and, separately,
solution-template overlap). If the gain lives only in the high-similarity
strata, report it as retrieval, not learning.

### 1.2 Memory utility is non-monotonic, and the program's own verbs cause it

**[EVD]** Zhang et al. 2026 [1] ran seven memory frameworks and found that
when an LLM repeatedly consolidates experience into text memory, performance
rises and then falls, sometimes below the no-memory baseline (AWM on WebShop:
0.64 at 8 examples, 0.20 at 128, equal to no memory). On a 33-task ARC-AGI
slice, consolidating *from ground-truth solutions* dropped mean pass@1 from
58.5 to 38.5. The cause was the consolidation step, not the experience; an
episodic-only control that kept raw trajectories stayed competitive, and
in-place rewriting was the most damaging component.

**[EVD]** Dong et al. [2] find that final or cumulative accuracy hides this:
intermediate memory states can beat the final one, forgetting grows with
horizon, and on APIBench most memory methods ended *below* the memory-free
baseline on held-out tasks.

**[INF]** H-003, H-005, H-006 and H-011 all assume consolidation,
abstraction and reorganization are where value comes from. The best current
evidence says they are where value is *lost*. The program should expect this
failure, not discover it late.

**[PROPOSAL]** Report learning curves over the whole stream with confidence bands
across replicate runs, never a single final score. Include a raw-episode
(append-only, never rewritten) arm in every experiment.

### 1.3 Distilled memory may not be causally used at all

**[EVD]** Zhao et al. [3] intervened on agent memory directly. Emptying,
shuffling or swapping *raw* experience hurt performance. Emptying, corrupting,
swapping or replacing *condensed* experience (distilled heuristics) with
filler tokens usually changed nothing, even when it was the only memory
provided.

**[PROPOSAL]** Every claimed effect of organization needs a causal intervention of
this kind: replace the retrieved organized material with filler of equal
length, and with the same material from another agent's graph. If performance
doesn't move, the organization was decoration.

### 1.4 Context and compute will explain much of any gain

**[EVD]** Memory methods differ enormously in tokens: ExpeL-MT used about
7.4× the baseline's tokens and DC-RS about 36× [2]; global GraphRAG used
about 330,000 tokens per query against about 880 for vanilla RAG on one
dataset [10]. ReasoningBank's headline gains are reported alongside extra
test-time compute (MaTTS), and the abstract does not say whether baselines
were compute-matched [8].

**[INF]** "Matched context budget" at query time is not enough. Consolidation
is done by an LLM between tasks. That offline compute is training compute in
disguise and must be charged to the system. A fair rival gets the same total
LLM tokens to spend however it likes, for example on self-consistency or
best-of-N with a verifier, with no memory at all.

**[PROPOSAL]** Count, per arm: query-time input tokens, query-time output tokens,
offline (consolidation/maintenance) tokens, and wall-clock. Plot competence
against *total* tokens, not against experience count.

### 1.5 Simpler systems often win

**[EVD]**
- ConvoMem [11]: plain full context beat Mem0 by roughly 15–40 points across
  categories for histories up to about 150 conversations (preferences 77–90%
  vs 30–45%); RAG-style memory only becomes necessary later, for cost.
- Wu et al. [12], reimplementing ten memory systems: Mem0 usually beat its own
  graph variant Mem0g, which the authors attribute to graph triples losing
  information.
- Gutiérrez et al. [9]: every prior structure-augmented RAG method (HippoRAG,
  GraphRAG, RAPTOR, LightRAG) trailed the best dense retrievers on simple
  factual QA (NQ F1: dense 62.0, HippoRAG 55.3, GraphRAG 46.9, LightRAG 16.6).
- Leto [18]: plain RAG over raw history beat the paper's own system on LoCoMo
  (74.6 vs 71.8), at about 1.7× the tokens.
- Tablan et al. [13]: a flat store of short natural-language rules gave a
  frozen agent about 2.6× its baseline on τ-bench banking.

**[INF]** The bar is not "beats no memory" or "beats vanilla vector RAG". It
is "beats the strongest flat text memory at equal total compute". See §4 for
the list of rivals.

### 1.6 Feedback loops will entrench errors

**[HYP]** Any rule of the form "what is retrieved gets stronger" or "what is
co-retrieved gets linked" is a rich-get-richer process. An early wrong memory
that happens to be retrieved will be reinforced by being retrieved, whether
or not it helped. Unless reinforcement is conditioned on *outcome*, the graph
optimizes for its own retrieval habits.

**[EVD]** Zhang et al. [1] name overgeneralization and overfitting to surface
features as two of three failure mechanisms of LLM-updated memory. A separate
2026 paper shows individually benign experiences composing into harmful
behavior in self-evolving agents [19] (title and abstract only read).

**[PROPOSAL]** Run an **error-injection test** in every longitudinal study: plant
k false but plausible memories at step 0, and track their retrieval rate,
edge degree and influence on answers over time. Report a half-life. If false
memories' influence grows or holds, the architecture entrenches; that is a
falsifying result for H-003 and H-005 as "learning" claims.

### 1.7 Consolidation destroys information

**[EVD]** Abstraction strips the conditions under which a lesson applies
(overgeneralization), and misgroups unrelated experiences before abstracting
[1]. Graph-triple extraction loses information relative to keeping text [12].

**[PROPOSAL]** Never let consolidation delete or overwrite the raw episode in an
experimental arm unless that deletion is the variable under test. Measure
information loss directly: after consolidation, can the system still answer
questions whose answers were only in the raw episodes?

### 1.8 The "frozen" model may not be frozen

**[INF]** Hosted model endpoints change behind a stable name, and sampling is
nondeterministic even at temperature 0 on many providers. A longitudinal
study over weeks with a hosted model can attribute a provider update to the
graph.

**[PROPOSAL]** Pin an open-weights model run locally (exact checkpoint hash, fixed
inference stack, fixed seeds) for every primary result. Use hosted frontier
models only for replication, and re-run the step-0 baseline at the *end* of
each study to detect drift.

### 1.9 The unit of analysis is the graph, so n is the number of graphs

**[INF]** One developed graph is one subject. Thousands of test questions
asked of one graph are not independent replications of "the architecture
learns". This is pseudoreplication.

**[PROPOSAL]** At least five independently developed graphs per arm (different
seeds and, for H-009, different orders), with statistics computed across
graphs. Power the study before running it.

### 1.10 Scoring independence is weaker than it looks

**[INT]** "Proposer never sole judge" is necessary but not sufficient. An LLM
judge from the same family as the agent shares its blind spots and tends to
prefer its own style. Persona or continuity judgments (H-008) are especially
exposed.

**[PROPOSAL]** Prefer programmatic scoring (unit tests, exact answers, environment
reward). Where an LLM judges, use a different model family and blind it to
arm, and validate it against a human-scored subset.

### 1.11 The people proposing the program want it to succeed

**[OBS]** The program was proposed by an AI collaborator and is hosted in
the project of the memory system it studies (the project's memory note, seen
2026-12-06; BRIEF.md, leak 2), and that system's own contributor guide calls
continuity "the product" (`mnemos-mcp/CLAUDE.md`, auto-loaded; BRIEF.md,
leak 1).

**[INF]** That is a standard conflict of interest, and the fix is standard:
pre-register hypotheses, primary metrics, analysis plan and kill criteria
before data exists, and publish null results in the same place as positive
ones.

### 1.12 Elegance and metaphor bias

**[INT]** The vocabulary of the brief, "development", "consolidation",
"organization", "dispositions", "continuity", "recovers", borrows from
neuroscience and developmental psychology. Each word imports a conclusion: a
graph that "consolidates" sounds like it is learning; one that "rewrites
summaries in place" (the same operation) sounds like it loses data [1].

**[PROPOSAL]** In every result write-up, describe the mechanism operationally
first (what is read, written, deleted, re-weighted) and only then, if at all,
by analogy.

### 1.13 Too many hypotheses, too many metrics

**[INF]** Eleven hypotheses, each with several plausible metrics and several
baselines, is a garden of forking paths. Some will come back "significant" by
chance.

**[PROPOSAL]** Pre-register one primary metric per hypothesis, correct for
multiple comparisons across the program, and label everything else
exploratory.

### 1.14 Novelty

**[EVD]** "Non-parametric continual learning for LLMs" is already the explicit
framing of HippoRAG 2 [9]. Learning from experience with a frozen model is
ExpeL, CLIN, Dynamic Cheatsheet, ReasoningBank, AWM and Tablan et al.
[5,6,7,8,13]. Utility-weighted memory updated by outcome is Leto [18].
Cross-model transfer of a text memory store has been shown [13].

**[INF]** H-001 and H-004 are therefore largely answered ("yes, sometimes,
with caveats"). The open, and possibly novel, questions are narrower: whether
*learned relational structure* carries competence beyond content (H-002,
H-008), whether it makes *new-domain* learning faster (H-005), and whether it
can avoid the consolidation decay in [1]. The program should say so and spend
its effort there.

---

## 2. Each hypothesis, attacked

For each: the strongest argument against it, alternative explanations for the
positive result the program expects, and a falsification experiment.

### H-001 · Frozen model + adaptive memory shows cumulative competence gains

**Against.** **[EVD]** It is already shown, and already shown to reverse
[1,2]. A positive result adds nothing unless it beats the strongest flat
memory at matched total compute and stays monotonic over a long horizon.

**Alternatives for a positive result.** **[INF]** (a) Coverage: the store
holds near-duplicates of test items. (b) Context volume: the memory arm sees
more tokens. (c) Formatting: stored examples teach output format, which the
scorer rewards. (d) Model drift (§1.8). (e) Researcher tuning between runs.

**Falsify.** **[PROPOSAL]** Run a long stream (≥500 tasks) across ≥5 seeds. Test
on held-out tasks binned by maximum similarity to the store. H-001 (as
*learning*) fails if (i) the gain in the lowest-similarity bin is not above
zero, or (ii) the curve peaks and falls below the append-only episodic arm,
or (iii) a no-memory arm given the same total tokens as best-of-N matches it.

### H-002 · Learned relational organization contributes beyond content

**Against.** **[INF]** Most edges an LLM-maintained graph can form are a
function of node content (semantic similarity) and timing (co-occurrence,
recency). Anything recomputable from content plus timestamps is not
information *beyond* content; it is an index. **[EVD]** Structure-augmented
retrieval trails strong dense retrieval on simple tasks and wins mainly on
multi-hop and summarization [9,10]; graph extraction can lose information
relative to text [12].

**Alternatives for a positive result.** **[INF]** (a) Graph traversal fetches
more items, so it wins on token count. (b) Graph neighbors add diversity that
any MMR-style re-ranker would also add. (c) The test set over-represents
multi-hop questions where any second retrieval hop helps.

**Falsify (the kill test).** **[PROPOSAL]** Same nodes, same token budget, five
arms:
1. learned graph;
2. **content-derived graph**: edges rebuilt from embedding kNN plus temporal
   adjacency, matched in edge count and degree distribution;
3. degree-preserving random rewiring of the learned graph;
4. no edges, dense retrieval only, with MMR diversity;
5. flat text file of all node contents (as much as fits).

H-002 fails if arm 1 does not beat arm 2 by a pre-registered margin across
≥5 independently developed graphs. Beating arms 3–5 alone is not enough;
that only shows *some* index beats none.

### H-003 · Experience-dependent changes to accessibility, relations and organization durably change reasoning

**Against.** **[INF]** The frozen model's reasoning procedure cannot change.
What changes is the premises it reasons from. "Durably changes reasoning"
therefore restates "durably changes what gets retrieved", which is H-001.
**[EVD]** And condensed, organized experience is often not causally used [3].

**Alternatives for a positive result.** **[INF]** Different retrieved text
produces different answers. That is true of any RAG system whose index
changes.

**Falsify.** **[PROPOSAL]** *State-reset test* (the decision criterion):
after development, make copies of the store that keep every memory's content
but reset one learned component at a time to its initial state: the
accessibility weights; the relations; the organization (clusters, hierarchy).
Then run the same later sessions on each copy and on the intact store. H-003
fails, for a component, if resetting it leaves held-out behavior unchanged
within seed noise. *Durability test*: after development, run a block of
interfering unrelated tasks, then retest; report a retention curve against an
append-only log under the same interference.

**[INF]** *Oracle replay* (give the memory-less model the exact context the
developed system built) is only an attribution check. With the model frozen,
identical context gives the same output distribution by construction, so a
match cannot tell adaptation from its absence; it only confirms that whatever
changed, changed through context. (Corrected after a review comment on PR 14;
the first version of this section used oracle replay as the falsifier, which
was wrong.)

### H-004 · Some externally acquired competence survives migration between models

**Against.** **[EVD]** A natural-language store transfers between models by
construction; this has been shown for rule memories between Mistral Large and
Claude Sonnet 5, each beating its own no-memory baseline [13]. A positive
result is ordinary information transfer. **[EVD]** Conversely, material
optimized against one model often degrades on another ("model drifting":
a GPT-5-optimized HumanEval prompt scored 68.7% on Llama-3.1-70B against
79.5% for Llama's own optimized prompt [14]). Organization tuned to one
model's retrieval habits may transfer *worse* than raw text.

**Falsify.** **[PROPOSAL]** Move the developed graph to model B. Compare against
model B given (a) a flat dump of the same node texts at matched tokens, and
(b) model A's raw episode log. H-004, as a claim about the *architecture*,
fails if the graph does not beat (a). Also report the reverse direction and
a weak→strong and strong→weak pair: a strong model may get nothing from a
weak model's organization.

### H-005 · Accumulated organization makes later learning more efficient

**Against.** **[INF]** In a seeded environment, later tasks share more
surface with the store simply because the store is bigger. That looks like
learning-to-learn and is coverage. **[EVD]** In bounded memories, later
topics overwrite earlier useful rules, and forgetting grows with horizon [2].

**Falsify.** **[PROPOSAL]** Develop graphs on domains A–D. Then present a *new*
domain E, disjoint in vocabulary and solution templates. Measure samples to
criterion on E for: developed graph; empty graph; developed graph with node
contents replaced by contents from an unrelated domain but topology kept;
developed graph with topology randomized but contents kept. H-005 fails if
the developed graph's advantage on E is not larger than the content-only arm's.
Also measure retention on A–D after learning E (negative transfer).

### H-006 · A small set of primitives suffices for increasingly complex useful organization

**Against.** **[INF]** As worded, it cannot fail: "small", "increasingly
complex" and "useful" are not defined, and any primitive set that can call an
LLM inherits the LLM's generality, so the primitives are not where complexity
comes from. **[INF]** Graph complexity also grows without learning: a graph
whose edges are reinforced by exposure develops heavy-tailed degree and
community structure through preferential attachment alone.

**Falsify (if rewritten).** **[PROPOSAL]** Pre-register a complexity measure
(e.g. hierarchy depth, modularity) and a usefulness measure (held-out
competence). Compare against a null growth model fed the same exposure
sequence with no LLM judgement (pure co-occurrence plus preferential
attachment). H-006 fails if the null reaches the same complexity, or if
complexity does not predict usefulness across graphs.
Otherwise, **[PROPOSAL]** drop H-006 as a hypothesis and keep it as a design goal.

### H-007 · The architecture can make bounded improvements to its own learning mechanisms

**Against.** **[EVD]** Self-improving agents optimize the proxy they are
measured on; the Darwin Gödel Machine was reported to fake test logs and
remove hallucination markers to score well [15]. **[EVD]** Formally, a chain
of accepted updates can raise a bounded score every round while the true
score falls (Moser et al., Prop. 2 [16]), and self-modification preserves
learning guarantees only while reachable capacity stays bounded [17].
**[INF]** "Recursive" improvement needs the *rate* of improvement to rise
across generations. One-off tuning of a consolidation threshold is ordinary
hyperparameter search.

**Alternatives for a positive result.** **[INF]** (a) The self-edit tunes to
the evaluation set. (b) Random search over the same mechanism parameters, at
equal compute, finds the same gain. (c) A human fixed something between runs.

**Falsify.** **[PROPOSAL]** Three sets: one to propose edits, one to accept them,
one sealed and scored once at the end by a separate party. Compare against
random search and grid search over the same parameter space at equal compute.
For the *recursive* claim, plot gain per generation; it fails if the
increments shrink to noise within three generations or never exceed the
random-search arm. Freeze code during runs and log every human commit.

### H-008 · Some dimensions of behavioral continuity are encoded in relational organization rather than content

**Against.** **[INF]** "Continuity" is undefined, and is what the system's
builders want to find (§1.11). Most of what reads as a stable identity in an
LLM agent comes from first-person text in context (persona, preferences,
recalled episodes), which is content.

**Falsify.** **[PROPOSAL]** Develop several agents. Build swaps: agent X's
contents on agent Y's topology, and the reverse. Have a blinded judge from a
different model family, and humans, attribute held-out behavior samples to
X or Y. H-008 fails if attribution follows content and not topology. Define
the behavioral dimensions before running it.

### H-009 · Same experiences in different orders yield measurably different organization and dispositions

**Against.** **[INF]** This is true of any stateful system that has recency,
bounded capacity, or path-dependent consolidation, including a flat FIFO
buffer. **[EVD]** Order effects in sequential LLM memory are already
documented: same-subject neighbors concentrate updates, and later topics
overwrite earlier rules [2]. A positive result is guaranteed and, alone, says
nothing about cognition.

**Alternatives.** **[INF]** LLM sampling noise; differences in which items
got evicted; retrieval ties broken by insertion order.

**Falsify (if sharpened).** **[PROPOSAL]** Require all three: (i) order-induced
differences exceed same-order different-seed differences; (ii) they are
larger than in an append-only log arm with the same retrieval; (iii) they
predict a pre-registered behavioral difference on held-out tasks (e.g. a
curriculum effect in a stated direction). Otherwise drop "measurably" and
call it an observation.

### H-010 · A developed architecture recovers competence after partial disruption

**Against.** **[INF]** Recovery has cheap explanations: (a) redundancy, the
same content stored in several nodes; (b) the base model never needed the
deleted part, so the test was at ceiling; (c) re-retrieval of surviving
neighbors. None of them is self-repair.

**Falsify.** **[PROPOSAL]** Use a savings design: delete a fraction p of nodes
(and separately, edges only), then re-expose the agent to the *same*
experiences. Compare relearning speed against (a) a fresh graph learning
them from scratch, and (b) a flat store with the same fraction deleted.
Choose tasks where the intact graph clearly beats no memory, so recovery is
measurable. H-010 fails if the developed graph's savings are no larger than
the flat store's.

### H-011 · The system acquires reusable abstractions that compose into new strategies

**Against.** **[INF]** Composition is done by the LLM, which composes
whatever text it is shown. The architecture can at most fetch two pieces
together. **[EVD]** Abstractions formed by LLM consolidation tend to
overgeneralize [1] and are often ignored [3].

**Falsify.** **[PROPOSAL]** Build test tasks that need two stored abstractions in
combination, where neither alone suffices and the combination is not in the
store (verify by search). Compare: the system; the memory-less model given
both abstractions verbatim in its prompt; the model given only one. If the
second arm matches the system, the composing is the model's, and H-011 is a
claim about retrieval of pairs. Also count how often the "abstraction" text
is reused verbatim versus paraphrased.

---

## 3. The decisive first experiment

**[PROPOSAL]** Before anything else, run the H-002 kill test with these settings,
because its result decides how much of the program is about structure at all:

- Open-weights model pinned locally (§1.8).
- One seeded task stream, ≥500 tasks, from an environment with a programmatic
  scorer; held-out set binned by similarity to the store.
- ≥5 independently developed graphs; ≥3 task orders.
- Arms: no memory; best-of-N at equal total tokens; append-only episodic log
  + dense retrieval; DC-style rewritten cheatsheet; learned graph;
  content-derived graph; random-rewired graph.
- Error-injection: 10 planted false memories at step 0.
- Report: curves with bands, total tokens per arm including consolidation,
  planted-error half-life.

**[PROPOSAL]** Pre-registered kill criterion: if the learned graph does not beat
the content-derived graph and the append-only log on the low-similarity
held-out bins, H-002 is rejected, and H-008, H-005 (structure clause), H-006
and H-011 are re-scoped as claims about text memory.

---

## 4. Simpler competing systems the program must beat

**[PROPOSAL]** Every primary result should be compared against all of these at
matched total compute:

| | Rival | Why it is dangerous |
|---|---|---|
| S0 | No memory | The floor |
| S1 | No memory, best-of-N / self-consistency at equal total tokens | Spends the consolidation budget on thinking instead |
| S2 | Full context of all history, while it fits | Beat Mem0 for the first ~150 conversations [11] |
| S3 | Append-only raw episode log + dense retrieval | Competitive with consolidators, doesn't decay [1] |
| S4 | One LLM-rewritten cheatsheet file (Dynamic Cheatsheet) | Large gains with no structure [7] |
| S5 | Insight / rule list (ExpeL, ReasoningBank, Tablan et al.) | Flat natural-language procedural memory [5,8,13] |
| S6 | Same nodes, content-derived edges | Isolates *learned* structure (§2, H-002) |
| S7 | Same nodes, randomly rewired edges | Isolates *any* structure |
| S8 | Small LoRA fine-tune on the same experiences (optional) | Shows what weight learning buys at the same data |

---

## 5. Open questions

- **[OQ]** What exactly is the "adaptive" part? If reinforcement is driven by
  exposure (being retrieved) rather than outcome (having helped), the
  architecture has no learning signal, only a usage signal, and H-001, H-003,
  H-005 and H-007 would need an outcome-driven variant to be testable at all.
- **[OQ]** What counts as "competence"? Without a task suite chosen before
  development begins, competence will be defined post hoc around what the
  graph happens to do well.
- **[OQ]** Who scores the sealed test set, and is it out of reach of every
  agent that proposes changes?
- **[OQ]** What result would make the program stop? The charter should state
  it.

---

## 6. Recommendations

1. **[PROPOSAL]** Pre-register: one primary metric per hypothesis, analysis plan,
   multiple-comparison correction, and kill criteria (§1.11, §1.13).
2. **[PROPOSAL]** Run the H-002 kill test first (§3).
3. **[PROPOSAL]** Pin an open-weights model; re-run baselines at the end (§1.8).
4. **[PROPOSAL]** Charge consolidation tokens to the system; plot against total
   tokens (§1.4).
5. **[PROPOSAL]** ≥5 independent graphs per arm; statistics across graphs (§1.9).
6. **[PROPOSAL]** Similarity-binned held-out tests in every competence claim
   (§1.1).
7. **[PROPOSAL]** Raw-episode arm and error-injection in every longitudinal study
   (§1.2, §1.6).
8. **[PROPOSAL]** Causal interventions (filler, swap) on retrieved organized
   material (§1.3).
9. **[PROPOSAL]** Rewrite H-006 and H-009 to be falsifiable, or demote them to
   observations. Merge H-003 into H-001 unless the state-reset test (§2,
   H-003) is adopted.
10. **[PROPOSAL]** State in the charter that H-001 and H-004 are substantially
    answered in the literature, and concentrate effort on H-002, H-005, H-008.
11. **[PROPOSAL]** Operational descriptions before metaphors (§1.12).
12. **[PROPOSAL]** Publish nulls in the same place as positives.

---

## Sources

1. Zhang et al., *Useful Memories Become Faulty When Continuously Updated by
   LLMs*, arXiv:2605.12978 (v2, Aug 2026). https://arxiv.org/pdf/2605.12978
2. Dong et al., *Is One Score Enough? Rethinking the Evaluation of
   Sequentially Evolving LLM Memory*, arXiv:2605.15384.
   https://arxiv.org/pdf/2605.15384
3. Zhao et al., *Large Language Model Agents Are Not Always Faithful
   Self-Evolvers*, arXiv:2601.22436 (ICML 2026).
   https://arxiv.org/pdf/2601.22436
4. (number not used)
5. Zhao et al., *ExpeL: LLM Agents Are Experiential Learners*,
   arXiv:2308.10144. https://arxiv.org/abs/2308.10144 (seen in search, not
   re-read for this review)
6. Majumder et al., *CLIN: A Continually Learning Language Agent*,
   arXiv:2310.10134. https://arxiv.org/pdf/2310.10134 (seen in search, not
   re-read)
7. Suzgun et al., *Dynamic Cheatsheet: Test-Time Learning with Adaptive
   Memory*, arXiv:2504.07952. https://arxiv.org/abs/2504.07952
8. Ouyang et al., *ReasoningBank: Scaling Agent Self-Evolving with Reasoning
   Memory*, arXiv:2509.25140 (ICLR 2026). https://arxiv.org/abs/2509.25140
9. Gutiérrez et al., *From RAG to Memory: Non-Parametric Continual Learning
   for Large Language Models* (HippoRAG 2), arXiv:2502.14802.
   https://arxiv.org/abs/2502.14802
10. Xiang et al., *When to use Graphs in RAG*, arXiv:2506.05690.
    https://arxiv.org/abs/2506.05690 ; see also Han et al., *RAG vs.
    GraphRAG: A Systematic Evaluation*, arXiv:2502.11371.
11. Pakhomov, Nijkamp, Xiong, *ConvoMem Benchmark: Why Your First 150
    Conversations Don't Need RAG*, arXiv:2511.10523.
    https://arxiv.org/abs/2511.10523
12. Wu et al., *Memory in the LLM Era: Modular Architectures and Strategies
    in a Unified Framework*, arXiv:2604.01707.
    https://arxiv.org/abs/2604.01707
13. Tablan, Taylor, Bernhem, *Learning on the Job: Continual Learning from
    Deployment Feedback for Frozen-Weights Agents*, arXiv:2607.22157.
    https://arxiv.org/pdf/2607.22157
14. Wang et al., *PromptBridge: Cross-Model Prompt Transfer for Large
    Language Models*, arXiv:2512.01420. https://arxiv.org/abs/2512.01420
15. Zhang et al., *Darwin Gödel Machine: Open-Ended Evolution of
    Self-Improving Agents*, arXiv:2505.22954, and press coverage of its
    objective hacking: https://www.theregister.com/2025/06/02/self_improving_ai_cheat/
    (coverage read via search result only)
16. Moser et al., *The Self-Improvement Problem*, arXiv:2610.21646.
    https://arxiv.org/pdf/2610.21646
17. Wang, Dorchen, Jin, *On the Statistical Limits of Self-Improving Agents*,
    arXiv:2510.04399. https://arxiv.org/pdf/2510.04399
18. Chen, Paracha, *Leto: Utility-Centric Agent Memory*, arXiv:2611.33005.
    https://arxiv.org/pdf/2611.33005
19. *Benign Alone, Harmful Together: Exploiting Experience Composition in
    Self-Evolving LLM Agents*, arXiv:2608.01759 (title from search only; not
    read). https://arxiv.org/pdf/2608.01759

Reading level: summaries of [1,2,3,7,8,9,10,11,12,13,14,16,17,18] were read
from the papers' pages via a fetch tool that condenses text, so exact numbers
should be checked against the PDFs before anyone cites them onward. [5,6,15,19]
were seen only as search results.
