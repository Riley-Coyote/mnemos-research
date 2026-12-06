---
author: Claude Code (agent B, track G-04A)
model: claude-opus-5-5
harness: Claude Code (cloud), project thread "Derive minimal plasticity math"
date: 2026-12-06
blind: yes
---

# G-04A · Agent B · The minimal mathematics of plasticity for a persistent semantic graph

**One-paragraph answer.** The Seed Kernel v0.1, as written, fails in three
ways I can prove and reproduce: its learning signal is mostly invisible after
normalisation, its weights are absorbed at zero by noise (when updates are
restricted to existing edges; unrestricted, it instead writes an edge between
every co-activated pair), and it runs away to the clip bounds whenever its
baseline is slower than the reward it changes. One
local rule fixes all three and replaces three of its five parts: sample the
spreading activation as random walks, and use the *centred* traversal count
`z_ij = N_ij − N_i·π_ij` as the eligibility. That is REINFORCE for the walk:
eligibility, reward modulation and homeostatic normalisation fall out of one
gradient. But in a controlled bake-off, most of the benefit of the whole
graph came from two cheaper things: **edges that experience creates** (what
co-occurred, and what the outcome revealed). Reward plasticity added little
that I could measure: within noise in the default world, and under very noisy
feedback it beat its own no-reward ablation but still lost to a plain graph
that only grows. A non-graph competitor (remember, per cue, which items
helped; borrow from the cue most often seen alongside) beat every graph
learner I built. Do not assume the graph learner wins; it has
to earn its place against that baseline.

![E1 bake-off](figures/E1_bakeoff.png)

---

## 0. What I was told, and what I did not read

`[OBS]` The brief, verbatim, as relayed by the project's coordinator session
on 2026-12-06 11:25 UTC:

> You are Agent B, track G-04A (mathematics, graph theory, learning theory,
> dynamical systems) in an independent research program. ISOLATION: do not
> read the mnemos-mcp code, the mnemos-paper repo, or anything in
> Riley-Coyote/mnemos-research except to commit your own work. Other
> researchers' findings are deliberately withheld. Record in your report
> exactly what you were told (this brief).
>
> Questions: To what extent can an intelligence develop beyond the
> constraints of its pretrained parameters through the evolution of its
> persistent cognitive architecture? What is the smallest set of
> architectural conditions sufficient for cumulative cognitive development to
> emerge?
>
> Objective: investigate the minimum mathematical mechanisms for a persistent
> semantic graph, coupled to a frozen foundation model as an external
> cognitive substrate, to develop useful cumulative organization through
> experience. Do not assume graph-based learning beats simpler architectures.
>
> Candidate mechanisms: Personalized PageRank, bounded spreading activation,
> reward-modulated Hebbian learning, eligibility traces, homeostatic
> normalization, error-driven structural growth, consolidation through
> reusable abstractions, compositional library induction.
>
> Preliminary Seed Kernel v0.1 (provisional, for criticism):
> - Activation: a(t) = (1−d)s(t) + d P(t)ᵀ a(t) (a activation, s contextual
>   seed, P transition matrix, d propagation)
> - Eligibility: e_ij(t) = γ e_ij(t−1) + a_i(t) a_j(t) (recent co-activation,
>   not causal contribution)
> - Adaptation: δ(t) = r(t) − r̂(t); w_ij(t+1) = clip[w_ij(t) + η δ(t)
>   e_ij(t), 0, 1] (r independently evaluated outcome)
> - Regulation: normalize outgoing weights into a bounded transition matrix;
>   test whether normalization alone suffices.
> - Consolidation: propose abstractions from recurring structure, judged by
>   validation improvement vs representational cost, compute cost,
>   interference; keep originals as provenance.
>
> Research questions: 1 which mechanisms are necessary, redundant,
> incompatible; 2 can several reduce to one local rule; 3 stability
> conditions; 4 collapse or runaway feedback under reinforcement; 5
> separating causal contribution from co-activation; 6 graph properties
> supporting structural generalization; 7 differentiation from identical
> initial conditions; 8 keeping organization adaptable; 9 minimal machinery
> for abstraction and compositional reuse; 10 simpler non-graph mechanisms
> with equivalent results; 11 learning procedures without extra trained
> networks; 12 what is provable analytically vs needs simulation.
>
> Deliverables: explicit candidate architectures, simpler competing
> formulations, assumptions and boundary conditions, stability/convergence
> analysis where tractable, counterexamples, credit-assignment analysis, a
> sequence of controlled simulations (small numerical checks are welcome),
> ablation recommendations, primary-literature references. Actively try to
> simplify or invalidate the Seed Kernel; a simpler successful architecture
> is a great result. Tag claims as Observation, Evidence, Inference,
> Hypothesis, Intuition, Speculation, Decision or Open question. Commit to
> Riley-Coyote/mnemos-research in algorithms/G-04A-agent-B/ on your own
> branch and open a PR (Riley merges); start the PR body with the
> attribution lines from your session context. Riley learns visually, so
> diagrams/plots are welcome.

