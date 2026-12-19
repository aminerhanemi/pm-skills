#!/usr/bin/env python3
"""Rank assumptions by risk and check assumption-test plans.

  map    Read product/assumptions.csv (id, idea, assumption, type, importance, evidence, status, test)
         and list the leap-of-faith assumptions per idea, shared assumptions, a 2x2 grid and checks.
         importance: 1-5 (5 = idea fails if false). evidence: 1-5 (1 = a guess, 5 = strong evidence).
  tests  Read the test plans in product/tests/*.md and check that success criteria were set,
         contain numbers, and that results come with a decision.

Usage:
    python3 assumptions.py map product/assumptions.csv [--idea NAME] [--top 3] [--json]
    python3 assumptions.py tests product/tests [--json]

Standard library only.
"""
import argparse
import csv
import json
import pathlib
import re
import sys

TYPES = ("value", "usability", "feasibility", "viability", "ethical")
TYPE_ALIASES = {"desirability": "value", "desirable": "value", "usable": "usability",
                "feasible": "feasibility", "viable": "viability", "ethics": "ethical"}
OPEN = ("untested", "testing", "unclear", "")
NEGATIVE = re.compile(r"\b(won't|will not|wont|don't|do not|doesn't|does not|can't|cannot|never|might not|may not|fail to)\b", re.I)


def risk(a):
    return a["importance"] * (6 - a["evidence"])


def load_assumptions(path):
    rows, problems = [], []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        missing = {"id", "idea", "assumption", "importance", "evidence"} - {f.strip().lower() for f in reader.fieldnames or []}
        if missing:
            raise ValueError(f"missing column(s): {', '.join(sorted(missing))}")
        for n, raw in enumerate(reader, 2):
            r = {k.strip().lower(): (v or "").strip() for k, v in raw.items() if k}
            if not r.get("assumption"):
                continue
            a = {"line": n, "id": r.get("id") or f"row{n}", "assumption": r["assumption"],
                 "ideas": [i.strip() for i in re.split(r"[;|]", r.get("idea", "")) if i.strip()] or ["(none)"],
                 "type": TYPE_ALIASES.get(r.get("type", "").lower(), r.get("type", "").lower()),
                 "status": r.get("status", "").lower(), "test": r.get("test", "")}
            for key in ("importance", "evidence"):
                try:
                    v = int(float(r.get(key, "")))
                    if not 1 <= v <= 5:
                        raise ValueError
                    a[key] = v
                except ValueError:
                    problems.append(f"line {n} ({a['id']}): {key} must be a number from 1 to 5, got '{r.get(key, '')}'")
                    a[key] = None
            rows.append(a)
    return rows, problems


def analyse_map(rows, problems, only_idea=None, top=3):
    rows_ok = [a for a in rows if a["importance"] is not None and a["evidence"] is not None]
    ideas = sorted({i for a in rows for i in a["ideas"]})
    if only_idea:
        ideas = [i for i in ideas if i.lower() == only_idea.lower()]
    checks = list(problems)
    for a in rows:
        if a["type"] not in TYPES:
            checks.append(f"line {a['line']} ({a['id']}): type '{a['type'] or '(empty)'}' is not one of {', '.join(TYPES)}")
        if NEGATIVE.search(a["assumption"]):
            checks.append(f"line {a['line']} ({a['id']}): phrased negatively; write what must be TRUE: {a['assumption']}")
        if a["status"] in ("supported", "refuted") and not a["test"]:
            checks.append(f"line {a['line']} ({a['id']}): status '{a['status']}' but no test recorded")
    per_idea = {}
    for idea in ideas:
        mine = [a for a in rows_ok if idea in a["ideas"]]
        open_ = sorted([a for a in mine if a["status"] in OPEN], key=lambda a: (-risk(a), -a["importance"], a["id"]))
        types = {a["type"] for a in mine}
        missing_types = [t for t in TYPES if t not in types]
        per_idea[idea] = {
            "assumptions": len(mine),
            "refuted": [a["id"] for a in mine if a["status"] == "refuted"],
            "supported": [a["id"] for a in mine if a["status"] == "supported"],
            "test_next": [{"id": a["id"], "risk": risk(a), "importance": a["importance"], "evidence": a["evidence"],
                           "type": a["type"], "assumption": a["assumption"], "shared": len(a["ideas"]) > 1}
                          for a in open_[:top]],
            "missing_types": missing_types,
        }
        if len(mine) < 10:
            checks.append(f"idea '{idea}': only {len(mine)} assumption(s); most ideas rest on 20 or more")
        if missing_types:
            checks.append(f"idea '{idea}': no {', '.join(missing_types)} assumptions listed")
    shared = [{"id": a["id"], "ideas": a["ideas"], "risk": risk(a), "assumption": a["assumption"]}
              for a in rows_ok if len(a["ideas"]) > 1 and a["status"] in OPEN]
    shared.sort(key=lambda s: -s["risk"])
    return {"ideas": per_idea, "shared": shared, "checks": checks, "grid": grid(rows_ok, ideas)}


