#!/usr/bin/env python3
"""Scan product documents for warning signs of output-over-outcome work. Read-only.

Reads Markdown and text files (a file or a folder, recursively) and reports heuristic signals
with line numbers, so a reviewer knows where to look. It never modifies anything.

Signals:
  feature-date     a build/launch/ship verb or feature word on the same line as a date or quarter
  output-goal      a goal/objective/KR line whose wording is a deliverable (launch, ship, build, migrate ...)
  goal-no-number   a goal/objective/KR/target/metric line with no number
  vanity-metric    totals that only grow (total users, page views, downloads, sign-ups) without a rate
  problem-balance  solution language far outweighs problem/customer language in a file
  no-customer      a file of some length that never mentions customers or users
  no-evidence      a plan or spec that never mentions interviews, tests, data or research
  no-success       a spec/PRD/brief/roadmap with no success measure (metric, KPI, outcome, key result)

Usage:
    python3 doc_scan.py path/to/docs [--json] [--min-words 150]

Standard library only. Heuristics: always read the passage before reporting a finding.
"""
import argparse
import json
import pathlib
import re
import sys

EXTS = {".md", ".markdown", ".txt", ".text"}
MONTHS = r"jan(uary)?|feb(ruary)?|mar(ch)?|apr(il)?|may|june?|july?|aug(ust)?|sep(t(ember)?)?|oct(ober)?|nov(ember)?|dec(ember)?"
DATE = re.compile(rf"\b(\d{{4}}-\d{{2}}(-\d{{2}})?|q[1-4]\b( ?\d{{2,4}})?|h[12] ?\d{{2,4}}|({MONTHS})\.? ?\d{{1,2}}(st|nd|rd|th)?\b|by ({MONTHS})\b|end of (the )?(month|quarter|year))", re.I)
OUTPUT_VERB = re.compile(r"\b(launch(es|ed|ing)?|ship(s|ped|ping)?|release[sd]?|build(s|ing)?|deliver(s|ed|ing)?|implement(s|ed|ing)?|"
                         r"migrat(e|es|ed|ing|ion)|roll ?out|go[- ]live|integrat(e|es|ed|ion)|redesign(s|ed)?|develop(s|ed)?|v\d(\.\d)?)\b", re.I)
FEATURE_WORD = re.compile(r"\b(feature|app|module|integration|dashboard|redesign|release|version|mvp|platform)\b", re.I)
GOAL_LINE = re.compile(r"^\s*(?:[-*#>|]+\s*)*(?:\*\*)?(goal|objective|okr|kr\s*\d*|key result|target|success metric|success criteria|metric)s?\b", re.I)
NUMBER = re.compile(r"\d")
VANITY = re.compile(r"\b(total (users|customers|sign-?ups|downloads|visits|page ?views)|page ?views|downloads|number of (users|sign-?ups|visits)|registered users|app installs)\b", re.I)
RATE = re.compile(r"(%|\bper\b|\brate\b|\bshare\b|\bratio\b|\bweekly\b|\bmonthly\b|\bcohort\b|\bretention\b|\bconversion\b)", re.I)
PROBLEM = re.compile(r"\b(problem|pain|need|needs|struggle|frustrat\w*|job to be done|opportunit(y|ies)|outcome|customer|user|why)\b", re.I)
SOLUTION = re.compile(r"\b(feature|button|screen|page|dashboard|integration|module|api|field|toggle|setting|build|implement|launch|ship)\b", re.I)
CUSTOMER = re.compile(r"\b(customers?|users?|clients?|buyers?|members?|patients?|students?|shoppers?|merchants?|personas?)\b", re.I)
EVIDENCE = re.compile(r"\b(interview\w*|research|usability|prototype|experiment|a/b|test(ed|s|ing)?|survey|data|analytics|evidence|insight|snapshot)\b", re.I)
SUCCESS = re.compile(r"\b(success (metric|measure|criteria)|kpi|key result|outcome|metric|measure[sd]?|baseline|target)\b", re.I)
PLANLIKE = re.compile(r"\b(prd|spec(ification)?|requirements?|brief|roadmap|epic|plan)\b", re.I)


