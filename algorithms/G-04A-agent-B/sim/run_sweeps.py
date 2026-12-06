# author: Claude Code (agent B, track G-04A)
# model: claude-opus-5-5
# harness: Claude Code (cloud)
# date: 2026-12-06
# blind: yes
"""E1b: how wrong can the revealed outcomes be?  E1c: how sparse can
experience be?  (Both in regime R2, where structure is only in experience.)"""
import json, sys, numpy as np
from run_bakeoff import run
seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 5
out = {"p_wrong": {}, "sessions": {}}
keyA = ["graph + growth", "episodic kNN (1-hop exp)", "Seed Kernel v0.1", "centred kernel", "centred, no reward"]
for pw in [0.0, 0.3, 0.5, 0.7]:
    out["p_wrong"][pw] = [run(s, "R2", 900, 900, p_wrong=pw, only=keyA, snapshot_dir="../results/snapshots/E1b", tag=f"pwrong{pw}") for s in range(seeds)]
    print("p_wrong", pw, {k: round(np.mean([r[k]["curve"][-1][2] for r in out["p_wrong"][pw]]), 2) for k in keyA}, flush=True)
keyB = ["graph + growth", "episodic kNN (1-hop exp)", "centred kernel", "centred + abstraction"]
for ss in [12, 24, 48, 150]:
    out["sessions"][ss] = [run(s, "R2", 900, 900, sessions=ss, only=keyB, snapshot_dir="../results/snapshots/E1c", tag=f"sessions{ss}") for s in range(seeds)]
    print("sessions", ss, {k: round(np.mean([r[k]["curve"][-1][2] for r in out["sessions"][ss]]), 2) for k in keyB}, flush=True)
json.dump(out, open("../results/E1bc_sweeps.json", "w"))
