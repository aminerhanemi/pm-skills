#!/usr/bin/env python3
"""Rank backlog items by cost of delay divided by duration (CD3) and check capacity.

CSV columns (header names are case-insensitive; extra columns are kept):
    id, title, kind, serves, value_per_week, value, urgency, profile, duration_weeks, deadline
  kind            delivery | discovery | health | commitment | request
  serves          the outcome, opportunity or reason the item exists
  value_per_week  cost of delay in money per week  (money mode)
  value, urgency  1-5 each; cost of delay = value x urgency  (score mode, when money is unknown)
  profile         standard | urgent | fixed-date | intangible
  duration_weeks  weeks of team time to ship
  deadline        YYYY-MM-DD, for fixed-date items

Usage:
    python3 cost_of_delay.py backlog.csv [--capacity delivery=60,discovery=20,health=20]
                             [--weeks 12] [--today YYYY-MM-DD] [--csv ranked.csv] [--json]

Standard library only. Exit code 1 if the file can't be ranked (mixed or missing estimates).
"""
import argparse
import csv
import datetime as dt
import json
import sys

KINDS = ("delivery", "discovery", "health", "commitment", "request")
MAX_WEEKS = 6


def num(v):
    v = (v or "").strip().replace(",", "")
    if not v:
        return None
    try:
        return float(v)
    except ValueError:
        return "bad"


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        rows = []
        for n, raw in enumerate(reader, 2):
            r = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
            if not any(r.values()):
                continue
            r["_line"] = n
            rows.append(r)
    return rows


def analyse(rows, capacity=None, weeks=None, today=None):
    today = today or dt.date.today()
    issues, items = [], []
    for r in rows:
        it = {"id": r.get("id") or f"line{r['_line']}", "title": r.get("title", ""), "line": r["_line"],
              "kind": (r.get("kind") or "").lower(), "serves": r.get("serves", ""),
              "profile": (r.get("profile") or "standard").lower(), "deadline": r.get("deadline", ""),
              "money": num(r.get("value_per_week")), "value": num(r.get("value")), "urgency": num(r.get("urgency")),
              "duration": num(r.get("duration_weeks"))}
        tag = f"{it['id']} ({it['title'][:40]})"
        for k in ("money", "value", "urgency", "duration"):
            if it[k] == "bad":
                issues.append(f"{tag}: '{k}' is not a number")
                it[k] = None
        if it["kind"] not in KINDS:
            issues.append(f"{tag}: kind '{it['kind'] or '(empty)'}' should be one of {', '.join(KINDS)}")
        if it["kind"] == "request":
            issues.append(f"{tag}: request not yet turned into a problem; find the need and link it before ranking")
        elif not it["serves"] and it["kind"] != "health":
            issues.append(f"{tag}: doesn't say which outcome, opportunity or commitment it serves")
        if it["duration"] is None:
            issues.append(f"{tag}: no duration_weeks")
        elif it["duration"] <= 0:
            issues.append(f"{tag}: duration must be more than 0")
            it["duration"] = None
        elif it["duration"] > MAX_WEEKS:
            issues.append(f"{tag}: {it['duration']:g} weeks is too big to rank well; slice it")
        for k in ("value", "urgency"):
            if isinstance(it[k], float) and not 1 <= it[k] <= 5:
                issues.append(f"{tag}: {k} should be 1-5")
        if it["profile"] == "fixed-date":
            try:
                d = dt.date.fromisoformat(it["deadline"])
                it["deadline_date"] = d
                if it["duration"]:
                    start = d - dt.timedelta(weeks=it["duration"] * 1.25)  # 25% buffer
                    it["start_by"] = start.isoformat()
                    if start < today:
                        issues.append(f"{tag}: should already have started (start by {start}, with 25% buffer) to meet {d}")
                    elif (start - today).days <= 14:
                        issues.append(f"{tag}: must start within two weeks (by {start}) to meet {d}")
            except ValueError:
                issues.append(f"{tag}: fixed-date item without a valid deadline (YYYY-MM-DD)")
        items.append(it)

    ranked_kinds = ("delivery", "commitment", "health")
    rankable = [i for i in items if i["kind"] in ranked_kinds]
    has_money = [i for i in rankable if isinstance(i["money"], float)]
    has_score = [i for i in rankable if isinstance(i["value"], float) and isinstance(i["urgency"], float)]
    mode, fatal = None, False
    if has_money and has_score and len(has_money) != len(rankable):
        issues.append("some items use money per week and others value x urgency scores; they can't be compared. "
                      "Use one scale for all delivery, commitment and health items")
        fatal = True
    elif has_money:
        mode = "money"
    elif has_score:
        mode = "score"
    for i in rankable:
        cod = i["money"] if mode == "money" else (i["value"] * i["urgency"] if mode == "score" and
                                                    isinstance(i["value"], float) and isinstance(i["urgency"], float) else None)
        if cod is None and mode and i["profile"] != "fixed-date":
            issues.append(f"{i['id']} ({i['title'][:40]}): no cost-of-delay estimate in {mode} mode")
        i["cost_of_delay"] = cod
        i["cd3"] = cod / i["duration"] if cod is not None and i["duration"] else None
    order = sorted(rankable, key=lambda i: (
        0 if i.get("start_by") and (dt.date.fromisoformat(i["start_by"]) - today).days <= 14 else 1,
        -(i["cd3"] if i["cd3"] is not None else -1), i["id"]))
    discovery = [i for i in items if i["kind"] == "discovery"]
    requests = [i for i in items if i["kind"] == "request"]

    cap = None
    if capacity:
        planned = {}
        for i in items:
            if i["kind"] in ("delivery", "discovery", "health", "commitment") and i["duration"]:
                k = "delivery" if i["kind"] == "commitment" else i["kind"]
                planned[k] = planned.get(k, 0) + i["duration"]
        total = sum(planned.values()) or 1
        cap = {"target_pct": capacity, "planned_weeks": planned,
               "planned_pct": {k: round(100 * v / total) for k, v in planned.items()}}
        for k, pct in capacity.items():
            actual = cap["planned_pct"].get(k, 0)
            if abs(actual - pct) >= 10:
                issues.append(f"capacity: {k} is {actual}% of planned work vs a target of {pct:g}%")
        if weeks and total > weeks:
            issues.append(f"capacity: {total:g} weeks of work planned for {weeks:g} weeks available; "
                          f"everything below the cut-off waits")
        if weeks:
            run, cut = 0.0, None
            for idx, i in enumerate(order):
                run += i["duration"] or 0
                if run > weeks and cut is None:
                    cut = idx
            cap["cutoff_index"] = cut
    return {"mode": mode, "fatal": fatal, "order": order, "discovery": discovery, "requests": requests,
            "capacity": cap, "issues": issues}


