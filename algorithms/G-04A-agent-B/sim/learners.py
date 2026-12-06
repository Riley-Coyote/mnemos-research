# author: Claude Code (agent B, track G-04A)
# model: claude-opus-5-5
# harness: Claude Code (cloud)
# date: 2026-12-06
# blind: yes
"""Candidate architectures and simpler competitors.

Every learner sees the same stream: a cue, it retrieves k items, an
independently evaluated reward r arrives, and on failure an (imperfect)
revealed item may arrive. Nothing here trains an extra network.
"""
from __future__ import annotations
import numpy as np

K = 2  # items placed in the frozen model's context


def ppr(P, s, d, iters=40):
    """a = (1-d) s + d P^T a, by fixed-point iteration (contraction, rate d)."""
    a = s.copy()
    for _ in range(iters):
        a = (1 - d) * s + d * (P.T @ a)
    return a


def row_norm(W):
    rs = W.sum(1, keepdims=True)
    P = np.divide(W, rs, out=np.zeros_like(W), where=rs > 0)
    dead = rs[:, 0] == 0
    P[dead, dead] = 1.0  # dangling nodes hold their mass (absorbed at restart)
    return P


def topk_items(score, items, rng, k=K):
    sc = score[items] + 1e-9 * rng.random(len(items))
    return list(items[np.argsort(-sc)[:k]])


class Static:
    """Pretrained similarity + propagation over the initial graph.
    grow=True adds an edge cue->revealed item (error-driven growth) but no
    reward plasticity. d=0 means plain cosine similarity, no graph."""
    def __init__(self, w, grow=False, d=0.85, use_graph=True):
        self.w, self.grow, self.d = w, grow, d
        self.W = w.W0.copy() if use_graph else np.zeros_like(w.W0)
        self.use_graph = use_graph

    def score(self, cue):
        if not self.use_graph:
            return self.w.emb @ self.w.emb[cue]
        s = np.zeros(self.w.N); s[cue] = 1
        return ppr(row_norm(self.W), s, self.d)

    def retrieve(self, cue, rng, greedy=False):
        return topk_items(self.score(cue), self.w.item_ids, rng)

    def learn(self, cue, ret, r, rev):
        if self.grow and rev is not None:
            self.W[cue, rev] = max(self.W[cue, rev], 1.0)


class Bandit:
    """Non-graph: cosine similarity + one learned scalar utility per item."""
    def __init__(self, w, eta=0.2, beta=1.0):
        self.w, self.eta, self.beta = w, eta, beta
        self.u = np.zeros(w.N); self.rhat = 0.5

    def retrieve(self, cue, rng, greedy=False):
        return topk_items(self.w.emb @ self.w.emb[cue] + self.beta * self.u, self.w.item_ids, rng)

    def learn(self, cue, ret, r, rev):
        d = r - self.rhat; self.rhat += 0.05 * d
        for i in ret: self.u[i] += self.eta * d
        if rev is not None: self.u[rev] += self.eta


class Episodic:
    """Non-graph instance memory (episodic control style): remember
    (cue -> item value); a new cue borrows from the nearest remembered cue
    by pretrained embedding. sim='emb' or 'cooc' (1-hop experience links)."""
    def __init__(self, w, eta=0.3, sim="emb"):
        self.w, self.eta, self.sim = w, eta, sim
        self.V = {}; self.rhat = 0.5

    def _neighbors(self, cue):
        if cue in self.V: return [cue]
        known = [c for c in self.V]
        if not known: return []
        if self.sim == "emb":
            sims = self.w.emb[known] @ self.w.emb[cue]
        else:
            sims = self.w.cooc[cue, known] + 1e-3 * (self.w.emb[known] @ self.w.emb[cue])
        return [known[int(np.argmax(sims))]]

    def retrieve(self, cue, rng, greedy=False):
        sc = self.w.emb @ self.w.emb[cue] * 0.1
        for c in self._neighbors(cue):
            for i, v in self.V[c].items(): sc[i] += v
        return topk_items(sc, self.w.item_ids, rng)

    def learn(self, cue, ret, r, rev):
        d = r - self.rhat; self.rhat += 0.05 * d
        t = self.V.setdefault(cue, {})
        for i in ret:
            if i in t: t[i] += self.eta * d
        if rev is not None: t[rev] = t.get(rev, 0.0) + 1.0


