# author: Claude Code (agent B, track G-04A)
# model: claude-opus-5-5
# harness: Claude Code (cloud)
# date: 2026-12-06
# blind: yes
"""Synthetic world for G-04A agent B (blind track).

A frozen "foundation model" is stood in for by fixed random embeddings.
Cues (things the agent is asked) and items (notes it can retrieve) live in
one graph. Each cue belongs to a latent cluster m; the item that helps with
any cue of cluster m is y_m. Answers sit far from their cues in embedding
space (the vocabulary gap), so pretrained similarity alone cannot find them.

Regime R1: cluster membership is visible in cue embeddings.
Regime R2: it is not; it only shows up in experience, as cues that
           co-occur in the same sessions.
"""
from __future__ import annotations
import numpy as np
from dataclasses import dataclass


@dataclass
class World:
    n_clusters: int
    cues_per: int
    n_distract: int
    emb: np.ndarray            # (N, dim) unit vectors
    cue_ids: np.ndarray        # (C*cues_per,)
    cue_cluster: np.ndarray
    answer_ids: np.ndarray     # (C,)
    item_ids: np.ndarray       # answers + distractors (retrievable)
    popular: int               # a generic distractor that gets revealed a lot
    train_cues: np.ndarray
    test_cues: np.ndarray
    W0: np.ndarray             # initial weighted adjacency (kNN + co-occurrence)
    cooc: np.ndarray           # co-occurrence part only (cue x cue, full N x N)
    N: int


def _unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def make_world(rng, regime="R2", n_clusters=6, cues_per=8, n_distract=30,
               dim=16, knn=4, sessions=150, session_len=3, cooc_w=0.5,
               visible_noise=0.35):
    C, Q = n_clusters, n_clusters * cues_per
    N = Q + C + n_distract
    cue_ids = np.arange(Q)
    cue_cluster = np.repeat(np.arange(C), cues_per)
    answer_ids = np.arange(Q, Q + C)
    distract_ids = np.arange(Q + C, N)
    item_ids = np.arange(Q, N)
    mu = _unit(rng.normal(size=(C, dim)))
    emb = _unit(rng.normal(size=(N, dim)))
    if regime == "R1":
        emb[cue_ids] = _unit(mu[cue_cluster] + visible_noise * rng.normal(size=(Q, dim)))
    # answers: random direction (vocabulary gap) -> already random
    # kNN cosine graph over all nodes (what a similarity index gives you)
    S = emb @ emb.T
    np.fill_diagonal(S, -np.inf)
    W0 = np.zeros((N, N))
    for i in range(N):
        nb = np.argsort(-S[i])[:knn]
        W0[i, nb] = np.clip(S[i, nb], 0.05, 1.0)
    # experience: sessions of same-cluster cues co-occur (all cues, incl. held-out)
    cooc = np.zeros((N, N))
    for _ in range(sessions):
        m = rng.integers(C)
        members = rng.choice(cue_ids[cue_cluster == m], size=session_len, replace=False)
        for a in members:
            for b in members:
                if a != b:
                    cooc[a, b] = 1.0
    W0 = np.maximum(W0, cooc_w * cooc)
    train, test = [], []
    for m in range(C):
        cs = cue_ids[cue_cluster == m]
        train += list(cs[: cues_per // 2]); test += list(cs[cues_per // 2:])
    return World(C, cues_per, n_distract, emb, cue_ids, cue_cluster, answer_ids,
                 item_ids, int(distract_ids[0]), np.array(train), np.array(test),
                 W0, cooc, N)


def reveal(u1, u2, world, cue, p_wrong=0.3, p_popular=0.5):
    """After a failure the outcome reveals which item would have helped.
    Imperfect: with p_wrong it points at a wrong item, often the popular one.
    u1, u2 are uniforms drawn by the environment, so the reveal is the same
    for every learner at a given episode."""
    if u1 < p_wrong:
        if u2 < p_popular:
            return world.popular
        wrong = world.item_ids[world.n_clusters:]
        return int(wrong[min(int((u2 - p_popular) / (1 - p_popular) * len(wrong)), len(wrong) - 1)])
    return int(world.answer_ids[world.cue_cluster[cue]])


def outcome(u, world, cue, retrieved, noise=0.1):
    """Independently evaluated outcome: 1 if the helpful item was in context.
    u is a uniform drawn by the environment (label noise)."""
    hit = int(world.answer_ids[world.cue_cluster[cue]]) in set(retrieved)
    r = float(hit)
    if u < noise:
        r = 1.0 - r
    return r, hit
