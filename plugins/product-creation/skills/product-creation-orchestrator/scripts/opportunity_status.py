#!/usr/bin/env python3
"""Report the stage of a product idea from the files in the product/ folder, count evidence labels,
and flag inconsistencies between artifacts. Read-only.

Usage:
    python3 opportunity_status.py product [--json]

Standard library only.
"""
import argparse
import csv
import json
import pathlib
import re
import sys

LABELS = ("Fact", "Research", "Estimate", "Assumption", "Hypothesis", "Unknown")
ARTIFACTS = [
    ("market-research.md", 1), ("customer-profile.md", 2), ("conversations", 2), ("competitive-alternatives.md", 2),
    ("value-proposition.md", 3), ("positioning.md", 3), ("strategy-kernel.md", 3), ("advantage.md", 3),
    ("acquisition.md", 4), ("business-model.md", 4),
    ("assumption-map.csv", 5), ("experiments", 5), ("validation-report.md", 5), ("mvbp.md", 6),
]
STAGE_NAMES = {0: "idea", 1: "beachhead chosen", 2: "customer and problem evidenced", 3: "value and positioning defined",
               4: "business model shaped", 5: "key hypotheses tested", 6: "MVBP defined"}
PH = re.compile(r"<[^>]+>")


def read(p):
    try:
        return re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8"), flags=re.S)
    except OSError:
        return ""


def labels(text):
    return {l: len(re.findall(rf"\[{l}\b", text)) for l in LABELS}


def filled(text):
    """Rough share of non-placeholder content."""
    lines = [l for l in text.splitlines() if l.strip() and not l.startswith("#") and not set(l.strip()) <= set("|-: ")]
    if not lines:
        return 0.0
    real = [l for l in lines if not PH.search(l) and re.search(r"[A-Za-z0-9]{3}", re.sub(r"\|", "", l))]
    return len(real) / len(lines)


def first(pattern, text):
    m = re.search(pattern, text, re.M | re.I)
    v = m.group(1).strip().strip("*").strip() if m else ""
    return "" if PH.fullmatch(v or "<>") or not v else v


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    root = pathlib.Path(args.folder)
    if not root.is_dir():
        print(f"Not a folder: {root} (no product files yet: stage 0, start with intake)", file=sys.stderr)
        return 2
    status, texts, issues = [], {}, []
    for name, stage in ARTIFACTS:
        p = root / name
        if p.is_dir():
            files = [f for f in p.glob("*.md")]
            text = "\n".join(read(f) for f in files)
            state = "missing" if not files else "present"
            detail = f"{len(files)} file(s)"
        elif p.exists():
            text = read(p)
            share = filled(text) if p.suffix == ".md" else 1.0
            state = "draft" if share < 0.6 else "present"
            detail = f"{share:.0%} filled" if p.suffix == ".md" else "csv"
        else:
            text, state, detail = "", "missing", ""
        texts[name] = text
        lab = labels(text)
        weak = lab["Assumption"] + lab["Unknown"]
        strong = lab["Fact"] + lab["Research"]
        if state != "missing" and name.endswith(".md") and strong == 0 and weak > 0:
            state = "assumption-only"
        status.append({"artifact": name, "stage": stage, "state": state, "detail": detail, "labels": lab})

    # stage = highest stage whose artifacts (and all earlier) are present with some evidence
    stage = 0
    for s in range(1, 7):
        needed = [a for a in status if a["stage"] == s]
        core = {1: ["market-research.md"], 2: ["customer-profile.md", "conversations"], 3: ["value-proposition.md"],
                4: ["business-model.md"], 5: ["validation-report.md"], 6: ["mvbp.md"]}[s]
        ok = all(next(a for a in needed if a["artifact"] == c)["state"] == "present" for c in core)
        if ok and stage == s - 1:
            stage = s

    # consistency checks
    mr = texts.get("market-research.md", "")
    beach = first(r"^Beachhead:\s*(.+)$", mr)
    for name in ("customer-profile.md", "positioning.md", "mvbp.md"):
        t = texts.get(name, "")
        if beach and t:
            key = [w for w in re.findall(r"[a-z0-9-]{5,}", beach.lower())][:3]
            if key and not any(k in t.lower() for k in key):
                issues.append(f"{name} doesn't seem to mention the beachhead ('{beach[:60]}')")
    if (root / "assumption-map.csv").exists():
        try:
            with open(root / "assumption-map.csv", newline="", encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
            refuted = [r.get("id", "?") for r in rows if (r.get("status") or "").lower() == "refuted"]
            untested_critical = [r.get("id", "?") for r in rows if (r.get("status") or "untested").lower() == "untested"
                                 and (r.get("importance") or "0").strip()[:1] in ("4", "5")
                                 and (r.get("evidence") or "9").strip()[:1] in ("1", "2")]
            if refuted:
                issues.append(f"refuted hypotheses {', '.join(refuted)}: check no artifact still relies on them")
            if untested_critical and texts.get("mvbp.md"):
                issues.append(f"MVBP defined while critical hypotheses are untested: {', '.join(untested_critical)}")
        except (OSError, csv.Error) as e:
            issues.append(f"assumption-map.csv unreadable: {e}")
    if texts.get("business-model.md") and not texts.get("acquisition.md"):
        issues.append("business model without an acquisition map: CoCA has no basis")
    if texts.get("positioning.md") and not texts.get("competitive-alternatives.md"):
        issues.append("positioning without competitive-alternatives.md: alternatives may be untested assumptions")
    if texts.get("mvbp.md") and not texts.get("validation-report.md"):
        issues.append("MVBP defined without a validation report")
    later_without_earlier = [a["artifact"] for a in status if a["state"] != "missing" and a["stage"] > stage + 1]
    if later_without_earlier:
        issues.append("later-stage artifacts exist before earlier evidence: " + ", ".join(later_without_earlier))

    result = {"stage": stage, "stage_name": STAGE_NAMES[stage], "beachhead": beach, "artifacts": status, "issues": issues}
    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"Stage {stage}: {STAGE_NAMES[stage]}" + (f"  |  Beachhead: {beach}" if beach else ""))
    print("\n| Artifact | Stage | State | Detail | Fact | Research | Estimate | Assumption | Hypothesis | Unknown |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for a in status:
        l = a["labels"]
        print(f"| {a['artifact']} | {a['stage']} | {a['state']} | {a['detail']} | {l['Fact']} | {l['Research']} | "
              f"{l['Estimate']} | {l['Assumption']} | {l['Hypothesis']} | {l['Unknown']} |")
    nxt = [a["artifact"] for a in status if a["stage"] == min(stage + 1, 6) and a["state"] != "present"]
    if nxt:
        print(f"\nTo reach stage {min(stage + 1, 6)}: work on {', '.join(nxt)}")
    if issues:
        print("\nInconsistencies and risks:")
        for i in issues:
            print(f"  - {i}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
