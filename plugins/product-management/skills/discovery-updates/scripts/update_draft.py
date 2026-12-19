#!/usr/bin/env python3
"""Draft a stakeholder update from recent changes in the shared product folder.

Looks in the folder (default layout of the product-management skills) for:
  outcomes.md            Period, the first key result, the latest check-in row
  opportunity-tree.md    the {target} opportunity and its solutions
  interviews/*.md        snapshots since the date, most frequent opportunity tags
  tests/*.md             tests run since the date, with verdict and decision
  impact/*.md            impact reviews since the date, with decision
  roadmap.md             change-log rows and commitments
  briefs/*.md            decision-log rows since the date
Missing files are skipped. Nothing is changed; the draft is printed.

Usage:
    python3 update_draft.py product --since 2027-01-01 [--audience weekly|leadership|company]

Standard library only.
"""
import argparse
import datetime as dt
import pathlib
import re
import sys

DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
PH = re.compile(r"<[^>]*>")


def read(p):
    try:
        return re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8"), flags=re.S)
    except OSError:
        return None


def field(text, name):
    m = re.search(rf"^\s*(?:[-*]\s+)?{name}\s*:\s*(.+)$", text, re.M | re.I)
    v = m.group(1).strip() if m else ""
    return "" if not v or PH.fullmatch(v) else v


def table_rows(text, heading):
    m = re.search(rf"^##\s+{heading}\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S | re.I)
    if not m:
        return []
    rows = []
    for line in m.group(1).splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s|:-]+\|?$", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if any(c and not PH.fullmatch(c) for c in cells):
                rows.append(cells)
    return rows[1:] if rows else []  # drop header


def as_date(s):
    m = DATE.search(s or "")
    try:
        return dt.date.fromisoformat(m.group(1)) if m else None
    except ValueError:
        return None


def gather(folder, since):
    g = {"outcome": None, "checkin": None, "period": None, "target": None, "solutions": [], "interviews": 0,
         "tags": {}, "tests": [], "impact": [], "roadmap_changes": [], "commitments": [], "decisions": []}
    t = read(folder / "outcomes.md")
    if t:
        g["period"] = field(t, "Period")
        m = re.search(r"^###\s+(?:KR|Key result|Outcome)\b[^:]*:\s*(.+)$", t, re.M | re.I)
        if m and not PH.search(m.group(1)):
            g["outcome"] = m.group(1).strip()
        rows = table_rows(t, "Check-ins")
        if rows:
            g["checkin"] = rows[-1]
    t = read(folder / "opportunity-tree.md")
    if t:
        lines = t.splitlines()
        for i, line in enumerate(lines):
            if "{target}" in line.lower():
                g["target"] = re.sub(r"\s*\{target\}|\[[^\]]*\]|\(n=\d+\)|^\s*[-*]\s+O:\s*", "", line, flags=re.I).strip()
                indent = len(line) - len(line.lstrip())
                for nxt in lines[i + 1:]:
                    if nxt.strip() and len(nxt) - len(nxt.lstrip()) <= indent:
                        break
                    m = re.match(r"^\s*[-*]\s+S:\s*(.+)$", nxt)
                    if m:
                        g["solutions"].append(m.group(1).strip())
                break
    for p in sorted((folder / "interviews").glob("*.md")) if (folder / "interviews").is_dir() else []:
        t = read(p) or ""
        d = as_date(field(t, "Date")) or as_date(p.name)
        if "## Opportunities" not in t or not d or d < since:
            continue
        g["interviews"] += 1
        sec = t.split("## Opportunities", 1)[1].split("\n## ", 1)[0]
        for tag in set(re.findall(r"^\s*[-*]\s+\[([^\]]+)\]", sec, re.M)):
            g["tags"][tag.lower()] = g["tags"].get(tag.lower(), 0) + 1
    for p in sorted((folder / "tests").glob("*.md")) if (folder / "tests").is_dir() else []:
        t = read(p) or ""
        run = as_date(field(t, "Date run"))
        if not run or run < since or not field(t, "Result"):
            continue
        title = re.search(r"^#\s*(?:Test:\s*)?(.+)$", t, re.M)
        g["tests"].append({"title": title.group(1).strip() if title else p.stem, "result": field(t, "Result"),
                           "verdict": field(t, "Verdict"), "decision": field(t, "Decision"), "file": p.name})
    for p in sorted((folder / "impact").glob("*.md")) if (folder / "impact").is_dir() else []:
        t = read(p) or ""
        d = as_date(p.name) or as_date(t)
        dec = ""
        if "## Readout" in t:
            dec = field(t.split("## Readout", 1)[1], "Decision")
            d = as_date(t.split("## Readout", 1)[1].splitlines()[0]) or d
        if not dec or (d and d < since):
            continue
        title = re.search(r"^#\s*(?:Impact review:\s*)?(.+)$", t, re.M)
        g["impact"].append({"title": title.group(1).strip() if title else p.stem, "decision": dec, "file": p.name})
    t = read(folder / "roadmap.md")
    if t:
        g["roadmap_changes"] = [r for r in table_rows(t, "Change log") if (as_date(r[0]) or dt.date.min) >= since]
        g["commitments"] = table_rows(t, "Commitments")
    for p in sorted((folder / "briefs").glob("*.md")) if (folder / "briefs").is_dir() else []:
        t = read(p) or ""
        for r in table_rows(t, "Decisions and open questions"):
            if (as_date(r[0]) or dt.date.min) >= since:
                g["decisions"].append((p.stem, r))
    return g


