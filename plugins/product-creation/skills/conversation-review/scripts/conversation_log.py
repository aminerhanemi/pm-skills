#!/usr/bin/env python3
"""Summarise tagged customer-conversation notes and flag weak evidence. Read-only.

Reads every *.md in a folder (except plan.md and review-*.md) written from
customer-conversations/templates/notes.md: lines tagged [fact] [pain] [goal] [obstacle]
[workaround] [context] [request] [money] [person] [followup] [compliment] [fluff] [idea]
[emotion], plus "Date:", "Slice:", "Commitment:" and "Next step:" lines.
Fitzpatrick's note symbols are accepted as well.

Usage:
    python3 conversation_log.py product/conversations [--since YYYY-MM-DD] [--slice TEXT] [--json]

Standard library only. Never modifies the notes.
"""
import argparse
import datetime as dt
import json
import pathlib
import re
import sys

TAGS = ("fact", "pain", "goal", "obstacle", "workaround", "context", "request", "money", "person",
        "followup", "compliment", "fluff", "idea", "emotion")
SYMBOLS = {"☇": "pain", "⨅": "goal", "☐": "obstacle", "⤴": "workaround", "^": "context", "☑": "request",
           "＄": "money", "$": "money", "♀": "person", "☆": "followup", ":)": "emotion", ":(": "emotion", ":|": "emotion"}
EVIDENCE = ("fact", "pain", "goal", "obstacle", "workaround", "money")
WEAK = ("compliment", "fluff", "idea")
COMMIT_KINDS = ("money", "reputation", "time")
LINE = re.compile(r"^\s*[-*]?\s*\[(\w+)\]\s*(.*)$")
FUTURE = re.compile(r"\b(i|we) (would|will|might|could|'d)\b|\b(usually|always|never|generally|definitely)\b", re.I)


def parse(path):
    text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    note = {"file": path.name, "date": None, "slice": "", "tags": {t: [] for t in TAGS}, "untagged": 0,
            "commitment": "", "next_step": "", "fluff_suspects": []}
    section = ""
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#"):
            section = s.lower()
            continue
        m = re.match(r"^(Date|Slice|Commitment|Next step)\s*:\s*(.*)$", s, re.I)
        if m:
            k, v = m.group(1).lower(), m.group(2).strip()
            if re.fullmatch(r"<.*>", v):
                v = ""
            if k == "date":
                try:
                    note["date"] = dt.date.fromisoformat(v[:10])
                except ValueError:
                    note["date_raw"] = v
            elif k == "slice":
                note["slice"] = v
            elif k == "commitment":
                note["commitment"] = v
            else:
                note["next_step"] = v
            continue
        if not s or s.lower().startswith("interpretation") or "interpretation" in section:
            continue
        m = LINE.match(s)
        if m and m.group(1).lower() in TAGS:
            tag, body = m.group(1).lower(), m.group(2).strip()
            if body:
                note["tags"][tag].append(body)
                if tag == "fact" and FUTURE.search(body) and not re.search(r"\b(last|ago|yesterday|in 20\d\d)\b", body, re.I):
                    note["fluff_suspects"].append(body)
            continue
        if s.startswith(("-", "*")) and "notes" in section:
            body = s.lstrip("-* ").strip()
            for sym, tag in SYMBOLS.items():
                if body.startswith(sym):
                    note["tags"][tag].append(body[len(sym):].strip())
                    break
            else:
                if body:
                    note["untagged"] += 1
    return note


def commitment_kind(text):
    t = text.lower()
    if not t or t.startswith(("none", "no ")) or t == "no":
        return "none"
    for k in COMMIT_KINDS:
        if t.startswith(k) or f"{k} " in t[:20]:
            return k
    return "unclear"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder")
    ap.add_argument("--since")
    ap.add_argument("--slice")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    folder = pathlib.Path(args.folder)
    if not folder.is_dir():
        print(f"Not a folder: {folder}", file=sys.stderr)
        return 2
    since = dt.date.fromisoformat(args.since) if args.since else None
    notes = []
    for p in sorted(folder.glob("*.md")):
        if p.name == "plan.md" or p.name.startswith("review-"):
            continue
        n = parse(p)
        if since and n["date"] and n["date"] < since:
            continue
        if args.slice and args.slice.lower() not in n["slice"].lower():
            continue
        notes.append(n)

    flags, pains, works, money, commits = [], {}, {}, [], {"none": 0, "time": 0, "reputation": 0, "money": 0, "unclear": 0}
    for n in notes:
        t = n["tags"]
        ev = sum(len(t[k]) for k in EVIDENCE)
        weak = sum(len(t[k]) for k in WEAK)
        kind = commitment_kind(n["commitment"])
        n["commitment_kind"] = kind
        commits[kind] += 1
        if n["date"] is None:
            flags.append(f"{n['file']}: missing or invalid Date")
        if not t["fact"]:
            flags.append(f"{n['file']}: no [fact] lines; what specific past events did you learn?")
        if weak > ev:
            flags.append(f"{n['file']}: more compliments/fluff/ideas ({weak}) than evidence ({ev})")
        if kind == "none" and not n["next_step"]:
            flags.append(f"{n['file']}: no commitment and no next step")
        elif not n["commitment"]:
            flags.append(f"{n['file']}: no 'Commitment:' line")
        for f in n["fluff_suspects"]:
            flags.append(f"{n['file']}: tagged [fact] but sounds hypothetical or generic: {f}")
        if n["untagged"]:
            flags.append(f"{n['file']}: {n['untagged']} untagged note line(s)")
        for p in t["pain"]:
            pains.setdefault(p.lower()[:70], []).append(n["file"])
        for w in t["workaround"]:
            works.setdefault(w.lower()[:70], []).append(n["file"])
        money += [(n["file"], m) for m in t["money"]]

    result = {"conversations": len(notes), "commitments": commits, "flags": flags,
              "notes": [{k: (v.isoformat() if isinstance(v, dt.date) else v) for k, v in n.items()} for n in notes]}
    if args.json:
        print(json.dumps(result, indent=2, default=str))
        return 0
    print("| File | Date | Slice | Facts | Pains | Workarounds | Money | Compliments | Fluff | Ideas | Commitment | Next step |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for n in notes:
        t = n["tags"]
        print(f"| {n['file']} | {n['date'] or '?'} | {n['slice'] or '-'} | {len(t['fact'])} | {len(t['pain'])} | "
              f"{len(t['workaround'])} | {len(t['money'])} | {len(t['compliment'])} | {len(t['fluff'])} | {len(t['idea'])} | "
              f"{n['commitment_kind']} | {'yes' if n['next_step'] else 'no'} |")
    print(f"\nCommitments: " + ", ".join(f"{k} {v}" for k, v in commits.items() if v))
    if pains:
        print("\nPains mentioned (first words; group them yourself):")
        for p, files in sorted(pains.items(), key=lambda kv: -len(kv[1])):
            print(f"  - ({len(files)}) {p}")
    if works:
        print("\nWorkarounds (people already spending effort):")
        for w, files in sorted(works.items(), key=lambda kv: -len(kv[1])):
            print(f"  - ({len(files)}) {w}")
    if money:
        print("\nMoney, budgets, purchasing:")
        for f, m in money:
            print(f"  - {f}: {m}")
    if flags:
        print("\nWarning signs:")
        for f in flags:
            print(f"  - {f}")
    print("\nOnly facts and commitments are evidence. Compliments, fluff and ideas are not.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
