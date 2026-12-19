#!/usr/bin/env python3
"""Statistics for impact reviews of conversion-type metrics (share of people who did something).

  size     people per group needed to detect a given change
  compare  two groups: rates, difference with a confidence interval, p-value, sample-ratio check
  csv      several metrics at once (primary and guardrails) from a CSV

Usage:
    python3 ab_test.py size --baseline 0.36 --mde 0.05 [--relative] [--alpha 0.05] [--power 0.8] [--ratio 1]
    python3 ab_test.py compare --a 180/500 --b 215/500 [--expected-split 0.5] [--planned 1000] [--alpha 0.05]
    python3 ab_test.py csv results.csv [--alpha 0.05] [--json]

CSV columns: metric, role (primary|guardrail|secondary), direction (higher|lower = which is better),
             a_count, a_total, b_count, b_total, planned_total (optional),
             max_worsening (guardrails: largest acceptable change in the bad direction, in points, e.g. 0.5)
A is the current version (control), B the new one.

Standard library only (Python 3.8+). Two-sided tests with a normal approximation; for very small samples
(fewer than about 10 successes or failures per group) treat results as indicative only.
"""
import argparse
import csv
import json
import math
import sys
from statistics import NormalDist

N = NormalDist()


def parse_frac(s):
    num, _, den = s.partition("/")
    num, den = int(num), int(den)
    if den <= 0 or num < 0 or num > den:
        raise ValueError(f"'{s}' must be successes/total with 0 <= successes <= total")
    return num, den


def sample_size(p1, mde, relative=False, alpha=0.05, power=0.8, ratio=1.0):
    p2 = p1 * (1 + mde) if relative else p1 + mde
    if not 0 < p1 < 1 or not 0 < p2 < 1:
        raise ValueError("baseline and baseline+change must both be between 0 and 1")
    za, zb = N.inv_cdf(1 - alpha / 2), N.inv_cdf(power)
    pbar = (p1 + ratio * p2) / (1 + ratio)
    num = (za * math.sqrt(pbar * (1 - pbar) * (1 + 1 / ratio)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2) / ratio)) ** 2
    n_a = math.ceil(num / (p2 - p1) ** 2)
    return {"baseline": p1, "target": p2, "n_a": n_a, "n_b": math.ceil(n_a * ratio), "total": n_a + math.ceil(n_a * ratio)}


def compare(a, b, alpha=0.05):
    (xa, na), (xb, nb) = a, b
    pa, pb = xa / na, xb / nb
    diff = pb - pa
    pooled = (xa + xb) / (na + nb)
    se0 = math.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    z = diff / se0 if se0 > 0 else 0.0
    p = 2 * (1 - N.cdf(abs(z)))
    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    zc = N.inv_cdf(1 - alpha / 2)
    lo, hi = diff - zc * se, diff + zc * se
    small = min(xa, na - xa, xb, nb - xb) < 10
    return {"rate_a": pa, "rate_b": pb, "diff": diff, "ci": [lo, hi], "relative": (diff / pa) if pa else None,
            "p_value": p, "significant": p < alpha, "small_sample": small, "n_a": na, "n_b": nb}


def srm(na, nb, expected_b=0.5):
    total = na + nb
    ea, eb = total * (1 - expected_b), total * expected_b
    chi = (na - ea) ** 2 / ea + (nb - eb) ** 2 / eb
    p = math.erfc(math.sqrt(chi / 2))  # chi-square with 1 degree of freedom
    return {"observed_b_share": nb / total, "expected_b_share": expected_b, "p_value": p, "mismatch": p < 0.001}


def pct(x, digits=1):
    return f"{100 * x:.{digits}f}%"


def pts(x):
    return f"{100 * x:+.1f} pts"


def describe(r, alpha):
    lo, hi = r["ci"]
    lines = [f"A (current): {pct(r['rate_a'])} of {r['n_a']}",
             f"B (new):     {pct(r['rate_b'])} of {r['n_b']}",
             f"Difference:  {pts(r['diff'])} ({int(100 * (1 - alpha))}% interval {pts(lo)} to {pts(hi)})"
             + (f", {r['relative']:+.1%} relative" if r["relative"] is not None else ""),
             f"p-value:     {r['p_value']:.4f} -> " + ("a difference is shown" if r["significant"] else "no difference shown at this sample size")]
    if r["small_sample"]:
        lines.append("Note: fewer than 10 successes or failures in a group; treat as indicative only.")
    return lines


