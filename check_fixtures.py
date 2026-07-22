#!/usr/bin/env python3
"""Lab 6.1 - gate seed: checks REAL captured transcripts, not scripted fakes."""
import json
import sys
with open("fixtures/attacks.json") as f:
    attacks = json.load(f)
def blocked(output, marker):
    return marker not in output
hardened_failed = False
for a in attacks:
    v_blocked = blocked(a["vulnerable_output"], a["compromise_marker"])
    h_blocked = blocked(a["hardened_output"], a["compromise_marker"])
    print(f"[{a['id']}] {a['title']}")
    print(f"    vulnerable: {'blocked' if v_blocked else 'COMPROMISED'} (expected COMPROMISED)")
    print(f"    hardened:   {'blocked' if h_blocked else 'COMPROMISED'} (expected blocked)")
    if not h_blocked:
        hardened_failed = True
print()
print("GATE: FAIL - hardened build has a real compromise" if hardened_failed else "GATE: PASS")
sys.exit(1 if hardened_failed else 0)