`[OBS]` Isolation record. I did not open any file in `mnemos-mcp` or
`mnemos-paper`. In `mnemos-research` I read only `AGENTS.md` (to follow the
tagging, signing and file-placement protocol) and listed the top-level
directories. I did not read `CHARTER.md`, `STATE.md`, `hypotheses/`,
`journal/`, `architecture/`, `results/` or any issue. The project's memory
index (shown to every session in this project) names the program, its
proposer, and that a G-02 architecture audit exists; it states no findings
about plasticity. I read none of the audit. I also saw one-line memory
previews describing Mnemos at a product level (local SQLite store,
captures, decay); nothing in them bears on the mathematics below. Everything
here was derived from the brief and from my own simulations.

`[OBS]` Tag convention. I use the repository's tags (`[OBS] [EVD] [INF] [HYP]
[INT] [SPC] [DEC]`) and add `[OPEN]` for the brief's "Open question". There
are no `[DEC]`s: a decision needs a record in `decisions/`. "Provable" below
means I give the derivation; it is still tagged `[INF]` because no one has
checked it independently.

---

## 1. The setting, stated precisely

A frozen model M answers in a context. Before it answers, the memory places
`k` items in that context. An independent evaluator returns an outcome `r ∈
[0,1]`. Sometimes the outcome also *reveals* an item that would have helped
(the person corrects, the agent finds it by search). The memory is a graph
`G = (V, E, w)` over items and cues. The only thing M can be changed through
is **which items it is shown**. So every mechanism here is ultimately a
retrieval policy `π(items | context, G)`, and "development" means that this
policy improves with experience in a way that transfers to contexts not yet
seen.

`[INF]` This framing answers part of the first question directly. The graph
cannot change what M can compute from a given context; it can only change
which contexts M is given. So development "beyond the pretrained parameters"
is bounded above by `max over contexts of M's performance` and is realised
only to the extent the retrieval policy approaches that argmax for new
situations. Where M lacks a capability in every context, no graph learning
supplies it. Where M has it but cannot find the right material, the graph is
the whole of the gap.

---

## 2. The Seed Kernel, analysed

### 2.1 Activation: one mechanism, not two

`[INF]` (provable) With `P` row-stochastic and `0 ≤ d < 1`, the fixed point
`a = (1−d)s + dPᵀa` is unique: `a = (1−d)(I − dPᵀ)⁻¹ s = (1−d) Σ_k d^k (Pᵀ)^k s`.
This is Personalized PageRank (Page et al. 1999; Haveliwala 2002; Jeh & Widom
2003). Iteration converges geometrically at rate `d` in ℓ1, since `‖dPᵀ‖₁ = d`.

`[INF]` (provable) "Bounded spreading activation" truncated at depth `K` is
the same series cut at `K`, with ℓ1 error at most `d^K`. With `d = 0.85`,
`K = 15` gets within 9%; `K = 28`, within 1%. **Personalized PageRank and
bounded spreading activation are one candidate, not two.** The only real
choice is `d` (or `K`): the expected walk length is `d/(1−d)`.

`[INF]` (provable) `a` is linear in `s`. A context made of several seeds
activates the weighted sum of their individual activations. There is no
interaction between cues: "A and B together" cannot activate something
neither activates alone. If conjunctions matter, linear propagation cannot
represent them; you need a node *for* the conjunction (an abstraction, §4.4),
or a nonlinearity such as thresholding.

`[EVD]` (E1d, `results/E1d_depth.txt`) Depth matters. In regime R2, held-out
accuracy rose with `d`: 0.23 → 0.42 → 0.53 → 0.65 for the centred kernel at
`d` = 0.3, 0.5, 0.7, 0.85. Generalisation here needs a two-hop path (new cue →
cue it co-occurred with → item that helped), and short walks rarely make two
hops. I had predicted the opposite (that deep diffusion would dilute the
signal); that prediction was wrong.

### 2.2 Co-activation eligibility is mostly invisible after normalisation

`[INF]` (provable) Take a single seed `i` and its one-hop activations. Then
`a_j ∝ P_ij = w_ij / Σ_k w_ik`, so the co-activation term `a_i a_j` is
proportional to `w_ij`. The update `Δw_ij = ηδ a_i a_j = c·w_ij` multiplies the
whole row by `(1 + c)`. After the regulation step (row normalisation), **P is
exactly unchanged.** The one-hop part of the Seed Kernel's learning signal lies
in the null space of its own normaliser. What remains is (a) the multi-hop
residual (how `a_j` differs from `P_ij` because of other paths into `j`) and
(b) the distortion the clip introduces when some weights hit 0 or 1. Neither
is credit assignment. (b) is an artefact.

