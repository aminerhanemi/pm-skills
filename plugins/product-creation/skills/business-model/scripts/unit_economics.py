#!/usr/bin/env python3
"""Lifetime value (LTV), cost of customer acquisition (CoCA), LTV:CoCA and payback, for low and high cases.

LTV is computed as the present value of the gross profit an average new customer brings
over `years` (default 5): one-time revenue in year 0 (plus repeat one-time purchases every
`product_life_years`, by `repurchase_rate`), recurring and upsell revenue in years 1..N weighted by
retention^(t-1) for the share of customers still paying, all discounted by (1 + cost_of_capital)^t.

Input: a JSON file (see references/methodology.md#script-input). Keys per case:
  one_time, one_time_margin, annual_recurring, recurring_margin, annual_upsell, upsell_margin,
  retention, cost_of_capital, product_life_years, repurchase_rate, coca
Optional "labels": {"retention": "assumption", ...} to record evidence labels per input.

Usage:
    python3 unit_economics.py economics.json [--json]

Standard library only.
"""
import argparse
import json
import sys

KEYS = ("one_time", "one_time_margin", "annual_recurring", "recurring_margin", "annual_upsell", "upsell_margin",
        "retention", "cost_of_capital", "product_life_years", "repurchase_rate", "coca")
FRACTIONS = ("one_time_margin", "recurring_margin", "upsell_margin", "retention", "repurchase_rate")
LABELS = ("fact", "research", "estimate", "assumption", "unknown")


def ltv(c, years):
    r = c.get("cost_of_capital", 0.0)
    ret = c.get("retention", 1.0)
    rows, total, cumulative, payback_year = [], 0.0, 0.0, None
    life = c.get("product_life_years") or 0
    for t in range(0, years + 1):
        alive = ret ** (t - 1) if t >= 1 else 1.0
        profit = 0.0
        if t == 0:
            profit += c.get("one_time", 0) * c.get("one_time_margin", 0)
        elif life and t % int(life) == 0:
            profit += c.get("one_time", 0) * c.get("one_time_margin", 0) * c.get("repurchase_rate", 0) * alive
        if t >= 1:
            profit += alive * (c.get("annual_recurring", 0) * c.get("recurring_margin", 0)
                               + c.get("annual_upsell", 0) * c.get("upsell_margin", 0))
        pv = profit / (1 + r) ** t
        total += pv
        cumulative += profit
        if payback_year is None and c.get("coca") and cumulative >= c["coca"]:
            payback_year = t
        rows.append({"year": t, "share_paying": round(alive, 3), "gross_profit": profit, "present_value": pv})
    return total, rows, payback_year


def payback_months(c):
    """Months of gross profit from a newly acquired customer to recover CoCA (ignoring churn within year 1)."""
    monthly = (c.get("annual_recurring", 0) * c.get("recurring_margin", 0) + c.get("annual_upsell", 0) * c.get("upsell_margin", 0)) / 12
    upfront = c.get("one_time", 0) * c.get("one_time_margin", 0)
    coca = c.get("coca")
    if not coca:
        return None
    remaining = coca - upfront
    if remaining <= 0:
        return 0.0
    return remaining / monthly if monthly > 0 else None


def check(case, name, labels):
    issues = []
    for k, v in case.items():
        if k not in KEYS:
            issues.append(f"{name}: unknown key '{k}'")
        elif not isinstance(v, (int, float)):
            issues.append(f"{name}: '{k}' must be a number")
        elif k in FRACTIONS and not 0 <= v <= 1:
            issues.append(f"{name}: '{k}' must be a fraction between 0 and 1")
        elif v < 0:
            issues.append(f"{name}: '{k}' is negative")
    if case.get("retention", 1) >= 0.99 and case.get("annual_recurring"):
        issues.append(f"{name}: retention of ~100% is unrealistic for a new product; use a measured or conservative rate")
    if not case.get("cost_of_capital"):
        issues.append(f"{name}: no cost_of_capital; profits are not discounted (new ventures face a high cost of capital)")
    if "coca" not in case:
        issues.append(f"{name}: no coca; cannot compare LTV with acquisition cost")
    for k in ("retention", "coca", "annual_recurring"):
        lab = (labels.get(k) or "").lower()
        if k in case and lab not in LABELS:
            issues.append(f"{name}: no evidence label for '{k}' (add labels: fact/research/estimate/assumption/unknown)")
    return issues


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        with open(args.file, encoding="utf-8") as fh:
            spec = json.load(fh)
    except (OSError, ValueError) as e:
        print(f"Cannot read {args.file}: {e}", file=sys.stderr)
        return 2
    years = int(spec.get("years", 5))
    cur = spec.get("currency", "$")
    cases = spec.get("cases") or {"base": {k: v for k, v in spec.items() if k in KEYS}}
    labels = spec.get("labels", {})
    base = cases.get("low") or next(iter(cases.values()))
    results, issues = {}, []
    for name, case in cases.items():
        merged = {**base, **case} if name != "low" else dict(case)
        issues += check(merged, name, labels)
        if any(i.startswith(f"{name}: '") and "must be" in i for i in issues):
            continue
        value, rows, pb_year = ltv(merged, years)
        coca = merged.get("coca")
        results[name] = {"ltv": value, "coca": coca, "ratio": (value / coca) if coca else None,
                         "payback_months": payback_months(merged), "cumulative_payback_year": pb_year, "years": rows}
    if args.json:
        print(json.dumps({"results": results, "issues": issues}, indent=2))
        return 0
    print(f"| Case | LTV (PV of gross profit, {years} yrs) | CoCA | LTV:CoCA | Payback |")
    print("|---|---|---|---|---|")
    for name, r in results.items():
        ratio = f"{r['ratio']:.1f}:1" if r["ratio"] is not None else "-"
        pb = f"{r['payback_months']:.0f} months" if r["payback_months"] is not None else "never (no recurring profit)"
        coca = f"{cur}{r['coca']:,.0f}" if r["coca"] else "-"
        print(f"| {name} | {cur}{r['ltv']:,.0f} | {coca} | {ratio} | {pb} |")
    for name, r in results.items():
        if r["ratio"] is not None:
            if r["ratio"] < 1:
                print(f"\n{name}: LTV below CoCA; each customer loses money. Change price, model, retention, channel or segment.")
            elif r["ratio"] < 3:
                print(f"\n{name}: LTV:CoCA under 3:1 (the rule of thumb Aulet relays from David Skok); little room for error.")
    print("\nAll results are [Estimate]s; they are only as good as the labelled inputs.")
    if issues:
        print("\nChecks:")
        for i in issues:
            print(f"  - {i}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