def draft(g, audience, since, today):
    title = {"weekly": "Weekly", "leadership": "Leadership", "company": "Company learning"}[audience]
    out = [f"# {title} update, {today.isoformat()} (since {since.isoformat()})", "",
           "**In short:** <write the one or two things the reader most needs>", ""]
    if audience != "company":
        out += ["## Outcome"]
        if g["outcome"]:
            out.append(f"{g['outcome']}" + (f" ({g['period']})" if g["period"] else ""))
            if g["checkin"]:
                c = g["checkin"] + [""] * 6
                out.append(f"Latest check-in {c[0]}: value {c[2] or '?'}, confidence {c[3] or '?'}. {c[4]}".strip())
        else:
            out.append("<no outcome found in outcomes.md>")
        if g["target"]:
            out.append(f"Working on: \"{g['target']}\"" +
                       (f", testing {len(g['solutions'])} solutions: " + "; ".join(g["solutions"]) if g["solutions"] else ""))
        out.append("")
    out += ["## What we learned"]
    if g["interviews"]:
        top = sorted(g["tags"].items(), key=lambda kv: -kv[1])[:3]
        out.append(f"- {g['interviews']} customer interview(s)" +
                   (": most mentioned " + ", ".join(f"{k} ({v})" for k, v in top) if top else "") +
                   ". <add one quote that matters>")
    for t in g["tests"]:
        out.append(f"- Test \"{t['title']}\": {t['result']}" + (f" -> {t['verdict']}" if t["verdict"] else "") +
                   (f". Next: {t['decision']}" if t["decision"] and audience != "company" else ""))
    for i in g["impact"]:
        out.append(f"- Impact of \"{i['title']}\": {i['decision']}")
    if not (g["interviews"] or g["tests"] or g["impact"]):
        out.append("- <nothing recorded since the date; say what the team did and learned>")
    out.append("")
    if audience != "company":
        decided = [f"- {d[1][1]} ({d[0]})" for d in g["decisions"] if len(d[1]) > 1]
        decided += [f"- Roadmap: {r[1]}" + (f" because {r[2]}" if len(r) > 2 and r[2] else "") for r in g["roadmap_changes"]]
        out += ["## What we decided"] + (decided or ["- <none recorded>"]) + [""]
        out += ["## Next", "- <what we test or build next, and why>", "", "## Needed from you", "- <decision or input, by when>", ""]
    if audience == "leadership" and g["commitments"]:
        out += ["## Commitments", "| Deliverable | Date | Status |", "|---|---|---|"]
        for c in g["commitments"]:
            c = c + [""] * 5
            out.append(f"| {c[0]} | {c[1]} | {c[4]} |")
        out.append("")
    if audience == "company":
        out += ["## What we'll try next", "- <one line>", ""]
    out.append("<!-- Draft generated from the product folder. Check every number, add the story, cut what this audience doesn't need. -->")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder", help="the product folder, e.g. product")
    ap.add_argument("--since", required=True, help="YYYY-MM-DD")
    ap.add_argument("--audience", choices=("weekly", "leadership", "company"), default="weekly")
    ap.add_argument("--today", help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    folder = pathlib.Path(args.folder)
    if not folder.is_dir():
        print(f"Not a folder: {folder}", file=sys.stderr)
        return 2
    try:
        since = dt.date.fromisoformat(args.since)
        today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    except ValueError:
        print("Dates must be YYYY-MM-DD", file=sys.stderr)
        return 2
    print(draft(gather(folder, since), args.audience, since, today))
    return 0


if __name__ == "__main__":
    sys.exit(main())