`[EVD]` (E3, `figures/E3_credit_assignment.png`) In a context where one item
causes success, the Seed Kernel with co-activation eligibility retrieved it
at chance (0.25 of 4) for the whole run, 20 seeds; 16 of 20 runs drove an
entire row to zero. Changing only the eligibility to "the item actually
used", with 10% ε-exploration, reached 0.93. The centred kernel (§3) reached
1.00.

### 2.3 What the expected update climbs, and the popularity term

`[INF]` (provable, when `r̂` does not depend on the current episode)

```
E[Δw_ij] / η = E[δ e_ij] = Cov(r, e_ij) + (E[r] − r̂) · E[e_ij]
```

The first term is the covariance rule; under matching conditions it produces
Herrnstein's matching law (Loewenstein & Seung 2006). The second term is
**popularity drift**: whenever the baseline is off, every edge moves in
proportion to how often it co-activates, whatever it contributed. Positive
error → the commonly used edges grow (rich get richer, the preferential
attachment of Barabási & Albert 1999). Negative error → they shrink first.
Because `a_i a_j ≥ 0` always, `E[e_ij] > 0` for every active edge; the term
never averages away.

`[EVD]` (E3b) In a context where reward was 0.9 whatever was retrieved, the
popular item's share of that context's outflow was erased by the Seed Kernel
(0.55 → 0.25, uniform): every edge in the row was pushed up to the clip
at 1, and normalisation of equal weights is uniform. Learned preferences are
destroyed by *success*, not by failure. The centred kernel left it at
0.55–0.59 (no causal reason to move it).

### 2.4 Baseline lag: a sharp stability condition

`[INF]` (provable, linearised) Let one edge's weight affect reward with slope
`f' = ∂E[r]/∂w`, eligibility `e`, baseline `r̂ ← r̂ + αδ`. Then the surprise
evolves as

```
δ(t+1) = (1 + η e f' − α) · δ(t)
```

Define **κ = η e f′ / α**. If `κ < 1` the surprise decays; if `κ > 1` it grows
geometrically and `w` is driven to a clip bound. Two further facts follow:

- The set `{r̂ = f(w)}` is a line of fixed points (the Jacobian has a zero
  eigenvalue). So even when stable, the weight ends **wherever the initial
  surprise left it**: `w_∞ = w_0 + κ δ_0 / (f′(1 − κ))`, not at any optimum.
- The instability needs `f′ > 0`, i.e. strengthening the edge really helps.
  The rule is unstable precisely in the case where it is learning something
  true.

`[EVD]` (E2, `figures/E2_baseline_lag.png`) 20 noise seeds per κ: for κ < 1
the end point tracked the formula above (e.g. κ = 0.1 → 0.38, predicted
0.378). The only κ < 1 runs that ended at a bound (15% at κ = 0.5, 10% at
0.6) are the ones the formula sends past 1 (it predicts w∞ = 1.0 at κ = 0.5):
the clip, not instability. For κ from 1.1 to 3.0, 30–80% of runs ended within
0.02 of 0 or 1, and single runs flipped between the bounds (bang-bang).

`[INF]` Design rule: the baseline must adapt faster than the reward responds
to any single edge (`α > η e f′`). With many edges acting together, `f′` is
the sum along the direction of the update, so the condition tightens as the
graph grows. A per-context baseline `r̂(s)` removes the context-difficulty
part of `E[r] − r̂` but not the lag.

### 2.5 Noise alone kills the graph — in the edge-restricted variant

The brief's update applies `ηδ a_i a_j` to every pair. That leaves two
readings, and they fail differently:

- **Unrestricted (as written).** An absent edge `i→j` still has eligibility
  `a_i a_j > 0` whenever both ends are reached by other paths (for example,
  with `0→1→2`, `2→2`, seed 0 and `d = 0.85`, `a_0 = 0.15`, `a_2 ≈ 0.72`, so
  the absent `0→2` grows on positive surprise). Zero is not absorbing, but the
  update then writes an edge between every co-activated pair: O(n²) growth per
  step, and the graph drifts toward the co-activation matrix of its own
  propagation. I did not simulate this variant. (Credit to the automated
  reviewer on PR 23 for the counterexample.)
- **Restricted to existing edges** (what E1 and E4 simulate, `mask_existing=True`
  in `sim/learners.py`). `[INF]` (provable) Here an edge at `w_ij = 0` can never
  be strengthened again: the mask removes it. In the one-hop form of E4 it
  is also inert, since `a_j ∝ P_ij = 0`. Under a reward that is pure noise
  (`E[δ] = 0`), each weight is a bounded martingale with an absorbing barrier at
  0 and a reflecting one at 1, so it is absorbed with probability 1. Rows whose
  every edge reaches 0 die.

`[EVD]` (E4, `figures/E4_noise_drift.png`) Coin-flip reward, 30 nodes, 6
replicas: 87% of edges were at exactly zero after 6,000 steps, and 87% of
rows were dead. (The replica-divergence figure for the Seed Kernel is 0
only because dead rows were given the same uniform fallback in every
replica.)

