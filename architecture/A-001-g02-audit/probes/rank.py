# author: Claude Code | model: claude-opus-5-5 | harness: Claude Code (cloud) | date: 2026-12-06 | blind: no
# A-001 (G-02) probe, for mnemos-mcp@c54faa8. Run only against a throwaway HOME (see run_all.sh); never a real ~/.mnemos.
"""Probe 2: do a memory's strength, stability and accessibility change recall's order?
Edits the runtime's own store (rt.db_path) on a copy, and restores it afterwards."""
import re, shutil, sqlite3
from mnemos.simple_runtime import MnemosRuntime

def order(q):
    out = MnemosRuntime(agent_id="probe")._recall_own(q, reinforce=False)
    return re.findall(r"id=engram_\w*?(\w{6}) ", out)

def set_numbers(c, content_start, s, st, a):
    n = c.execute("update engrams set strength=?, stability=?, accessibility=? where content like ?",
                  (s, st, a, content_start + "%")).rowcount
    assert n == 1, f"expected one memory starting {content_start!r}, updated {n}"

db = str(MnemosRuntime(agent_id="probe").db_path)
shutil.copy(db, db + ".bak")
try:
    q = "Vell obligation suffix"
    before = order(q)
    c = sqlite3.connect(db)
    set_numbers(c, "Vell speakers place the obligation suffix", 0.01, 0.0, 0.06)   # pushed toward fading, still active
    set_numbers(c, "The Vell harbour council meets", 1.0, 1.0, 1.0)
    c.commit(); c.close()
    after = order(q)
    print("before:", before)
    print("after dual-trace swap:", after)
    print("order unchanged:", before == after)
finally:
    shutil.copy(db + ".bak", db)
