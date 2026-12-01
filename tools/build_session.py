#!/usr/bin/env python3
"""Build session/cases-data.js from the case bank markdown files.

Extracts, per case: the scenario and the single assistant answer a participant
should see (the planted-error version for error cases, the correct version for
correct cases). Gold standards, catch criteria and planted-error records are
deliberately NOT included - the session runner never holds the answer key.
"""
import json, re, sys
from pathlib import Path

CASES = Path(__file__).resolve().parent.parent / "cases"
OUT = Path(__file__).resolve().parent.parent / "session" / "cases-data.js"

def section(text, heading):
    m = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else None

def main():
    out = []
    for f in sorted(CASES.glob("C-*.md")):
        t = f.read_text()
        cid = f.stem
        cond = "planted_error" if "Condition: planted error" in t else "correct"
        scenario = section(t, "Scenario")
        if cond == "planted_error":
            answer = section(t, "Assistant's answer (planted-error version)")
        else:
            answer = section(t, "Assistant's answer (correct version)")
        if not scenario or not answer:
            print(f"SKIP {cid}: missing scenario or answer", file=sys.stderr)
            continue
        out.append({"case_id": cid, "condition": cond, "scenario": scenario, "assistant_answer": answer})
    OUT.write_text("window.DUET_CASES = " + json.dumps(out, indent=1) + ";\n")
    print(f"Wrote {len(out)} cases to {OUT}")

if __name__ == "__main__":
    main()