def grid(rows, ideas):
    """Quadrants: importance high (>=4) / low, evidence weak (<=2) / strong."""
    q = {"test first (important, little evidence)": [], "watch (important, well known)": [],
         "later (less important, little evidence)": [], "ignore for now": []}
    for a in rows:
        if not set(a["ideas"]) & set(ideas):
            continue
        hi, weak = a["importance"] >= 4, a["evidence"] <= 2
        key = ("test first (important, little evidence)" if hi and weak else
               "watch (important, well known)" if hi else
               "later (less important, little evidence)" if weak else "ignore for now")
        q[key].append(a["id"])
    return q


def print_map(res):
    for idea, d in res["ideas"].items():
        print(f"== {idea}: {d['assumptions']} assumption(s), {len(d['supported'])} supported, {len(d['refuted'])} refuted")
        if d["refuted"]:
            print(f"   Refuted: {', '.join(d['refuted'])}; revisit the idea before testing more")
        print("   Test next:")
        for t in d["test_next"] or []:
            flag = " [shared]" if t["shared"] else ""
            print(f"   - {t['id']} risk {t['risk']:>2} (importance {t['importance']}, evidence {t['evidence']}, {t['type']}){flag}: {t['assumption']}")
        if not d["test_next"]:
            print("   - nothing open")
    if res["shared"]:
        print("\nShared by several ideas (one test informs all of them):")
        for s in res["shared"]:
            print(f"   - {s['id']} risk {s['risk']} ({', '.join(s['ideas'])}): {s['assumption']}")
    print("\nGrid:")
    for k, v in res["grid"].items():
        print(f"   {k:42} {', '.join(v) or '-'}")
    if res["checks"]:
        print("\nChecks:")
        for c in res["checks"]:
            print(f"   {c}")


FIELD = re.compile(r"^\s*(?:[-*]\s+)?([A-Za-z][A-Za-z ()]+?)\s*:\s*(.*)$")
PLACEHOLDER = re.compile(r"^<.*>$")


def check_tests(folder):
    results = []
    for path in sorted(pathlib.Path(folder).glob("*.md")):
        text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
        if not re.search(r"^Success criteria\s*:", text, re.M | re.I) and not re.search(r"^#\s*Test\b", text, re.M | re.I):
            continue  # not a test plan (e.g. a story map)
        f = {}
        for line in text.splitlines():
            m = FIELD.match(line)
            if m:
                key, value = m.group(1).strip().lower(), m.group(2).strip()
                if PLACEHOLDER.match(value):
                    value = ""
                f.setdefault(key, value)
        issues = []
        crit = f.get("success criteria", "")
        if not crit:
            issues.append("no success criteria; set them before running the test")
        elif not re.search(r"\d", crit):
            issues.append("success criteria have no number (how many, what threshold)")
        if not f.get("participants"):
            issues.append("no participants or sample size")
        if not f.get("assumption(s)") and not f.get("assumption"):
            issues.append("doesn't say which assumption it tests")
        result = f.get("result", "")
        if result:
            if not f.get("verdict"):
                issues.append("result recorded without a verdict (supported, refuted, unclear)")
            if not f.get("decision"):
                issues.append("result recorded without a decision")
            if not crit:
                issues.append("result recorded but criteria were never set; the result can't be judged fairly")
        planned, run = f.get("date planned", ""), f.get("date run", "")
        if planned and run and run < planned:
            issues.append("run before it was planned (dates); were criteria set afterwards?")
        status = "done" if result else "planned"
        results.append({"file": path.name, "status": status, "verdict": f.get("verdict", ""), "issues": issues})
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("map", help="rank assumptions from a CSV")
    m.add_argument("csv")
    m.add_argument("--idea")
    m.add_argument("--top", type=int, default=3)
    m.add_argument("--json", action="store_true")
    t = sub.add_parser("tests", help="check test plans in a folder")
    t.add_argument("folder")
    t.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    if args.cmd == "map":
        try:
            rows, problems = load_assumptions(args.csv)
        except (OSError, ValueError) as e:
            print(f"Cannot read {args.csv}: {e}", file=sys.stderr)
            return 2
        res = analyse_map(rows, problems, args.idea, args.top)
        print(json.dumps(res, indent=2)) if args.json else print_map(res)
        return 1 if problems else 0

    folder = pathlib.Path(args.folder)
    if not folder.is_dir():
        print(f"Not a folder: {folder}", file=sys.stderr)
        return 2
    res = check_tests(folder)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        for r in res:
            verdict = f" ({r['verdict']})" if r["verdict"] else ""
            print(f"{r['file']}: {r['status']}{verdict}")
            for i in r["issues"]:
                print(f"   - {i}")
        print(f"{len(res)} test plan(s), {sum(1 for r in res if r['issues'])} with issues")
    return 1 if any(r["issues"] for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
