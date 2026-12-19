---
name: value-proposition
description: Design and quantify a value proposition for the beachhead persona - map the full life cycle of how the customer discovers, buys, uses and pays for the product, sketch a high-level product specification, quantify the as-is versus possible state on the persona's top priority, and check fit with the Value Proposition Canvas (jobs, pains, gains vs pain relievers and gain creators). Use when defining what the product does for the customer, writing a value proposition or one-pager, before positioning or pricing, when a team describes features but not measurable benefits, or when checking whether a solution fits the customer's real jobs and pains. Writes product/value-proposition.md, read by positioning, business-model, assumption-mapping and mvbp-definition.
license: MIT
metadata:
  plugin: product-creation
  source: "Disciplined Entrepreneurship (Aulet) Steps 6-8; Value Proposition Canvas (Osterwalder et al.) as used in Testing Business Ideas"
---

# Value proposition

**Method sources.** Bill Aulet's **Full Life Cycle Use Case** (his sixth step: how the persona finds, acquires, uses, pays for and spreads the product); the **High-Level Product Specification** (seventh step: a simple visual of what the product does and its benefits, iterated with customers); and **Quantify the Value Proposition** (eighth step: the "as-is" state versus the "possible" state, measured on the persona's top priority). The **Value Proposition Canvas** by Alexander Osterwalder and colleagues (Strategyzer), which *Testing Business Ideas* uses to shape ideas: the customer profile (**jobs, pains, gains**) and the value map (**products and services, pain relievers, gain creators**), and the notion of **fit**. **Our adaptations**: running both together, evidence labels, and the hand-off of untested claims to assumptions. How they differ is explained in [the methodology](references/methodology.md#how-they-differ).

## Objectives
- Show, in the customer's terms and numbers, why the persona is better off with the product.
- Make sure the product addresses jobs, pains and gains the customer actually has.
- Turn every unproven claim into an assumption to test.

## Inputs
Required: the persona and their ranked purchasing criteria (`product/customer-profile.md`), the idea.
Optional: `product/conversations/review-*.md`, `product/competitive-alternatives.md` (the as-is), `product/advantage.md`.

## Steps
1. **Life cycle use case** (Aulet, sixth step): walk through, with evidence from conversations: how the persona realizes there's a need, finds out about the product, evaluates it, acquires it, installs or sets it up, uses it, sees the value, pays, gets support, and buys more or tells others. Mark the steps where you have no evidence.
2. **High-level product specification** (seventh step): a simple visual (sketch, mock brochure, one-page mockup) showing what the product does and the benefits, not a technical spec. Show it to persona-like customers; record reactions as **[Research]** (and treat praise as compliments, see `conversation-review`).
3. **Quantify the value** (Step 8): pick the persona's **top** purchasing criterion; measure the **as-is** state today (time, money, errors, risk) and estimate the **possible** state with the product, in the same units. Show the difference simply. Label each number and its source.
4. **Value Proposition Canvas** ([how](references/methodology.md#value-proposition-canvas)): fill the customer profile from evidence (jobs: functional, social, emotional; pains; gains; ranked by importance), then the value map (products and services, pain relievers, gain creators). Check which important pains and gains are addressed and which aren't.
5. **Assess fit**: problem-solution fit (you address jobs, pains and gains customers care about, with evidence), then product-market fit (customers actually choose and use it; later), then business-model fit (see `business-model`). Be explicit about which level you've reached.
6. **List the claims you can't yet support** and send them to `assumption-mapping`.
7. **Write `product/value-proposition.md`** ([template](templates/output-template.md)), including a one-sentence value statement in the customer's terms.

## Decision framework
- Quantify on the persona's **top** priority, not on whatever is easiest to measure.
- If the possible state is only marginally better than the as-is (or than the status quo alternative), the value proposition is too weak to make customers switch; revisit the idea or the segment.
- Pain relievers for low-importance pains don't count toward fit.
- If the economic buyer differs from the end user, quantify value for both.

## Outputs
`product/value-proposition.md`: life cycle use case, product sketch link and reactions, as-is vs possible table, Value Proposition Canvas, fit status, value statement, assumptions handed over.

## Quality criteria
- Each life-cycle step and canvas item is labelled with evidence.
- The quantified value uses the customer's units and a stated method.
- The canvas lists what the product does *not* address.
- The value statement makes sense to a customer without explanation.

## Common mistakes
- Listing features as benefits.
- Big percentage claims with no baseline.
- Filling the canvas from imagination before talking to customers.
- Declaring "fit" from positive reactions to a mockup.

## Dependencies
- Before: `customer-profile`, `conversation-review`; helpful `competitive-alternatives`.
- After: `positioning` (value themes), `business-model` (pricing on value), `assumption-mapping`, `mvbp-definition`.

## References
- [references/methodology.md](references/methodology.md): Aulet Steps 6–8, the Value Proposition Canvas, the three kinds of fit, how they differ.
- [templates/output-template.md](templates/output-template.md).
