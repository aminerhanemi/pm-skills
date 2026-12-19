#!/usr/bin/env python3
"""Compute TAM (and optional SAM/SOM) ranges bottom-up, with a top-down cross-check,
and flag inputs that have no evidence label or no source.

CSV columns (one market per row):
  market, kind (beachhead|follow-on), users_low, users_high, users_label, users_source,
  arpu_low, arpu_high, arpu_label, arpu_source, sam_share, som_share, topdown_total, topdown_share
Labels: fact, research, estimate, assumption, unknown. Shares are fractions (0.15 = 15%).

Usage:
    python3 market_size.py sizing.csv [--json] [--currency USD]

Standard library only.
"""
import argparse
import csv
import json
import sys

LABELS = ("fact", "research", "estimate", "assumption", "unknown")
NEEDS_SOURCE = ("fact", "research")


def num(v, name, issues, market):
    v = (v or "").strip().replace(",", "").replace("_", "")
    if not v:
        return None
    try:
        return float(v)
    except ValueError:
        issues.append(f"{market}: {name} '{v}' is not a number")
        return None


def money(x, cur):
    if x is None:
        return "-"
    for div, suf in ((1e9, "bn"), (1e6, "m"), (1e3, "k")):
        if abs(x) >= div:
            return f"{cur}{x / div:,.1f}{suf}"
    return f"{cur}{x:,.0f}"


def analyse(rows):
    out, issues = [], []
    for r in rows:
        m = r.get("market") or "(unnamed)"
        kind = (r.get("kind") or "beachhead").lower()
        ul, uh = num(r.get("users_low"), "users_low", issues, m), num(r.get("users_high"), "users_high", issues, m)
        al, ah = num(r.get("arpu_low"), "arpu_low", issues, m), num(r.get("arpu_high"), "arpu_high", issues, m)
        uh = uh if uh is not None else ul
        ah = ah if ah is not None else al
        for part in ("users", "arpu"):
            label = (r.get(f"{part}_label") or "").lower()
            source = (r.get(f"{part}_source") or "").strip()
            what = "end-user count" if part == "users" else "revenue per end user"
            if label not in LABELS:
                issues.append(f"{m}: {what} has no valid label ({', '.join(LABELS)})")
            elif label in NEEDS_SOURCE and not source:
                issues.append(f"{m}: {what} labelled '{label}' but no source; add source and date or relabel")
            elif label in ("assumption", "unknown"):
                issues.append(f"{m}: {what} is an {label}; the TAM is only as good as this input")
        if None in (ul, al):
            issues.append(f"{m}: missing users_low or arpu_low; cannot compute")
            continue
        if ul > uh or al > ah:
            issues.append(f"{m}: a low value is above its high value")
        tam = (ul * al, uh * ah)
        row = {"market": m, "kind": kind, "users": (ul, uh), "arpu": (al, ah), "tam": tam,
               "spread": (tam[1] / tam[0]) if tam[0] else None}
        sam_s = num(r.get("sam_share"), "sam_share", issues, m)
        som_s = num(r.get("som_share"), "som_share", issues, m)
        for n in ("sam_s", "som_s"):
            v = locals()[n]
            if v is not None and not 0 < v <= 1:
                issues.append(f"{m}: {n.replace('_s', '_share')} must be a fraction between 0 and 1")
        sam_s = sam_s if sam_s is not None and 0 < sam_s <= 1 else None
        som_s = som_s if som_s is not None and 0 < som_s <= 1 else None
        if sam_s is not None:
            row["sam"] = (tam[0] * sam_s, tam[1] * sam_s)
            if som_s is not None:
                row["som"] = (row["sam"][0] * som_s, row["sam"][1] * som_s)
        elif som_s is not None:
            issues.append(f"{m}: som_share given without sam_share")
        tdt, tds = num(r.get("topdown_total"), "topdown_total", issues, m), num(r.get("topdown_share"), "topdown_share", issues, m)
        if tdt is not None and tds is not None:
            td = tdt * tds
            row["topdown"] = td
            mid = (tam[0] * tam[1]) ** 0.5
            ratio = td / mid if mid else None
            row["topdown_ratio"] = ratio
            if ratio and (ratio > 3 or ratio < 1 / 3):
                issues.append(f"{m}: top-down ({td:,.0f}) and bottom-up (~{mid:,.0f}) differ more than 3x; explain before using either")
        if row["spread"] and row["spread"] > 5:
            issues.append(f"{m}: high/low TAM differ {row['spread']:.0f}x; narrow the most uncertain input with research")
        out.append(row)
    beach = [r for r in out if r["kind"] == "beachhead"]
    if len(beach) > 1:
        issues.append(f"{len(beach)} beachhead rows; a venture should have one beachhead")
    return out, issues


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv")
    ap.add_argument("--currency", default="$")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        with open(args.csv, newline="", encoding="utf-8") as fh:
            rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(fh)]
    except OSError as e:
        print(f"Cannot read {args.csv}: {e}", file=sys.stderr)
        return 2
    out, issues = analyse(rows)
    if args.json:
        print(json.dumps({"markets": out, "issues": issues}, indent=2))
        return 0
    c = args.currency
    print("| Market | Kind | End users | Revenue / user / yr | TAM (annual) | SAM | SOM | Top-down check |")
    print("|---|---|---|---|---|---|---|---|")
    for r in out:
        rng = lambda t: f"{money(t[0], c)}–{money(t[1], c)}" if t else "-"
        users = f"{r['users'][0]:,.0f}–{r['users'][1]:,.0f}"
        td = money(r.get("topdown"), c) + (f" ({r['topdown_ratio']:.1f}x bottom-up)" if r.get("topdown_ratio") else "") if r.get("topdown") else "-"
        print(f"| {r['market']} | {r['kind']} | {users} | {rng(r['arpu'])} | {rng(r['tam'])} | {rng(r.get('sam'))} | {rng(r.get('som'))} | {td} |")
    follow = [r for r in out if r["kind"] != "beachhead"]
    if follow:
        lo = sum(r["tam"][0] for r in follow)
        hi = sum(r["tam"][1] for r in follow)
        print(f"\nFollow-on markets together: {money(lo, c)}–{money(hi, c)} (shown separately; don't add to the beachhead TAM)")
    print("\nAll TAM figures are [Estimate]s: end users × annual revenue per end user. SAM/SOM are an adaptation, not Aulet's method.")
    if issues:
        print("\nChecks:")
        for i in issues:
            print(f"  - {i}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
