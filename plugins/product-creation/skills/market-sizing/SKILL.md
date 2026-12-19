---
name: market-sizing
description: Estimate the total addressable market (TAM) of a beachhead market bottom-up, cross-check it top-down and with comparables, size the follow-on markets, and optionally derive SAM and SOM - with every number labelled as fact, research, estimate or assumption and every source dated. Use after a beachhead is chosen, when someone asks "how big is this market?", for an investor or planning slide, when a market number looks invented, or when deciding whether a beachhead is too small or too big. Writes the sizing section of product/market-research.md. Includes a script that computes ranges and flags unsourced inputs.
license: MIT
metadata:
  plugin: product-creation
  source: "Disciplined Entrepreneurship (Aulet), Steps 4 and 14"
---

# Market sizing

**Method source.** Aulet, Step 4 (TAM of the beachhead, built bottom-up from a count of end users and the annual revenue each represents, checked top-down and against comparables) and Step 14 (TAM of follow-on markets). **Our adaptations**: ranges instead of single numbers, the evidence labels, and SAM/SOM, which are a common practice *not* part of Aulet's method and are kept clearly separate.

## Objectives
- A defensible, sourced annual TAM range for the beachhead, with the method shown.
- A view of follow-on markets, to check the beachhead leads somewhere.
- A clear list of what is unknown and how to learn it.

## Inputs
Required: the beachhead definition (`product/market-research.md` or the user), the end-user profile if available.
Optional: desk research sources, conversation notes, pricing ideas, comparable companies.

## Steps
1. **Restate the beachhead** precisely (who, where). A vague segment makes any number meaningless.
2. **Count end users, bottom-up.** Find sources that let you count the actual end users (or organizations) in the beachhead: industry associations, registers, directories, job listings, government statistics, your own lists. Record each source with its date. Give a low and high estimate.
3. **Estimate annual revenue per end user**: what each would plausibly spend per year on a solution like yours, from their current spending on alternatives, budgets heard in conversations, and comparable products. Low and high.
4. **Compute TAM = end users × annual revenue per end user**, as a range. Run `scripts/market_size.py` ([format](references/methodology.md#script-input)).
5. **Cross-check top-down**: start from a published total market and narrow it down by the filters that define the beachhead. If top-down and bottom-up differ by a lot, find out why before trusting either.
6. **Check comparables**: what do similar products in neighbouring markets charge, and how many customers do they have?
7. **Judge the size**: is the beachhead big enough to reach positive cash flow and build references, but small enough to dominate? Aulet gives indicative ranges in the book; treat them as orientation, not a rule.
8. **Follow-on markets** (Step 14): list adjacent markets the beachhead could lead to (same product to new segments, new products to the same customers) and size each roughly. They justify the beachhead strategically; don't let them distract from it.
9. **Optional SAM/SOM**, labelled as an adaptation: SAM = the part of TAM your product and channels can actually serve now; SOM = the share you can realistically win in a stated period, with the reasoning.
10. **Write** the sizing section of `product/market-research.md` ([template](templates/output-template.md)).

## Decision framework
- **No source, no fact.** A number without a source is an **[Estimate]** (with method) or an **[Assumption]**, never a fact.
- Prefer bottom-up over top-down for the decision; use top-down only as a sanity check.
- If the low end of the range is too small to sustain the business, flag it to the orchestrator; it may mean re-choosing the beachhead.
- If ranges are very wide, the next step is research to narrow the most uncertain input, not more precise arithmetic.

## Outputs
TAM range for the beachhead, method, inputs with labels and sources, top-down and comparable checks, follow-on markets, optional SAM/SOM, unknowns and how to learn them.

## Quality criteria
- Every input has a label; every [Fact] or [Research] has a source and date.
- The calculation can be repeated by someone else from the inputs.
- Ranges, not false precision; units are annual revenue.
- Differences between methods are explained.

## Common mistakes
- Quoting an analyst's huge industry total as the TAM.
- Counting buyers when the revenue model is per end user (or the reverse).
- "If we get 1% of a huge market" reasoning.
- Adding up beachhead and follow-on markets into one big number.
- Inventing a figure to fill a gap instead of marking it **[Unknown]**.

## Dependencies
- Before: `market-segmentation` (beachhead). Helpful: `customer-profile` (who the end user is), `customer-conversations` (spending heard).
- After: `business-model` (pricing, revenue), `product-creation-orchestrator` (go/no-go on beachhead size).

## References
- [references/methodology.md](references/methodology.md): Aulet's TAM approach, top-down vs bottom-up, SAM/SOM as an adaptation, script input.
- [templates/output-template.md](templates/output-template.md): sizing section.
- `scripts/market_size.py`: computes TAM/SAM/SOM ranges and flags unlabelled or unsourced inputs.
