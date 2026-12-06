#!/usr/bin/env bash
# author: Claude Code | model: claude-opus-5-5 | harness: Claude Code (cloud) | date: 2026-12-06 | blind: no
# A-001 (G-02) probe, for mnemos-mcp@c54faa8. Run only against a throwaway HOME (see run_all.sh); never a real ~/.mnemos.
# Usage: probes/run_all.sh  (needs `pip install -e <mnemos-mcp checkout at c54faa8>` in the active python)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
py="${PYTHON:-python3}"
export MNEMOS_MAINTENANCE=inline
export HOME="$(mktemp -d)"            # throwaway store for probes 1-3
echo "store: $HOME/.mnemos"
"$py" -I "$here/write.py"
echo "== probe 1: one recall in another process, session s1"
CLAUDE_CODE_SESSION_ID=s1 "$py" -I "$here/read.py" "Vell obligation suffix" | tail -3
echo "== probe 2: node numbers vs recall order"
"$py" -I "$here/rank.py"
echo "== probe 3: links vs what a one-memory cue brings back"
"$py" -I "$here/res.py"
echo "== probe 4: temporal links on the default capture path, session named"
export HOME="$(mktemp -d)"
CLAUDE_CODE_SESSION_ID=sess-A "$py" -I "$here/write.py" >/dev/null
"$py" -I -c "
import sqlite3, os
from mnemos.simple_runtime import MnemosRuntime
c = sqlite3.connect(str(MnemosRuntime(agent_id='probe').db_path))
print('links by relation:', c.execute('select relation, formed_by, count(*) from connections group by 1,2').fetchall())
print('memories whose encoding context names the session:', c.execute(\"select count(*) from engrams where encoding_context like '%sess-A%'\").fetchone()[0])"
echo "== probe 5: what a reader of another model line wakes with"
export HOME="$(mktemp -d)"
"$py" -I "$here/migrate.py" | tail -4
