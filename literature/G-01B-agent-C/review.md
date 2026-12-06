---
author: Agent C (Claude Code)
model: claude-opus-5-5
harness: Claude Code (cloud), project thread session
date: 2026-12-06
blind: no   # see README.md, "Isolation"
track: G-01B
---

# Can a frozen model develop through what it keeps outside itself?

An independent, interdisciplinary review of the evidence, for track G-01B.

Citation keys in square brackets resolve in [`bibliography.md`](bibliography.md), which also gives each source's verification level (V2 numbers checked against full text this session, V1 identifier confirmed, V0 from prior knowledge). Every number quoted below comes from a V2 source except the Sarukkai et al. ALFWorld figures, which were read from the abstract (see Section 13).

---

## 0. The answer in one page

**Question 1.** *To what extent can an intelligence develop beyond the constraints of its pretrained parameters through the evolution of its persistent cognitive architecture?*

- `[EVD]` Frozen-weight agents measurably improve on a task distribution through external state alone. The cleanest numbers: trajectory accumulation lifts ALFWorld success from 73% to 89%, and to 93% with curation [Sarukkai25]; a library of distilled strategies lifts WebArena success by 4.6 to 8.3 points across three backbones [Ouyang25-ReasoningBank]; an evolving "playbook" context adds 10.6% on AppWorld agents [Zhang25-ACE]; an archive of self-modified agent code lifts SWE-bench Verified from 20.0% to 50.0% [Zhang25-DGM].
- `[EVD]` Those gains are **bounded, local and fragile**. They scale with how similar new tasks are to old ones (Pearson r = 0.717 between task similarity and gain on one backbone [Wei25-EvoMemory]). They can be matched or beaten by simply giving the model a long context of its history [Hu25-MemoryAgentBench; Wang26-EvoMemBench]. They need an external outcome signal [Huang24-SelfCorrect; Zhang25-ACE]. Every memory system tested fails at revising multi-hop beliefs (≤ 7% accuracy) [Hu25-MemoryAgentBench]. Unfiltered memory makes agents worse (−12 points) [Xiong25-ExperienceFollowing]. Memory written by one model reads worse in another [Yang26-Rosetta; Chang26-MemCollab]. Self-evolving agents forget what they had learned even with frozen weights [Yu26-SelfEvolvingForget].
- `[INF]` So the literature supports **"external state yields real, causally attributable, task-local improvement"** and does **not** yet support **"external state yields cumulative development"**, in the sense of a learning rate that rises with experience, competence that generalises to structurally new problems, and retention that holds as learning continues. Nobody has shown that, and almost nobody has measured it. That absence is the gap, and it is the most promising place for this programme to contribute.

**Question 2.** *What is the smallest set of architectural conditions sufficient for cumulative cognitive development to emerge?*

`[HYP]` From the convergent evidence (Section 6), six conditions look jointly necessary, and are the best candidate for sufficient:

| | Condition | Strongest support |
|---|---|---|
| M1 | **Persistent, writable state** that survives sessions and is read back without being asked | every positive result; CLS theory [McClelland95; Kumaran16] |
| M2 | **An outcome-grounded credit signal** that gates what is written and strengthens or weakens what is kept | strict vs add-all memory, +21.8 / −12 pts [Xiong25]; no self-correction without signal [Huang24]; ACE degrades without feedback [Zhang25-ACE] |
| M3 | **An abstraction operator** that turns episodes into reusable, compositional procedures or schemas | skill-library ablation [Wang23-Voyager]; strategies beat raw trajectories [Ouyang25]; schema-accelerated consolidation [Tse07; Kumaran16] |
| M4 | **Selective forgetting and revision**, with protection for what has been validated | deletion improves accuracy while shrinking memory [Xiong25]; evidence-gated preservation [Yu26]; transience as a feature [Richards17] |
| M5 | **Bounded, task-conditioned injection**: what reaches the model is selected and capped | bounded stores stable over 5,000 tasks, unbounded store fails [Gupta26-Collapse]; lost-in-the-middle [Liu24] |
| M6 | **Diverse experience**: exploration or curriculum that keeps the agent off its own well-worn path | DGM without open-ended archive: 50.0 → 23.0 [Zhang25-DGM]; diverse traces transfer, narrow ones don't [Belikova26-AFTER] |

And one more if the memory is to move between models:

