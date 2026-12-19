---
name: market-segmentation
description: Turn a product idea or technology into a list of concrete candidate market segments, research them with primary market research, compare them on Aulet's beachhead criteria, and recommend one beachhead market with the reasoning and the gaps in evidence. Use at the very start of a new product or venture, when "everyone" is the target customer, when a team can't agree who to sell to first, when an idea could serve many industries, or when re-choosing a beachhead after weak traction. Writes product/market-research.md (segments and beachhead), read by market-sizing, customer-profile and the orchestrator.
license: MIT
metadata:
  plugin: product-creation
  source: "Disciplined Entrepreneurship (Aulet), Steps 0, 1, 1A, 2"
---

# Market segmentation and beachhead selection

**Method source.** Bill Aulet's *Disciplined Entrepreneurship*: Step 0 (getting started from an idea, a technology or a passion), Step 1 (market segmentation), Step 1A (primary market research), Step 2 (select a beachhead market). Aulet's eight segment questions build on Geoffrey Moore's criteria. **Our adaptations**: the evidence labels, the segment-definition test, and the comparison table format.

## Objectives
- Replace "everyone could use this" with 6–12 specific, findable segments.
- Gather primary evidence about the most promising ones by talking to potential customers.
- Recommend **one** beachhead market small enough to dominate, with the reasons and what is still unknown.

## Inputs
Required: the idea, technology or capability; the founding team's interests and constraints (values, location, network).
Optional: `product/opportunity-brief.md`, existing customers or pilots, desk research, a list of contacts.

## Steps
1. **Starting point.** Record whether the venture starts from an idea, a technology or a passion (Step 0) and what the team can uniquely bring. Note the team's values; they are a selection criterion later.
2. **Brainstorm broadly.** List every end-user group that could plausibly benefit, by industry and by end user (the person who uses it, not only the buyer). Aim for 20+ before cutting.
3. **Define each segment so it's a real market** ([test](references/methodology.md#is-it-a-segment)): its customers buy similar products, have a similar sales cycle and expectation of value, and refer to each other (word of mouth works inside it). Split segments that fail.
4. **Fill the segmentation matrix** for the 6–12 most plausible ([template](templates/output-template.md)): who the end user is, the job they do, the benefit, how urgent it is, named example users, respected early adopters (Aulet's lead customers), how open they are to change, how often they buy, how concentrated the buyers are, related markets, a rough labelled size, competing alternatives, and partners needed for a whole product. Label every cell with an evidence tag; most cells start as **[Assumption]** or **[Unknown]**.
5. **Primary market research** (Step 1A) on the top 3–5: talk directly with potential end users and buyers in each (use `customer-conversations` for how). Observe their work where possible. Don't pitch the solution; learn whether the problem, urgency and money are there. Update the matrix and change the labels as evidence arrives.
6. **Score against the eight beachhead questions** ([details](references/methodology.md#the-eight-beachhead-questions)): well-funded customers; reachable by your own sales effort; compelling reason to buy; whole product deliverable now (with partners); entrenched competition; leverage into adjacent segments; fit with team values and goals; how quickly you can win. Use High/Medium/Low with a one-line reason and an evidence label.
7. **Choose one beachhead.** Prefer the segment with the highest odds of winning soon *and* a path to adjacent markets. If two are close, pick the one where you have better access and evidence. Narrow further if the segment is still heterogeneous (sub-segment until it passes step 3).
8. **Write `product/market-research.md`**: segments, matrix, research log, scores, the beachhead and its reasoning, runners-up kept for later, open questions. Hand over to `market-sizing` (beachhead TAM) and `customer-profile`.

## Decision framework
- A **knock-out** on "compelling reason to buy", "reachable" or "well-funded" removes a segment unless new evidence appears.
- When evidence is thin everywhere, choose the segment that is **cheapest to learn about** and run more research before committing; say so.
- Don't select by market size alone; a large segment you can't win is worse than a smaller one you can dominate.
- Revisit the beachhead only with new evidence (Step 1A findings, failed sales), not because a new idea feels exciting.

## Outputs
`product/market-research.md` sections: Starting point · Segments (matrix) · Primary research log · Beachhead scoring · Beachhead decision · Later markets · Open questions. Every claim carries **[Fact]**, **[Research]**, **[Estimate]**, **[Assumption]**, **[Hypothesis]** or **[Unknown]**; facts and research name a source and date.

## Quality criteria
- Segments are defined by who the end user is and what they do, not by demographics alone.
- Each finalist has evidence from real conversations, not only desk research.
- The beachhead is one segment, specific enough to list real example customers.
- Scores have reasons; unknowns are visible, not hidden in averages.

## Common mistakes
- Picking several beachheads "to keep options open"; this splits a small team.
- Treating a broad industry ("healthcare", "SMBs") as a segment.
- Doing all research online; Aulet's method depends on talking to customers.
- Letting the technology choose the market instead of the customer's urgency.
- Inventing market numbers to make a segment look attractive.

## Dependencies
- Before: `product-creation-orchestrator` (intake) or nothing.
- Uses: `customer-conversations` for Step 1A interviews.
- After: `market-sizing`, `customer-profile`, `competitive-alternatives`.

## References
- [references/methodology.md](references/methodology.md): Aulet's Steps 0–2 explained, the segment test, the eight questions, research tips.
- [templates/output-template.md](templates/output-template.md): `product/market-research.md` structure.
- [examples/example.md](examples/example.md): a worked (fictional) example.