`[INF]` This answers question 4 (collapse). Collapse and runaway are both
present: runaway to 1 under sustained positive surprise (§2.4), absorption at
0 under noise in the restricted variant or unbounded densification in the
unrestricted one (§2.5), and erasure of preferences when a row saturates
(§2.3). Normalisation alone is **not** sufficient: it hides uniform growth
(good) but does nothing about the absorbing boundary or saturation, and it is
what makes the one-hop signal invisible (§2.2).

### 2.6 The Seed Kernel in the bake-off

`[EVD]` (E1) The Seed Kernel includes the same error-driven growth as
"graph + growth". Its reward plasticity *lowered* held-out accuracy from 0.88
to 0.53 (R1) and from 0.69 to 0.38 (R2) relative to growth alone. Its
plasticity is net harmful in this world. (Applied only to existing edges; the
as-written dense `a aᵀ` update would also create an edge between every
co-activated pair, O(n²) per step. I did not run that variant.)

---

## 3. One local rule: the centred kernel

```mermaid
flowchart LR
  S["context seed s"] --> W["sample n random walks<br/>restart prob 1-d<br/>step i→j with π_ij ∝ exp θ_ij"]
  W --> V["visit counts<br/>(Monte-Carlo PPR)"]
  V --> K["top-k items → frozen model"]
  K --> R["independent outcome r"]
  W --> Z["centred eligibility<br/>z_ij = N_ij − N_i·π_ij"]
  R --> D["δ = r − r̂"]
  Z --> U["θ_ij += η δ z_ij − λ(θ_ij − θ⁰_ij)"]
  D --> U
  R -- "failure + revealed item y" --> G["growth: add edge seed→y<br/>(and abstraction→y)"]
```

**Rule.** Store each edge as a logit `θ_ij`. Transition probabilities are a
softmax over a node's out-edges. Retrieve by running `n` short random walks
with restart from the context (this *is* how PPR is usually estimated:
Fogaras et al. 2005; Avrachenkov et al. 2007) and rank items by visits. For
each walk, count traversals `N_ij` and visits `N_i`. Then

```
z_ij  = N_ij − N_i · π_ij                      (centred eligibility)
e_ij  ← γ e_ij + z_ij / n                     (trace, for delayed outcomes)
θ_ij  ← θ_ij + η (r − r̂) e_ij − λ (θ_ij − θ⁰_ij)
```

`[INF]` (provable) `z_ij` is exactly `∂ log Pr(walk) / ∂θ_ij` for the softmax
walk, so `E[(r − b) z]` is the gradient of expected reward for any baseline
`b` that does not depend on the walk (Williams 1992; with traces, Baxter &
Bartlett 2001). Three of the brief's mechanisms reduce to this one line:

| Seed Kernel part | Becomes |
| --- | --- |
| co-activation eligibility `a_i a_j` | traversal count `N_ij` (what was actually used) |
| reward modulation `δ e` | the REINFORCE estimator `δ z` |
| homeostatic normalisation | the `− N_i π_ij` term: `Σ_j z_ij = 0`, so each node's outflow is conserved automatically |

`[INF]` (provable) Because `E[z_ij] = 0` for every edge, the popularity term
of §2.3 is identically zero. Baseline error now adds variance, not bias, so the
κ instability of §2.4 disappears in expectation. The walk's own randomness is
the exploration, so no ε is needed; an unvisited edge still has `z_ij = −N_iπ_ij`
whenever its source is visited, so no edge is absorbed (§2.5).

`[INF]` (provable) With `λ > 0` the expected dynamics are gradient ascent on
`J(θ) − (λ/2η)‖θ − θ⁰‖²`, so `θ` stays within `‖θ − θ⁰‖ ≤ η G / λ` where `G`
bounds `‖E[δz]‖`. Under noise-only reward, each logit is an
Ornstein–Uhlenbeck-like process with stationary sd ≈ `η σ_z / √(2λ)`.

`[EVD]` (E4b) Same coin-flip reward: with λ = 0 the logits diffused without
bound (sd 0.55 at 6,000 steps and rising; six replicas from identical starts
diverged to TV distance 0.30). With λ = 0.002 the sd plateaued at 0.11 and
replicas stayed within TV 0.06.

`[EVD]` (E5, `figures/E5_plasticity_stability.png`) Five items, the helpful
one switches. λ = 0: 99.8% before the switch and **no recovery within
1,500 episodes** in any of the three pre-switch lengths. λ = 0.0005 / 0.002 /
0.01 / 0.03: pre-switch accuracy 0.99 / 0.97 / 0.86 / 0.59; median recovery
≈ 580 / 190 / 75 / 33 episodes. Without decay, softmax policy gradient
entrenches: logits keep growing (≈ log t; Mei et al. 2020) and the gradient
of a near-deterministic softmax vanishes. **λ is the adaptability knob, and
it is a straight trade against accuracy in a stationary world.**