def scan_file(path, min_words):
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return {"file": str(path), "error": str(e)}
    lines = text.splitlines()
    words = len(re.findall(r"\w+", text))
    sig = []

    def add(kind, n, line, note=""):
        sig.append({"signal": kind, "line": n, "text": line.strip()[:160], "note": note})

    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        has_date = DATE.search(line)
        if has_date and (OUTPUT_VERB.search(line) or FEATURE_WORD.search(line)) and not SUCCESS.search(line):
            add("feature-date", n, line, "a deliverable with a date; is it a genuine commitment, and what outcome is it for?")
        gm = GOAL_LINE.match(line)
        if gm:
            body = GOAL_LINE.sub("", line, count=1)
            qualitative = gm.group(1).lower().startswith(("objective", "okr"))  # objectives are qualitative by design
            if OUTPUT_VERB.search(body):
                add("output-goal", n, line, "goal worded as a deliverable; what behavior or result should it cause?")
            elif not qualitative and not NUMBER.search(body) and len(body.split()) >= 3:
                add("goal-no-number", n, line, "goal or metric without a number; add baseline and target")
        if VANITY.search(line) and not RATE.search(line):
            add("vanity-metric", n, line, "a total that only grows; use a rate, cohort or comparison over time")

    file_level = []
    if words >= min_words:
        p, s = len(PROBLEM.findall(text)), len(SOLUTION.findall(text))
        if s >= 10 and s > 3 * max(p, 1):
            file_level.append({"signal": "problem-balance", "note": f"{s} solution words vs {p} problem/customer words; is the problem stated?"})
        if not CUSTOMER.search(text):
            file_level.append({"signal": "no-customer", "note": "never mentions customers or users"})
        planlike = PLANLIKE.search(path.name) or PLANLIKE.search(" ".join(lines[:5]))
        if planlike and not EVIDENCE.search(text):
            file_level.append({"signal": "no-evidence", "note": "a plan or spec with no mention of research, tests or data"})
        if planlike and not SUCCESS.search(text):
            file_level.append({"signal": "no-success", "note": "a plan or spec with no success measure"})
    return {"file": str(path), "words": words, "signals": sig, "file_signals": file_level}


def collect(target):
    p = pathlib.Path(target)
    if p.is_file():
        return [p]
    return sorted(f for f in p.rglob("*") if f.is_file() and f.suffix.lower() in EXTS
                  and not any(part.startswith(".") for part in f.relative_to(p).parts))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("path")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--min-words", type=int, default=150, help="minimum words for file-level signals")
    args = ap.parse_args(argv)
    if not pathlib.Path(args.path).exists():
        print(f"Not found: {args.path}", file=sys.stderr)
        return 2
    results = [scan_file(f, args.min_words) for f in collect(args.path)]
    if args.json:
        print(json.dumps(results, indent=2))
        return 0
    totals = {}
    for r in results:
        if "error" in r:
            print(f"{r['file']}: cannot read ({r['error']})")
            continue
        n = len(r["signals"]) + len(r["file_signals"])
        print(f"{r['file']} ({r['words']} words): {n} signal(s)")
        for s in r["file_signals"]:
            totals[s["signal"]] = totals.get(s["signal"], 0) + 1
            print(f"   [file] {s['signal']}: {s['note']}")
        for s in r["signals"]:
            totals[s["signal"]] = totals.get(s["signal"], 0) + 1
            print(f"   line {s['line']:<5} {s['signal']}: {s['text']}")
            print(f"              -> {s['note']}")
    print(f"\n{len(results)} file(s) scanned. Signals: " + (", ".join(f"{k} {v}" for k, v in sorted(totals.items())) or "none"))
    print("These are heuristics: read each passage before reporting it as a finding.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