| M7 | **A model-neutral representation** for what is kept (executable code, tests, contrastive invariants), or a translation layer | DGM agents transfer across models for code [Zhang25-DGM]; raw text memory loses 13.7–25.9 F1 off its writer [Yang26-Rosetta] |

`[OPQ]` A **graph** is not on the list. No study found here isolates graph topology as a cause of cumulative learning; structure-augmented memory systems (graph RAG, Mem0, Zep) score *lowest* on test-time learning in the one benchmark that measured it [Hu25-MemoryAgentBench]. A graph may still be the right substrate for M3 and M4, but that is a hypothesis to test, not a finding to build on.

---

## 1. Framing: what would count as "development"

`[INF]` Most of the literature measures *point performance on a stream of tasks*. That conflates three different things a persistent memory can do:

1. **Cache.** Retrieve a near-duplicate of a past solution. Fast, real, and not development. [Xiong25] calls the signature "experience-following": when a retrieved record's input is very similar to the query, the output copies it (r ≈ 1 in one agent).
2. **Compress.** Make a long history fit a short window. Valuable, but its benefit shrinks as context windows grow. [Wang26-EvoMemBench] observes exactly that: the best memory method's gain over a memory-free model falls from +14.5 at 16K tokens to +8.5 at 128K.
3. **Develop.** Change *how* the agent learns, so later learning is faster, transfers further and does not erase earlier learning.

`[HYP]` A memory architecture demonstrates **cumulative development** only if, against matched controls, it shows all of:

- **D1 acceleration**: the learning curve on a *new* task family is steeper after experience on *other* families than before (learning to learn, not recall);
- **D2 structural transfer**: competence carries to problems that share relational structure but not surface content (the TEM test, Section 2);
- **D3 retention**: earlier competence survives later learning (no "capability erosion" [Yu26]);
- **D4 correctability**: a belief can be revised, and the revision propagates to what depended on it (the multi-hop conflict test [Hu25]);
- **D5 attribution**: the gains vanish when the memory is removed or shuffled, and do not appear when the same tokens are given as raw long context.

`[OBS]` Of the papers read in full this session, none reports all five. D5 (ablation) is common. D2 appears only in narrow forms (Voyager's new-world test, DGM's cross-benchmark test). D1 is approximated only by Voyager's tech-tree speed-ups and Evo-Memory's sequence-order experiment. D3 and D4 are measured by benchmarks that find current systems failing them.

---

## 2. Territory I · Structural learning

**Cognitive maps and factorised structure.**

- `[EVD]` The Tolman-Eichenbaum Machine factorises *structure* (entorhinal, grid-like codes) from *content* (sensory codes) and binds them in a hippocampal memory. After training on many environments with shared structure, it "immediately makes inferences in new transitive inference tasks without any additional experience" [Whittington20]. Place-grid relationships persisted across remapping in rodent recordings, as the model predicts.
- `[EVD]` The hippocampus as a predictive map: place fields behave like a successor representation, encoding expected future states under the current policy [Stachenfeld17, V1]. Behrens et al. generalise this into the claim that the same machinery that maps space maps abstract relational structure [Behrens18, V0].
- `[INF]` The transferable unit in this literature is never the episode; it is the *relational skeleton* that many episodes share. An external memory that stores episodes and links them by co-occurrence or similarity stores the wrong thing for D2. What should be stored, and ranked, are abstractions whose content slots can be refilled.

**Relational generalisation in machines.**

- `[EVD]` Lake et al. argue human-like learning needs compositional, causal models built from few examples [Lake17, V0]; Chollet operationalises intelligence as skill-acquisition efficiency over priors and experience, and builds ARC to measure it [Chollet19, V0].
- `[INF]` Chollet's definition is exactly D1. It gives the programme a ready-made metric: *skill acquired per unit of experience*, measured on tasks held out by design.

**Procedural abstraction in frozen agents.**

- `[EVD]` Voyager's skill library of executable code is the clearest early demonstration that compositional procedures, not episodes, carry transfer. Without the library, the agent reached the iron-tool milestone in 29±11 iterations against 21±7 with it, and never reached diamond tools; in a new world with an empty inventory it solved all held-out tasks where baselines solved none within 50 iterations [Wang23-Voyager]. (Per-task numbers in Table 2 were cut off in the fetch.)
- `[EVD]` The 2026 AFTER benchmark finds the hard part is extraction, not storage: skills evolved from one trace gained 14.9 points on training tasks and *lost* 2.7 on test; skills evolved from diverse multi-model traces reached 73.1% cross-model test accuracy against 36.0–59.4% from single-model sources [Belikova26-AFTER]. The authors' summary: "the central challenge of procedural memory is not storing more experience, but extracting procedural structure that remains useful beyond the environment in which it was learned."

