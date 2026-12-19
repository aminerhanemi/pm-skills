---
name: competitive-alternatives
description: Identify what target customers would really use or do if your product didn't exist (including spreadsheets, hiring someone, doing nothing), research those alternatives with dated sources, and chart your competitive position on the two priorities customers care about most. Use when listing competitors, before positioning or value-proposition work, when a team only compares itself with look-alike startups, when an investor asks "who else does this?", or when a "we have no competition" claim needs checking. Writes product/competitive-alternatives.md, read by positioning, value-proposition, advantage-analysis and strategy-kernel.
license: MIT
metadata:
  plugin: product-creation
  source: "Obviously Awesome (Dunford) Step 4; Disciplined Entrepreneurship (Aulet) Step 11"
---

# Competitive alternatives

**Method sources.** April Dunford, *Obviously Awesome*, Step 4: list the **true competitive alternatives**, meaning what customers would do if your product didn't exist, as seen by customers rather than by the team. Bill Aulet, *Disciplined Entrepreneurship*, Step 11: **chart your competitive position** on two axes that matter most to the persona, including the customer's status quo. **Our adaptations**: the research log with evidence labels, and the merge of the two into one artifact.

## Objectives
- A customer's-eye list of alternatives, including non-product ones.
- Dated, sourced facts about each alternative's strengths, weaknesses and price.
- A competitive position chart that shows where you can win and where you can't.

## Inputs
Required: the target customer (beachhead or best customers), the product or idea.
Optional: `product/market-research.md`, `product/customer-profile.md`, conversation notes, win/loss notes, sales feedback.

## Steps
1. **Ask what customers do today.** From conversations (`product/conversations/`) and sales notes: when they face this problem, what do they use, who do they pay, what workaround do they build? If you have no evidence, mark the list **[Assumption]** and plan conversations.
2. **List alternatives by type** ([types](references/methodology.md#kinds-of-alternatives)): do nothing / live with it; manual work (spreadsheets, paper, email); hire a person or service; general tools bent to the purpose; direct competitors; adjacent products expanding into the space.
3. **Group** alternatives the customer sees as equivalent. Dunford's question: what would they replace you with if you disappeared?
4. **Research each** with dated sources: what it does well, where it falls short for this customer, price, switching cost, who chooses it. Mark each item **[Fact]** (public source, date) or **[Research]** (your conversations).
5. **Choose the two axes** for Aulet's chart: the two benefits the persona ranks highest (from conversations, not from your feature list). Place the status quo, each alternative and your product. Your product should be top-right on criteria customers actually care about; if it only wins on criteria you chose because you win them, the chart is self-serving.
6. **State the implications**: where you clearly beat the alternatives, where you're at parity, where you lose and whether that matters to the beachhead.
7. **Write `product/competitive-alternatives.md`** ([template](templates/output-template.md)).

## Decision framework
- The main competitor is often **the status quo**; treat "do nothing" as a real alternative with real advantages (free, no change).
- An alternative counts only if target customers would actually consider it; analysts' competitor lists don't count by themselves.
- If customers don't rank your strongest benefit in their top two, either the target customer or the value proposition needs rethinking: flag it to the orchestrator.

## Outputs
`product/competitive-alternatives.md`: alternatives table with labels and sources, the two customer priorities and the evidence for them, the position chart (text or Mermaid quadrant), implications, open questions.

## Quality criteria
- At least one non-product alternative is considered.
- Every claim about a competitor has a source and date, or is labelled as an assumption.
- The axes come from customer priorities, with evidence.
- Weak spots are stated honestly.

## Common mistakes
- Saying "no competition" (there is always the status quo).
- Feature-by-feature checklists instead of what customers value.
- Out-of-date competitor information presented as current.
- Choosing chart axes that flatter your product.

## Dependencies
- Before: `market-segmentation` (who), ideally `customer-conversations`/`conversation-review` (what they do today).
- After: `positioning` (Dunford Steps 5–8 start from this list), `value-proposition` (as-is state), `advantage-analysis`, `strategy-kernel` (diagnosis).

## References
- [references/methodology.md](references/methodology.md): Dunford's competitive alternatives and Aulet's competitive position, how they differ, research sources.
- [templates/output-template.md](templates/output-template.md).
