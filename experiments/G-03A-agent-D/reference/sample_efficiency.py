"""S-TAB-kind accuracy by amount of acquisition (SPEC.md §3.4). Ad hoc check.

author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see ../README.md)
"""
import greenhouse as g

for n in (5, 10, 20, 40):
    acc = {}
    for i in range(12):
        w = g.generate_world(f"dev-{i}")
        eps = g.acquisition(w, n_episodes=n)
        L = g.TabularLearner(w, eps, True)
        for it in g.predict_items(w, eps, n_per_split=30):
            acc.setdefault(it["split"], []).append(
                g.score_predict(it, L.predict(it["start"], it["actions"]))["exact"])
    print(n, {k: (len(v), round(sum(v) / len(v), 2)) for k, v in sorted(acc.items())})
