#!/usr/bin/env python3
"""Check an outcome roadmap and produce views for different audiences.

Reads a roadmap written from templates/roadmap.md: sections "## Now", "## Next", "## Later",
one "### <problem or theme>" per item with "- Field: value" lines.

Usage:
    python3 roadmap.py check product/roadmap.md [--teams N] [--json]
    python3 roadmap.py view  product/roadmap.md --audience team|leadership|sales

Standard library only. "check" exits 1 if there are errors.
"""
import argparse
import json
import re
import sys

HORIZONS = ("now", "next", "later")
STAGES = ("exploring", "early access", "limited rollout", "available to all")
SALES_STAGES = ("limited rollout", "available to all")
DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2}|(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? \d{1,2}|q[1-4]\b|h[12]\b)", re.I)
FEATURE_WORDS = re.compile(r"^(add|build|launch|ship|release|implement|integrate|create|new|v\d|version)\b|\b(feature|redesign|app|integration|dashboard|module)\b", re.I)
FIELD = re.compile(r"^\s*[-*]\s+([A-Za-z][A-Za-z -]*?)\s*:\s*(.*)$")
PLACEHOLDER = re.compile(r"<[^>]*>")


def parse(text):
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    items, horizon, cur = [], None, None
    for n, line in enumerate(text.splitlines(), 1):
        m = re.match(r"^##\s+(.*?)\s*$", line)
        if m and not line.startswith("###"):
            h = m.group(1).strip().lower()
            horizon = h if h in HORIZONS else None
            cur = None
            continue
        m = re.match(r"^###\s+(.*?)\s*$", line)
        if m:
            cur = {"title": m.group(1), "horizon": horizon, "line": n, "fields": {}} if horizon else None
            if cur:
                items.append(cur)
            continue
        m = FIELD.match(line)
        if m and cur is not None:
            cur["fields"][m.group(1).strip().lower()] = m.group(2).strip()
    return items


def empty(v):
    return not v or bool(PLACEHOLDER.fullmatch(v.strip()))


def is_commitment(item):
    c = item["fields"].get("commitment", "").strip().lower()
    return bool(c) and c not in ("none", "no", "n/a", "-") and not PLACEHOLDER.fullmatch(c)