## 3. Territory II · Emergent organisation

- `[EVD]` Self-organising maps [Kohonen82, V0] and growing neural gas [Fritzke95, V0] show that topology can be learned from data by local competitive rules, with nodes and edges added where error accumulates and removed where they age out. Growing neural gas is a reproducible algorithm for a graph that grows *and prunes* (Section 9).
- `[EVD]` Preferential attachment produces scale-free degree distributions from a rich-get-richer rule [Barabasi99, V0]. `[INF]` Any memory graph whose link or retrieval probability rises with prior use will develop hubs. Hubs make retrieval cheap and make the system path-dependent; a few early memories can dominate for a long time.
- `[EVD]` Adaptive (coevolutionary) networks, in which node states and topology change each other, show phenomena neither part shows alone: self-organisation toward critical states, emergent hierarchy, and sudden topological transitions [Gross08, V1].
- `[EVD]` Open-ended systems need a continual source of *novel and learnable* artifacts as judged by an observer [Hughes24, V1]. POET and the Darwin Gödel Machine operationalise this with archives of stepping stones; removing DGM's open-ended archive cut SWE-bench from 50.0% to 23.0%, and removing self-improvement cut it to 39.0% [Zhang25-DGM].
- `[INF]` Organisation does not emerge from accumulation alone. In every working system above there is a *selection pressure* (error, fitness, novelty) acting on structure. In the absence of one, growth gives hubs and drift, not hierarchy.

## 4. Territory III · External plasticity

This territory carries the direct evidence. Main quantitative results:

| System | Setting | Without memory | With | Source |
|---|---|---|---|---|
| Trajectory bootstrapping | ALFWorld | 73% | 89% (93% curated) | [Sarukkai25] |
| ReasoningBank | WebArena, Gemini 2.5 Flash / Pro / Claude 3.7 | 40.5 / 46.7 / 41.7 | 48.8 / 53.9 / 46.3 | [Ouyang25] |
| ReasoningBank | SWE-bench Verified, Flash / Pro | 34.2 / 54.0 | 38.8 / 57.4 | [Ouyang25] |
| ReasoningBank | Mind2Web cross-domain SR, Flash | 1.0 | 1.6 | [Ouyang25] |
| ACE | AppWorld, mean gain | — | +10.6% | [Zhang25-ACE] |
| ReMem | Evo-Memory multi-turn success, Claude 3.7 | 0.24 | 0.78 | [Wei25] |
| ReMem | Evo-Memory single-turn, Claude 3.7 | 0.54 | 0.58 | [Wei25] |
| Darwin Gödel Machine | SWE-bench Verified (agent code evolves) | 20.0% | 50.0% | [Zhang25-DGM] |

- `[INF]` The pattern: large gains in **multi-step environments with repeated structure** (ALFWorld, AppWorld, Evo-Memory multi-turn), small gains on **diverse single-shot reasoning** (Evo-Memory single-turn +0.04 on Claude 3.7; Mind2Web cross-domain in absolute terms tiny). External memory teaches *how to operate in an environment* far better than it teaches *how to think*.
- `[EVD]` Learning from failure helps only when failures are abstracted. Adding failures raised ReasoningBank from 46.5 to 49.7 on WebArena-Shopping, but *lowered* AWM, which stores workflows, from 44.4 to 42.2 [Ouyang25].
- `[EVD]` The largest effect in the table is DGM's, and DGM changes the **agent's own code**, i.e. its procedures and control flow, not a store of records. `[INF]` The locus of the strongest external plasticity found so far is procedural and executable, not declarative.

**Weights versus context, as competing loci.**

