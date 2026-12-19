#!/usr/bin/env python3
"""Tally opportunities across interview snapshots and check the interview cadence.

Reads every *.md file in a folder that has a "## Opportunities" section, written from
templates/snapshot.md. Each opportunity line looks like:
    - [late-payments] Clients only pay once I've chased them twice

Usage:
    python3 snapshots.py product/interviews [--since YYYY-MM-DD] [--segment TEXT] [--json]

Standard library only.
"""
import argparse
import datetime as dt
import json
import pathlib
import re
import sys

OPP_LINE = re.compile(r"^\s*[-*]\s+(?:\[([^\]]+)\]\s*)?(.+?)\s*$")
FIELD = re.compile(r"^(Date|Segment|Memorable quote)\s*:\s*(.*)$", re.I)
SECTION = re.compile(r"^##\s+(.*)$")
# Wording that usually describes a solution rather than a need.
SOLUTION_HINTS = re.compile(
    r"^(add|build|create|make|give|allow|let|show|provide|integrat|support|an? (button|feature|option|setting|toggle|filter|report|dashboard|export|app|integration))\b"
    r"|\b(should have|should add|needs? an? (button|feature|option|setting|app|integration)|i want an? (button|feature|option|app))\b",
    re.I,
)
PLACEHOLDER = re.compile(r"^<.*>$")


def parse_snapshot(path):
    text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    snap = {"file": path.name, "date": None, "segment": None, "opportunities": []}
    section = None
    for line in text.splitlines():
        m = SECTION.match(line)
        if m:
            section = m.group(1).strip().lower()
            if section == "opportunities":
                snap["has_section"] = True
            continue
        if section is None:
            m = FIELD.match(line)
            if m:
                key, value = m.group(1).lower(), m.group(2).strip()
                if PLACEHOLDER.match(value):
                    value = ""
                if key == "date":
                    try:
                        snap["date"] = dt.date.fromisoformat(value[:10])
                    except ValueError:
                        snap["date_raw"] = value
                elif key == "segment":
                    snap["segment"] = value or None
            continue
        if section == "opportunities":
            m = OPP_LINE.match(line)
            if m and not PLACEHOLDER.match(m.group(2)):
                tag = (m.group(1) or "").strip().lower() or None
                snap["opportunities"].append({"tag": tag, "text": m.group(2)})
    return snap if snap.get("has_section") else None


def load(folder, since=None, segment=None):
    snaps, skipped = [], []
    for path in sorted(pathlib.Path(folder).glob("*.md")):
        snap = parse_snapshot(path)
        if snap is None:
            skipped.append(path.name)
            continue
        snap.pop("has_section", None)
        if since and snap["date"] and snap["date"] < since:
            continue
        if segment and segment.lower() not in (snap["segment"] or "").lower():
            continue
        snaps.append(snap)
    return snaps, skipped


def analyse(snaps, today=None):
    tags = {}
    issues = []
    for s in snaps:
        if s["date"] is None:
            raw = s.get("date_raw")
            issues.append({"file": s["file"], "issue": f"invalid Date '{raw}' (use YYYY-MM-DD)" if raw else "missing Date (YYYY-MM-DD)"})
        if not s["segment"]:
            issues.append({"file": s["file"], "issue": "missing Segment; patterns can't be compared across segments"})
        if not s["opportunities"]:
            issues.append({"file": s["file"], "issue": "no opportunities recorded"})
        seen = set()
        for o in s["opportunities"]:
            if o["tag"] is None:
                issues.append({"file": s["file"], "issue": f"untagged opportunity: {o['text']}"})
            if SOLUTION_HINTS.search(o["text"]):
                issues.append({"file": s["file"], "issue": f"reads like a solution, capture the need behind it: {o['text']}"})
            if o["tag"] is None or o["tag"] in seen:
                continue
            seen.add(o["tag"])
            t = tags.setdefault(o["tag"], {"tag": o["tag"], "interviews": 0, "segments": set(), "last": None, "examples": []})
            t["interviews"] += 1
            if s["segment"]:
                t["segments"].add(s["segment"])
            if s["date"] and (t["last"] is None or s["date"] > t["last"]):
                t["last"] = s["date"]
            if len(t["examples"]) < 2:
                t["examples"].append(o["text"])
    ranked = sorted(tags.values(), key=lambda t: (-t["interviews"], t["tag"]))
    for t in ranked:
        t["segments"] = sorted(t["segments"])
        t["last"] = t["last"].isoformat() if t["last"] else None

    dates = sorted(s["date"] for s in snaps if s["date"])
    cadence = {"interviews": len(snaps), "first": None, "last": None, "weeks_without_interviews": []}
    if dates:
        cadence["first"], cadence["last"] = dates[0].isoformat(), dates[-1].isoformat()
        end = today or dt.date.today()
        weeks = {(d.isocalendar()[0], d.isocalendar()[1]) for d in dates}
        monday = dates[0] - dt.timedelta(days=dates[0].weekday())
        while monday <= end:
            iso = monday.isocalendar()
            if (iso[0], iso[1]) not in weeks:
                cadence["weeks_without_interviews"].append(f"{iso[0]}-W{iso[1]:02d}")
            monday += dt.timedelta(days=7)
    segments = {}
    for s in snaps:
        segments[s["segment"] or "(none)"] = segments.get(s["segment"] or "(none)", 0) + 1
    return {"opportunities": ranked, "cadence": cadence, "segments": segments, "issues": issues}


def print_report(result, skipped):
    c = result["cadence"]
    print(f"{c['interviews']} interview(s) from {c['first'] or '?'} to {c['last'] or '?'}")
    print("Segments: " + (", ".join(f"{k} ({v})" for k, v in sorted(result["segments"].items())) or "none"))
    print()
    print("| Opportunity tag | Interviews | Segments | Last heard | Example |")
    print("|---|---|---|---|---|")
    for t in result["opportunities"]:
        ex = t["examples"][0].replace("|", "/")
        print(f"| {t['tag']} | {t['interviews']} | {', '.join(t['segments']) or '-'} | {t['last'] or '-'} | {ex} |")
    print()
    gaps = c["weeks_without_interviews"]
    if gaps:
        shown = ", ".join(gaps[-8:]) + (" ..." if len(gaps) > 8 else "")
        print(f"Weeks without interviews ({len(gaps)}): {shown}")
    else:
        print("An interview every week since the first one.")
    if result["issues"]:
        print("\nChecks:")
        for i in result["issues"]:
            print(f"  {i['file']}: {i['issue']}")
    if skipped:
        print("\nSkipped (not snapshots): " + ", ".join(skipped))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder")
    ap.add_argument("--since", help="only interviews on or after this date (YYYY-MM-DD)")
    ap.add_argument("--segment", help="only snapshots whose Segment contains this text")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--today", help=argparse.SUPPRESS)  # for tests
    args = ap.parse_args(argv)
    folder = pathlib.Path(args.folder)
    if not folder.is_dir():
        print(f"Not a folder: {folder}", file=sys.stderr)
        return 2
    try:
        since = dt.date.fromisoformat(args.since) if args.since else None
        today = dt.date.fromisoformat(args.today) if args.today else None
    except ValueError:
        print("Dates must be YYYY-MM-DD", file=sys.stderr)
        return 2
    snaps, skipped = load(folder, since, args.segment)
    result = analyse(snaps, today)
    if args.json:
        result["skipped"] = skipped
        print(json.dumps(result, indent=2))
    else:
        print_report(result, skipped)
    return 0


if __name__ == "__main__":
    sys.exit(main())
