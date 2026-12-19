---
name: opportunity-solution-tree
description: Build, update and use an opportunity solution tree - one product outcome at the root, customer needs, pain points and desires (opportunities) beneath it, then candidate solutions and the tests for them - to decide which customer problem to work on next and to generate several solutions for it. Use when a team has an outcome and interview findings and must decide what to work on, when drawing a customer experience map, structuring or cleaning up research findings, choosing a target opportunity, running an ideation session, explaining why the team works on a problem, or reviewing an existing tree or discovery board (read-only). Writes product/opportunity-tree.md and product/experience-map.md. Includes a script that checks the tree's rules and draws it as a Mermaid diagram.
---

# Opportunity solution tree

Teams jump from a goal straight to a feature, then argue about features. The tree puts a layer in between: **what customer need would this address, and is that the most important need for our outcome?** It also shows anyone who asks why the team is building something.

```
Outcome (one, from product/outcomes.md)
└── Opportunity: a need, pain point or desire, in the customer's words
    └── Sub-opportunity (more specific)
        └── ★ Target opportunity
            ├── Solution A ── assumption tests
            ├── Solution B ── assumption tests
            └── Solution C ── assumption tests
```

## Where the files live
- `product/experience-map.md`: how customers go about the activity today ([template](templates/experience-map.md)).
- `product/opportunity-tree.md`: the tree, as an indented list in a fixed format the script reads ([template](templates/opportunity-tree.md)). Use any whiteboard tool as well if the team likes; keep this file as the record.

## The file format
```markdown
- Outcome: Share of invoices paid within 14 days, 38% → 50%
  - O: Getting paid is a hassle after the invoice goes out
    - O: I don't know which clients have paid [who-paid] (n=4)
    - O: Chasing clients feels awkward [chasing] (n=3) {target}
      - S: Polite reminder sent automatically on the due date
        - T: 8 of 10 owners keep it switched on after two weeks
      - S: Client portal showing what is due
      - S: "Pay now" link inside the invoice
```
`O:` opportunity, `S:` solution, `T:` assumption test. `[tag]` links back to interview snapshot tags; `(n=4)` is how many interviews mentioned it; `{target}` marks the current target opportunity. Indent two spaces per level.

## Procedure: map the experience
1. **Scope from the outcome.** Ask what customer activity the outcome depends on, and phrase the scope as a question: "How do small-firm owners get paid for their work today?" Too narrow ("... using our product") hides competitors and workarounds; too broad loses focus. Details: [references/experience-maps.md](references/experience-maps.md).
2. **Each person drafts alone first** (product manager, designer, engineer), as boxes and arrows, not prose. Starting together produces the loudest person's view.
3. **Compare and merge.** Look at what each draft shows that others missed; build one shared map of the steps customers go through, with the people and tools involved.
4. **Write `product/experience-map.md`.** Its main steps, the distinct moments of the customer's experience, become the top-level branches of the tree.

## Procedure: map the opportunity space
1. **Start the tree** with the outcome at the root and one top-level opportunity per major moment of the experience map.
2. **Take an inventory** from interview snapshots (run `customer-interviews/scripts/snapshots.py` for the tally). Add an opportunity only if all three are true: it's a need, not a solution; it was heard from more than one customer (or is clearly important); addressing it could move the outcome.
3. **Place each under one moment.** If it fits several, it's too broad: split it into one specific opportunity per moment.
4. **Structure each branch.** Merge opportunities that say the same thing; group siblings under a parent that captures what they share (you may add a parent nobody said literally, if customers would recognize it); repeat until each branch climbs to its top-level opportunity.
5. **Check the anti-patterns** ([references/opportunity-mapping.md](references/opportunity-mapping.md)): framed from the company's point of view, vertical chains of single children, an opportunity with two parents, vague themes, solutions in disguise, feelings instead of their causes.
6. **Run the script** and fix what it reports. Don't polish forever: the tree will be redone many times as you learn.

## Procedure: choose the target opportunity
Work down the tree, one level at a time, **comparing siblings with each other**, never judging one opportunity alone ([details](references/choosing-and-ideating.md#choosing-a-target-opportunity)):
1. Compare the top-level opportunities through four lenses: **size** (how many customers, how often), **market** (table stakes vs differentiator, trends), **company** (strategy, principles, strengths, politics), **customer** (how important it is to them and how unhappy they are with today's options).
2. Pick the most promising one; ignore the other branches for now.
3. Repeat with its children until you reach an opportunity with no children. That's the target, marked `{target}`. Working on a small leaf delivers value sooner than a big parent.
4. Don't score and sum the lenses into one number: discuss them and decide. This is reversible; if the evidence turns, pick another.
5. One target per team at a time.

## Procedure: generate solutions
1. **Ideate individually, more than once** (at different times and places, with breaks in between), then share and build on each other's ideas. Aim for 15–20 ideas for the target opportunity; the first few are usually the obvious ones.
2. **Filter**: drop ideas that don't address the target opportunity.
3. **Narrow to three** by voting as a group (several rounds), then check everyone is willing to pursue all three.
4. **Add the three as `S:` nodes.** Keeping three alive lets the team compare them as evidence comes in instead of falling for the first idea. Hand them to `assumption-testing`, which adds `T:` nodes.
Details and facilitation: [references/choosing-and-ideating.md](references/choosing-and-ideating.md#ideation).

## The script
`scripts/ost.py` (Python 3 standard library only):
```bash
python3 scripts/ost.py product/opportunity-tree.md              # check the rules, print a summary
python3 scripts/ost.py product/opportunity-tree.md --mermaid    # print a Mermaid flowchart to paste into docs
python3 scripts/ost.py product/opportunity-tree.md --json
```
Errors: no single outcome root, solutions not under an opportunity, tests not under a solution, bad indentation, more than one target, a target that still has sub-opportunities. Warnings: vertical chains, the same opportunity under two parents, opportunities that read like solutions or feelings, fewer than three solutions for the target, opportunities with no evidence. Exit 1 on errors.

## Procedure: keep it current
Update the tree at least weekly: new opportunities from interviews, reframed ones, tests added and their results, solutions dropped. When a solution's tests fail, try the next solution; when all fail, revisit the target. When the outcome changes, start a new tree and archive the old one (`opportunity-tree-2026-Q4.md`). Discovery is messy; the tree records the current best understanding, not a plan.

## Procedure: review an existing tree (read-only)
Don't change the user's tree unless asked. Run the script if the file uses the format; otherwise read it (or a picture of a board) and check: one outcome at the top; opportunities are needs in the customer's words and backed by interviews; one parent each; no solutions or feelings posing as opportunities; a single leaf target; at least three solutions being compared; tests attached to solutions. Report each finding with the node, the problem and a suggested rewrite.

## How this connects to the other skills
- **Reads** `product/outcomes.md` (the root) and `product/interviews/` (the evidence).
- **Writes** `product/experience-map.md` and `product/opportunity-tree.md`.
- `assumption-testing` takes the three solutions for the target and adds tests; `product-brief` starts from the winning solution; `backlog-prioritization` uses the target opportunity to rank work; `discovery-updates` uses the tree to show stakeholders the reasoning.
