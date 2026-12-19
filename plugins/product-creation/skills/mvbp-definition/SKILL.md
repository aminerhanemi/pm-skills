---
name: mvbp-definition
description: Scope the MVBP (minimum viable business product) for the beachhead - the smallest product that gives customers real value, that they pay for, and that starts a feedback loop - plan how to show that customers actually adopt and pay (Aulet's "dogs eat the dog food" test) with conversion and usage metrics, and sketch the product plan beyond the beachhead. Use after the key hypotheses have been tested, when scoping an MVP or first release, when a team wants to build everything before selling, when an MVP has no paying customers, or when planning what comes after the first product. Writes product/mvbp.md, the final product-direction artifact the orchestrator reports on.
license: MIT
metadata:
  plugin: product-creation
  source: "Disciplined Entrepreneurship (Aulet) Steps 22-24"
---

# Minimum viable business product

**Method source.** Bill Aulet: Step 22, the **MVBP**, which must meet three conditions: the customer gets value from using it, the customer pays for it, and it is enough to start a feedback loop with customers. Aulet contrasts this with the narrower Lean Startup idea of a minimum viable product, which can be a test that isn't a product people pay for. Step 23, the **"dogs eat the dog food"** proof: quantitative evidence that customers buy and use the MVBP (conversion rates, usage, word of mouth). Step 24, **product plan**: what comes after the MVBP in the beachhead and in follow-on markets. **Our adaptations**: the scope test, the evidence labels, the go/no-go criteria and the link to experiment results.

## Objectives
- The smallest paid product that delivers the quantified value to the beachhead persona.
- A measurement plan that proves adoption and payment with real numbers.
- A sequenced plan for what comes next, without losing beachhead focus.

## Inputs
Required: `product/value-proposition.md` (quantified value), `product/customer-profile.md`, `product/business-model.md` (price), evaluated experiments (`product/validation-report.md`).
Optional: `product/positioning.md`, `product/acquisition.md`, `product/strategy-kernel.md`, `product/market-research.md` (follow-on markets).

## Steps
1. **Check readiness**: are the riskiest desirability and viability hypotheses supported with at least medium evidence (`product/validation-report.md`)? If not, recommend more experiments instead of building.
2. **List candidate scope** from the life-cycle use case and the value proposition. For each element ask: is it needed for the persona to get the top quantified benefit? to pay? to give feedback? Keep only what passes ([scope test](references/methodology.md#scope-test)).
3. **Choose the delivery form**: software, partly manual (concierge-style operations behind it), partner components. The MVBP may be manual behind the scenes if the customer gets the value and pays.
4. **Set price and terms** from `business-model`, including early-adopter terms.
5. **Define success metrics** (Step 23): conversion along the acquisition process (contacted → trial/pilot → paying), usage frequency, retention over the first months, referrals. Set go/no-go thresholds before launch; label them **[Hypothesis]**.
6. **Plan the feedback loop**: how you'll learn from each customer (regular conversations using `customer-conversations`, usage data), and how changes get made.
7. **Product plan** (Step 24): what to add for the beachhead after the MVBP, and which follow-on market comes next with what changes, in sequence. Keep it high level; it's a direction, not a commitment.
8. **Write `product/mvbp.md`** ([template](templates/output-template.md)).

## Decision framework
- If a customer wouldn't pay for it, it's not an MVBP; it's a prototype or an experiment.
- Cut anything that doesn't serve value, payment or feedback, even if customers asked for it.
- Don't scale sales or build for follow-on markets until the Step 23 metrics are met in the beachhead.
- If metrics miss after a fair period, go back to `experiment-evaluation` (pivot or kill), not to adding features.

## Outputs
`product/mvbp.md`: readiness check, MVBP scope (in/out with reasons), delivery form, price and terms, success metrics and thresholds, feedback loop, product plan.

## Quality criteria
- Each in-scope element is justified by value, payment or feedback.
- Thresholds are numeric and set in advance.
- The plan states which hypotheses are still open.
- Follow-on steps don't distract from the beachhead.

## Common mistakes
- A free pilot presented as an MVBP.
- An "MVP" that takes a year to build.
- Feature lists driven by the loudest prospect.
- No measurement until after launch.

## Dependencies
- Before: `value-proposition`, `customer-profile`, `business-model`, `experiment-evaluation`; helpful `positioning`, `customer-acquisition`, `strategy-kernel`.
- After: `product-creation-orchestrator` (final recommendation); for ongoing product work after launch, the `product-management` plugin (outcomes, discovery, roadmaps).

## References
- [references/methodology.md](references/methodology.md): Aulet Steps 22–24, MVBP vs MVP, scope test, metrics.
- [templates/output-template.md](templates/output-template.md).