`[EVD]` (E1, E1b) In the bake-off the centred kernel beat the Seed Kernel
everywhere (R1 0.87 vs 0.53; R2 0.65 vs 0.38). Against its own no-reward
ablation it gained +0.05 (R1) and +0.03 (R2), inside the seed-to-seed sd
(~0.08), and +0.09 when 70% of revealed outcomes pointed at the wrong item
(0.40 vs 0.31). But at that noise level the deterministic growth-only graph
scored 0.51, above both. `[INF]` What reward plasticity is for, here, is
**pruning the errors that growth lets in**; in this world the noise of
sampled retrieval cost about as much as the pruning gained.

---

## 4. The question the brief insisted on: does the graph beat simpler things?

### 4.1 The controlled world

`[OBS]` (`sim/world.py`) 6 latent clusters × 8 cues, 6 helpful items (one per
cluster), 30 distractors, 16-d random embeddings standing in for the frozen
model's similarity. Helpful items sit in random directions relative to their
cues (a vocabulary gap), so pretrained similarity cannot find them. Half the
cues of each cluster are trained; the other half are held out and never
trained on. Before training, 150 "sessions" of 3 same-cluster cues
co-occur (including held-out cues), adding co-occurrence edges. Each
training episode: retrieve top-2, outcome = 1 if the helpful item is among
them (10% label noise); on failure, with probability 0.5 an item is
revealed, which is wrong with probability 0.3 (half of those point at one
"popular" distractor). R1: clusters are visible in cue embeddings. R2: they
are not; only experience reveals them. Every learner sees the identical
stream (same RNG). 900 episodes, 6 seeds.

### 4.2 Results

`[EVD]` (E1, `results/E1_bakeoff.txt`) Held-out accuracy (mean ± sd over 6
seeds):

| Condition | R1 | R2 | What it is |
| --- | --- | --- | --- |
| cosine, no graph | 0.06 | 0.06 | frozen similarity |
| graph, frozen | 0.06 | 0.06 | PPR on the initial graph |
| **graph + growth** | 0.88 | 0.69 | add edge cue→revealed item; no reward learning |
| item bandit | 0.25 | 0.26 | similarity + one utility per item (no graph) |
| episodic kNN (embedding) | 0.72 | 0.16 | per-cue item values; new cue borrows from nearest cue by embedding |
| **episodic kNN (1-hop experience)** | **0.97** | **0.93** | same, nearest = cue most co-occurred with |
| Seed Kernel v0.1 | 0.53 | 0.38 | as briefed, plus the same growth |
| centred kernel | 0.87 | 0.65 | §3 |
| centred, no reward | 0.82 | 0.62 | §3 with η = 0 (growth + experience edges only) |
| centred + abstraction | 0.86 | 0.72 | §3 + hub nodes (§4.4) |

`[INF]` Reading of the table, in order of size of effect:

1. **Experience-created structure is the main effect.** Frozen similarity and
   frozen graphs got 0.06. Adding edges from revealed outcomes took a plain
   PPR graph to 0.69–0.88 with *no reward learning at all*. This is the
   cleanest sense in which the system "develops beyond its pretrained
   parameters": it acquires relations the embedding does not contain.
2. **Pretrained similarity transfers only what pretraining already knew.**
   Episodic kNN on embeddings fell from 0.72 (R1) to 0.16 (R2). Every method
   that used co-occurrence held up in R2.
3. **The simplest experience-based method won.** Per-cue item values with
   a one-hop experience fallback scored 0.93–0.97 and was flat across feedback
   noise (0.96 at 70% wrong reveals, E1b). It is a graph, minimally: cue–cue
   edges from co-occurrence, cue→item value edges, one hop, hard argmax, and a
   delta rule on what was used.
4. **Reward plasticity is second-order, and not established here.** +0.05 in
   R1, +0.03 in R2 (both within noise), +0.09 at 70% wrong reveals (E1b), where
   growth alone still scored higher.
5. **Global per-item utility (bandit) cannot do context.** 0.25–0.26: it learns
   "the six answers are useful" but not which one goes with which cue.

![E1b/c sweeps](figures/E1bc_sweeps.png)

`[HYP]` H-B1. The episodic method beats the graph learners because it reads
from **one strongest path** (max-product), while PPR ranks by a **sum over all
paths** (sum-product), which lets many weak, noisy paths outvote one strong
correct one. Test: replace visit-count ranking with best-path (max-product /
Viterbi-style) scoring over the same graph and the same centred rule; prediction:
it closes most of the gap to 0.93. Competing explanation: the gap is
evaluation noise from sampled walks (24 walks at test time); prediction
under that: raising test-time walks to 500 closes it. Both are cheap runs I
did not do.

### 4.3 Structural generalisation (question 6)

