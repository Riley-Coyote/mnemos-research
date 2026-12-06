# author: Claude Code | model: claude-opus-5-5 | harness: Claude Code (cloud) | date: 2026-12-06 | blind: no
# A-001 (G-02) probe, for mnemos-mcp@c54faa8. Run only against a throwaway HOME (see run_all.sh); never a real ~/.mnemos.
import sqlite3, sys, os
from mnemos.simple_runtime import MnemosRuntime
rt = MnemosRuntime(agent_id="probe")
print(rt.recall(sys.argv[1])[:1500])
db = rt.db_path
c = sqlite3.connect(db); c.row_factory=sqlite3.Row
print("engrams:", [(r['id'][-6:], round(r['strength'],3), round(r['stability'],3), round(r['accessibility'],3), r['access_count'], r['state']) for r in c.execute("select * from engrams order by created_at")])
print("edges:", [(r['source_id'][-6:], r['target_id'][-6:], r['relation'], r['strength'], r['formed_by']) for r in c.execute("select * from connections")])
print("emotional rows:", c.execute("select count(*) from emotional_state_history").fetchone()[0], "beliefs:", c.execute("select count(*) from beliefs").fetchone()[0])
