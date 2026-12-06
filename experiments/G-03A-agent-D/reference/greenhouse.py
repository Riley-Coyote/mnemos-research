"""Greenhouse: reference generator, simulator and scorer for G-03A / E-001.

author: Claude Code (Agent D, track G-03A)
model: claude-opus-5-5
harness: Claude Code (cloud)
date: 2026-12-06
blind: no (see ../README.md, "What I was told and what I read")

This is a REFERENCE, not the harness. It exists so that the specification in
../SPEC.md is executable and its claims about the environment can be checked.
The engineering agent rebuilds it to the spec (../CODEX-BRIEF.md) and must
reproduce the golden checksums printed by `python greenhouse.py --selftest`.

Standard library only. Deterministic: every random draw comes from a
`random.Random` seeded from a string, never from global state or time.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import random
import sys
from collections import deque
from dataclasses import dataclass, field, asdict

GENERATOR_VERSION = "greenhouse-ref-0.1"

# ---------------------------------------------------------------- names

CONSONANTS = "bdfgklmnprstvz"
VOWELS = "aeiou"
# A production generator rejects against a full English wordlist and a list
# of common model-vocabulary names (SPEC.md §2.6). This short list is only
# what the reference can carry without a dependency.
BLOCKLIST = {
    "banana", "potato", "tomato", "salami", "kimono", "sofa", "data", "beta",
    "delta", "gamma", "kappa", "zeta", "meta", "soda", "tuna", "pasta",
    "lava", "nova", "vega", "luna", "terra", "mono", "tempo", "solo",
    "radio", "piano", "memo", "kilo", "limo", "lotus", "basis", "bonus",
    "minus", "focus", "torus", "virus", "sinus", "fetus", "rotor", "motor",
    "manor", "tenor", "sonar", "lunar", "solar", "polar", "radar", "nadir",
}


def rng_for(*parts) -> random.Random:
    """A Random seeded by a stable hash of its labels (SPEC.md §6.1)."""
    h = hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()
    return random.Random(int(h[:16], 16))


def make_names(rng: random.Random, n: int, syllables: tuple[int, int], taken: set[str]) -> list[str]:
    out = []
    while len(out) < n:
        k = rng.randint(*syllables)
        w = "".join(rng.choice(CONSONANTS) + rng.choice(VOWELS) for _ in range(k))
        if rng.random() < 0.3:
            w += rng.choice("lmnrs")
        # a final "e" makes many English words (same, raze, dime); forbid it
        if w in taken or w in BLOCKLIST or len(w) < 4 or w.endswith("e"):
            continue
        taken.add(w)
        out.append(w)
    return out


# ---------------------------------------------------------------- world


@dataclass
class World:
    """A Greenhouse world: the schema (indices) plus its surface (names)."""

    seed: str
    kinds: list[int]                    # kind index of each entity
    n_states: list[int]                 # states per kind
    perms: list[list[list[int]]]        # perms[op][kind][state] -> state
    gate: list[tuple[int, int] | None]  # gate[e] = (parent, required state) or None
    couple: list[int | None]            # couple[e] = child entity or None
    names: dict = field(default_factory=dict)

    @property
    def n_entities(self) -> int:
        return len(self.kinds)

    @property
    def n_ops(self) -> int:
        return len(self.perms)

    def schema(self) -> dict:
        d = asdict(self)
        d.pop("names")
        d.pop("seed")
        return d

    def schema_hash(self) -> str:
        return hashlib.sha256(json.dumps(self.schema(), sort_keys=True).encode()).hexdigest()[:16]


def generate_world(seed: str, n_entities=8, n_kinds=2, n_ops=4, states=(3, 4),
                   p_identity=0.25, p_gate=0.35, p_couple=0.3) -> World:
    r = rng_for("world", seed)
    n_states = [r.randint(*states) for _ in range(n_kinds)]
    kinds = [i % n_kinds for i in range(n_entities)]
    r.shuffle(kinds)
    perms = []
    for o in range(n_ops):
        row = []
        for k in range(n_kinds):
            p = list(range(n_states[k]))
            if r.random() >= p_identity:
                while p == list(range(n_states[k])):
                    r.shuffle(p)
            row.append(p)
        if all(row[k] == list(range(n_states[k])) for k in range(n_kinds)):
            k = r.randrange(n_kinds)
            p = list(range(n_states[k]))
            while p == list(range(n_states[k])):
                r.shuffle(p)
            row[k] = p
        perms.append(row)
    order = list(range(n_entities))
    r.shuffle(order)  # gates point from earlier to later in this order: a DAG
    gate: list = [None] * n_entities
    for i, e in enumerate(order):
        if i > 0 and r.random() < p_gate:
            g = order[r.randrange(i)]
            gate[e] = (g, r.randrange(n_states[kinds[g]]))
    couple: list = [None] * n_entities
    for e in range(n_entities):
        if r.random() < p_couple:
            c = r.randrange(n_entities - 1)
            couple[e] = c if c < e else c + 1
    w = World(seed, kinds, n_states, perms, gate, couple)
    w.names = surface(rng_for("surface", seed), w)
    return w


def all_names(w: World) -> set[str]:
    n = w.names
    return set(n["entities"] + n["kinds"] + n["ops"] + sum(n["states"], []))


def surface(r: random.Random, w: World, exclude: set[str] | None = None) -> dict:
    taken: set[str] = set(exclude or ())
    return {
        "entities": make_names(r, w.n_entities, (2, 3), taken),
        "kinds": make_names(r, len(w.n_states), (2, 2), taken),
        "states": [make_names(r, m, (2, 2), taken) for m in w.n_states],
        "ops": make_names(r, w.n_ops, (2, 2), taken),
    }


def isomorph(w: World, seed: str) -> tuple[World, dict]:
    """Same schema up to relabelling, new surface. Returns (world, mapping old->new)."""
    r = rng_for("isomorph", w.seed, seed)
    E, K, O = w.n_entities, len(w.n_states), w.n_ops
    se = list(range(E)); r.shuffle(se)          # old entity -> new
    sk = list(range(K)); r.shuffle(sk)          # old kind -> new
    so = list(range(O)); r.shuffle(so)          # old op -> new
    ss = []                                     # per old kind: old state -> new
    for k in range(K):
        t = list(range(w.n_states[k])); r.shuffle(t); ss.append(t)
    n_states = [0] * K
    for k in range(K):
        n_states[sk[k]] = w.n_states[k]
    kinds = [0] * E
    for e in range(E):
        kinds[se[e]] = sk[w.kinds[e]]
    perms = [[None] * K for _ in range(O)]
    for o in range(O):
        for k in range(K):
            p = [0] * w.n_states[k]
            for s in range(w.n_states[k]):
                p[ss[k][s]] = ss[k][w.perms[o][k][s]]   # conjugate: t∘π∘t⁻¹
            perms[so[o]][sk[k]] = p
    gate: list = [None] * E
    for e in range(E):
        if w.gate[e] is not None:
            g, req = w.gate[e]
            gate[se[e]] = (se[g], ss[w.kinds[g]][req])
    couple: list = [None] * E
    for e in range(E):
        if w.couple[e] is not None:
            couple[se[e]] = se[w.couple[e]]
    v = World(f"{w.seed}~{seed}", kinds, n_states, perms, gate, couple)
    # the new surface may share no name with the source (SPEC §2.5)
    v.names = surface(rng_for("surface", v.seed), v, exclude=all_names(w))
    return v, {"entity": se, "kind": sk, "op": so, "state": ss}


# ---------------------------------------------------------------- dynamics

BLOCKED, CHANGED, NO_EFFECT = "blocked", "changed", "no_effect"


def step(w: World, state: tuple, op: int, e: int) -> tuple[tuple, str]:
    g = w.gate[e]
    if g is not None and state[g[0]] != g[1]:
        return state, BLOCKED
    new = list(state)
    new[e] = w.perms[op][w.kinds[e]][state[e]]
    c = w.couple[e]
    if c is not None:  # depth-1 propagation, ignores gates (SPEC.md §2.3)
        new[c] = w.perms[op][w.kinds[c]][state[c]]
    new_t = tuple(new)
    return new_t, (CHANGED if new_t != state else NO_EFFECT)


def run(w: World, state: tuple, actions) -> tuple[tuple, list[str]]:
    outs = []
    for op, e in actions:
        state, out = step(w, state, op, e)
        outs.append(out)
    return state, outs


def atoms_of_step(w: World, state: tuple, op: int, e: int) -> set[tuple]:
    """The rule atoms an agent must know to predict this step (SPEC.md §3.4)."""
    g = w.gate[e]
    if g is not None and state[g[0]] != g[1]:
        return {("gate", g[0], e)}
    a = {("inst", op, e, state[e]), ("kind", op, w.kinds[e], state[e])}
    if g is not None:
        a.add(("gate", g[0], e))
    c = w.couple[e]
    if c is not None:
        a |= {("couple", e, c), ("kind", op, w.kinds[c], state[c])}
    return a


def random_state(w: World, r: random.Random) -> tuple:
    return tuple(r.randrange(w.n_states[k]) for k in w.kinds)


# ---------------------------------------------------------------- experience


def withheld_pairs(w: World, frac=0.2) -> set[tuple[int, int]]:
    """(op, entity) pairs never acted on directly during acquisition, chosen only
    where another entity of the same kind remains exercised (enables FAR items)."""
    r = rng_for("withhold", w.seed)
    pairs = [(o, e) for o in range(w.n_ops) for e in range(w.n_entities)]
    r.shuffle(pairs)
    held: set = set()
    target = int(frac * len(pairs))
    for o, e in pairs:
        if len(held) >= target:
            break
        same = [x for x in range(w.n_entities) if w.kinds[x] == w.kinds[e] and x != e and (o, x) not in held]
        if same:
            held.add((o, e))
    return held


def acquisition(w: World, n_episodes=20, ep_len=6, order_seed="0") -> list[dict]:
    r = rng_for("acq", w.seed)
    held = withheld_pairs(w)
    allowed = [(o, e) for o in range(w.n_ops) for e in range(w.n_entities) if (o, e) not in held]
    eps = []
    for i in range(n_episodes):
        s0 = random_state(w, r)
        s, steps = s0, []
        for _ in range(ep_len):
            op, e = r.choice(allowed)
            s2, out = step(w, s, op, e)
            steps.append({"op": op, "entity": e, "outcome": out, "after": list(s2)})
            s = s2
        eps.append({"episode": i, "start": list(s0), "steps": steps})
    rord = rng_for("acq-order", w.seed, order_seed)
    rord.shuffle(eps)  # order is a counterbalanced factor (SPEC.md §4.5)
    return eps


def observed_atoms(w: World, eps: list[dict]) -> set[tuple]:
    seen: set = set()
    for ep in eps:
        s = tuple(ep["start"])
        for st in ep["steps"]:
            seen |= atoms_of_step(w, s, st["op"], st["entity"])
            s = tuple(st["after"])
    return seen


# ---------------------------------------------------------------- tasks


def classify(needed: set, seen: set) -> str:
    """REP is assigned by construction; this decides NEAR / FAR / UNSUPPORTED."""
    missing = needed - seen
    if not missing:
        return "near"
    inferable = all(
        a[0] == "inst" and any(b[0] == "kind" and b[1] == a[1] and b[3] == a[3] and b in seen for b in needed)
        for a in missing
    )
    return "far" if inferable else "unsupported"


def predict_items(w: World, eps: list[dict], n_per_split=40, max_len=3) -> list[dict]:
    seen = observed_atoms(w, eps)
    r = rng_for("predict", w.seed)
    items, buckets = [], {"rep": 0, "near": 0, "far": 0, "unsupported": 0}
    keys: set = set()  # items are unique per world (SPEC §3.3)
    # REP: verbatim segments of acquisition
    # Every item must change something: otherwise "nothing happens" solves it
    # without any knowledge of the rules (SPEC.md §3.3).
    while buckets["rep"] < n_per_split:
        ep = r.choice(eps)
        L = r.randint(1, max_len)
        i = r.randrange(len(ep["steps"]) - L + 1)
        s0 = tuple(ep["start"]) if i == 0 else tuple(ep["steps"][i - 1]["after"])
        acts = [(st["op"], st["entity"]) for st in ep["steps"][i:i + L]]
        key = (s0, tuple(acts))
        if run(w, s0, acts)[0] == s0 or key in keys:
            continue
        keys.add(key)
        items.append(_predict(w, s0, acts, "rep"))
        buckets["rep"] += 1
    tries = 0
    while min(buckets["near"], buckets["far"]) < n_per_split and tries < 200000:
        tries += 1
        s0 = random_state(w, r)
        acts = [(r.randrange(w.n_ops), r.randrange(w.n_entities)) for _ in range(r.randint(1, max_len))]
        needed, s = set(), s0
        for op, e in acts:
            needed |= atoms_of_step(w, s, op, e)
            s, _ = step(w, s, op, e)
        split = classify(needed, seen)
        key = (s0, tuple(acts))
        if buckets[split] >= n_per_split or s == s0 or key in keys:
            continue
        keys.add(key)
        buckets[split] += 1
        items.append(_predict(w, s0, acts, split))
    return items


def _predict(w, s0, acts, split):
    final, outs = run(w, s0, acts)
    return {"type": "predict", "split": split, "start": list(s0),
            "actions": [list(a) for a in acts], "answer": list(final), "outcomes": outs}


def bfs_plan(w: World, s0: tuple, goal: dict, max_len=5):
    """Shortest action sequence reaching goal {entity: state}; None if > max_len."""
    if all(s0[e] == v for e, v in goal.items()):
        return []
    q, prev = deque([s0]), {s0: None}
    while q:
        s = q.popleft()
        depth = 0
        t = s
        while prev[t] is not None:
            depth += 1
            t = prev[t][0]
        if depth >= max_len:
            continue
        for op in range(w.n_ops):
            for e in range(w.n_entities):
                s2, out = step(w, s, op, e)
                if s2 in prev:
                    continue
                prev[s2] = (s, (op, e))
                if all(s2[x] == v for x, v in goal.items()):
                    path, t = [], s2
                    while prev[t] is not None:
                        path.append(prev[t][1]); t = prev[t][0]
                    return path[::-1]
                q.append(s2)
    return None


def plan_items(w: World, n=20, lengths=(2, 4)) -> list[dict]:
    r = rng_for("plan", w.seed)
    items, keys = [], set()
    while len(items) < n:
        s0 = random_state(w, r)
        ents = r.sample(range(w.n_entities), r.randint(1, 2))
        goal = {e: r.randrange(w.n_states[w.kinds[e]]) for e in ents}
        key = (s0, tuple(sorted(goal.items())))
        if key in keys:
            continue
        keys.add(key)
        p = bfs_plan(w, s0, goal, max_len=lengths[1])
        if p is None or len(p) < lengths[0]:
            continue
        items.append({"type": "plan", "split": "plan", "start": list(s0),
                      "goal": {str(k): v for k, v in goal.items()}, "optimal_len": len(p)})
    return items


# ---------------------------------------------------------------- scoring


def score_predict(item: dict, response: list | None) -> dict:
    ok = response is not None and len(response) == len(item["answer"])
    exact = ok and list(response) == item["answer"]
    per = sum(a == b for a, b in zip(response or [], item["answer"])) / len(item["answer"]) if ok else 0.0
    return {"exact": int(exact), "per_entity": per, "valid": int(ok)}


def score_plan(w: World, item: dict, response: list | None, max_len=8) -> dict:
    if response is None or len(response) > max_len or any(
            not (0 <= op < w.n_ops and 0 <= e < w.n_entities) for op, e in response):
        return {"success": 0, "efficiency": 0.0, "valid": 0}
    final, _ = run(w, tuple(item["start"]), [tuple(a) for a in response])
    ok = all(final[int(e)] == v for e, v in item["goal"].items())
    eff = (item["optimal_len"] / max(len(response), 1)) if ok else 0.0
    return {"success": int(ok), "efficiency": eff, "valid": 1}


# ---------------------------------------------------------------- symbolic reference learners


class TabularLearner:
    """S-TAB (SPEC.md §5.3): a non-LLM learner that sees exactly the acquisition
    stream. `use_kind=False` memorizes instances; `True` also applies the
    principle that an operator acts the same on every entity of a kind."""

    def __init__(self, w: World, eps: list[dict], use_kind: bool):
        self.w, self.use_kind = w, use_kind
        self.inst, self.kind, self.child = {}, {}, {}
        events = {e: [] for e in range(w.n_entities)}
        for ep in eps:
            s = tuple(ep["start"])
            for st in ep["steps"]:
                op, e, after = st["op"], st["entity"], tuple(st["after"])
                events[e].append((s, st["outcome"] != BLOCKED))
                if st["outcome"] != BLOCKED:
                    self.inst[(op, e, s[e])] = after[e]
                    self.kind[(op, w.kinds[e], s[e])] = after[e]
                    for c in range(w.n_entities):
                        if c != e and after[c] != s[c]:
                            self.child[e] = c
                            self.kind[(op, w.kinds[c], s[c])] = after[c]
                s = after
        self.gate = {}
        for e, evs in events.items():
            if all(ok for _, ok in evs):
                continue
            for g in range(w.n_entities):
                if g == e:
                    continue
                for req in range(w.n_states[w.kinds[g]]):
                    if all((s[g] == req) == ok for s, ok in evs):
                        self.gate[e] = (g, req)
                        break
                if e in self.gate:
                    break

    def _apply(self, op, x, sx):
        if (op, x, sx) in self.inst:
            return self.inst[(op, x, sx)]
        if self.use_kind:
            return self.kind.get((op, self.w.kinds[x], sx), sx)
        return sx

    def predict(self, start, actions):
        s = list(start)
        for op, e in actions:
            g = self.gate.get(e)
            if g is not None and s[g[0]] != g[1]:
                continue
            old = list(s)
            s[e] = self._apply(op, e, old[e])
            c = self.child.get(e)
            if c is not None:
                s[c] = self._apply(op, c, old[c]) if (op, c, old[c]) in self.inst or self.use_kind else \
                    self.kind.get((op, self.w.kinds[c], old[c]), old[c])
        return s


# ---------------------------------------------------------------- rendering


def render_state(w: World, s) -> str:
    n = w.names
    return ", ".join(f"{n['entities'][e]}={n['states'][w.kinds[e]][s[e]]}" for e in range(w.n_entities))


def render_episode(w: World, ep: dict) -> str:
    """Raw-history text of one acquisition episode (SPEC.md §4.3)."""
    n = w.names
    lines = [f"start: {render_state(w, ep['start'])}"]
    for st in ep["steps"]:
        lines.append(f"{n['ops'][st['op']]} {n['entities'][st['entity']]} -> {st['outcome']}; "
                     f"now {render_state(w, st['after'])}")
    return "\n".join(lines)


def render_predict(w: World, item: dict) -> str:
    n = w.names
    acts = "; ".join(f"{n['ops'][o]} {n['entities'][e]}" for o, e in item["actions"])
    kinds = ", ".join(f"{n['entities'][e]} ({n['kinds'][w.kinds[e]]})" for e in range(w.n_entities))
    return (f"Objects and their kinds: {kinds}.\n"
            f"Start: {render_state(w, item['start'])}.\n"
            f"Actions, in order: {acts}.\n"
            "Give the state of every object after the last action.")


# ---------------------------------------------------------------- self-test


def build(seed: str) -> dict:
    w = generate_world(seed)
    eps = acquisition(w)
    return {"world": w, "eps": eps, "predict": predict_items(w, eps), "plan": plan_items(w)}


def digest(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=list).encode()).hexdigest()[:16]


def selftest(n_worlds=12) -> int:
    fails = 0
    # 1. determinism: two independent builds agree byte for byte
    a, b = build("dev-0"), build("dev-0")
    same = digest([a["world"].schema(), a["world"].names, a["eps"], a["predict"], a["plan"]]) == \
        digest([b["world"].schema(), b["world"].names, b["eps"], b["predict"], b["plan"]])
    print(f"determinism              {'ok' if same else 'FAIL'}")
    fails += not same
    # 2. isomorphs behave identically under the mapping, and share no names
    r = random.Random(7)
    iso_ok, name_overlap = True, 0
    for i in range(n_worlds):
        w = generate_world(f"dev-{i}")
        v, m = isomorph(w, "x1")
        name_overlap += len(all_names(w) & all_names(v))
        for _ in range(200):
            s = random_state(w, r)
            acts = [(r.randrange(w.n_ops), r.randrange(w.n_entities)) for _ in range(4)]
            f1, o1 = run(w, s, acts)
            sv = [0] * w.n_entities
            for e in range(w.n_entities):
                sv[m["entity"][e]] = m["state"][w.kinds[e]][s[e]]
            f2, o2 = run(v, tuple(sv), [(m["op"][op], m["entity"][e]) for op, e in acts])
            mapped = [0] * w.n_entities
            for e in range(w.n_entities):
                mapped[m["entity"][e]] = m["state"][w.kinds[e]][f1[e]]
            iso_ok &= (tuple(mapped) == f2 and o1 == o2)
    print(f"isomorph equivalence     {'ok' if iso_ok else 'FAIL'}")
    fails += not iso_ok
    for i in range(n_worlds, 200):  # names: check many more worlds than dynamics
        w = generate_world(f"dev-{i}")
        name_overlap += len(all_names(w) & all_names(isomorph(w, "x1")[0]))
    print(f"isomorph shares no names {'ok' if name_overlap == 0 else 'FAIL'}   (200 worlds, collisions: {name_overlap})")
    fails += name_overlap != 0
    dups = 0
    for i in range(n_worlds):
        d = build(f"dev-{i}")
        ks = [json.dumps(it, sort_keys=True) for it in d["predict"] + d["plan"]]
        dups += len(ks) - len(set(ks))
    print(f"items unique per world   {'ok' if dups == 0 else 'FAIL'}   (duplicates: {dups})")
    fails += dups != 0
    # 3. the splits mean what they claim: S-TAB learners on each split
    rows = {}
    for i in range(n_worlds):
        d = build(f"dev-{i}")
        w, eps = d["world"], d["eps"]
        L0, L1 = TabularLearner(w, eps, False), TabularLearner(w, eps, True)
        for it in d["predict"]:
            for name, L in (("instance", L0), ("kind", L1), ("identity", None)):
                guess = list(it["start"]) if L is None else L.predict(it["start"], it["actions"])
                rows.setdefault((it["split"], name), []).append(score_predict(it, guess)["exact"])
        for it in d["plan"]:
            rows.setdefault(("plan", "opt_len"), []).append(it["optimal_len"])
    print(f"\nexact-match accuracy on Predict items, {n_worlds} dev worlds")
    print(f"{'split':<12}{'n':>6}{'identity':>10}{'S-TAB-inst':>12}{'S-TAB-kind':>12}")
    for split in ("rep", "near", "far", "unsupported"):
        n = len(rows.get((split, "kind"), []))
        if not n:
            print(f"{split:<12}{0:>6}")
            continue
        f = lambda k: sum(rows[(split, k)]) / n
        print(f"{split:<12}{n:>6}{f('identity'):>10.2f}{f('instance'):>12.2f}{f('kind'):>12.2f}")
    ol = rows[("plan", "opt_len")]
    print(f"plan items: n={len(ol)}, mean optimal length {sum(ol)/len(ol):.2f}")
    golden = digest([a["world"].schema(), a["world"].names, a["eps"], a["predict"], a["plan"]])
    print(f"\ngolden digest dev-0      {golden}   ({GENERATOR_VERSION})")
    return fails


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--example" in sys.argv:
        d = build(sys.argv[-1] if len(sys.argv) > 2 else "dev-0")
        w = d["world"]
        print(render_episode(w, d["eps"][0]))
        print()
        print(render_predict(w, next(i for i in d["predict"] if i["split"] == "far")))
        print()
        print(json.dumps({"generator": GENERATOR_VERSION, "seed": w.seed, "schema_hash": w.schema_hash(),
                          "schema": w.schema(), "surface": w.names,
                          "acquisition_first_episode": d["eps"][0],
                          "predict_examples": [next(i for i in d["predict"] if i["split"] == s)
                                               for s in ("rep", "near", "far")],
                          "plan_example": d["plan"][0]}))
