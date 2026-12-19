#!/usr/bin/env python3
"""Check business hypotheses and print an Assumptions Map (importance vs evidence).

CSV columns: id, hypothesis, type (desirability|feasibility|viability), source, importance (1-5),
evidence (1-5), evidence_source, status (untested|testing|supported|refuted|unclear), experiment

Checks each hypothesis for the three qualities Bland and Osterwalder describe - testable,
precise, discrete - using simple heuristics, and reports coverage by type.

Usage:
    python3 assumption_map.py product/assumption-map.csv [--top 5] [--json]

Standard library only.
"""
import argparse
import csv
import json
import re
import sys

TYPES = ("desirability", "feasibility", "viability")
STATUSES = ("untested", "testing", "supported", "refuted", "unclear")
VAGUE = re.compile(r"\b(like|love|enjoy|interested|better|easier|good|great|valuable|useful|many|some|a lot|significant(ly)?|engag\w+|happy|satisf\w+)\b", re.I)
NUMBER_OR_WHO = re.compile(r"\d|%|\b(per|each|every|weekly|monthly|daily|within|at least|more than|less than)\b", re.I)


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = []
        for n, r in enumerate(csv.DictReader(fh), 2):
            r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items()}
            if r.get("hypothesis"):
                r["_line"] = n
                rows.append(r)
    return rows


def score(v):
    try:
        x = int(float(v))
        return x if 1 <= x <= 5 else None
    except ValueError:
        return None


def analyse(rows, top):
    issues, items = [], []
    for r in rows:
        hid = r.get("id") or f"line{r['_line']}"
        h = r["hypothesis"]
        t = r.get("type", "").lower()
        imp, ev = score(r.get("importance", "")), score(r.get("evidence", ""))
        st = (r.get("status") or "untested").lower()
        if t not in TYPES:
            issues.append(f"{hid}: type '{t or '(empty)'}' should be desirability, feasibility or viability")
        if imp is None or ev is None:
            issues.append(f"{hid}: importance and evidence must be 1-5")
        if st not in STATUSES:
            issues.append(f"{hid}: status '{st}' not one of {', '.join(STATUSES)}")
        if not re.match(r"^we believe\b", h, re.I):
            issues.append(f"{hid}: start with 'We believe that ...' so it reads as a belief to test")
        body = re.sub(r"^we believe( that)?\s*", "", h, flags=re.I)
        if re.search(r"\b(and|as well as|while also)\b", body, re.I) or body.count(",") >= 2:
            issues.append(f"{hid}: may not be discrete (several claims?); split it: {h}")
        if not NUMBER_OR_WHO.search(body):
            issues.append(f"{hid}: may not be precise; add who, how much or by when")
        m = VAGUE.search(body)
        if m:
            issues.append(f"{hid}: '{m.group(0)}' is hard to test; describe observable behavior")
        if ev and ev >= 3 and not r.get("evidence_source"):
            issues.append(f"{hid}: evidence {ev} with no evidence_source")
        if st in ("supported", "refuted") and not r.get("experiment"):
            issues.append(f"{hid}: marked {st} but no experiment recorded")
        items.append({"id": hid, "hypothesis": h, "type": t, "importance": imp, "evidence": ev, "status": st,
                      "risk": (imp * (6 - ev)) if imp and ev else None})
    open_items = [i for i in items if i["status"] in ("untested", "testing", "unclear") and i["risk"] is not None]
    quad = {"test first": [], "watch": [], "later": [], "low priority": []}
    for i in items:
        if i["risk"] is None:
            continue
        hi, weak = i["importance"] >= 4, i["evidence"] <= 2
        quad["test first" if hi and weak else "watch" if hi else "later" if weak else "low priority"].append(i["id"])
    ranked = sorted(open_items, key=lambda i: (-i["risk"], -i["importance"], i["id"]))[:top]
    coverage = {t: sum(1 for i in items if i["type"] == t) for t in TYPES}
    for t, n in coverage.items():
        if n == 0:
            issues.append(f"no {t} hypotheses; check the related canvas blocks")
    testing = sum(1 for i in items if i["status"] == "testing")
    if testing > 5:
        issues.append(f"{testing} hypotheses in testing at once; finish some before starting more")
    return {"quadrants": quad, "test_next": ranked, "coverage": coverage, "issues": issues}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv")
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        rows = load(args.csv)
    except OSError as e:
        print(f"Cannot read {args.csv}: {e}", file=sys.stderr)
        return 2
    res = analyse(rows, args.top)
    if args.json:
        print(json.dumps(res, indent=2))
        return 0
    q = res["quadrants"]
    print("Assumptions Map (importance ↑, evidence →)\n")
    print(f"  IMPORTANT, little evidence  -> TEST FIRST : {', '.join(q['test first']) or '-'}")
    print(f"  IMPORTANT, some evidence    -> watch      : {', '.join(q['watch']) or '-'}")
    print(f"  less important, no evidence -> later      : {', '.join(q['later']) or '-'}")
    print(f"  less important, evidence    -> low        : {', '.join(q['low priority']) or '-'}")
    print("\nTest next:")
    for i in res["test_next"]:
        print(f"  {i['id']} [{i['type']}] importance {i['importance']}, evidence {i['evidence']}: {i['hypothesis']}")
    c = res["coverage"]
    print(f"\nCoverage: desirability {c['desirability']}, feasibility {c['feasibility']}, viability {c['viability']}")
    if res["issues"]:
        print("\nChecks:")
        for x in res["issues"]:
            print(f"  - {x}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