- `[EVD]` For *knowledge*, retrieval beats fine-tuning: on current events, Mistral 7B went 0.481 → 0.875 with RAG versus 0.504 with fine-tuning; Llama 2 7B fell from 0.353 to 0.219 when fine-tuned on the raw facts [Ovadia24].
- `[EVD]` But weight updates are getting less destructive. Sparse memory fine-tuning, which updates only memory-layer slots that are unusually active for the new data, cut held-out NaturalQuestions F1 by 11%, against 89% for full fine-tuning and 71% for LoRA at equal new-fact learning (1.3B model, factual QA only) [Lin25-SparseMemFT]. The authors argue retrieval is unsuitable for reasoning and coding, where "retrieval is difficult".
- `[SPC]` If in-weight continual learning keeps improving (also [Behrouz25-NestedLearning, V1]), the long-run case for external memory shifts from "the only way to learn" to "the way to keep learning *portable, inspectable and revisable* across models". That is a narrower but sturdier claim.

**Cross-model transfer.**

- `[EVD]` Raw memory is model-specific. Across 7 writer-reader pairs, same-model F1 exceeded cross-model F1 by 13.7 points on HotpotQA and 25.9 on 2WikiMultihopQA; a learned read/write translator closed the gap (≈ −0.4 and −0.2) on small test sets (159, 67, 62 items) [Yang26-Rosetta].
- `[EVD]` Memory distilled from a stronger model can hurt a weaker one: Qwen-2.5-7B averaged 57.1 alone, 59.8 with its own memory, and 55.0 with the 32B model's memory; memory built by contrasting several models' trajectories reached 71.6 [Chang26-MemCollab].
- `[EVD]` Code transfers better. DGM agents evolved with one model improved under others: o3-mini 23.0% → 33.0%, Claude 3.7 Sonnet 19.0% → 59.5% on a 200-task SWE-bench subset; but only 32.0% → 33.3% on Polyglot with Claude 3.5 [Zhang25-DGM].
- `[INF]` The representation decides portability. Natural-language notes carry the writer's idiom and blind spots; executable artifacts and contrastive "do this, avoid that" invariants carry more of the competence.

## 5. Territory IV · Complementary learning systems

