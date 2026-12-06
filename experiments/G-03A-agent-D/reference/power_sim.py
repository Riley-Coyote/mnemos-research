"""Power by simulation for E-001's primary contrasts (ANALYSIS-PLAN.md §3).

author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see ../README.md)
Generative model (assumptions to be replaced with pilot estimates):
  logit P(correct) = mu + world + item + cond_effect * treated + world_x_cond
  world ~ N(0, sd_world), item ~ N(0, sd_item), world_x_cond ~ N(0, sd_wxc)
Test: paired t-test on per-world mean accuracy differences (the world is the
unit of replication), alpha = 0.05/4 (Holm's first step over four primary contrasts).
"""
import numpy as np
from math import erf, sqrt


def t_sf(t, df):  # survival function of Student t via normal approx with df correction
    z = t * (1 - 1 / (4 * df)) / sqrt(1 + t * t / (2 * df))
    return 0.5 * (1 - erf(z / sqrt(2)))


def marginal(offset, sd):
    """E[logistic(offset + Z)], Z ~ N(0, sd²), by Gauss-Hermite quadrature."""
    x, wts = np.polynomial.hermite.hermgauss(80)
    return float((wts / np.sqrt(np.pi) / (1 + np.exp(-(offset + np.sqrt(2) * sd * x)))).sum())


def solve(target, sd, lo=-20.0, hi=20.0):
    """The logit offset whose marginal accuracy, over all random effects, is target."""
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if marginal(mid, sd) < target else (lo, mid)
    return (lo + hi) / 2


def power(n_worlds, items, delta_pp, base=0.5, sd_world=0.6, sd_item=1.2, sd_wxc=0.25,
          alpha=0.05 / 4, sims=2000, seed=0):
    rng = np.random.default_rng(seed)
    # Calibrate on the marginal scale the test measures: mean accuracy over
    # worlds, items and world x condition effects is base and base + delta.
    sd = np.sqrt(sd_world ** 2 + sd_item ** 2 + sd_wxc ** 2)
    mu = solve(base, sd)
    shift = solve(base + delta_pp, sd) - mu
    hits = 0
    for _ in range(sims):
        w = rng.normal(0, sd_world, n_worlds)[:, None]
        it = rng.normal(0, sd_item, (n_worlds, items))
        x = rng.normal(0, sd_wxc, (n_worlds, 2))
        p0 = 1 / (1 + np.exp(-(mu + w + it + x[:, :1])))
        p1 = 1 / (1 + np.exp(-(mu + w + it + shift + x[:, 1:])))
        d = (rng.random(p1.shape) < p1).mean(1) - (rng.random(p0.shape) < p0).mean(1)
        t = d.mean() / (d.std(ddof=1) / np.sqrt(n_worlds))
        hits += 2 * t_sf(abs(t), n_worlds - 1) < alpha and t > 0
    return hits / sims


if __name__ == "__main__":
    print("worlds  items/world(FAR, both orders)  delta  power")
    for nw in (24, 32, 40, 48, 64):
        for d in (0.05, 0.06, 0.08, 0.10):
            print(f"{nw:>6}  {80:>29}  {d:>5.2f}  {power(nw, 80, d):.2f}")
    # check the calibration by brute force: realized marginal difference
    rng = np.random.default_rng(1)
    sd = np.sqrt(0.6 ** 2 + 1.2 ** 2 + 0.25 ** 2)
    z = rng.normal(0, sd, 2_000_000)
    mu, sh = solve(0.5, sd), solve(0.58, sd) - solve(0.5, sd)
    print("calibration check, delta 0.08 ->",
          round(float((1 / (1 + np.exp(-(mu + sh + z)))).mean() - (1 / (1 + np.exp(-(mu + z)))).mean()), 4))
