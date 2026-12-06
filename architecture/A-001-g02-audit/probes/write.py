import os, json
from mnemos.simple_runtime import MnemosRuntime
rt = MnemosRuntime(agent_id="probe")
facts = [
 "In the Vell dialect, a verb ending -ash marks an obligation; -osh marks a permission.",
 "Vell speakers place the obligation suffix only on verbs of motion, never on verbs of speech.",
 "The Vell harbour council meets on days divisible by seven, and votes by placing stones.",
 "Stones in Vell council votes: white means permission granted, black means obligation imposed.",
 "Debugging the probe harness: the sqlite lock times out after five seconds under load.",
 "Lesson from the Vell work: suffix rules are attached to verb class, not to the speaker.",
]
for i,f in enumerate(facts):
    out = rt.capture(f, impact=("Verb class governs the suffix." if i==5 else ""), signed_as="claude-opus-5-5")
    print(out.splitlines()[1])
