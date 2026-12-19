#!/usr/bin/env python3
"""Check the user stories in a product brief and export them to CSV.

Reads a brief written from templates/brief.md: the four opportunity-assessment fields and
story blocks like
    ### S3: Send a reminder on the due date
    Activity: Follow up | Slice: 1
    As a small-firm owner, I want ..., so that ...
    Acceptance criteria:
    - Given ..., when ..., then ...

Usage:
    python3 brief_stories.py product/briefs/reminders.md [--csv stories.csv] [--json]

Exit code 1 if there are errors (missing assessment answers, stories without criteria).
Standard library only.
"""
import argparse
import csv
import json
import re
import sys

STORY = re.compile(r"^###\s+(S[\w.-]*)\s*[:.-]\s*(.*)$", re.I)
HEADING = re.compile(r"^#{1,3}\s")
META = re.compile(r"(Activity|Slice)\s*:\s*([^|]*)", re.I)
ASSESS = {"objective": "Objective", "key result": "Key result", "customer problem": "Customer problem",
          "target customer": "Target customer"}
PLACEHOLDER = re.compile(r"<[^>]*>")
BENEFIT = re.compile(r"\bso (that|i can|we can|they can)\b", re.I)
USER = re.compile(r"^\s*(as an?|as the|when)\b", re.I)
VAGUE = re.compile(r"\b(fast|quick(ly)?|easy|easily|simple|intuitive|user[- ]friendly|seamless(ly)?|robust|"
                   r"appropriate(ly)?|etc\.?|and so on|as needed|properly|nice|good)\b", re.I)
GWT = re.compile(r"\bgiven\b.*\bthen\b|\bwhen\b.*\bthen\b", re.I)
MAX_CRITERIA = 6
BROAD_TARGET = re.compile(r"^(all|every|any)\s+(users?|customers?)$|^(users?|customers?|everyone)$", re.I)


def parse(text):
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    assess, stories = {}, []
    cur, in_criteria = None, False
    for n, line in enumerate(text.splitlines(), 1):
        m = STORY.match(line)
        if m:
            cur = {"id": m.group(1), "title": m.group(2).strip(), "line": n, "activity": "", "slice": "",
                   "story": "", "criteria": [], "notes": ""}
            stories.append(cur)
            in_criteria = False
            continue
        if HEADING.match(line):
            cur, in_criteria = None, False
        if cur is None:
            fm = re.match(r"^\s*([A-Za-z ]+?)\s*:\s*(.*)$", line)
            if fm and fm.group(1).strip().lower() in ASSESS:
                assess[fm.group(1).strip().lower()] = fm.group(2).strip()
            continue
        s = line.strip()
        if not s:
            continue
        metas = META.findall(s)
        if metas and s.lower().startswith(("activity", "slice")):
            for k, v in metas:
                cur[k.lower()] = v.strip()
            continue
        if re.match(r"^acceptance criteria\s*:?\s*$", s, re.I):
            in_criteria = True
            continue
        if re.match(r"^notes?\s*:", s, re.I):
            cur["notes"] = s.split(":", 1)[1].strip()
            in_criteria = False
            continue
        if in_criteria and re.match(r"^[-*]\s+", s):
            cur["criteria"].append(re.sub(r"^[-*]\s+", "", s))
            continue
        if not cur["story"] and not in_criteria:
            cur["story"] = s
        elif not in_criteria:
            cur["story"] += " " + s
    return assess, stories


