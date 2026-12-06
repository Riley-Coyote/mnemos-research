# author: Claude Code (agent B, track G-04A)
# model: claude-opus-5-5
# harness: Claude Code (cloud)
# date: 2026-12-06
# blind: yes
"""E1: bake-off. Same stream for every learner; train on half the cues of
each cluster, test greedy retrieval on held-out cues of the same clusters.
Usage: python run_bakeoff.py [seeds] [episodes]"""
import sys, json, time, numpy as np, networkx as nx
from world import make_world, reveal, outcome
from learners import Static, Bandit, Episodic, SeedKernel, CenteredKernel


def detect_hubs(w):
    """Consolidation step: propose one abstraction node per community of the
    experience (co-occurrence) graph. No labels used."""
    G = nx.Graph()
    G.add_nodes_from(w.cue_ids)
    for a, b in zip(*np.nonzero(w.cooc)):
        G.add_edge(int(a), int(b))
    comms = nx.algorithms.community.greedy_modularity_communities(G)
    hubs, h = {}, w.N
    for c in comms:
        if len(c) < 2: continue
        for node in c: hubs[int(node)] = h
        h += 1
    return hubs


def conditions(w):
    return {
        "cosine (no graph)":        lambda: Static(w, use_graph=False),
        "graph, frozen":            lambda: Static(w),
        "graph + growth":           lambda: Static(w, grow=True),
        "item bandit":              lambda: Bandit(w),
        "episodic kNN (emb)":       lambda: Episodic(w, sim="emb"),
        "episodic kNN (1-hop exp)": lambda: Episodic(w, sim="cooc"),
        "Seed Kernel v0.1":         lambda: SeedKernel(w),
        "centred kernel":           lambda: CenteredKernel(w),
        "centred, no reward":       lambda: CenteredKernel(w, learn_reward=False),
        "centred + abstraction":    lambda: CenteredKernel(w, hubs=detect_hubs(w)),
    }


def evaluate(L, w, cues, rng, reps=2):
    hits = 0; n = 0
    for c in cues:
        for _ in range(reps):
            ret = L.retrieve(int(c), rng, greedy=True)
            hits += int(w.answer_ids[w.cue_cluster[c]]) in ret; n += 1
    return hits / n


def run(seed, regime, episodes=900, eval_every=100, p_wrong=0.3, sessions=150, only=None,
        snapshot_dir=None, tag=None):
    rng_w = np.random.default_rng(seed)
    w = make_world(rng_w, regime=regime, sessions=sessions)
    out, snaps = {}, {}
    for name, mk in conditions(w).items():
        if only and name not in only: continue
        # Environment randomness is drawn per episode from its own generator, keyed
        # by (seed, episode), and every draw is made unconditionally, so every
        # learner faces exactly the same cues, label noise and reveals whatever
        # it retrieves. Learner randomness (walks, tie-breaks) is a separate stream.
        lrng = np.random.default_rng(20_000 + seed)
        L = mk(); curve = []
        for t in range(episodes + 1):
            if t % eval_every == 0:
                er = np.random.default_rng(99 + t)
                curve.append((t, evaluate(L, w, w.train_cues, er), evaluate(L, w, w.test_cues, er)))
            if t == episodes: break
            env = np.random.default_rng((10_000 + seed, t))
            cue = int(env.choice(w.train_cues)); u = env.random(4)
            ret = L.retrieve(cue, lrng)
            r, hit = outcome(u[0], w, cue, ret)
            cand = reveal(u[2], u[3], w, cue, p_wrong=p_wrong)
            rev = cand if (not hit and u[1] < 0.5) else None
            L.learn(cue, ret, r, rev)
        extra = {}
        if hasattr(L, "W"): extra["popular_in_weight"] = float(L.W[:, w.popular].sum())
        if hasattr(L, "theta"):
            extra["popular_in_weight"] = float(sum(np.exp(L.theta[i, w.popular]) / np.exp(L.theta[i][L.E[i]]).sum()
                                                   for i in range(w.N) if L.E[i, w.popular]))
        out[name] = {"curve": curve, **extra}
        snaps[name] = graph_state(L)
    if snapshot_dir:
        import os, hashlib
        os.makedirs(snapshot_dir, exist_ok=True)
        fn = os.path.join(snapshot_dir, f"{tag or regime}_seed{seed}.npz")
        np.savez_compressed(fn, W0=w.W0.astype(np.float32), emb=w.emb.astype(np.float32),
                            cue_cluster=w.cue_cluster, train=w.train_cues, test=w.test_cues,
                            **{k.replace(" ", "_").replace(",", "").replace("(", "").replace(")", ""): v
                               for k, v in snaps.items()})
        out["_snapshot"] = {"file": os.path.basename(fn),
                            "sha256": hashlib.sha256(open(fn, "rb").read()).hexdigest()}
    return out


def graph_state(L):
    """Final learned state as one dense float32 matrix (rows = from, cols = to).
    Graph learners: their weights / transition logits (-inf-free: absent = 0
    and a mask row-normalised P for the centred kernel). Bandit: utilities on
    the diagonal. Episodic: cue -> item values."""
    if hasattr(L, "theta"):
        P = np.where(L.E, np.exp(L.theta - np.where(L.E, L.theta, -np.inf).max(1, keepdims=True)), 0.0)
        P = np.divide(P, P.sum(1, keepdims=True), out=np.zeros_like(P), where=P.sum(1, keepdims=True) > 0)
        return P.astype(np.float32)
    if hasattr(L, "W"): return L.W.astype(np.float32)
    if hasattr(L, "u"): return np.diag(L.u).astype(np.float32)
    M = np.zeros((L.w.N, L.w.N), np.float32)
    for c, t in L.V.items():
        for i, v in t.items(): M[c, i] = v
    return M


if __name__ == "__main__":
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    eps = int(sys.argv[2]) if len(sys.argv) > 2 else 900
    res = {}
    t0 = time.time()
    for regime in ["R1", "R2"]:
        res[regime] = [run(s, regime, eps, snapshot_dir="../results/snapshots/E1") for s in range(seeds)]
        print(regime, "done", round(time.time() - t0, 1), "s", flush=True)
    json.dump(res, open("../results/E1_bakeoff.json", "w"))
    for regime in res:
        print(f"\n{regime}  (final greedy hit rate: train / held-out, mean over {seeds} seeds)")
        for name in [n for n in res[regime][0] if not n.startswith("_")]:
            tr = np.mean([r[name]["curve"][-1][1] for r in res[regime]])
            te = np.mean([r[name]["curve"][-1][2] for r in res[regime]])
            ts = np.std([r[name]["curve"][-1][2] for r in res[regime]])
            print(f"  {name:26s} {tr:5.2f}  {te:5.2f} ± {ts:.2f}")
