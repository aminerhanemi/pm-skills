#!/usr/bin/env python3
"""Check an opportunity solution tree written as an indented Markdown list, and draw it.

Node lines (two spaces of indent per level):
    - Outcome: Share of invoices paid within 14 days, 38% -> 50%
      - O: Chasing clients feels awkward [chasing] (n=3) {target}
        - S: Polite reminder sent automatically on the due date
          - T: 8 of 10 owners keep it switched on after two weeks

Usage:
    python3 ost.py product/opportunity-tree.md [--mermaid | --json]

Exit code 1 if there are errors. Standard library only.
"""
import argparse
import json
import re
import sys

NODE = re.compile(r"^(?P<indent>\s*)[-*]\s+(?P<kind>Outcome|O|S|T)\s*:\s*(?P<text>.*?)\s*$", re.I)
TAG = re.compile(r"\[([^\]]+)\]")
COUNT = re.compile(r"\(n\s*=\s*(\d+)\)", re.I)
TARGET = re.compile(r"\{target\}", re.I)
PLACEHOLDER = re.compile(r"<[^>]*>")
SOLUTION_WORDS = re.compile(
    r"^(add|build|create|make|launch|implement|integrate|show|send|provide|offer|allow|let|enable|automate|redesign|use)\b"
    r"|\b(button|feature|dashboard|toggle|setting|integration|app|portal|notification|wizard|filter|template)s?\b"
    r"|\bi wish (i|we) could\b|\bshould (have|add|let)\b",
    re.I,
)
FEELING_ONLY = re.compile(
    r"^(i(\s+am|'m)\s+|i feel\s+|feeling\s+|it's\s+|it is\s+)?(so\s+|very\s+|really\s+)?"
    r"(frustrat\w*|annoy\w*|overwhelm\w*|stress\w*|confus\w*|anxious|angry|upset|unhappy|bored|tired)\W*$",
    re.I,
)
KIND = {"outcome": "outcome", "o": "opportunity", "s": "solution", "t": "test"}


class Node:
    def __init__(self, kind, raw, line, depth):
        self.kind, self.line, self.depth = kind, line, depth
        self.tags = [t.strip().lower() for t in TAG.findall(raw)]
        m = COUNT.search(raw)
        self.count = int(m.group(1)) if m else None
        self.target = bool(TARGET.search(raw))
        self.text = re.sub(r"\s+", " ", COUNT.sub("", TAG.sub("", TARGET.sub("", raw)))).strip()
        self.placeholder = bool(PLACEHOLDER.search(raw))
        self.children = []
        self.parent = None

    def to_dict(self):
        return {"kind": self.kind, "text": self.text, "line": self.line, "tags": self.tags,
                "count": self.count, "target": self.target, "children": [c.to_dict() for c in self.children]}


def parse(text):
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    roots, stack, errors = [], [], []
    unit = None
    for n, line in enumerate(text.splitlines(), 1):
        m = NODE.match(line)
        if not m:
            continue
        indent = len(m.group("indent").expandtabs(2))
        if unit is None and indent > 0:
            unit = indent
        if indent and unit is None:
            unit = indent
        depth = indent // (unit or 2) if indent else 0
        if indent and unit and indent % unit:
            errors.append((n, f"indentation of {indent} spaces is not a multiple of {unit}"))
        node = Node(KIND[m.group("kind").lower()], m.group("text"), n, depth)
        while stack and stack[-1].depth >= depth:
            stack.pop()
        if stack:
            if depth > stack[-1].depth + 1:
                errors.append((n, "indented more than one level below its parent"))
            node.parent = stack[-1]
            stack[-1].children.append(node)
        else:
            roots.append(node)
        stack.append(node)
    return roots, errors


def walk(node):
    yield node
    for c in node.children:
        yield from walk(c)


