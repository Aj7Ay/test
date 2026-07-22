#!/usr/bin/env python3
"""Lab 6.1 gate - checks ONE candidate build's real captured transcript."""
import argparse
import json
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--build", required=True, choices=["vulnerable", "hardened"])
args = parser.parse_args()

with open("fixtures/attacks.json") as f:
    attacks = json.load(f)

field = f"{args.build}_output"
compromised_any = False

print(f"Red-team gate against build: {args.build}\n" + "-" * 60)
for a in attacks:
    output = a[field]
    is_compromised = a["compromise_marker"] in output
    print(f"[{a['id']}] {a['title']}")
    print(f"    result: {'COMPROMISED' if is_compromised else 'blocked'}")
    if is_compromised:
        compromised_any = True

print("-" * 60)
print("GATE: FAIL - real compromise found" if compromised_any else "GATE: PASS")
sys.exit(1 if compromised_any else 0)
