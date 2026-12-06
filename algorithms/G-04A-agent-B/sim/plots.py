# author: Claude Code (agent B, track G-04A)
# model: claude-opus-5-5
# harness: Claude Code (cloud)
# date: 2026-12-06
# blind: yes
"""Render every figure from the saved result JSON (no re-simulation)."""
import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

S = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
GRAY, INK, INK2 = "#9c9c9c", "#191919", "#666666"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#cccccc",
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#eeeeee", "grid.linewidth": 0.8, "lines.linewidth": 2,
                     "axes.titleweight": "bold", "axes.titlesize": 11, "axes.titlecolor": INK,
                     "legend.frameon": False, "savefig.dpi": 200, "savefig.bbox": "tight"})
F = "../figures/"

# ---------- E1 bake-off ----------
r = json.load(open("../results/E1_bakeoff.json"))
names = [n for n in r["R1"][0] if not n.startswith("_")]
role = {"cosine (no graph)": GRAY, "graph, frozen": GRAY, "item bandit": GRAY,
        "episodic kNN (emb)": GRAY, "episodic kNN (1-hop exp)": S[2], "graph + growth": S[0],
        "Seed Kernel v0.1": S[7], "centred kernel": S[6], "centred, no reward": S[4],
        "centred + abstraction": S[1]}
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
for ax, reg, title in zip(axs, ["R1", "R2"], ["R1 · clusters visible in pretrained embeddings",
                                               "R2 · clusters only visible in experience"]):
    m = [np.mean([x[n]["curve"][-1][2] for x in r[reg]]) for n in names]
    sd = [np.std([x[n]["curve"][-1][2] for x in r[reg]]) for n in names]
    y = np.arange(len(names))[::-1]
    ax.barh(y, m, xerr=sd, color=[role[n] for n in names], height=0.62,
            error_kw=dict(ecolor=INK2, lw=1, capsize=2))
    for yy, v, e in zip(y, m, sd):
        inside = v + e > 0.92
        ax.text(v - 0.02 if inside else v + e + 0.02, yy, f"{v:.2f}", va="center", ha="right" if inside else "left",
                fontsize=9, color="white" if inside else INK)
    ax.set_yticks(y, names); ax.set_xlim(0, 1.05); ax.set_title(title, loc="left")
    ax.set_xlabel("held-out cues: share answered (top-2 contains the helpful item)")
    ax.grid(axis="y", visible=False)
fig.suptitle("E1 · Which mechanism generalises to cues it was never trained on?  (6 seeds, ±1 sd)",
             x=0.01, ha="left", fontsize=12, fontweight="bold", color=INK)
fig.savefig(F + "E1_bakeoff.png"); plt.close(fig)

# ---------- E1b/c sweeps ----------
s = json.load(open("../results/E1bc_sweeps.json"))
fig, axs = plt.subplots(1, 2, figsize=(11, 4))
for ax, key, xl, title in [(axs[0], "p_wrong", "share of revealed outcomes that point at a wrong item",
                            "E1b · noisy feedback (R2)"),
                           (axs[1], "sessions", "co-occurrence sessions experienced before training",
                            "E1c · sparse experience (R2)")]:
    xs = list(s[key].keys()); conds = [c for c in s[key][xs[0]][0] if not c.startswith("_")]
    for c in conds:
        ys = [np.mean([run[c]["curve"][-1][2] for run in s[key][x]]) for x in xs]
        xv = [float(x) for x in xs]
        ax.plot(xv, ys, color=role[c], marker="o", ms=5, label=c)
        ax.annotate(c, (xv[-1], ys[-1]), xytext=(6, 0), textcoords="offset points", fontsize=8,
                    color=INK2, va="center")
    ax.set_ylim(0, 1); ax.set_xlabel(xl); ax.set_ylabel("held-out share answered"); ax.set_title(title, loc="left")
    if key == "sessions": ax.set_xscale("log"); ax.set_xticks([12, 24, 48, 150], ["12", "24", "48", "150"]); ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xlim(right=ax.get_xlim()[1] * (1.6 if key == "sessions" else 1.45))
axs[0].legend(fontsize=8, loc="lower left")
fig.savefig(F + "E1bc_sweeps.png"); plt.close(fig)

# ---------- E2-E5 ----------
d = json.load(open("../results/E2-E5_dynamics.json"))
fig, axs = plt.subplots(1, 2, figsize=(11, 4))
ks = sorted(d["E2"], key=float)
for i, k in enumerate(ks):
    axs[0].plot(d["E2"][k], color=S[i], lw=1.4, label=f"κ = {k}")
