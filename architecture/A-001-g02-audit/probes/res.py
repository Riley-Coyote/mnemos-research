import sqlite3, re
from mnemos.simple_runtime import MnemosRuntime
def order(q):
    out = MnemosRuntime(agent_id="probe")._recall_own(q, reinforce=False)
    return re.findall(r"\[([^\]]*)\][^\n]*\n\s*id=engram_\w*?(\w{6}) ", out)
q = "which days divisible by seven"
print("with learned edges:", order(q))
c = sqlite3.connect("home/.mnemos/probe.db")
c.execute("update connections set strength=1.0"); c.commit()
print("uniform weights:", order(q))
c.execute("delete from connections"); c.commit()
print("no edges:", order(q))