class SeedKernel:
    """Seed Kernel v0.1 as written in the brief.
    a = PPR(s); e = g e + a a^T; delta = r - rhat; W = clip(W + eta delta e, 0, 1);
    P = row-normalised W. Growth: cue->revealed edge at w_new.
    mask_existing=False applies the update to every pair (as written)."""
    def __init__(self, w, eta=2.0, gamma=0.0, d=0.85, alpha=0.05, w_new=0.5,
                 mask_existing=True, scale_a=True):
        self.w, self.eta, self.g, self.d, self.alpha = w, eta, gamma, d, alpha
        self.W = w.W0.copy(); self.e = np.zeros_like(self.W)
        self.rhat = 0.5; self.w_new = w_new; self.mask = mask_existing
        self.scale_a = scale_a; self._a = None

    def retrieve(self, cue, rng, greedy=False):
        s = np.zeros(self.w.N); s[cue] = 1
        self._a = ppr(row_norm(self.W), s, self.d)
        return topk_items(self._a, self.w.item_ids, rng)

    def learn(self, cue, ret, r, rev):
        a = self._a / self._a.max() if self.scale_a else self._a
        self.e = self.g * self.e + np.outer(a, a)
        delta = r - self.rhat; self.rhat += self.alpha * delta
        upd = self.eta * delta * self.e
        if self.mask: upd = upd * (self.W > 0)
        self.W = np.clip(self.W + upd, 0, 1)
        if rev is not None: self.W[cue, rev] = max(self.W[cue, rev], self.w_new)


class CenteredKernel:
    """Proposed minimal kernel (one local rule).
    Transitions are a softmax over each node's out-edges: pi_ij ∝ exp(theta_ij).
    Retrieval = Monte Carlo PPR: n_walks random walks with restart prob 1-d;
    items ranked by visit counts (so exploration is built in).
    Eligibility = centred traversal count  z_ij = N_ij - N_i pi_ij.
    Update: theta += eta (r - b) z / n_walks - lam (theta - theta0).
    This is REINFORCE for the walk policy: an unbiased estimate of the
    gradient of expected reward, and sum_j z_ij = 0 so each node's outflow is
    conserved (homeostasis comes free).  hubs: optional abstraction nodes
    {cue: hub}; growth then also attaches the revealed item to the hub."""
    def __init__(self, w, eta=1.0, lam=0.002, d=0.85, n_walks=24, alpha=0.05,
                 theta_new=1.0, gamma=0.0, hubs=None, grow=True, learn_reward=True):
        self.w, self.eta, self.lam, self.d, self.nw = w, eta, lam, d, n_walks
        self.alpha, self.theta_new, self.g = alpha, theta_new, gamma
        self.grow, self.learn_reward = grow, learn_reward
        W0 = w.W0.copy(); N = w.N
        self.hubs = hubs or {}
        if hubs:
            nh = max(hubs.values()) + 1 - N
            W0 = np.pad(W0, ((0, nh), (0, nh)))
            for c, h in hubs.items():
                W0[c, h] = 1.0; W0[h, c] = 0.5
        self.N = W0.shape[0]
        self.E = W0 > 0
        self.theta0 = np.where(self.E, np.log(np.maximum(W0, 1e-9)), 0.0)
        self.theta = self.theta0.copy()
        self.e = np.zeros_like(self.theta); self.rhat = 0.5
        self._z = None; self.items = w.item_ids

    def pi_row(self, i):
        nb = np.flatnonzero(self.E[i])
        if len(nb) == 0: return nb, nb
        x = self.theta[i, nb]; p = np.exp(x - x.max()); return nb, p / p.sum()

    def retrieve(self, cue, rng, greedy=False):
        visits = np.zeros(self.N); z = np.zeros_like(self.theta)
        cache = {}
        for _ in range(self.nw):
            i = cue
            while rng.random() < self.d:
                if i not in cache: cache[i] = self.pi_row(i)
                nb, p = cache[i]
                if len(nb) == 0: break
                j = nb[rng.choice(len(nb), p=p)]
                z[i, nb] -= p; z[i, j] += 1.0
                i = j; visits[i] += 1
        self._z = z
        return topk_items(visits, self.items, rng)

    def learn(self, cue, ret, r, rev):
        delta = r - self.rhat; self.rhat += self.alpha * delta
        self.e = self.g * self.e + self._z / self.nw
        if self.learn_reward:
            self.theta += self.eta * delta * self.e
        self.theta -= self.lam * (self.theta - self.theta0) * self.E
        if self.grow and rev is not None:
            targets = [cue] + ([self.hubs[cue]] if cue in self.hubs else [])
            for c in targets:
                if not self.E[c, rev]:
                    self.E[c, rev] = True
                    self.theta[c, rev] = self.theta0[c, rev] = self.theta_new
