---
name: customer-acquisition
description: Map, step by step, how a beachhead customer goes from not knowing the product to paying for it - who in the decision-making unit acts at each step, how long it takes, what can block it and what it costs - identify the windows of opportunity and triggers when customers are open to change, and plan how the revenue engine will evolve from founder-led selling to scalable channels. Use when planning go-to-market or first sales, when deals stall, when estimating the sales cycle or the cost of acquiring a customer, when choosing sales channels, or before calculating CoCA. Writes product/acquisition.md, read by business-model, assumption-mapping and mvbp-definition.
license: MIT
metadata:
  plugin: product-creation
  source: "Disciplined Entrepreneurship (Aulet) Steps 13, 13A, 18"
---

# Customer acquisition

**Method source.** Aulet's map of how a customer is acquired and pays (Step 13: the steps, people, time and obstacles from first contact to payment, building on the decision-making unit from Step 12); his windows-and-triggers step (13A: when customers are open to buying, and how to act at those moments, including the role of habits); and the scalable revenue engine (Step 18: how selling evolves over the short, medium and long term across sales channels). **Our adaptations**: the evidence labels, the obstacle table and the hand-off of cycle time and cost to `business-model`.

## Objectives
- A realistic map of how a customer actually buys, with time and obstacles.
- Clear windows of opportunity and the triggers that create action.
- A plan for how acquisition shifts from founders to repeatable channels.

## Inputs
Required: the decision-making unit and persona (`product/customer-profile.md`), the beachhead.
Optional: `product/positioning.md`, `product/value-proposition.md` (life cycle), conversation notes, early sales data.

## Steps
1. **List the steps** from the customer's first awareness to payment and renewal: becoming aware, engaging, evaluating (trials, demos, references), getting budget and approvals, purchasing, onboarding, paying. Use the life-cycle use case from `value-proposition` as a starting point.
2. **For each step, note** ([table](templates/output-template.md)): which DMU members act, what they need to see, how long it takes, what could stop it (budget timing, security review, procurement, switching costs), and what it costs you (people's time, materials). Label each entry; early on most are **[Assumption]** until a few real deals happen.
3. **Estimate the sales cycle** (from first contact to payment) as a range, and the total effort per customer. Hand both to `business-model` (CoCA).
4. **Windows of opportunity** (Step 13A): when is the customer most open to change? (budget cycles, contract renewals, regulation dates, seasonal peaks, a new hire, a painful incident). List them with evidence.
5. **Triggers**: design actions that meet customers at those windows (outreach timing, offers, content, partner introductions), and plan how to make the product part of a habit once adopted.
6. **Revenue engine over time** (Step 18): short term (founders and direct sales to the first customers), medium term (repeatable motion: inside sales, marketing-generated demand, a few partners), long term (channels that scale: resellers, self-serve, partnerships), each justified by the customer's LTV and buying behavior. Note which channels fit the persona's watering holes.
7. **Name the blockers** and turn the critical ones into assumptions for `assumption-mapping`.
8. **Write `product/acquisition.md`**.

## Decision framework
- If the cycle is longer than the venture's runway allows, change the beachhead, the offer (e.g. a pilot) or the buyer.
- Channels must match LTV: expensive field sales need high lifetime value; low LTV needs self-serve or very cheap channels.
- The first customers are acquired by the founders; don't hire sales before the founders can sell repeatedly.
- Every step with a veto holder needs a plan for that person.

## Outputs
`product/acquisition.md`: acquisition map with DMU roles, durations, obstacles and costs; sales cycle range; windows and triggers; revenue engine plan by horizon; blockers sent to assumptions.

## Quality criteria
- Steps are written from the customer's side, not the sales team's.
- Times and costs are ranges with labels.
- Windows of opportunity have evidence (conversations, public dates).
- The engine plan links channel choice to LTV.

## Common mistakes
- A one-step "they sign up" map for a B2B sale.
- Forgetting procurement, IT, legal or security reviews.
- Planning scalable channels before any repeatable sale.
- Ignoring the inertia of the status quo.

## Dependencies
- Before: `customer-profile` (DMU), `value-proposition`; helpful `positioning`.
- After: `business-model` (CoCA, LTV-driven channels), `assumption-mapping`, `mvbp-definition`.

## References
- [references/methodology.md](references/methodology.md): Aulet's Steps 13, 13A and 18.
- [templates/output-template.md](templates/output-template.md).