def check(items, teams=None):
    out = []

    def add(level, item, msg):
        out.append({"level": level, "line": item["line"] if item else None,
                    "item": item["title"] if item else "", "message": msg})

    if not items:
        add("error", None, "no items found under '## Now', '## Next' or '## Later'")
    for it in items:
        f, h = it["fields"], it["horizon"]
        if PLACEHOLDER.search(it["title"]):
            add("warning", it, "title still has a <placeholder>")
        if FEATURE_WORDS.search(it["title"]):
            add("warning", it, "title reads like a feature; name the problem or theme instead")
        if h in ("now", "next") and empty(f.get("outcome")):
            add("error", it, "no outcome; every now/next item says which metric it should move")
        if empty(f.get("strategy")):
            add("warning", it, "no link to a strategic intent or initiative")
        stage = f.get("stage", "").lower()
        if h == "now":
            if empty(stage):
                add("error", it, "no stage")
            elif stage not in STAGES:
                add("warning", it, f"stage '{stage}' is not one of: {', '.join(STAGES)}")
            if empty(f.get("hypothesis")):
                add("warning", it, "no hypothesis (we believe ... will ... because ...)")
        conf = f.get("confidence", "").lower()
        if empty(conf):
            add("warning", it, "no confidence level")
        elif not re.search(r"\bbecause\b", conf) and h != "later":
            add("info", it, "confidence without a reason ('because ...')")
        if h == "later" and conf.startswith("high"):
            add("info", it, "high confidence on a 'later' item; is it really later?")
        if is_commitment(it):
            if not re.search(r"\d{4}-\d{2}-\d{2}", f.get("commitment", "")):
                add("error", it, "commitment without a date (YYYY-MM-DD)")
            if stage == "exploring":
                add("warning", it, "committed while still exploring; commit after enough discovery to know feasibility and size")
        for key, val in f.items():
            if key in ("commitment",):
                continue
            if DATE.search(val) and not is_commitment(it):
                add("warning", it, f"date in '{key}' on an item that isn't a commitment; dates are for commitments only")
                break
        if DATE.search(it["title"]) and not is_commitment(it):
            add("warning", it, "date in the title of an item that isn't a commitment")
    now = [i for i in items if i["horizon"] == "now"]
    if teams and len(now) > teams:
        add("warning", None, f"{len(now)} items in Now for {teams} team(s); each team should pursue one target at a time")
    commits = [i for i in items if is_commitment(i)]
    if items and len(commits) > max(1, len(items) // 3):
        add("warning", None, f"{len(commits)} of {len(items)} items are commitments; the roadmap is turning back into a date plan")
    return out


def view(items, audience):
    lines = []
    if audience == "sales":
        lines += ["# What we're working on", ""]
        avail = [i for i in items if i["fields"].get("stage", "").lower() in SALES_STAGES]
        if avail:
            lines += ["## Available or rolling out", ""]
            for i in avail:
                stage = i["fields"].get("stage", "").lower()
                desc = i["fields"].get("customer-facing") or i["title"]
                lines.append(f"- {desc} ({'available to all' if stage == 'available to all' else 'rolling out'})")
            lines.append("")
        # Undated commitments aren't shown to customers until they have a date.
        commits = [i for i in items if is_commitment(i) and i not in avail
                   and re.search(r"\d{4}-\d{2}-\d{2}", i["fields"]["commitment"])]
        if commits:
            lines += ["## Committed", ""]
            for i in commits:
                desc = i["fields"].get("customer-facing") or i["title"]
                date = re.search(r"\d{4}-\d{2}-\d{2}", i["fields"]["commitment"])
                lines.append(f"- {desc} (by {date.group(0)})")
            lines.append("")
        explore = [i for i in items if i["horizon"] in ("now", "next") and i not in avail and i not in commits
                   and not is_commitment(i)]
        if explore:
            lines += ["## Problems we're exploring (no dates, may change)", ""]
            for i in explore:
                lines.append(f"- {i['fields'].get('customer-facing') or i['title']}")
            lines.append("")
        lines.append("Only items above are confirmed for customer conversations. Please don't share internal hypotheses or dates beyond the committed ones.")
        return "\n".join(lines)
    lines += [f"# Roadmap ({audience} view)", ""]
    for h in HORIZONS:
        sel = [i for i in items if i["horizon"] == h]
        if not sel:
            continue
        lines += [f"## {h.capitalize()}", ""]
        for i in sel:
            f = i["fields"]
            if audience == "leadership":
                parts = [f"**{i['title']}**"]
                for k in ("outcome", "strategy", "stage", "confidence"):
                    if f.get(k) and not empty(f.get(k)):
                        parts.append(f"{k}: {f[k]}")
                if is_commitment(i):
                    parts.append(f"commitment: {f['commitment']}")
                lines.append("- " + "; ".join(parts))
            else:
                lines.append(f"### {i['title']}")
                for k, v in f.items():
                    lines.append(f"- {k.capitalize()}: {v}")
                lines.append("")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("file")
    c.add_argument("--teams", type=int, help="number of product teams, to check the Now column")
    c.add_argument("--json", action="store_true")
    v = sub.add_parser("view")
    v.add_argument("file")
    v.add_argument("--audience", choices=("team", "leadership", "sales"), required=True)
    args = ap.parse_args(argv)
    try:
        with open(args.file, encoding="utf-8") as fh:
            items = parse(fh.read())
    except OSError as e:
        print(f"Cannot read {args.file}: {e}", file=sys.stderr)
        return 2
    if args.cmd == "view":
        print(view(items, args.audience))
        return 0
    findings = check(items, args.teams)
    errors = sum(1 for f in findings if f["level"] == "error")
    if args.json:
        print(json.dumps({"items": items, "findings": findings}, indent=2))
    else:
        counts = {h: sum(1 for i in items if i["horizon"] == h) for h in HORIZONS}
        print(f"{args.file}: now {counts['now']}, next {counts['next']}, later {counts['later']}, "
              f"commitments {sum(1 for i in items if is_commitment(i))}")
        order = {"error": 0, "warning": 1, "info": 2}
        for f in sorted(findings, key=lambda f: (order[f["level"]], f["line"] or 0)):
            loc = f"line {f['line']}" if f["line"] else "roadmap"
            item = f" {f['item']}:" if f["item"] else ""
            print(f"  {f['level'].upper():7} {loc:9}{item} {f['message']}")
        print(f"{errors} error(s), {sum(1 for f in findings if f['level'] == 'warning')} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