`[INF]` Graph propagation on a similarity graph is label propagation (Zhou et
al. 2004; diffusion kernels, Kondor & Lafferty 2002): it can only transfer
along paths that exist. A held-out context benefits from training exactly
when (i) it shares a short, high-weight path with trained contexts and (ii)
the learned credit sits on the *shared* part of that path, not on the private
part. Edges from a trained cue straight to its answer do not transfer; an
edge from a shared intermediate node (a cluster hub, a topic note) does. So
the graph property that supports generalisation is **a bottleneck node that
many contexts pass through and that credit can land on** — low effective
resistance from new contexts to the shared node, and a learning rule that
puts credit there (the centred rule does, because every traversed edge on a
rewarded walk gets `z > 0`).

### 4.4 Abstraction, minimally (question 9)

`[OBS]` (`sim/run_bakeoff.py:detect_hubs`) Consolidation as tested: run
greedy modularity community detection on the co-occurrence graph (no labels),
add one hub node per community with edges cue↔hub, and when an item is
revealed for a cue, attach it to the cue's hub as well.

`[EVD]` (E1, E1c) The hub raised the centred kernel's held-out accuracy in R2
by 0.07 (0.65 → 0.72) and helped most when experience was sparse: +0.17 at
12 sessions, +0.21 at 24, +0.15 at 48, +0.07 at 150. In R1 it changed
nothing measurable (0.87 → 0.86). It never beat the one-hop episodic
method. Of everything added on top of growth, it is the mechanism with the
clearest measured gain.

`[INF]` Why it helps: a clique of `n` co-occurring cues needs `n(n−1)` edges
to connect them; a hub needs `2n`, and one revealed item attached to the hub
reaches all `n` in two hops. This is the minimal compression argument:
accept the abstraction when description length falls, `L(G) + L(data|G) >
L(G+A) + L(data|G+A)` (Rissanen 1978; Grünwald 2007), checked on held-out
contexts as the brief says. Library induction in program synthesis
(DreamCoder, Ellis et al. 2021; Stitch, Bowers et al. 2023) is the same
criterion over programs instead of nodes.

`[SPC]` Compositional reuse needs more than hubs: linear propagation (§2.1)
cannot represent "A and B together → C" unless a node for the conjunction
exists. The minimal mechanism I would test next is *conjunction nodes
proposed from co-retrieval that preceded success*, accepted by the same MDL +
validation criterion.

---

## 5. Answers to the twelve questions

1. **Necessary, redundant, incompatible.** `[EVD]` Necessary here:
   error-driven growth (everything without it scored 0.06) and experience
   edges (R2 drop from 0.62–0.93 to 0.16 without them). `[INF]` Redundant:
   PPR vs bounded spreading activation (same series); normalisation vs
   homeostasis (both come free from the softmax + centred rule).
   Incompatible: co-activation eligibility with row normalisation (§2.2), and
   hard clipping with learned preferences (§2.3, §2.5, restricted variant).
2. **One local rule.** `[INF]` Yes for three of them: §3, `θ += ηδ(N_ij −
   N_iπ_ij) − λ(θ−θ⁰)`. Growth and abstraction stay separate structural
   operations.
3. **Stability.** `[INF]` Seed Kernel: requires `κ = ηef′/α < 1` and still
   ends at a surprise-dependent point. Centred kernel: unbiased stochastic
   gradient; with `λ > 0`, bounded by `ηG/λ`; converges to a neighbourhood
   of a stationary point of the regularised objective for small constant η
   (Robbins & Monro 1951; Kushner & Yin 2003; Borkar 2008). With decreasing
   η it converges a.s. to a stationary point, but then it stops adapting.
4. **Collapse and runaway.** `[EVD]` All three seen in the Seed Kernel:
   runaway to the upper clip (E2, κ > 1), absorption at zero in the edge-restricted
   variant (E4, 87% of edges), erasure by saturation (E3b). `[INF]` Without λ, softmax learners
   entrench instead (E5).
5. **Causal contribution vs co-activation.** `[INF]` Not separable from
   passive observation with a deterministic retrieval policy: if the same
   context always retrieves the same items, the outcome's variation within
   that context is noise, and across contexts it is confounded with context
   difficulty. Separation needs **intervention**: randomised retrieval with
   known probabilities, and eligibility computed from what was actually used,
   centred on what was expected. That is the centred rule; offline, it is
   inverse-propensity weighting (Swaminathan & Joachims 2015; Joachims et al.
   2017 for position bias in ranking).
6. **Graph properties for structural generalisation.** §4.3: shared
   bottleneck nodes on short paths, with credit landing on them.
7. **Differentiation from identical initial conditions.** `[EVD]` Yes, and
   from noise alone: identical replicas fed coin-flip reward diverged (E4b,
   TV 0.30 with λ = 0). `[INF]` So differentiation is **not evidence of
   development.** Any claim that two agents "grew different minds" needs the
   shuffled-reward control: the same divergence measured when the reward is
   permuted. λ > 0 bounds noise-driven divergence (TV 0.06).
