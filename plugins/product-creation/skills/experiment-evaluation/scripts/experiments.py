#!/usr/bin/env python3
"""Check Test Cards and Learning Cards in an experiments folder and summarise validation status. Read-only.

Expects files written from experiment-design/templates/test-card.md (<id>-test-card.md) and
experiment-evaluation/templates/learning-card.md (<id>-learning-card.md).

Usage:
    python3 experiments.py product/experiments [--json]

Standard library only. Never modifies the cards.
"""
import argparse
import datetime as dt
import json
import pathlib
import re
import sys

PH = re.compile(r"^<.*>$")


def fields(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    out = {}
    for line in text.splitlines():
        for part in line.split("  |  "):
            m = re.match(r"^\s*(?:[-*]\s+)?([A-Za-z][A-Za-z ()/'-]*?)\s*:\s*(.*)$", part.strip())
            if m:
                k, v = m.group(1).strip().lower(), m.group(2).strip()
                if PH.match(v) or not v:
                    v = ""
                out.setdefault(k, v)
    return out


def date(s):
    m = re.search(r"\d{4}-\d{2}-\d{2}", s or "")
    try:
        return dt.date.fromisoformat(m.group(0)) if m else None
    except ValueError:
        return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    folder = pathlib.Path(args.folder)
    if not folder.is_dir():
        print(f"Not a folder: {folder}", file=sys.stderr)
        return 2
    tests, learns = {}, {}
    for p in sorted(folder.glob("*.md")):
        if p.name.endswith("-test-card.md"):
            tests[p.name[: -len("-test-card.md")]] = fields(p.read_text(encoding="utf-8"))
        elif p.name.endswith("-learning-card.md"):
            learns[p.name[: -len("-learning-card.md")]] = fields(p.read_text(encoding="utf-8"))
    rows, issues = [], []
    for eid in sorted(set(tests) | set(learns)):
        t, l = tests.get(eid), learns.get(eid)
        if t is None:
            issues.append(f"{eid}: learning card without a test card; criteria were never written down")
            t = {}
        for k, label in (("hypothesis", "hypothesis"), ("test", "test"), ("audience", "audience"),
                         ("metric", "metric"), ("criteria", "success criteria"), ("invalidation", "invalidation criteria")):
            if t and not t.get(k):
                issues.append(f"{eid}: test card has no {label}")
        crit = t.get("criteria", "")
        if crit and not re.search(r"\d", crit):
            issues.append(f"{eid}: success criteria have no number or threshold")
        if t.get("hypothesis") and not re.match(r"we believe", t["hypothesis"], re.I):
            issues.append(f"{eid}: hypothesis should read 'We believe that ...'")
        verdict = decision = strength = ""
        if l:
            verdict = l.get("result vs criteria", "")
            m = re.search(r"verdict\s*:\s*(supported|refuted|unclear)", verdict, re.I)
            verdict = (m.group(1).lower() if m else (l.get("verdict", "") or "").lower())
            decision = (l.get("decision", "") or "").split(" ")[0].lower()
            sm = re.search(r"overall\s*(weak|medium|strong)", l.get("evidence strength", ""), re.I)
            strength = sm.group(1).lower() if sm else ""
            if not l.get("we observed"):
                issues.append(f"{eid}: learning card has no observations")
            if verdict not in ("supported", "refuted", "unclear"):
                issues.append(f"{eid}: no verdict (supported, refuted or unclear)")
            if decision not in ("persevere", "pivot", "kill"):
                issues.append(f"{eid}: no decision (persevere, pivot or kill)")
            if not strength:
                issues.append(f"{eid}: evidence strength not rated")
            if verdict == "supported" and strength == "weak":
                issues.append(f"{eid}: 'supported' on weak evidence; treat as a signal and run a stronger test")
            start, run = date(t.get("planned start", "")), date(l.get("date run", ""))
            if start and run and run < start:
                issues.append(f"{eid}: run before the planned start; were the criteria written afterwards?")
        rows.append({"id": eid, "hypotheses": t.get("hypothesis id(s)", ""), "kind": t.get("kind", ""),
                     "status": "evaluated" if l else "planned/running", "verdict": verdict, "strength": strength,
                     "decision": decision})
    if args.json:
        print(json.dumps({"experiments": rows, "issues": issues}, indent=2))
        return 0
    print("| Experiment | Hypotheses | Kind | Status | Verdict | Evidence | Decision |")
    print("|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['id']} | {r['hypotheses'] or '-'} | {r['kind'] or '-'} | {r['status']} | {r['verdict'] or '-'} | "
              f"{r['strength'] or '-'} | {r['decision'] or '-'} |")
    kills = [r["id"] for r in rows if r["decision"] == "kill"]
    if kills:
        print(f"\nKill decisions: {', '.join(kills)}; make sure the validation report and assumption map reflect them.")
    if issues:
        print("\nChecks:")
        for i in issues:
            print(f"  - {i}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
