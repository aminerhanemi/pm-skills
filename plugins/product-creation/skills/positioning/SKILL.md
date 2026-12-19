---
name: positioning
description: Define how a product is positioned so the right customers immediately understand what it is, why it's different and why it matters to them, using April Dunford's positioning components (the alternatives customers would otherwise use, what is unique, the value that enables, the customers who care most, the market category, and an optional trend) and her step-by-step process, including choosing a market frame of reference (head to head, big fish in a small pond, or creating a new game). Use when messaging is confusing, sales cycles stall on "so what is it?", launching or repositioning a product, choosing a product category, writing a positioning statement or canvas, or briefing marketing and sales. Writes product/positioning.md, read by business-model, customer-acquisition, mvbp-definition and experiment-design.
license: MIT
metadata:
  plugin: product-creation
  source: "Obviously Awesome (Dunford)"
---

# Positioning

**Method source.** April Dunford, *Obviously Awesome*. Positioning defines how your product is the best in the world at delivering some value that a well-defined set of customers cares a lot about. It sets the **context** customers use to make sense of a product. Her components: **competitive alternatives**, **unique attributes**, **value (and proof)**, **target market characteristics** (who cares a lot), **market category**, plus optionally **relevant trends**. Her process runs in ten steps, from understanding the customers who love the product to capturing the result in a shareable document. **Our adaptations**: a pre-launch mode (Dunford's process assumes customers who already love the product), evidence labels, and hand-offs to experiments.

## Objectives
- A positioning the whole team agrees on and can explain in one breath.
- A market frame that makes the product's strengths obvious to the target customers.
- Clear proof for each value claim, or an experiment to get it.

## Inputs
Required: the product (or a concrete prototype), `product/competitive-alternatives.md` or equivalent knowledge.
Optional: best customers or pilot users and their conversation notes, `product/customer-profile.md`, `product/value-proposition.md`, `product/advantage.md`.

## Steps
Follow Dunford's sequence ([details](references/methodology.md#the-process)):
1. **Start from the customers who love the product**: who gets the most value, and why? Pre-launch: use pilot users, the most committed prospects from `conversation-review`, or label everything **[Hypothesis]** and plan tests.
2. **Form a positioning team** with leaders from product, sales, marketing, customer success and the founders; positioning needs their agreement.
3. **Agree on vocabulary and let go of baggage**: separate how the product was *intended* from what it actually is for customers now.
4. **Competitive alternatives**: take them from `product/competitive-alternatives.md` (what customers would do if you didn't exist).
5. **Unique attributes**: capabilities, features, delivery model, expertise that the alternatives lack. List them honestly; check each against the alternatives.
6. **Value themes**: translate each attribute into the value it enables for customers ("so what?"), then cluster into a few themes. Attach proof (data, quotes, results) to each; missing proof → **[Hypothesis]**.
7. **Who cares a lot**: the characteristics of the customers for whom that value matters most (behaviors, situations, attributes that make them easy to identify), not a broad persona.
8. **Market frame of reference**: choose the category that makes your value obvious ([options](references/methodology.md#market-frame-of-reference)): win an existing category head to head, win a subsegment of one (big fish, small pond), or create a new game. Test candidate frames by asking whether the target customers would immediately understand the product and its strengths in that frame.
9. **Trend (optional, carefully)**: only add a trend if it's clearly relevant to the target customers and makes the value more compelling now; don't use buzzwords.
10. **Capture it** in the positioning canvas ([template](templates/output-template.md)) and share it. Write the claims that need proof as hypotheses for `experiment-design` (e.g. landing-page or sales-pitch tests).

## Decision framework
- Positioning follows from the value the best customers already get; never pick a category first and force the product into it.
- **Head to head** only if you're clearly better on what the category's buyers already value and can afford the fight; **big fish, small pond** when a subsegment has needs the leader underserves; **create a new game** only with the resources and patience to teach a market a new category.
- If unique attributes don't translate into value the target cares about, the issue is the product or the segment, not the wording.
- Pre-launch positioning is a hypothesis; validate it with customers before scaling marketing.

## Outputs
`product/positioning.md`: positioning canvas (alternatives, unique attributes, value themes with proof, who cares a lot, market category and style, trend), one-paragraph positioning statement, claims needing proof, the team's sign-off.

## Quality criteria
- Each unique attribute is unique against the listed alternatives.
- Each value theme has proof or is labelled as a hypothesis.
- The target is described by observable characteristics.
- The chosen frame is explained against the other two styles.

## Common mistakes
- Treating positioning as a slogan or messaging exercise.
- Copying the category a competitor or investor uses without testing it.
- Positioning for everyone, which positions for no one.
- Layering a trendy buzzword over weak value.

## Dependencies
- Before: `competitive-alternatives`; helpful `customer-profile`, `value-proposition`, `advantage-analysis`, `conversation-review`.
- After: `customer-acquisition` (messaging and channels), `business-model` (pricing context), `experiment-design` (test positioning claims), `mvbp-definition`.

## References
- [references/methodology.md](references/methodology.md): Dunford's components, process and market frame styles; pre-launch adaptation.
- [templates/output-template.md](templates/output-template.md): positioning canvas.
- [examples/example.md](examples/example.md): fictional canvas.