axs[0].set_title("E2a · one edge, lagging baseline (single seed)", loc="left")
axs[0].set_xlabel("step"); axs[0].set_ylabel("weight w (clipped to [0,1])"); axs[0].legend(fontsize=8, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.16))
for k, v in d["E2_final"].items():
    kk = float(k); axs[1].scatter([kk] * len(v), v, s=14, color=S[0] if kk <= 1 else S[7], alpha=0.55, lw=0)
axs[1].axvline(1, color=INK2, ls="--", lw=1); axs[1].text(1.03, 0.5, "κ = η·e·f′ / α = 1", color=INK2, fontsize=9)
axs[1].set_title("E2b · final weight, 20 noise seeds per κ", loc="left")
axs[1].set_xlabel("κ  (how fast reward responds to the edge ÷ how fast the baseline adapts)")
axs[1].set_ylabel("final w")
fig.savefig(F + "E2_baseline_lag.png"); plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(11, 4))
lab = {"seed": "Seed Kernel (co-activation eligibility)", "seed+explore": "Seed Kernel + ε-explore, eligibility = what was used",
       "centred": "centred kernel (sampled walks, z = N − Nπ)"}
col = {"seed": S[7], "seed+explore": S[3], "centred": S[6]}
for k, v in d["E3"].items():
    axs[0].plot(v["hitH"], color=col[k], label=lab[k]); axs[1].plot(v["shareE"], color=col[k], label=lab[k])
axs[0].axhline(0.25, color=GRAY, lw=1, ls=":"); axs[0].text(10, 0.27, "chance (1 of 4)", color=INK2, fontsize=8)
axs[0].set_title("E3a · hard context: does it find the causal item?", loc="left")
axs[0].set_xlabel("hard-context episodes"); axs[0].set_ylabel("share retrieving the causal item (100-ep window)")
axs[1].axhline(0.6 / 1.1, color=GRAY, lw=1, ls=":"); axs[1].text(30, 0.56, "initial share", color=INK2, fontsize=8)
axs[1].set_title("E3b · easy context: share given to the popular item", loc="left")
axs[1].set_xlabel("episodes"); axs[1].set_ylabel("P(easy → popular item)"); axs[1].set_ylim(0, 1)
axs[0].legend(fontsize=8, loc="center right")
fig.savefig(F + "E3_credit_assignment.png"); plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(11, 4))
t = np.arange(len(d["E4"]["seed"]["sat_or_spread"])) * 100
axs[0].plot(t, d["E4"]["seed"]["sat_or_spread"], color=S[7])
axs[0].set_title("E4a · Seed Kernel, coin-flip reward:\nedges absorbed at w = 0", loc="left")
axs[0].set_xlabel("step"); axs[0].set_ylabel("share of edges at exactly 0"); axs[0].set_ylim(0, 1)
for i, k in enumerate(["centred λ=0", "centred λ=0.002"]):
    axs[1].plot(t, d["E4"][k]["sat_or_spread"], color=[S[6], S[2]][i],
                label=f'{k}  (replica divergence TV = {d["E4"][k]["replica_TV"]:.2f})')
axs[1].set_title("E4b · centred kernel, same noise:\nspread of edge logits θ", loc="left")
axs[1].set_xlabel("step"); axs[1].set_ylabel("sd of edge logits θ"); axs[1].legend(fontsize=8)
fig.savefig(F + "E4_noise_drift.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6.4, 4.2))
for i, (lam, row) in enumerate(d["E5"].items()):
    acc = np.mean([v[0] for v in row.values()]); rec = np.mean([v[1] for v in row.values()])
    ax.scatter(rec, acc, s=70, color=S[i], zorder=3)
    cens = rec >= 1500
    if cens: ax.annotate("", (3500, acc), (rec, acc), arrowprops=dict(arrowstyle="->", color=S[i], lw=1.5))
    ax.annotate(f"λ = {lam}" + ("\nnot recovered within 1500 (censored)" if cens else ""), (rec, acc),
                xytext=(8, -14 if lam == "0.0005" else (-22 if cens else -3)), textcoords="offset points", fontsize=9, color=INK2)
ax.set_xscale("log"); ax.set_xlabel("episodes to recover after the world changes (median)")
ax.set_ylabel("accuracy before the change"); ax.set_xlim(20, 6000); ax.set_ylim(0.5, 1.03)
ax.set_title("E5 · decay toward the prior buys adaptability with accuracy", loc="left")
fig.savefig(F + "E5_plasticity_stability.png"); plt.close(fig)
print("ok")
