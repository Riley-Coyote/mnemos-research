# author: Claude Code (agent B, track G-04A)
# model: claude-opus-5-5
# harness: Claude Code (cloud)
# date: 2026-12-06
# blind: yes
"""E2-E5: small controlled checks of the analytic claims.
E2 baseline-lag instability   E3 credit assignment & popularity confound
E4 noise-driven drift / 'differentiation' from identical starts
E5 plasticity vs stability after a world switch."""
import json, numpy as np
R = {}

# ---------- E2: baseline lag.  delta_{t+1} = (1 + eta e f' - alpha) delta_t ----------
def e2(kappa, alpha=0.05, e=1.0, fp=0.5, T=4000, sigma=0.05, seed=0):
    rng = np.random.default_rng(seed); eta = kappa * alpha / (e * fp)
    w, rhat = 0.3, 0.0; f = lambda w: 0.2 + fp * w
    ws = []
    for _ in range(T):
        r = f(w) + sigma * rng.normal(); d = r - rhat
        w = float(np.clip(w + eta * e * d, 0, 1)); rhat += alpha * d; ws.append(w)
    return ws
R["E2"] = {str(k): e2(k) for k in [0.25, 0.75, 0.95, 1.05, 1.5, 3.0]}
R["E2_final"] = {str(k): [e2(k, seed=s)[-1] for s in range(20)] for k in np.round(np.linspace(0.1, 3, 30), 2)}

# ---------- E3: one hub, items reached from two contexts ----------
# context E (easy): r ~ Bern(.9) whatever is retrieved.  context H (hard):
# r = 1 if causal item c is retrieved else Bern(.1). Popular item z is
# strongly linked from E and (initially) from H. Retrieval: top-1.
def e3(rule, T=3000, seed=0, eta=None, n_walks=24):
    rng = np.random.default_rng(seed)
    items = ["z", "c", "x1", "x2"]
    w = {"E": np.array([0.6, 0.1, 0.2, 0.2]), "H": np.array([0.4, 0.3, 0.2, 0.2])}
    th = {k: np.log(v) for k, v in w.items()}; rhat = 0.5
    hitH, shareE = [], []
    for t in range(T):
        ctx = "E" if rng.random() < 0.5 else "H"
        if rule.startswith("seed"):
            P = w[ctx] / w[ctx].sum() if w[ctx].sum() > 0 else np.full(4, .25); a = P            # one-hop PPR from the seed: a_j ∝ P_j
            if rule == "seed+explore" and rng.random() < 0.1:
                j = int(rng.integers(4))
            else:
                j = int(np.argmax(P + 1e-9 * rng.random(4)))
            elig = a / a.max() if rule == "seed" else np.eye(4)[j]   # co-activation vs. what was used
        else:
            p = np.exp(th[ctx] - th[ctx].max()); p /= p.sum()
            cnt = rng.multinomial(n_walks, p); j = int(np.argmax(cnt + 1e-9 * rng.random(4)))
            elig = (cnt - n_walks * p) / n_walks
        r = float(rng.random() < 0.9) if ctx == "E" else (1.0 if j == 1 else float(rng.random() < 0.1))
        d = r - rhat; rhat += 0.05 * d
        if rule.startswith("seed"):
            w[ctx] = np.clip(w[ctx] + (eta or 0.05) * d * elig, 0, 1)
        else:
            th[ctx] += (eta or 0.5) * d * elig
        if ctx == "H": hitH.append(float(j == 1))
        PE = (w["E"] / w["E"].sum() if w["E"].sum() > 0 else np.full(4, .25)) if rule.startswith("seed") else np.exp(th["E"]) / np.exp(th["E"]).sum()
        shareE.append(float(PE[0]))
    dead = rule.startswith("seed") and (w["H"].sum() == 0 or w["E"].sum() == 0)
    return hitH, shareE, dead
R["E3"] = {}
for rule in ["seed", "seed+explore", "centred"]:
    runs = [e3(rule, seed=s) for s in range(20)]
    R["E3"][rule] = {"hitH": np.mean([np.convolve(h, np.ones(100) / 100, "valid")[:1200] for h, _, _ in runs], 0).tolist(),
                      "shareE": np.mean([s[:3000] for _, s, _ in runs], 0).tolist(),
                      "rows_dead": int(sum(x[2] for x in runs))}