def fmt(x, money):
    if x is None:
        return "-"
    return f"{x:,.0f}" if money else f"{x:g}"


def print_report(res):
    money = res["mode"] == "money"
    unit = "money/week" if money else "value x urgency"
    print(f"Ranking by CD3 (cost of delay ÷ duration), cost of delay in {unit if res['mode'] else '(no estimates)'}\n")
    print("| Rank | Id | Title | Kind | Profile | Cost of delay | Weeks | CD3 | Start by |")
    print("|---|---|---|---|---|---|---|---|---|")
    cut = (res["capacity"] or {}).get("cutoff_index")
    for n, i in enumerate(res["order"], 1):
        if cut is not None and n - 1 == cut:
            print("| --- | | **capacity cut-off: items below wait** | | | | | | |")
        print(f"| {n} | {i['id']} | {i['title']} | {i['kind']} | {i['profile']} | {fmt(i['cost_of_delay'], money)} | "
              f"{fmt(i['duration'], False)} | {fmt(i['cd3'], money)} | {i.get('start_by', '')} |")
    if res["discovery"]:
        print("\nDiscovery work (ordered by the opportunity tree, not by CD3):")
        for i in res["discovery"]:
            print(f"  - {i['id']} {i['title']} ({fmt(i['duration'], False)} wk)")
    if res["requests"]:
        print("\nRequests waiting to be turned into problems:")
        for i in res["requests"]:
            print(f"  - {i['id']} {i['title']}")
    if res["capacity"]:
        c = res["capacity"]
        print("\nCapacity (share of planned weeks vs target):")
        for k in sorted(set(c["target_pct"]) | set(c["planned_pct"])):
            print(f"  {k:10} planned {c['planned_pct'].get(k, 0):>3}%  target {fmt(c['target_pct'].get(k), False)}%"
                  f"  ({c['planned_weeks'].get(k, 0):g} wk)")
    if res["issues"]:
        print("\nChecks:")
        for x in res["issues"]:
            print(f"  - {x}")


def parse_capacity(s):
    out = {}
    for part in s.split(","):
        k, _, v = part.partition("=")
        out[k.strip().lower()] = float(v.strip().rstrip("%"))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv")
    ap.add_argument("--capacity", help="target shares, e.g. delivery=60,discovery=20,health=20")
    ap.add_argument("--weeks", type=float, help="team-weeks available in the period")
    ap.add_argument("--today", help="YYYY-MM-DD (default: today)")
    ap.add_argument("--csv-out", "--csv", dest="out", help="write the ranked items to a CSV")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        rows = load(args.csv)
        cap = parse_capacity(args.capacity) if args.capacity else None
        today = dt.date.fromisoformat(args.today) if args.today else None
    except (OSError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
    res = analyse(rows, cap, args.weeks, today)
    if args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["rank", "id", "title", "kind", "profile", "cost_of_delay", "duration_weeks", "cd3", "start_by"])
            for n, i in enumerate(res["order"], 1):
                w.writerow([n, i["id"], i["title"], i["kind"], i["profile"], i["cost_of_delay"], i["duration"],
                            round(i["cd3"], 2) if i["cd3"] is not None else "", i.get("start_by", "")])
    if args.json:
        clean = lambda i: {k: (v.isoformat() if isinstance(v, dt.date) else v) for k, v in i.items()}
        print(json.dumps({**res, "order": [clean(i) for i in res["order"]],
                          "discovery": [clean(i) for i in res["discovery"]],
                          "requests": [clean(i) for i in res["requests"]]}, indent=2))
    else:
        print_report(res)
    return 1 if res["fatal"] else 0


if __name__ == "__main__":
    sys.exit(main())
