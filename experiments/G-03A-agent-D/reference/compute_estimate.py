"""Token and call estimate for E-001 (COMPUTE.md). Edit the parameters, rerun.

author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see ../README.md)
All per-call token sizes are assumptions to be replaced by pilot measurements.
"""

WORLDS = 40            # test worlds (ANALYSIS-PLAN.md §4 power)
ORDERS = 2             # acquisition orderings per world (counterbalanced)
REPLICATE_FRAC = 0.2   # share of eval calls repeated once for sampling noise

# eval items per world, by split
ITEMS = {"rep": 20, "near": 40, "far": 40, "plan": 20, "xfer": 20, "neg": 20}

# per-call sizes, tokens (assumptions)
SYS, TASK, MEM, EPISODES_IN_PROMPT, OUT = 350, 150, 1500, 600, 250

E001A = {  # condition: (uses memory block, runs on xfer/neg splits)
    "C0 no memory": (False, True), "C1 raw history": (True, False),
    "C2 vector": (True, True), "C3 procedural NL": (True, False),
    "C4 intact graph": (True, True), "C5 flattened": (True, True),
    "C6 rewired": (True, True), "C7 standardized weights": (True, False),
    "C8a relations unlabeled": (True, False), "C8b relations permuted": (True, False),
    "C9 oracle retrieval": (True, True), "C10 rule-text oracle": (True, False),
    "C11 mismatched memory": (True, True),
}
SC_SAMPLES = 5  # C0-SC: self-consistency samples at matched compute
E001B = ["B0 absent", "B1 absent, padded", "B2 accurate", "B3 shuffled targets",
         "B3g rewired graph", "B4 standardized", "B5 unlabeled", "B6 permuted labels",
         "B7 oracle relations"]
E001B_SPLITS = ("near", "far", "plan")

BUILD_CALLS = {"record": (20, 1800, 400), "practice": (20, 2300, 250),
               "feedback": (20, 1000, 200), "procedural": (1, 10000, 800)}


def main():
    rows = []
    in_split = ("rep", "near", "far", "plan")
    for c, (mem, xfer) in E001A.items():
        n = sum(ITEMS[s] for s in in_split) + (ITEMS["xfer"] + ITEMS["neg"] if xfer else 0)
        n_x = ITEMS["xfer"] + ITEMS["neg"] if xfer else 0
        calls = WORLDS * ORDERS * n * (1 + REPLICATE_FRAC)
        tin = calls * (SYS + TASK + (MEM if mem else 0)) + WORLDS * ORDERS * n_x * EPISODES_IN_PROMPT
        rows.append(("E-001A", c, calls, tin, calls * OUT))
    n = sum(ITEMS[s] for s in in_split)
    calls = WORLDS * ORDERS * n * SC_SAMPLES
    rows.append(("E-001A", "C0-SC self-consistency x5", calls, calls * (SYS + TASK), calls * OUT))
    for c in E001B:
        n = sum(ITEMS[s] for s in E001B_SPLITS)
        calls = WORLDS * ORDERS * n * (1 + REPLICATE_FRAC)
        mem = MEM + (0 if c.startswith("B0") else 200)
        rows.append(("E-001B", c, calls, calls * (SYS + TASK + mem), calls * OUT))
    for k, (n, i, o) in BUILD_CALLS.items():
        calls = WORLDS * ORDERS * n
        rows.append(("build", k, calls, calls * i, calls * o))

    tot = [0, 0, 0]
    print(f"{'part':<8}{'condition':<30}{'calls':>10}{'in Mtok':>10}{'out Mtok':>10}")
    for part, c, calls, tin, tout in rows:
        print(f"{part:<8}{c:<30}{calls:>10,.0f}{tin/1e6:>10.2f}{tout/1e6:>10.2f}")
        tot[0] += calls; tot[1] += tin; tot[2] += tout
    print(f"{'total':<38}{tot[0]:>10,.0f}{tot[1]/1e6:>10.1f}{tot[2]/1e6:>10.1f}")
    for label, pin, pout in (("illustrative small model  $1 / $5 per Mtok", 1, 5),
                             ("illustrative large model $5 / $25 per Mtok", 5, 25)):
        print(f"{label}: ${tot[1]/1e6*pin + tot[2]/1e6*pout:,.0f} per evaluator model")
    print("pilot (4 dev worlds, 1 order, C0 C2 C4 C5 C6 C9 C10, no replicates):",
          f"{4 * 1 * 120 * 7:,} calls")


if __name__ == "__main__":
    main()
