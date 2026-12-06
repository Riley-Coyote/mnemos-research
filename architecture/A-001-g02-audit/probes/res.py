# author: Claude Code | model: claude-opus-5-5 | harness: Claude Code (cloud) | date: 2026-12-06 | blind: no
# A-001 (G-02) probe, for mnemos-mcp@c54faa8. Run only against a throwaway HOME (see run_all.sh); never a real ~/.mnemos.
"""Probe 3: do learned links change what a one-memory cue brings back?
Uses the runtime's own store (rt.db_path) and restores it afterwards."""
import re, shutil, sqlite3
from mnemos.simple_runtime import MnemosRuntime

def order(q):
    out = MnemosRuntime(agent_id="probe")._recall_own(q, reinforce=False)
    return re.findall(r"\[([^\]]*)\][^\n]*\n\s*id=engram_\w*?(\w{6}) ", out)

db = str(MnemosRuntime(agent_id="probe").db_path)
shutil.copy(db, db + ".bak")
try:
    q = "which days divisible by seven"
    print("with learned edges:", order(q))
    c = sqlite3.connect(db)
    assert c.execute("select count(*) from connections").fetchone()[0] > 0, "no links: run read.py first"
    c.execute("update connections set strength=1.0"); c.commit()
    print("uniform weights:", order(q))
    c.execute("delete from connections"); c.commit(); c.close()
    print("no edges:", order(q))
finally:
    shutil.copy(db + ".bak", db)