def check(assess, stories):
    findings = []

    def add(level, where, msg, line=None):
        findings.append({"level": level, "where": where, "line": line, "message": msg})

    for key, label in ASSESS.items():
        v = assess.get(key, "")
        if not v or PLACEHOLDER.fullmatch(v.strip()) or PLACEHOLDER.search(v) and len(PLACEHOLDER.sub("", v).strip()) < 3:
            add("error", "assessment", f"'{label}' is missing; answer the four questions before writing stories")
    tgt = assess.get("target customer", "").strip().rstrip(".")
    if tgt and BROAD_TARGET.match(tgt):
        add("warning", "assessment", "target customer is everyone; name a specific segment or persona")
    kr = assess.get("key result", "")
    if kr and not PLACEHOLDER.search(kr) and not re.search(r"\d", kr):
        add("warning", "assessment", "key result has no number; give a baseline and target")

    if not stories:
        add("warning", "stories", "no stories found (expected '### S1: title' blocks)")
    ids = set()
    for st in stories:
        w = f"{st['id']} {st['title']}"
        if st["id"].lower() in ids:
            add("error", w, "duplicate story id", st["line"])
        ids.add(st["id"].lower())
        if PLACEHOLDER.search(st["title"] + st["story"]):
            add("warning", w, "still contains <placeholders>", st["line"])
        if not st["story"]:
            add("error", w, "no story sentence (As a ..., I want ..., so that ...)", st["line"])
        else:
            if not USER.search(st["story"]):
                add("warning", w, "doesn't say who it's for ('As a ...' or 'When ...')", st["line"])
            if not BENEFIT.search(st["story"]):
                add("warning", w, "no benefit ('so that ...'); why does the user want this?", st["line"])
        if not st["criteria"]:
            add("error", w, "no acceptance criteria", st["line"])
        if len(st["criteria"]) > MAX_CRITERIA:
            add("warning", w, f"{len(st['criteria'])} acceptance criteria; consider splitting the story", st["line"])
        thin = 0
        for c in st["criteria"]:
            m = VAGUE.search(c)
            if m:
                add("warning", w, f"vague word '{m.group(0)}' in criterion: {c}", st["line"])
            elif not GWT.search(c) and len(c.split()) < 6:
                thin += 1
        if thin:
            add("info", w, f"{thin} criterion/criteria may be too thin to test; write them as Given/When/Then examples", st["line"])
        if not st["slice"]:
            add("info", w, "no slice", st["line"])
    if stories and not any(st["slice"].strip() == "1" for st in stories):
        add("warning", "stories", "no story in slice 1; mark the smallest end-to-end slice")
    return findings


def export_csv(stories, path):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "title", "story", "acceptance_criteria", "activity", "slice", "notes"])
        for st in stories:
            w.writerow([st["id"], st["title"], st["story"], "\n".join(f"- {c}" for c in st["criteria"]),
                        st["activity"], st["slice"], st["notes"]])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("brief")
    ap.add_argument("--csv", metavar="FILE", help="write the stories to a CSV file")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        with open(args.brief, encoding="utf-8") as fh:
            assess, stories = parse(fh.read())
    except OSError as e:
        print(f"Cannot read {args.brief}: {e}", file=sys.stderr)
        return 2
    findings = check(assess, stories)
    errors = sum(1 for f in findings if f["level"] == "error")
    if args.csv:
        export_csv(stories, args.csv)
    if args.json:
        print(json.dumps({"assessment": assess, "stories": stories, "findings": findings}, indent=2))
    else:
        slices = {}
        for st in stories:
            slices.setdefault(st["slice"] or "?", []).append(st["id"])
        print(f"{args.brief}: {len(stories)} stor{'y' if len(stories) == 1 else 'ies'}")
        for k in sorted(slices, key=lambda s: (not s.isdigit(), int(s) if s.isdigit() else 0, s)):
            print(f"  slice {k}: {', '.join(slices[k])}")
        order = {"error": 0, "warning": 1, "info": 2}
        for f in sorted(findings, key=lambda f: (order[f["level"]], f["line"] or 0)):
            loc = f"line {f['line']}" if f["line"] else ""
            print(f"  {f['level'].upper():7} {loc:9} {f['where']}: {f['message']}")
        print(f"{errors} error(s), {sum(1 for f in findings if f['level'] == 'warning')} warning(s)")
        if args.csv:
            print(f"Wrote {len(stories)} stories to {args.csv}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
