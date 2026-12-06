"""Draws assets/e001-pipeline.svg and assets/e001-ablations.svg.

author: Claude Code (Agent D, G-03A) · model: claude-opus-5-5 · date: 2026-12-06
Palette and type follow the repository banner (assets/garden-banner.svg).
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
BG0, BG1 = "#0b1210", "#101a16"
GREEN, GOLD, CREAM, TEXT, MUTED, RULE = "#8fcf9b", "#d9b56a", "#f1e4bf", "#eef3ee", "#b9c7bf", "#2c3b34"
PANEL = "#13201b"
SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,monospace"
SANS = "-apple-system,'Helvetica Neue',Helvetica,Arial,sans-serif"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def head(w, h, label):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">',
            '<defs>',
            f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG0}"/><stop offset="1" stop-color="{BG1}"/></linearGradient>',
            f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9" fill="none" stroke="{MUTED}" stroke-width="1.4"/></marker>',
            f'<marker id="arrg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9" fill="none" stroke="{GOLD}" stroke-width="1.4"/></marker>',
            '</defs>',
            f'<rect width="{w}" height="{h}" fill="url(#bg)"/>']


def text(x, y, s, size=13, fill=TEXT, family=SANS, anchor="start", weight="normal", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}"{st}>{esc(s)}</text>')


def box(x, y, w, h, title, lines, accent=GREEN, num=None):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{PANEL}" stroke="{accent}" stroke-opacity="0.55"/>']
    if num is not None:
        out.append(text(x + 14, y + 22, num, 11, accent, MONO))
    out.append(text(x + 14, y + (44 if num else 28), title, 17, TEXT, SERIF))
    for i, l in enumerate(lines):
        out.append(text(x + 14, y + (66 if num else 50) + 18 * i, l, 12, MUTED))
    return out


def arrow(x1, y1, x2, y2, gold=False, curve=None):
    m = "arrg" if gold else "arr"
    c = GOLD if gold else MUTED
    if curve is None:
        return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c}" stroke-width="1.3" fill="none" marker-end="url(#{m})"/>'
    cx, cy = curve
    return f'<path d="M{x1},{y1} Q{cx},{cy} {x2},{y2}" stroke="{c}" stroke-width="1.3" fill="none" marker-end="url(#{m})"/>'


def chips(x, y, items, accent, per_row=7, w=62, gap=8):
    out = []
    for i, (cid, lab) in enumerate(items):
        cx = x + (i % per_row) * (w + gap)
        cy = y + (i // per_row) * 46
        strong = cid in ("C4", "B2")
        out.append(f'<rect x="{cx}" y="{cy}" width="{w}" height="38" rx="6" fill="{accent if strong else BG0}" '
                   f'fill-opacity="{0.22 if strong else 1}" stroke="{accent}" stroke-opacity="{0.9 if strong else 0.35}"/>')
        out.append(text(cx + w / 2, cy + 16, cid, 12, CREAM if strong else TEXT, MONO, "middle", "bold" if strong else "normal"))
        out.append(text(cx + w / 2, cy + 30, lab, 9.5, MUTED, SANS, "middle"))
    return out


def pipeline():
    W, H = 1280, 720
    s = head(W, H, "E-001 pipeline: one snapshot per world, read many ways")
    s.append(text(48, 58, "E-001 · one snapshot, many readings", 28, CREAM, SERIF))
    s.append(text(48, 84, "Memory is built once per world and frozen. Conditions differ only in how the same records reach a frozen evaluator.", 13.5, MUTED))
    y, h, w = 118, 150, 216
    xs = [48, 290, 532, 774, 1016]
    s += box(xs[0], y, w, h, "Seed", ["one string fixes the world,", "its surface, streams, items", "and every ablation"], num="01")
    s += box(xs[1], y, w, h, "World", ["8 made-up objects, 2 kinds", "4 operators: permutations", "hidden gates and couplings"], num="02")
    s += box(xs[2], y, w, h, "Experience", ["20 episodes × 6 steps", "+ 20 practice items with", "feedback · 2 orders per world"], num="03")
    s += box(xs[3], y, w, h, "Build", ["frozen builder model writes", "records in its own words;", "the memory forms its links"], num="04")
    s += box(xs[4], y, w, h, "Snapshot S", ["records R + graph G", "(weights, labels, provenance)", "checksummed, then frozen"], accent=GOLD, num="05")
    for i in range(4):
        s.append(arrow(xs[i] + w + 4, y + h / 2, xs[i + 1] - 6, y + h / 2))
    # held-out items lane
    s.append(f'<path d="M{xs[1] + w/2},{y + h + 4} L{xs[1] + w/2},{H - 150}" stroke="{RULE}" stroke-width="1.3" stroke-dasharray="4 4" fill="none"/>')
    s.append(text(xs[1] + w / 2 + 10, y + h + 40, "held-out items, never in experience", 12, MUTED, SANS, italic=True))
    s.append(text(xs[1] + w / 2 + 10, y + h + 58, "rep · near · far · plan · xfer · neg", 12, GREEN, MONO))
    # branches
    ay, ah = 340, 190
    ax, aw = 348, 452
    bx, bw = 820, 412
    s.append(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="12" fill="{PANEL}" stroke="{GREEN}" stroke-opacity="0.5"/>')
    s.append(text(ax + 16, ay + 30, "E-001A · retrieval-mediated", 17, TEXT, SERIF))
    s.append(text(ax + 16, ay + 50, "the graph decides which records enter; records only are shown", 12, MUTED))
    s += chips(ax + 16, ay + 66, [("C0", "none"), ("C1", "raw"), ("C2", "vector"), ("C3", "rulebook"), ("C4", "intact"),
                                  ("C5", "flat"), ("C6", "rewired"), ("C7", "weights="), ("C8a", "unlabeled"), ("C8b", "relabeled"),
                                  ("C9", "oracle sel."), ("C10", "true rules"), ("C11", "mismatch"), ("SC", "C0 × k")], GREEN, w=54, gap=7)
    s.append(f'<rect x="{bx}" y="{ay}" width="{bw}" height="{ah}" rx="12" fill="{PANEL}" stroke="{GOLD}" stroke-opacity="0.5"/>')
    s.append(text(bx + 16, ay + 30, "E-001B · direct structural", 17, TEXT, SERIF))
    s.append(text(bx + 16, ay + 50, "identical records, order, budget; only the links shown vary", 12, MUTED))
    s += chips(bx + 16, ay + 66, [("B0", "absent"), ("B1", "padded"), ("B2", "accurate"), ("B3", "shuffled"), ("B3g", "rewired"),
                                  ("B4", "weights="), ("B5", "unlabeled"), ("B6", "relabeled"), ("B7", "oracle")], GOLD, per_row=5, w=68, gap=8)
    sx = xs[4] + w / 2
    s.append(arrow(sx - 40, y + h + 4, ax + aw - 40, ay - 6, gold=True, curve=(sx - 120, ay - 40)))
    s.append(arrow(sx, y + h + 4, bx + bw / 2 + 60, ay - 6, gold=True))
    # bottom lane
    ey = 580
    s.append(f'<rect x="{48}" y="{ey}" width="{W - 96}" height="96" rx="12" fill="{BG0}" stroke="{RULE}"/>')
    steps = [("Evaluate", "frozen model · one call per item · memory budget B · no tools"),
             ("Score", "the simulator runs every answer and plan"),
             ("Analyse", "40 worlds are the units · 4 primary contrasts, Holm")]
    cols = [72, 478, 858]
    for i, (t, d) in enumerate(steps):
        x = cols[i]
        s.append(text(x, ey + 38, t, 17, CREAM, SERIF))
        s.append(text(x, ey + 62, d, 12, MUTED))
        if i < 2:
            s.append(arrow(cols[i + 1] - 40, ey + 48, cols[i + 1] - 12, ey + 48))
    s.append(arrow(ax + aw / 2, ay + ah + 4, ax + aw / 2, ey - 6))
    s.append(arrow(bx + bw / 2, ay + ah + 4, bx + bw / 2, ey - 6))
    s.append(arrow(xs[1] + w / 2, H - 150, xs[1] + w / 2, ey - 6))
    s.append("</svg>")
    (OUT / "e001-pipeline.svg").write_text("\n".join(s))


def ablations():
    W, H = 1280, 420
    s = head(W, H, "The graph ablations of E-001 drawn on one small graph")
    s.append(text(48, 56, "Same records, different structure", 26, CREAM, SERIF))
    s.append(text(48, 82, "Each panel is the same seven records. Only the links change. Line width is weight; colour is the relation's label.", 13.5, MUTED))
    r = random.Random(5)
    n = 7
    pos = [(math.cos(2 * math.pi * i / n - math.pi / 2), math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)]
    edges = [(0, 1, 0.9, 0), (0, 3, 0.4, 1), (1, 2, 0.7, 0), (2, 5, 0.3, 2), (3, 4, 0.8, 1), (4, 6, 0.5, 2), (5, 6, 0.6, 0), (1, 4, 0.35, 1)]
    labcol = [GREEN, GOLD, "#a9c5e8"]

    def rewire(es):
        es = [list(e) for e in es]
        for _ in range(60):
            a, b = r.sample(range(len(es)), 2)
            (u, v), (x, y) = es[a][:2], es[b][:2]
            if len({u, v, x, y}) < 4:
                continue
            pairs = {tuple(sorted(e[:2])) for e in es}
            if tuple(sorted((u, y))) in pairs or tuple(sorted((x, v))) in pairs:
                continue
            es[a][1], es[b][1] = y, v
        return [tuple(e) for e in es]

    mean = sum(e[2] for e in edges) / len(edges)
    labs = [e[3] for e in edges]
    r2 = random.Random(3)
    perm = labs[:]
    while perm == labs:
        r2.shuffle(perm)
    panels = [("C4 · B2", "intact", edges),
              ("C5", "flattened", []),
              ("C6 · B3g", "degree-preserving rewired", rewire(edges)),
              ("C7 · B4", "standardized weights", [(u, v, mean, l) for u, v, _, l in edges]),
              ("C8a · B5", "labels removed", [(u, v, w, -1) for u, v, w, _ in edges]),
              ("C8b · B6", "labels permuted", [(u, v, w, perm[i]) for i, (u, v, w, _) in enumerate(edges)])]
    pw = (W - 96) / len(panels)
    for i, (cid, name, es) in enumerate(panels):
        cx, cy, R = 48 + pw * i + pw / 2, 230, 70
        s.append(f'<rect x="{48 + pw * i + 6}" y="{110}" width="{pw - 12}" height="{H - 140}" rx="12" fill="{PANEL}" '
                 f'stroke="{GOLD if i == 0 else RULE}" stroke-opacity="{0.6 if i == 0 else 1}"/>')
        for u, v, w, l in es:
            (x1, y1), (x2, y2) = pos[u], pos[v]
            col = MUTED if l == -1 else labcol[l]
            s.append(f'<line x1="{cx + R * x1:.1f}" y1="{cy + R * y1:.1f}" x2="{cx + R * x2:.1f}" y2="{cy + R * y2:.1f}" '
                     f'stroke="{col}" stroke-width="{0.8 + 4.2 * w:.2f}" stroke-opacity="0.85" stroke-linecap="round"/>')
        for k, (x, y) in enumerate(pos):
            s.append(f'<circle cx="{cx + R * x:.1f}" cy="{cy + R * y:.1f}" r="9" fill="{BG0}" stroke="{CREAM}" stroke-width="1.4"/>')
            s.append(text(cx + R * x, cy + R * y + 3.5, f"n{k}", 8.5, CREAM, MONO, "middle"))
        s.append(text(cx, 340, cid, 12, GOLD if i == 0 else GREEN, MONO, "middle"))
        s.append(text(cx, 362, name, 14, TEXT, SERIF, "middle"))
    s.append("</svg>")
    (OUT / "e001-ablations.svg").write_text("\n".join(s))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    pipeline()
    ablations()
    print("wrote", OUT / "e001-pipeline.svg", OUT / "e001-ablations.svg")
