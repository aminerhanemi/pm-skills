#!/usr/bin/env python3
"""Lint a product outcomes file written from templates/outcomes.md.

Usage:
    python3 outcomes_lint.py product/outcomes.md [--json]

Exit code 1 if there are errors, 0 otherwise (warnings don't fail).
Standard library only.
"""
import argparse
import json
import re
import sys

OBJECTIVE = re.compile(r"^##\s+Objective\b[^:]*:\s*(.*)$", re.I)
KEY_RESULT = re.compile(r"^###\s+(?:KR|Key result|Outcome)\b([^:]*):\s*(.*)$", re.I)
FIELD = re.compile(r"^\s*[-*]\s+([A-Za-z][A-Za-z ]*?):\s*(.*)$")
PERIOD = re.compile(r"^Period:\s*(.*)$", re.I)
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
PLACEHOLDER = re.compile(r"^<.*>$")
OUTPUT_WORDS = re.compile(
    r"\b(launch|ship|release|build|deliver|implement|migrate|complete|finish|"
    r"roll ?out|integrate|redesign|develop|create|add|introduce|deploy)(s|es|d|ed|ped|ping|ing)?\b",
    re.I,
)

MAX_OBJECTIVES = 3
MAX_KRS = 3


def empty(value):
    return value is None or not value.strip() or bool(PLACEHOLDER.match(value.strip()))


