---
name: assumption-mapping
description: Turn a business idea's canvases and plans into explicit desirability, feasibility and viability hypotheses, write them so they are testable, precise and discrete, and place them on an assumptions map (importance versus evidence) to find the few that must be tested first. Use after shaping a value proposition and business model, before building or fundraising, when a team is "pretty sure" about too many things, when choosing what to test next, or when Aulet's key assumptions need identifying. Reads the product/ artifacts; writes product/assumption-map.csv and product/assumption-map.md. Includes a script that checks the hypotheses and draws the map.
license: MIT
metadata:
  plugin: product-creation
  source: "Testing Business Ideas (Bland, Osterwalder): Design and Test; Disciplined Entrepreneurship (Aulet) Step 20"
---

# Assumption mapping

**Method sources.** David J. Bland and Alexander Osterwalder, *Testing Business Ideas*: shaping an idea with the Business Model Canvas and Value Proposition Canvas, writing **business hypotheses** ("We believe that ...") that are **testable, precise and discrete**, grouping them as **desirability** (do they want this?), **feasibility** (can we do this?) and **viability** (should we do this?), and the **Assumptions Map**, which places each on two axes, important vs unimportant and evidence vs no evidence, so the team tests the important ones with the least evidence first. Bill Aulet's Step 20, **identify key assumptions**: before building, step back and list the assumptions across all previous steps that the venture depends on. **Our adaptations**: the CSV format, the 1–5 scoring, the link to the source artifact, and the script. For the related method in the other plugin (five risk types, story maps, Torres/Cagan), see `assumption-testing` in `product-management`.

## Objectives
- Every important belief behind the idea written as a testable hypothesis.
- A shared map showing which hypotheses are critical and unsupported.
- A short, ordered list to hand to `experiment-design`.

## Inputs
Required: at least an idea description; ideally `product/value-proposition.md` and `product/business-model.md`.
Optional: `product/market-research.md`, `product/customer-profile.md`, `product/acquisition.md`, `product/strategy-kernel.md`, `product/advantage.md`, `product/positioning.md`, conversation reviews.

## Steps
1. **Collect beliefs from every artifact** (Aulet Step 20): walk through segment, persona, value, positioning, acquisition, pricing, LTV/CoCA, Core, strategy. Each statement still labelled **[Assumption]**, **[Hypothesis]** or **[Estimate]** is a candidate. Add the claims other skills handed over.
2. **Sort by type** ([prompts](references/methodology.md#types)): desirability (customer segments, value proposition, channels, relationships), feasibility (key resources, activities, partners), viability (revenue, costs, unit economics).
3. **Write each as a hypothesis**: "We believe that <who> <will do or is true> <how much / by when>". Make it **testable** (could be shown true or false), **precise** (who, what, when, how much), **discrete** (one thing each; split anything with "and").
4. **Score as a team**, quickly and relative to each other: **importance** 1–5 (if wrong, does the idea fail?) and **evidence** 1–5 (1 = none, 3 = some weak evidence such as what people said, 5 = strong evidence from behavior at scale). Note the evidence source.
5. **Map it**: `python3 scripts/assumption_map.py product/assumption-map.csv`. The script checks wording, splits by type and lists the quadrants.
6. **Pick what to test first**: the top-right quadrant, important with little evidence, prioritizing those that would kill the idea and those that block other hypotheses. Usually start with desirability, unless a feasibility or viability doubt would make the rest pointless.
7. **Write `product/assumption-map.md`** (summary, top hypotheses, reasoning) and hand the top 3–5 to `experiment-design`.
8. **Update after every experiment**: change evidence scores and status from `experiment-evaluation`; re-map.

## Decision framework
- Test the riskiest hypothesis, not the easiest one to test.
- Desirability first in most new ventures; but if feasibility is the real unknown (e.g. a hard technical claim), test it early.
- A hypothesis with strong evidence that is still "important" stays on the map as a watch item; don't re-test it without reason.
- Don't keep more than a handful "in testing" at once.

## Outputs
`product/assumption-map.csv` (one row per hypothesis) and `product/assumption-map.md` (map summary, top hypotheses to test, reasoning, changes since last version).

## Quality criteria
- Hypotheses are testable, precise and discrete.
- All three types are represented; nothing important is missing from any artifact.
- Scores were set by the team and cite evidence.
- The top list is short and ordered.

## Common mistakes
- Hypotheses so vague they can't fail ("customers will like it").
- Bundling several beliefs into one.
- Scoring alone, or treating opinions from interviews as strong evidence.
- Mapping once and never updating.

## Dependencies
- Before: `value-proposition`, `business-model` (and any other artifacts available).
- After: `experiment-design` (top hypotheses), `experiment-evaluation` (updates), `product-creation-orchestrator`.

## References
- [references/methodology.md](references/methodology.md): Bland and Osterwalder's hypotheses and Assumptions Map, Aulet Step 20, scoring guide, CSV format.
- [templates/assumption-map.md](templates/assumption-map.md), [templates/assumption-map.csv](templates/assumption-map.csv).
- `scripts/assumption_map.py`: checks hypotheses and prints the quadrants.