# ---------- E4: reward is pure noise; identical starts ----------
def e4(rule, lam=0.0, T=6000, reps=6, n=30, deg=4, seed=0):
    rng0 = np.random.default_rng(seed)
    E = np.zeros((n, n), bool)
    for i in range(n): E[i, rng0.choice([j for j in range(n) if j != i], deg, replace=False)] = True
    sat, ent, Ps, deads = [], [], [], []
    for rep in range(reps):
        rng = np.random.default_rng(1000 + rep)
        W = np.where(E, 0.5, 0.0); th = np.zeros((n, n)); rhat = 0.5; s_tr, e_tr = [], []
        for t in range(T):
            i = int(rng.integers(n)); r = float(rng.random() < 0.5); d = r - rhat; rhat += 0.05 * d
            nb = np.flatnonzero(E[i])
            if rule == "seed":
                if W[i, nb].sum() > 0:   # a dead row passes no activation, so learns nothing
                    P = W[i, nb] / W[i, nb].sum(); a = P / P.max()
                    # co-activation of the seed with its neighbours, and one hop further
                    W[i, nb] = np.clip(W[i, nb] + 0.2 * d * a, 0, 1)
                    for k, j in enumerate(nb):
                        nb2 = np.flatnonzero(E[j]); sj = W[j, nb2].sum()
                        if sj > 0:
                            W[j, nb2] = np.clip(W[j, nb2] + 0.1 * d * P[k] * W[j, nb2] / W[j, nb2].max(), 0, 1)
            else:
                p = np.exp(th[i, nb] - th[i, nb].max()); p /= p.sum()
                cnt = rng.multinomial(8, p); th[i, nb] += 0.5 * d * (cnt - 8 * p) / 8
                th[E] -= lam * th[E]
            if t % 100 == 0:
                if rule == "seed":
                    vals = W[E]; s_tr.append(float(np.mean(vals <= 1e-9))); dead_tr = float(np.mean(W.sum(1) == 0))
                    rs = W.sum(1, keepdims=True); PP = np.where(rs > 0, W / np.maximum(rs, 1e-12), E / deg)
                else:
                    s_tr.append(float(np.std(th[E])))
                    PP = np.where(E, np.exp(th), 0); PP /= PP.sum(1, keepdims=True)
                H = -np.nansum(np.where(PP > 0, PP * np.log(np.where(PP > 0, PP, 1)), 0), 1).mean() / np.log(deg)
                e_tr.append(float(H))
        sat.append(s_tr); ent.append(e_tr); Ps.append(PP); deads.append(dead_tr if rule == 'seed' else 0.0)
    div = float(np.mean([np.abs(Ps[a] - Ps[b]).sum(1).mean() / 2 for a in range(reps) for b in range(a + 1, reps)]))
    return {"sat_or_spread": np.mean(sat, 0).tolist(), "entropy": np.mean(ent, 0).tolist(), "replica_TV": div, "rows_dead": float(np.mean(deads))}
R["E4"] = {"seed": e4("seed"), "centred λ=0": e4("c", 0.0), "centred λ=0.002": e4("c", 0.002)}

# ---------- E5: plasticity vs stability ----------
def e5(lam, pre, post=1500, M=5, eta=0.5, n_walks=16, seed=0):
    rng = np.random.default_rng(seed); th = np.zeros(M); rhat = 0.5; good = 0; hits = []
    for t in range(pre + post):
        if t == pre: good = 1
        p = np.exp(th - th.max()); p /= p.sum(); cnt = rng.multinomial(n_walks, p)
        j = int(np.argmax(cnt + 1e-9 * rng.random(M)))
        r = float(j == good) if rng.random() > 0.1 else float(j != good)
        d = r - rhat; rhat += 0.05 * d
        th += eta * d * (cnt - n_walks * p) / n_walks - lam * th; hits.append(float(j == good))
    h = np.array(hits); sm = np.convolve(h, np.ones(50) / 50, "valid")
    before = h[pre - 300:pre].mean(); after = sm[pre:]
    rec = int(np.argmax(after >= 0.8 * max(before, 0.3))) if (after >= 0.8 * max(before, 0.3)).any() else post
    return before, rec
R["E5"] = {}
for lam in [0.0, 0.0005, 0.002, 0.01, 0.03]:
    row = {}
    for pre in [500, 2000, 8000]:
        xs = [e5(lam, pre, seed=s) for s in range(12)]
        row[pre] = (float(np.mean([x[0] for x in xs])), float(np.median([x[1] for x in xs])))
    R["E5"][str(lam)] = row
    print("lam", lam, row, flush=True)

json.dump(R, open("../results/E2-E5_dynamics.json", "w"))
print("E2 fraction of seeds ending at a bound, by kappa:", {k: round(float(np.mean([(x < .02) or (x > .98) for x in v])), 2) for k, v in list(R["E2_final"].items())[::3]})
print("E3 last-window hit rate on H / share of z from E:",
      {k: (round(np.mean(v["hitH"][-200:]), 2), round(v["shareE"][-1], 2), v.get("rows_dead")) for k, v in R["E3"].items()})
print("E4:", {k: (round(v["sat_or_spread"][-1], 2), round(v["entropy"][-1], 2), round(v["replica_TV"], 2), v["rows_dead"]) for k, v in R["E4"].items()})