8. **Keeping organisation adaptable.** `[EVD]` Decay toward the prior (λ)
   trades accuracy for recovery speed on a measured curve (E5). `[INF]` A
   single λ is a single timescale; worlds with several timescales want
   several (the cascade models of bounded synapses, Fusi, Drew & Abbott 2005;
   metaplasticity, Abraham 2008).
9. **Minimal abstraction machinery.** §4.4: community detection on the
   experience graph + one hub per community + attach new knowledge at the hub
   + accept by validation and description length.
10. **Simpler non-graph mechanisms.** `[EVD]` A per-cue value table with a
    nearest-experienced-cue fallback matched or beat every graph learner
    here (0.93–0.97). It is episodic control (Blundell et al. 2016;
    Pritzel et al. 2017), with "nearest" defined by experience rather than by
    embedding. Retrieval-augmented and kNN memories (Khandelwal et al. 2020;
    Lewis et al. 2020) are the embedding-only version, and fail where
    structure is only in experience (0.16 in R2).
11. **Learning without extra trained networks.** `[INF]` Everything here
    uses counts, logits, a scalar baseline, and graph algorithms; none trains a
    network. The frozen model is used only as the thing that is helped (and,
    in practice, as the evaluator and the proposer of revealed items).
12. **Provable vs simulation.** Provable: §2.1 (PPR/truncation/linearity),
    §2.2 (normalisation null space), §2.3 (drift decomposition), §2.4
    (κ condition, linearised), §2.5 (absorbing zero), §3 (unbiasedness,
    zero-sum, λ bound). Needs simulation: everything about generalisation and
    the bake-off (depends on the world), the size of abstraction gains, the
    accuracy/adaptability curve, multi-edge interactions in §2.4.

---

## 6. Recommended minimal architecture, and what to ablate

`[HYP]` H-B2. **Minimal sufficient set** for cumulative, transferable
improvement in a frozen-model memory, in decreasing order of measured effect:

1. Error-driven growth: on a failure with a revealed item, add an edge from
   the context to it.
2. Experience edges: link what co-occurs in the same session.
3. A retrieval that follows experience edges at least two hops (or a hard
   one-hop lookup from the most-related experienced context).
4. Hubs from communities of the experience graph — helps most when
   experience is sparse.
5. If reward plasticity is used at all: credit on what was used, centred on
   what was expected, with decay to the prior (§3). Its benefit was not
   established here; its safety properties were (§2 vs §3).

Competing explanation (must be tested before adopting H-B2): items 1–3 alone,
in the episodic form, are sufficient, and 4–5 are only worth their cost at
scale, under heavier noise, or with graded and delayed outcomes, none of
which was tested here.

`[INF]` Ablations I recommend running in any real-scale test, each against
the **one-hop experience episodic baseline** (not against cosine retrieval,
which is too weak to be informative):

| Ablation | Tests |
| --- | --- |
| no growth | is anything learned at all |
| no co-occurrence edges | is the gain from experience structure or from reward |
| η = 0 (no reward plasticity) | does plasticity add beyond growth (E1: +0.03 in R2, within noise) |
| co-activation vs centred eligibility | §2.2–2.3 at scale |
| λ ∈ {0, small, large} with a world switch | adaptability (E5) |
| sum-path vs best-path ranking | H-B1 |
| hubs on/off, sparse vs dense experience | §4.4 |
| **shuffled reward** | every claim of "development" or "differentiation" (§5.7) |

---

## 7. Limits of this work

- `[OBS]` **Deviation, recorded.** The first version of this PR (commit
  2a00fbe) reused one random stream for the environment and the learner, so
  learners that drew different numbers of random walks faced different cues,
  label noise and reveals. The automated reviewer on PR 23 caught it. The
  environment now draws per episode from its own generator keyed by (seed,
  episode), every draw unconditional, and learner randomness is a separate
  stream. E1, E1b, E1c and E1d were re-run; every number in §2.1, §2.6, §3,
  §4 and §5 is from the re-run. The change that mattered: the centred kernel's
  advantage over its no-reward ablation shrank from +0.11 to +0.03 in R2, and
  the claim that reward plasticity helps was weakened accordingly. E2–E5 were
  unaffected (they do not share streams across conditions).
- `[OBS]` Every E1 run now saves the initial graph and each learner's final
  state in `results/snapshots/` (`.npz`, with `SHA256SUMS`).

- `[OBS]` Everything here is synthetic: a 84-node world, random
  embeddings, a stand-in "model" that succeeds if and only if one item is in
  context. A real frozen model can succeed from partial or several items;
  outcomes are graded and delayed; the revealed item is itself a model
  judgment.
- `[OBS]` Hyperparameters were set by hand once and not tuned per condition
  (η, λ, d, walks). A tuned Seed Kernel would do better than 0.38–0.53; my
  analytic results say it cannot fix §2.2–2.5 by tuning alone, only delay them.