- `[EVD]` CLS: a fast hippocampal system stores episodes without interference; a slow neocortical system extracts structure through interleaved replay, because fast learning of overlapping content in a single distributed system causes catastrophic interference [McClelland95, V1].
- `[EVD]` Updated CLS: neocortical learning "does not necessarily learn slowly": schema-consistent information can be absorbed quickly, and replay "may be biased towards rewarding events", weighting experience by significance rather than frequency [Kumaran16].
- `[EVD]` Schemas: rats with a learned spatial schema learned new flavour-place pairs in a single trial, and the memories survived hippocampal lesions made as early as 48 hours later, while consolidation ordinarily takes weeks; with the schema rearranged, single-trial learning failed [Tse07, via Squire's commentary, V2 for the commentary].
- `[EVD]` Reconsolidation: retrieving a memory makes it labile and modifiable again [Nader00, V0]. `[INF]` This is the biological precedent for D4: revision happens *at retrieval*, which is when the system has the new evidence in hand.
- `[EVD]` Forgetting is functional: transience improves generalisation by dropping detail that overfits, and lets memory track a changing world [Richards17, V0]. Rational analysis finds human forgetting curves match the statistics of what the environment asks for again [Anderson91, V0].
- `[EVD]` In machine continual learning, replay is the most reliable defence against forgetting; brain-inspired generative replay scales it [vandeVen20, V0]. Separately, deep networks trained continually *lose plasticity*: on a sequence of 2,000 ImageNet binary tasks, accuracy that reached up to 88% early fell to near or below a linear baseline; reinitialising a small fraction of little-used units (continual backpropagation) maintained it [Dohare24].
- `[INF]` Mapping to a frozen-model agent: the *model* is the neocortex, but it cannot be updated, so the external memory must host **both** systems: an episodic store, and a slower consolidated layer of schemas and procedures that the model reads as if it were knowledge. Most deployed agent memories implement only the first, plus summarisation. The consolidated layer is where M3 lives.
- `[OPQ]` Does a frozen model show a schema effect, i.e. absorb schema-consistent memories faster and more durably than inconsistent ones? This is directly testable and, as far as this search found, untested.

## 6. Territory V · Dynamical systems

- `[EVD]` Path dependence: in increasing-returns processes (Pólya urns, technology adoption), early random events lock in outcomes [Arthur89, V0]. `[INF]` A memory that reinforces what is retrieved is a Pólya urn. Without a counterweight (decay, novelty bonus, outcome credit), its early contents will dominate indefinitely.
- `[EVD]` Resilience is distinct from stability: a system can persist through perturbation while moving between states [Holling73, V0]. Critical transitions are often preceded by slowing down and rising variance [Scheffer09, V0].
- `[EVD]` But a 2026 preregistered test found **no structural statistic of a memory store** (mean pairwise similarity, nearest-neighbour distance, size) reliably predicted when agent accuracy would decline (q < 0.05 not met); classifiers transferred to a new environment flagged 56.9% of healthy checkpoints and caught 18% of failed ones. In 5,000-task runs, size-bounded stores stayed stable; the one collapse was a whole-store prompt that exceeded a ≈ 272K-token limit, which token growth predicted to within 2.2% [Gupta26-Collapse].
- `[EVD]` Model collapse: training recursively on generated data erases the tails of the distribution first [Shumailov24]. `[INF]` A memory that an agent writes, reads, and rewrites from its own outputs is a recursive loop of the same kind, with its own weights frozen but its context distribution drifting. ACE documents one form: a full rewrite collapsed an 18,282-token context to 122 tokens and accuracy from 66.7 to 57.1, below the 63.7 no-memory baseline [Zhang25-ACE].
- `[EVD]` Homeostatic plasticity keeps neural activity in range while Hebbian learning changes it [Turrigiano08, V0]. `[INF]` A memory graph with only reinforcing rules needs a homeostatic counterpart: normalisation of strengths, caps on degree, or competition, or its dynamics will run away into hubs or saturate.

---

## 7. The strongest evidence against

The brief asks for the strongest case that external architecture does **not** yield real cumulative learning. Here it is, in order of force.

1. **The interpreter cannot change.** `[INF]` Everything stored outside is read by the same frozen function. External state can select, prime and compose behaviours the model can already produce when given the right context; it cannot add a capability the model cannot express in-context. Supporting evidence: experience-following (outputs copy retrieved inputs, r ≈ 1 at high similarity [Xiong25]); gains track task similarity (r = 0.717 and 0.563 [Wei25]); single-turn reasoning gains are small (+0.03 to +0.04 [Wei25]). *Counter:* DGM's code evolution reached 50% where the base scaffold scored 20%, so "what the model can express given the right context" is a much larger set than default prompting reveals. The ceiling is real but distant.
2. **A long context does as well.** `[EVD]` On test-time learning, long-context models scored 53.9 (Claude 3.7) and 50.0 (GPT-4o); the best memory agent scored 44.5 (BM25), MemGPT 40.8, Mem0 21.2 [Hu25]. In EvoMemBench, a long-context model (Gemini 3 Flash) outscored every memory method on in-episode execution at every budget [Wang26]. *Implication:* part of what memory papers call learning is context management.
3. **No signal, no learning.** `[EVD]` Without oracle labels, GPT-4's accuracy fell after self-correction on GSM8K (95.5 → 91.5 → 89.0) and HotpotQA (49.0 → 43.0) [Huang24]. ACE and Dynamic Cheatsheet "may degrade" and be "polluted" without reliable feedback [Zhang25-ACE]. *Implication:* the learning signal comes from the environment, not from the architecture. An architecture without a channel for outcomes has no source of improvement, only of change.
4. **Errors compound.** `[EVD]` Adding every experience lowered accuracy by 12 points on one agent (67.53 → 55.48); strict quality gating raised another by 21.8 (16.75 → 38.50) [Xiong25]. A 2026 benchmark records memory hurting outright: Gemini 2.5 Flash-Lite 0.58 without memory, 0.49 with full history [Wei25].
5. **Revision fails.** `[EVD]` "All methods fail on the multi-hop situation (with achieving at most 7% accuracy)" when a fact changes and dependent facts must follow [Hu25]. EvoMemBench: retention is easier than revision; Mem0 and A-Mem "drop sharply" on fact consolidation [Wang26].
6. **Gains erode.** `[EVD]` Frozen-weight agents forget through memory alone: new memories evict, suppress or out-compete older useful ones. Dynamic Cheatsheet's old-domain accuracy fell 83.9% → 81.6% while adapting to new domains [Yu26]. Narrowly evolved skills lost 2.7 points on test while gaining 14.9 on train [Belikova26].
7. **It does not travel well.** `[EVD]` 13.7–25.9 F1 lost off the writing model [Yang26]; a stronger model's memory made a weaker one worse [Chang26].
8. **It can be written by anyone.** `[EVD]` Query-only interaction implanted malicious records with 98.2% average injection success and 76.8% attack success across agents [Dong25-MINJA]. Every channel that lets experience shape the agent is an attack surface.

`[INF]` Taken together, these do not refute external learning. They refute *naive* external learning: append-everything stores, unsignalled self-reflection, whole-store rewriting, model-specific prose and unbounded injection. Each failure lines up with a missing condition in M1–M7.

## 8. What has and has not been demonstrated

| Claim | Status | Basis |
|---|---|---|
| Frozen agents improve on a task stream through external state | **Demonstrated** | [Sarukkai25; Ouyang25; Zhang25-ACE; Wei25] |
| Improvement is attributable to the memory (ablation) | **Demonstrated** | same, plus Voyager ablation [Wang23] |
| Abstracted procedures beat raw episodes | **Demonstrated, several domains** | [Ouyang25; Wang23; Belikova26] |
| Quality-gated writes and deletion beat append-all | **Demonstrated** | [Xiong25] |
| Evolving executable scaffolds yields large gains and some cross-model transfer | **Demonstrated, one lineage** | [Zhang25-DGM] |
| Memory beats a long-context baseline given the same history | **Contested; often not** | [Hu25; Wang26] |
| Learning *rate* rises with experience (D1) | **Not demonstrated** | only tech-tree speed-ups [Wang23]; order effects [Wei25] |
| Structural transfer to surface-novel problems (D2) | **Narrow demonstrations** | Voyager new world; DGM cross-benchmark (SWE → Polyglot 14.2% → 28.9%) |
| Retention under continued learning (D3) | **Fails by default; partial fixes** | [Yu26] |
| Belief revision that propagates (D4) | **Fails** | [Hu25; Wang26] |
| Raw memory portable across models | **Fails without translation** | [Yang26; Chang26] |
| Graph structure causally improves learning | **Not demonstrated** | no isolating study found |
| Gains compound over thousands of tasks | **Not demonstrated** | 5,000-task runs show stability, not growth [Gupta26] |
| An agent's development is path-dependent in its memory | **Untested here** | theory only [Arthur89] |

## 9. Competing architectures

| Family | Locus of change | Representative | Strength | Weakness |
|---|---|---|---|---|
| Retrieval over episodes | text records + embeddings | ExpRAG [Wei25], Synapse, trajectory bootstrapping [Sarukkai25] | simple, strong baseline | experience-following; no abstraction |
| Distilled strategy / insight banks | short natural-language lessons | ReasoningBank [Ouyang25], ExpeL (V0) | uses failures; compact | model-specific prose; no revision |
| Evolving playbooks | itemised context with counters | ACE [Zhang25-ACE], Dynamic Cheatsheet [Suzgun25, V1] | incremental deltas avoid collapse | needs feedback; grows |
| Skill libraries | executable code | Voyager [Wang23], AFTER skills [Belikova26] | composable, testable, portable | needs an executable domain |
| Self-modifying scaffolds | the agent's own code | DGM [Zhang25-DGM], ADAS (V0) | largest gains; transfers | costly (≈ 2 weeks per run); benchmark-bound |
| Graph memories | entities, notes and links | A-Mem [Xu25-AMem, V1], HippoRAG (V0), Zep, Mem0 | multi-hop retrieval; inspectability | lowest test-time learning in [Hu25]; revision fails |
| OS-style paging | tiers of context | MemGPT (V0) | handles long histories | 40.8 TTL vs 53.9 long-context [Hu25] |
| Offline "sleep-time" compute | precomputation between sessions | [Lin25-SleepTime, V1] | moves cost out of the turn | studied for query anticipation, not development |
| In-weight continual learning | parameters | sparse memory FT [Lin25-SparseMemFT], Titans/Nested Learning [Behrouz25, V1] | knowledge in the interpreter | not portable; forgetting; access to weights needed |
| Classical cognitive architectures | symbolic memories + learning mechanisms | Soar, ACT-R (V0); CoALA framing for LLMs [Sumers24, V1] | decades of theory on chunking and activation | rarely evaluated with LLMs at scale |

## 10. Reproducible algorithms

Each is specified well enough in its source to re-implement; all are small.

1. **Strict selective addition + history-based deletion** [Xiong25]. Write a record only when an evaluator scores the outcome above a strict threshold; periodically delete records whose retrieval has preceded poor outcomes. Baseline to beat: add-all.
2. **ACE grow-and-refine** [Zhang25-ACE]. Context is a list of bullets `{id, helpful_count, harmful_count, text}`. Generator marks which bullets helped or misled; Reflector writes lessons; Curator emits *deltas*; a deterministic merge appends, updates in place, and deduplicates by embedding. Never rewrite the whole.
3. **ReasoningBank** [Ouyang25]. LLM-as-judge labels each trajectory; successes → strategies, failures → pitfalls; items `{title, description, content}`; top-k cosine retrieval into the system prompt. MaTTS: spend extra rollouts per task and contrast them to write better items.
4. **Contrastive cross-model distillation** [Chang26]. Solve the same task with several models; pair preferred and unpreferred trajectories; extract "enforce invariant; avoid violation" entries tagged with source and failing model.
5. **Growing neural gas** [Fritzke95]. Each input moves its nearest node and that node's neighbours toward it; edges carry an age, reset when used and deleted past a maximum; nodes accumulate error and a new node is inserted where error is largest. A tested recipe for a graph that both grows and prunes by use.
6. **Continual backpropagation** [Dohare24]. Track a utility for each unit; reinitialise a small fraction of the least useful. The external-memory analogue is a *reinitialise-the-least-useful* step that keeps capacity for new structure.
7. **Evidence-gated preservation** [Yu26]. Protect memories with repeated self-verified support; leave low-evidence entries free to change.
8. **DGM archive** [Zhang25-DGM]. Keep every variant that compiles and scores above zero; sample parents with probability rising with score and falling with number of children; evaluate in stages. The archive, not greedy hill-climbing, carries the gain (39.7% greedy vs 50.0%).

## 11. Preliminary novelty assessment

Based on the searches run this session; a negative ("no work found") is weaker than a positive.

- `[OBS]` **Persistent graph memory for LLM agents** is crowded: A-Mem (NeurIPS 2025), Zep/Graphiti, Mem0 graph mode, HippoRAG, MemoryOS, plus a December 2025 survey with a three-part taxonomy of forms, functions and dynamics [Hu25-Survey]. Not novel by itself.
- `[OBS]` **Cross-model memory** became an active area in 2026: Rosetta Memory (June), MemCollab (March), AFTER's cross-model split (June), and a provenance protocol for portable agent memory (May, [Portable26, V1]). Not novel by itself.
- `[OBS]` **Offline reflection between sessions** exists as sleep-time compute [Lin25-SleepTime]. Not novel by itself.
- `[INF]` What this search did *not* find, and where novelty is plausible:
  1. A longitudinal study of **one persistent memory identity carried across successive model generations**, measuring whether competence survives and compounds through model swaps.
  2. Evaluation of agent memory with **developmental metrics** (D1–D5): learning-curve slope across task families, structural transfer with surface content relabelled, retention, propagating revision, and long-context controls, all in one protocol.
  3. A test of the **schema effect in frozen models** (Section 5).
  4. A **dynamical-systems characterisation** of a memory graph under use: hub formation, path dependence (rerun with permuted early experience), and resilience. The only close work found is the collapse-forecasting study [Gupta26], which looked for early warnings and did not find them.
  5. **Executable or test-backed memory as the portability layer** for a general-purpose personal agent, as opposed to a benchmark agent.
- `[INF]` The research *question* the brief poses (minimal conditions for cumulative development outside the weights) is not answered in the literature found. Framed with D1–D5 and the M1–M7 ablation design below, it is a contribution in itself.

## 12. Architectural recommendations

These are proposals, `[HYP]` unless marked otherwise. They are derived from the external literature; where this session's leaked context touches the same point, it says so.

- **R1 · Make outcome the write and strength signal.** Gate writes on evidence of usefulness; give every item two-sided credit (helped / misled, as in ACE's counters) and let retrieval read it. *Basis:* [Xiong25; Huang24; Zhang25-ACE; Kumaran16 on reward-biased replay]. *Disclosure:* the G-02 headline ("learns by exposure … never by outcome") was in this session's context; this recommendation corroborates it rather than discovering it independently.
- **R2 · Two systems, not one.** Keep an episodic layer and a separate **consolidated layer of schemas and procedures**, built offline from many episodes, versioned, and preferred at read time. Consolidate faster when a new episode fits an existing schema (the Tse effect) and hold inconsistent ones in the episodic layer until evidence accumulates. *Basis:* [McClelland95; Kumaran16; Tse07; Ouyang25; Wang23].
- **R3 · Prefer executable and testable forms where the domain allows.** A procedure with a test is portable across models and can be verified on read; a prose lesson is neither. For non-executable domains, store contrastive invariants ("do X; avoid Y; learned when Z failed") with the writing model's identity. *Basis:* [Zhang25-DGM; Wang23; Chang26; Yang26].
- **R4 · Revision as a first-class operation.** On retrieval with contradicting evidence, mark the old item superseded, keep provenance, and walk its dependents (reconsolidation). Measure with a multi-hop conflict test. *Basis:* [Nader00; Hu25; Wang26].
- **R5 · Homeostasis for the graph.** Bound injection; cap degree or normalise strengths; decay links that are not *useful*, not merely unused; reinitialise the least useful capacity. *Basis:* [Gupta26; Turrigiano08; Dohare24; Fritzke95; Arthur89].
- **R6 · Exploration pressure.** Keep an archive of alternatives and occasionally retrieve the less-travelled one, so early memories do not lock in. *Basis:* [Zhang25-DGM; Hughes24].
- **R7 · Provenance on every write.** Who or what caused it, from which input. *Basis:* [Dong25-MINJA].
- **R8 · Measure development, not performance.** Before building any of R1–R7, preregister an experiment with these arms on a synthetic agent: (a) no memory; (b) the full history as long context, token-matched; (c) the memory as built; (d) the memory with contents shuffled across tasks; (e) the memory written by one model and read by another; and the M-ablations (remove the credit signal, remove consolidation, remove forgetting, remove the graph links). Report D1–D5. The literature's main weakness is that it rarely runs (b) and (d); doing so is what would make a positive result believable.

`[INT]` If only one experiment can be run, run the **swap test**: build a memory with model A over a long task stream, hand it to model B, and compare B-with-A's-memory to B-from-scratch on held-out, structurally related tasks, with a long-context control. A positive result there would be evidence for the programme's distinctive claim (development that outlives the model it happened in), and nothing found in this review has shown it.

## 13. Evidence quality

- `[INF]` **Mostly preprints.** Of the 15 recent agent-memory papers whose full text was fetched, six appear in peer-reviewed proceedings according to search listings (ReasoningBank, ACE, MemoryAgentBench and the Darwin Gödel Machine at ICLR 2026; MINJA at NeurIPS 2025; Xiong et al. at ACL 2026). Those venues were read from conference pages and search results, not confirmed on the papers themselves. The rest of the 2026 work cited is arXiv-only.
- `[OBS]` **One headline number rests on an abstract.** Sarukkai et al.'s 73% → 89% / 93% ALFWorld figures were read from the arXiv abstract page only (the paper is at NeurIPS 2025); the brief asks for full text, so treat that row as V1 until checked.
- `[INF]` **Small, single-seed, benchmark-bound.** Rosetta's test sets are 159, 67 and 62 items; the collapse study's worst-case analyses use 34 examples; few papers report variance (DGM is an exception: 40.7% ± 2.3 across three runs).
- `[OBS]` **Internal inconsistencies** were found in two V2 sources: Evo-Memory reports the same ToolBench cell as 0.62/0.54 in Table 1a and 0.31/0.26 in Table 5; Xiong et al. report EHRAgent's coarse baseline as 26.19 in Table 1 and 25.91 in Table 2. Neither is reconciled in the paper.
- `[OBS]` **Claims that exceed tables.** Evo-Memory says smaller models benefit most; its own tables show the largest multi-turn gain on the stronger Claude 3.7 Sonnet (+0.54) [Wei25]. ReasoningBank's "emergent strategy evolution" is one illustrative case study [Ouyang25].
- `[INF]` **Neuroscience sources are strong but analogical.** CLS, schema consolidation and reconsolidation are well established in animals; their transfer to an LLM reading a database is an engineering hypothesis, not a finding.
- `[OBS]` **What this review did not do.** It did not read every paper end to end: several fetched pages were truncated near 100,000 characters (noted per source in the bibliography). It did not re-run any experiment. Foundational sources marked V0 were not re-checked this session.
