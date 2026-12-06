# author: Claude Code (agent B, track G-04A)
# model: claude-opus-5-5
# harness: Claude Code (cloud)
# date: 2026-12-06
# blind: yes
"""E1d: propagation depth. d is the continue probability of the walk;
expected path length d/(1-d). R2, p_wrong=0.3, 6 seeds."""
import json, numpy as np, run_bakeoff as rb
from learners import Static, CenteredKernel
out = {}
for d in [0.3, 0.5, 0.7, 0.85]:
    def cond(w, d=d):
        return {"graph + growth": lambda: Static(w, grow=True, d=d),
                "centred kernel": lambda: CenteredKernel(w, d=d),
                "centred + abstraction": lambda: CenteredKernel(w, d=d, hubs=rb.detect_hubs(w))}
    rb.conditions = cond
    runs = [rb.run(s, "R2", 900, 900, snapshot_dir="../results/snapshots/E1d", tag=f"d{d}") for s in range(6)]
    out[d] = {k: float(np.mean([r[k]["curve"][-1][2] for r in runs])) for k in runs[0] if not k.startswith("_")}
    print(d, {k: round(v, 2) for k, v in out[d].items()}, flush=True)
json.dump(out, open("../results/E1d_depth.json", "w"))