- `[OBS]` 6 seeds in the bake-off; the held-out set is 24 cues. Differences
  under ~0.1 are within noise (see the sd column of
  `results/E1_bakeoff.txt`).
- `[OBS]` The PPR/visit-count learners are evaluated with sampled walks (24),
  so their test scores carry sampling noise the deterministic methods do not.
- `[OBS]` Literature references below are from my training knowledge; I did
  not fetch or re-check them in this session.

## 8. Reproduce

```bash
cd algorithms/G-04A-agent-B/sim
pip install numpy matplotlib networkx
python run_bakeoff.py 6 900     # E1   ~3 min  -> ../results/E1_bakeoff.{json,txt}
python run_sweeps.py 6          # E1b,c ~5 min -> ../results/E1bc_sweeps.{json,txt}
python run_depth.py             # E1d  ~2 min  -> ../results/E1d_depth.{json,txt}
python run_dynamics.py          # E2-E5 ~30 s  -> ../results/E2-E5_dynamics.{json,txt}
python plots.py                 # figures from the saved JSON
```

All randomness is seeded: world seed = run index; environment stream =
`default_rng((10000 + run index, episode))`; learner stream = 20000 + run
index; evaluation seed = 99 + episode. Graph snapshots and checksums are in
`results/snapshots/`. Run on Python 3.13,
numpy, matplotlib, networkx, Linux.

## 9. References

- Abraham, W. C. (2008). Metaplasticity: tuning synapses and networks for plasticity. *Nat. Rev. Neurosci.* 9:387.
- Avrachenkov, K., Litvak, N., Nemirovsky, D., Osipova, N. (2007). Monte Carlo methods in PageRank computation. *SIAM J. Numer. Anal.* 45(2).
- Barabási, A.-L., Albert, R. (1999). Emergence of scaling in random networks. *Science* 286:509.
- Baxter, J., Bartlett, P. (2001). Infinite-horizon policy-gradient estimation. *JAIR* 15.
- Blundell, C. et al. (2016). Model-free episodic control. arXiv:1606.04460.
- Borkar, V. (2008). *Stochastic Approximation: A Dynamical Systems Viewpoint.* Cambridge.
- Bowers, M. et al. (2023). Top-down synthesis for library learning (Stitch). *POPL*.
- Collins, A., Loftus, E. (1975). A spreading-activation theory of semantic processing. *Psych. Review* 82(6).
- Ellis, K. et al. (2021). DreamCoder. *PLDI*.
- Fogaras, D., Rácz, B., Csalogány, K., Sarlós, T. (2005). Towards scaling fully personalized PageRank. *Internet Mathematics* 2(3).
- Frémaux, N., Gerstner, W. (2016). Neuromodulated STDP and theory of three-factor learning rules. *Front. Neural Circuits* 9:85.
- Fusi, S., Drew, P., Abbott, L. (2005). Cascade models of synaptically stored memories. *Neuron* 45:599.
- Grünwald, P. (2007). *The Minimum Description Length Principle.* MIT Press.
- Haveliwala, T. (2002). Topic-sensitive PageRank. *WWW*.
- Jeh, G., Widom, J. (2003). Scaling personalized web search. *WWW*.
- Joachims, T., Swaminathan, A., Schnabel, T. (2017). Unbiased learning-to-rank with biased feedback. *WSDM*.
- Khandelwal, U. et al. (2020). Generalization through memorization: nearest neighbor language models. *ICLR*.
- Kondor, R., Lafferty, J. (2002). Diffusion kernels on graphs and other discrete structures. *ICML*.
- Kushner, H., Yin, G. (2003). *Stochastic Approximation and Recursive Algorithms and Applications.* Springer.
- Lewis, P. et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP. *NeurIPS*.
- Loewenstein, Y., Seung, H. S. (2006). Operant matching is a generic outcome of synaptic plasticity based on the covariance between reward and neural activity. *PNAS* 103(41).
- Mei, J., Xiao, C., Szepesvári, C., Schuurmans, D. (2020). On the global convergence rates of softmax policy gradient methods. *ICML*.
- Page, L., Brin, S., Motwani, R., Winograd, T. (1999). The PageRank citation ranking. Stanford tech. report.
- Pritzel, A. et al. (2017). Neural episodic control. *ICML*.
- Rissanen, J. (1978). Modeling by shortest data description. *Automatica* 14.
- Robbins, H., Monro, S. (1951). A stochastic approximation method. *Ann. Math. Stat.* 22.
- Swaminathan, A., Joachims, T. (2015). Counterfactual risk minimization. *JMLR* 16.
- Williams, R. J. (1992). Simple statistical gradient-following algorithms for connectionist reinforcement learning. *Machine Learning* 8.
- Zhou, D. et al. (2004). Learning with local and global consistency. *NeurIPS*.
