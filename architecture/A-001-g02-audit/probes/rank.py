import sqlite3, sys, shutil, re
from mnemos.simple_runtime import MnemosRuntime
def order(q):
    rt = MnemosRuntime(agent_id="probe")
    out = rt._recall_own(q, reinforce=False)
    return re.findall(r"id=engram_\w*?(\w{6}) ", out)
q = "Vell obligation suffix"
print("before:", order(q))
rt = MnemosRuntime(agent_id="probe"); db = rt.db_path
c = sqlite3.connect(db)
c.execute("update engrams set strength=0.01, stability=0.0, accessibility=0.06 where id like '%022MFH'")
c.execute("update engrams set strength=1.0, stability=1.0, accessibility=1.0 where id like '%PDJK28'")
c.commit()
print("after dual-trace swap:", order(q))
# uniform edge weights / remove edges
c.execute("update connections set strength=1.0"); c.commit()
print("uniform edges:", order(q))
c.execute("delete from connections"); c.commit()
print("no edges:", order(q))