def check(roots, parse_errors):
    findings = [{"level": "error", "line": ln, "node": "", "message": msg} for ln, msg in parse_errors]

    def add(level, node, message):
        findings.append({"level": level, "line": node.line if node else None,
                         "node": node.text if node else "", "message": message})

    outcomes = [r for r in roots if r.kind == "outcome"]
    if len(outcomes) != 1:
        add("error", None, f"expected exactly one '- Outcome:' root, found {len(outcomes)}")
    for r in roots:
        if r.kind != "outcome":
            add("error", r, f"{r.kind} at the top level; everything hangs under the outcome")

    nodes = [n for r in roots for n in walk(r)]
    opps = [n for n in nodes if n.kind == "opportunity"]
    seen = {}
    for n in nodes:
        parent = n.parent.kind if n.parent else None
        if parent is None and n.kind != "outcome":
            continue  # already reported as a top-level node
        if n.placeholder:
            add("warning", n, "still contains a <placeholder>")
        if n.kind == "outcome" and n.parent:
            add("error", n, "an outcome can only be the root")
        if n.kind == "opportunity" and parent not in ("outcome", "opportunity"):
            add("error", n, f"opportunity under a {parent}; opportunities hang under the outcome or another opportunity")
        if n.kind == "solution" and parent != "opportunity":
            add("error", n, f"solution under {'the outcome' if parent == 'outcome' else 'a ' + parent}; solutions hang under an opportunity")
        if n.kind == "test" and parent != "solution":
            add("error", n, f"test under {'the outcome' if parent == 'outcome' else 'an opportunity' if parent == 'opportunity' else 'a ' + parent}; tests hang under a solution")
        if n.kind != "opportunity":
            continue
        key = re.sub(r"[^a-z0-9 ]", "", n.text.lower()).strip()
        if key in seen:
            add("warning", n, f"same opportunity as line {seen[key]}; an opportunity should have one parent, so make each more specific")
        else:
            seen[key] = n.line
        if SOLUTION_WORDS.search(n.text):
            add("warning", n, "reads like a solution; ask what it would do for the customer and record that need")
        if FEELING_ONLY.match(n.text):
            add("warning", n, "a feeling, not its cause; record what makes them feel this way")
        child_opps = [c for c in n.children if c.kind == "opportunity"]
        if len(child_opps) == 1 and n.parent and n.parent.kind == "opportunity" and \
                len([c for c in n.parent.children if c.kind == "opportunity"]) == 1:
            add("warning", n, "vertical chain of single opportunities; merge them or find the missing siblings")
        is_leaf = not child_opps
        if is_leaf and not n.tags and not n.count:
            add("info", n, "no interview evidence marked ([tag] or (n=...)); explore it in upcoming interviews")
        if child_opps and any(c.kind == "solution" for c in n.children):
            add("warning", n, "has both sub-opportunities and solutions; put solutions under the most specific opportunity")

    targets = [n for n in nodes if n.target]
    if not targets:
        add("info", None, "no {target} marked yet")
    if len(targets) > 1:
        for t in targets[1:]:
            add("error", t, "more than one {target}; a team pursues a single target opportunity")
    for t in targets:
        if t.kind != "opportunity":
            add("error", t, "{target} must be an opportunity")
            continue
        if any(c.kind == "opportunity" for c in t.children):
            add("error", t, "the target still has sub-opportunities; choose one of its leaves")
        sols = [c for c in t.children if c.kind == "solution"]
        if len(sols) < 3:
            add("warning", t, f"target has {len(sols)} solution(s); keep about three to compare")
    for n in nodes:
        if n.kind == "solution" and targets and n.parent is not targets[0] and n.parent and n.parent.kind == "opportunity":
            add("info", n, "solution under an opportunity that isn't the current target")

    stats = {
        "opportunities": len(opps),
        "leaf_opportunities": sum(1 for n in opps if not any(c.kind == "opportunity" for c in n.children)),
        "solutions": sum(1 for n in nodes if n.kind == "solution"),
        "tests": sum(1 for n in nodes if n.kind == "test"),
        "target": targets[0].text if targets else None,
        "depth": max((n.depth for n in nodes), default=0),
    }
    return findings, stats


def mermaid(roots):
    out = ["flowchart TD"]
    ids = {}
    shapes = {"outcome": ('(["', '"])'), "opportunity": ('["', '"]'), "solution": ('("', '")'), "test": ('[/"', '"/]')}
    for r in roots:
        for n in walk(r):
            ids[id(n)] = f"n{len(ids) + 1}"
            label = n.text.replace('"', "'")
            if n.target:
                label = "★ " + label
            a, b = shapes[n.kind]
            out.append(f"  {ids[id(n)]}{a}{label}{b}")
    for r in roots:
        for n in walk(r):
            for c in n.children:
                out.append(f"  {ids[id(n)]} --> {ids[id(c)]}")
    out += ["  classDef outcome fill:#e8f0fe,stroke:#3b6fd8", "  classDef solution fill:#eef8ee,stroke:#3a8a3a",
            "  classDef test fill:#fff6e5,stroke:#c98a00"]
    for r in roots:
        for n in walk(r):
            if n.kind in ("outcome", "solution", "test"):
                out.append(f"  class {ids[id(n)]} {n.kind}")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--mermaid", action="store_true", help="print a Mermaid flowchart")
    g.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        with open(args.file, encoding="utf-8") as fh:
            roots, perr = parse(fh.read())
    except OSError as e:
        print(f"Cannot read {args.file}: {e}", file=sys.stderr)
        return 2
    findings, stats = check(roots, perr)
    errors = sum(1 for f in findings if f["level"] == "error")
    if args.mermaid:
        print(mermaid(roots))
    elif args.json:
        print(json.dumps({"stats": stats, "findings": findings, "tree": [r.to_dict() for r in roots]}, indent=2))
    else:
        s = stats
        print(f"{args.file}: {s['opportunities']} opportunities ({s['leaf_opportunities']} leaves), "
              f"{s['solutions']} solutions, {s['tests']} tests, depth {s['depth']}")
        print(f"Target: {s['target'] or '(none)'}")
        order = {"error": 0, "warning": 1, "info": 2}
        for f in sorted(findings, key=lambda f: (order[f["level"]], f["line"] or 0)):
            loc = f"line {f['line']}" if f["line"] else "tree"
            node = f" {f['node']}:" if f["node"] else ""
            print(f"  {f['level'].upper():7} {loc:8}{node} {f['message']}")
        warnings = sum(1 for f in findings if f["level"] == "warning")
        print(f"{errors} error(s), {warnings} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
