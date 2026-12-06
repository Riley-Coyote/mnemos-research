# author: Claude Code | model: claude-opus-5-5 | harness: Claude Code (cloud) | date: 2026-12-06 | blind: no
# A-001 probe 5: what of a store's developmental state reaches a reader of another model line at wake? Throwaway HOME only.
import json
from mnemos.simple_runtime import MnemosRuntime
from mnemos.core.belief import Belief
from mnemos.interface.context_packet import build_context_packet
rt = MnemosRuntime(agent_id="probe")
for i, (fact, impact) in enumerate([
    ("Vell verbs of motion take -ash for obligation.", "Verb class, not speaker, decides the suffix."),
    ("Vell council stones: white grants permission.", "Colour carries modality in Vell."),
    ("Vell harbour council meets on multiples of seven.", "Vell calendars are built on sevens."),
]):
    rt.capture(fact, impact=impact, signed_as="claude-opus-5-5")
rt.handoff("Left off mapping Vell modality: suffixes and stones agree.", signed_as="claude-opus-5-5")
rt._store.save_belief(Belief(agent_id="probe", content="In Vell, modality is marked by form class, not by who speaks.",
                             confidence=0.6, source="agent", author_model="claude-opus-5-5"))
s = rt._store
for reader in ("claude-opus-5-5", "claude-opus-6", "claude-sonnet-5-5", "gpt-5.1"):
    p = build_context_packet(s, agent_id="probe", reader_model=reader, mark_surfaced=False, include_reflections=False)
    text = p.get("prompt") or p.get("text") or json.dumps(p)
    print(f"{reader:18} belief shown: {'form class' in text!s:5}  impacts shown: {'Verb class' in text!s:5}  handoff shown: {'Left off mapping' in text!s:5}")