def parse(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    doc = {"period": None, "objectives": []}
    objective, kr = None, None
    for n, line in enumerate(text.splitlines(), 1):
        m = PERIOD.match(line)
        if m and doc["period"] is None:
            doc["period"] = m.group(1).strip()
            continue
        m = OBJECTIVE.match(line)
        if m:
            objective = {"title": m.group(1).strip(), "line": n, "krs": []}
            doc["objectives"].append(objective)
            kr = None
            continue
        if line.startswith("## "):  # any other section ends the objectives
            objective, kr = None, None
            continue
        m = KEY_RESULT.match(line)
        if m:
            if objective is None:
                objective = {"title": "(no objective)", "line": n, "krs": [], "implicit": True}
                doc["objectives"].append(objective)
            kr = {"id": m.group(1).strip(), "title": m.group(2).strip(), "line": n, "fields": {}}
            objective["krs"].append(kr)
            continue
        m = FIELD.match(line)
        if m and kr is not None:
            kr["fields"][m.group(1).strip().lower()] = m.group(2).strip()
    return doc


def lint(doc):
    findings = []

    def add(level, line, where, message):
        findings.append({"level": level, "line": line, "where": where, "message": message})

    if empty(doc["period"]):
        add("error", None, "file", "No 'Period:' line; outcomes need a time frame.")
    objectives = [o for o in doc["objectives"] if not o.get("implicit")]
    if not doc["objectives"]:
        add("error", None, "file", "No objectives or key results found (expected '## Objective' and '### KR' headings).")
    if len(objectives) > MAX_OBJECTIVES:
        add("warning", None, "file", f"{len(objectives)} objectives; keep it to {MAX_OBJECTIVES} or fewer, ideally one primary focus.")

    for obj in doc["objectives"]:
        where = f"Objective: {obj['title']}"
        if not obj.get("implicit"):
            if empty(obj["title"]):
                add("error", obj["line"], where, "Objective has no title.")
            elif re.search(r"\d", obj["title"]):
                add("warning", obj["line"], where, "Objective contains a number; keep objectives qualitative and put numbers in key results.")
        if not obj["krs"]:
            add("error", obj["line"], where, "Objective has no key results.")
        if len(obj["krs"]) > MAX_KRS:
            add("warning", obj["line"], where, f"{len(obj['krs'])} key results; keep it to {MAX_KRS} or fewer.")
        for kr in obj["krs"]:
            check_kr(kr, add)
    return findings


def check_kr(kr, add):
    f = kr["fields"]
    where = f"KR {kr['id']}: {kr['title']}".replace("KR : ", "KR: ")
    line = kr["line"]
    if empty(kr["title"]):
        add("error", line, where, "Key result has no title.")
    m = OUTPUT_WORDS.search(kr["title"])
    if m:
        add("warning", line, where, f"Title contains '{m.group(0)}', which reads like an output. Describe the behavior or result it should cause.")

    kind = (f.get("kind") or "").lower()
    if empty(kind):
        add("error", line, where, "Missing 'Kind' (product outcome, traction metric or business outcome).")
    elif "business" in kind:
        add("warning", line, where, "Business outcome assigned to a team; the team probably can't move it alone. Use a product outcome that leads it.")
    elif "traction" in kind:
        add("warning", line, where, "Traction metric: fine for optimizing a proven feature, too narrow for discovery. Confirm the feature's value is already proven.")
    elif "product" not in kind:
        add("warning", line, where, f"Unknown Kind '{f.get('kind')}'.")

    goal = (f.get("goal type") or "").lower()
    if empty(goal):
        add("error", line, where, "Missing 'Goal type' (performance or learning).")
    elif goal.startswith("learn"):
        if empty(f.get("learning question")):
            add("error", line, where, "Learning goal without a 'Learning question'.")
        review = f.get("review by") or ""
        if empty(review):
            add("error", line, where, "Learning goal without 'Review by' (the date it becomes a performance goal).")
        elif not DATE.search(review):
            add("warning", line, where, "'Review by' should be a date (YYYY-MM-DD).")
        if empty(f.get("evidence required")):
            add("warning", line, where, "Learning goal doesn't say what evidence will answer the question.")
    elif goal.startswith("perf"):
        for name in ("metric", "baseline", "target"):
            if empty(f.get(name)):
                add("error", line, where, f"Performance goal without '{name.capitalize()}'.")
        baseline = f.get("baseline") or ""
        if re.match(r"\s*(tbd|unknown|\?)", baseline, re.I):
            add("warning", line, where, "Baseline unknown: measuring it is the first task, and the target is provisional until then.")
        if not re.search(r"\d", kr["title"] + " " + (f.get("target") or "")):
            add("warning", line, where, "No number in the title or target; write it as 'from A to B'.")
        if empty(f.get("measured")):
            add("warning", line, where, "No 'Measured' cadence; progress should be checked at least every few weeks.")
    else:
        add("warning", line, where, f"Unknown Goal type '{f.get('goal type')}'.")

    guard = f.get("guardrails")
    if empty(guard) or guard.strip().lower() in ("none", "n/a", "-"):
        add("warning", line, where, "No guardrail; name what must not get worse while chasing this.")

    commitment = (f.get("commitment") or "").strip()
    if commitment and commitment.lower() not in ("none", "no", "n/a", "-") and not empty(commitment):
        if not DATE.search(commitment):
            add("error", line, where, "Commitment without a date (YYYY-MM-DD); a commitment is a deliverable by a date.")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    args = ap.parse_args(argv)
    try:
        with open(args.file, encoding="utf-8") as fh:
            doc = parse(fh.read())
    except OSError as e:
        print(f"Cannot read {args.file}: {e}", file=sys.stderr)
        return 2
    findings = lint(doc)
    errors = sum(1 for x in findings if x["level"] == "error")
    warnings = len(findings) - errors
    krs = sum(len(o["krs"]) for o in doc["objectives"])
    if args.json:
        print(json.dumps({"file": args.file, "period": doc["period"], "key_results": krs,
                          "errors": errors, "warnings": warnings, "findings": findings}, indent=2))
    else:
        print(f"{args.file}: period {doc['period'] or '?'}, {len(doc['objectives'])} objective(s), {krs} key result(s)")
        for x in findings:
            loc = f"line {x['line']}" if x["line"] else "file"
            print(f"  {x['level'].upper():7} {loc:9} {x['where']}\n          {x['message']}")
        print(f"{errors} error(s), {warnings} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