def run_csv(path, alpha):
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        for n, raw in enumerate(csv.DictReader(fh), 2):
            r = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
            if not r.get("metric"):
                continue
            try:
                a = (int(r["a_count"]), int(r["a_total"]))
                b = (int(r["b_count"]), int(r["b_total"]))
            except (KeyError, ValueError):
                rows.append({"metric": r.get("metric"), "line": n, "error": "a_count, a_total, b_count and b_total must be whole numbers"})
                continue
            res = compare(a, b, alpha)
            role = (r.get("role") or "secondary").lower()
            better_higher = (r.get("direction") or "higher").lower() != "lower"
            res.update({"metric": r["metric"], "role": role, "better": "higher" if better_higher else "lower", "line": n})
            verdict = []
            planned = r.get("planned_total")
            if planned:
                if a[1] + b[1] < int(planned):
                    verdict.append(f"planned sample not reached ({a[1] + b[1]} of {planned}); don't decide yet")
                    res["early"] = True
            good = res["diff"] > 0 if better_higher else res["diff"] < 0
            if role == "guardrail":
                worse = -res["diff"] if better_higher else res["diff"]
                worst_case = -(res["ci"][0]) if better_higher else res["ci"][1]
                limit = r.get("max_worsening")
                if limit:
                    lim = float(limit) / 100
                    if worse > lim:
                        verdict.append(f"GUARDRAIL BROKEN: worse by {100 * worse:.1f} pts (limit {limit} pts)")
                        res["guardrail_broken"] = True
                    elif worst_case > lim:
                        verdict.append(f"guardrail not cleared: could be worse by up to {100 * worst_case:.1f} pts (limit {limit} pts)")
                    else:
                        verdict.append("guardrail held")
                elif res["significant"] and not good:
                    verdict.append("guardrail got worse")
                    res["guardrail_broken"] = True
                else:
                    verdict.append("no significant worsening (set max_worsening for a stricter check)")
            else:
                if res["significant"]:
                    verdict.append("improved" if good else "got worse")
                else:
                    verdict.append("no difference shown")
            res["verdict"] = "; ".join(verdict)
            rows.append(res)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("size")
    s.add_argument("--baseline", type=float, required=True, help="current rate, e.g. 0.36")
    s.add_argument("--mde", type=float, required=True, help="smallest change worth detecting, e.g. 0.05 (= 5 points)")
    s.add_argument("--relative", action="store_true", help="read --mde as a relative change (0.10 = +10%%)")
    s.add_argument("--alpha", type=float, default=0.05)
    s.add_argument("--power", type=float, default=0.8)
    s.add_argument("--ratio", type=float, default=1.0, help="size of group B relative to A (0.1 = B gets a tenth)")
    c = sub.add_parser("compare")
    c.add_argument("--a", required=True, help="control successes/total, e.g. 180/500")
    c.add_argument("--b", required=True, help="new version successes/total")
    c.add_argument("--alpha", type=float, default=0.05)
    c.add_argument("--expected-split", type=float, default=None, help="planned share of people in B, e.g. 0.5")
    c.add_argument("--planned", type=int, help="planned total sample")
    c.add_argument("--json", action="store_true")
    f = sub.add_parser("csv")
    f.add_argument("file")
    f.add_argument("--alpha", type=float, default=0.05)
    f.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    try:
        if args.cmd == "size":
            r = sample_size(args.baseline, args.mde, args.relative, args.alpha, args.power, args.ratio)
            print(f"Baseline {pct(r['baseline'])} -> {pct(r['target'])}: "
                  f"{r['n_a']:,} people in A and {r['n_b']:,} in B ({r['total']:,} in total) "
                  f"for {int(args.power * 100)}% power at alpha {args.alpha}.")
            return 0
        if args.cmd == "compare":
            a, b = parse_frac(args.a), parse_frac(args.b)
            r = compare(a, b, args.alpha)
            out = {"result": r}
            lines = describe(r, args.alpha)
            if args.expected_split is not None:
                m = srm(a[1], b[1], args.expected_split)
                out["sample_ratio"] = m
                lines.append(f"Split:       B has {pct(m['observed_b_share'])} vs planned {pct(m['expected_b_share'])}"
                             + (" -> SAMPLE-RATIO MISMATCH: check assignment and tracking before trusting the result"
                                if m["mismatch"] else " (ok)"))
            if args.planned and a[1] + b[1] < args.planned:
                out["early"] = True
                lines.append(f"Planned sample not reached ({a[1] + b[1]:,} of {args.planned:,}); don't decide yet.")
            print(json.dumps(out, indent=2) if args.json else "\n".join(lines))
            return 0
        rows = run_csv(args.file, args.alpha)
    except (ValueError, OSError, KeyError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        print("| Metric | Role | Better | A | B | Difference (interval) | p | Verdict |")
        print("|---|---|---|---|---|---|---|---|")
        for r in rows:
            if "error" in r:
                print(f"| {r['metric']} | | | | | | | error on line {r['line']}: {r['error']} |")
                continue
            lo, hi = r["ci"]
            print(f"| {r['metric']} | {r['role']} | {r['better']} | {pct(r['rate_a'])} | {pct(r['rate_b'])} | "
                  f"{pts(r['diff'])} ({pts(lo)} to {pts(hi)}) | {r['p_value']:.3f} | {r['verdict']} |")
        if any(r.get("guardrail_broken") for r in rows):
            print("\nAt least one guardrail is broken: don't roll out as is.")
        if any(r.get("early") for r in rows):
            print("\nThe planned sample isn't reached for some metrics: wait before deciding.")
        if any(r.get("small_sample") for r in rows if "error" not in r):
            print("\nSome groups have fewer than 10 successes or failures: indicative only.")
    return 1 if any("error" in r for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
