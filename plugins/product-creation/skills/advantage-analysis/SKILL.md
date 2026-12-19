---
name: advantage-analysis
description: Identify where a new product can build a real, defensible advantage - define its Core (Aulet), examine Rumelt's sources of power (leverage, focus, design, chain-link constraints, isolating mechanisms, waves of change, competitors' inertia) and decide how to deepen and protect the advantage - with every claim backed by evidence. Use when asked "what is our moat?", "why won't a big company copy this?", when defining what the startup must be best at, when a patent or "first mover" is offered as the advantage, before writing a guiding policy, or when evaluating whether an opportunity is worth pursuing. Writes product/advantage.md, read by strategy-kernel, positioning and business-model.
license: MIT
metadata:
  plugin: product-creation
  source: "Good Strategy/Bad Strategy (Rumelt) chapters 6, 8-14; Disciplined Entrepreneurship (Aulet) Step 10"
---

# Advantage analysis

**Method sources.** Richard Rumelt's **sources of power** in *Good Strategy/Bad Strategy* (Part II of the book, which covers, among others, leverage, focus, design and dynamics) and his treatment of **competitive advantage** and **isolating mechanisms**. Bill Aulet's Step 10, **Define your Core**: the capability or asset that lets you deliver what customers value far better than anyone else and that others find very hard to copy. **Our adaptations**: the evidence-scored inventory, the combined worksheet, and the hand-off to the kernel. The two authors look from different angles, kept separate below: Aulet asks the founders to *choose and build* one Core; Rumelt asks *where asymmetries already exist or can be created* and how to protect them.

## Objectives
- One clearly stated Core the founding team commits to building.
- An honest inventory of the asymmetries the product can use, and of those it lacks.
- A plan to deepen and protect the advantage over time.

## Inputs
Required: the product idea, target customer, the team's capabilities and assets.
Optional: `product/competitive-alternatives.md`, `product/value-proposition.md`, `product/market-research.md`, `product/strategy-kernel.md`.

## Steps
1. **List candidate Cores** (Aulet): what could you become better at than anyone, in a way that's very hard to copy? Common kinds: network effects, customer service, lowest cost, user experience, and others specific to the business ([list](references/methodology.md#core-aulet)). For each: why customers would value it, why rivals couldn't match it soon, what it would take to build. A patent alone is rarely a Core.
2. **Pick one Core** with the founders' agreement; note what you'll invest in to strengthen it. The Core is a capability, not a customer benefit; don't restate the value proposition.
3. **Inventory sources of power** (Rumelt) with evidence ([checklist](references/methodology.md#sources-of-power-rumelt)): what pivotal point gives leverage? where can you focus to create advantage in a narrow segment? what design (tight fit of resources and actions) would be hard to imitate? which weakest link limits the whole system? what waves of change are shifting the market, and what incumbent inertia can you exploit?
4. **Test the advantage**: is it an advantage for *this* customer (they value it), is it *sustainable* (what isolating mechanism prevents copying: secrets, scale, network, switching costs, reputation, legal rights, specialized assets), and is it *interesting* (can you increase its value)?
5. **Plan how to grow its value**, using Rumelt's four routes: deepen it, broaden its use, increase demand for what it makes you good at, and strengthen the isolating mechanisms.
6. **Name the gaps**: where you have no advantage. These become risks for `strategy-kernel` and assumptions for `assumption-mapping`.
7. **Write `product/advantage.md`** ([template](templates/output-template.md)).

## Decision framework
- An advantage that customers don't care about isn't one; check against the persona's priorities.
- "We're first" and "we have a patent" need an isolating mechanism and evidence to count.
- Prefer one Core the team can really build over several half-hearted ones.
- If there's no credible Core or source of power, say so; the orchestrator may recommend a narrower beachhead or a different idea.

## Outputs
`product/advantage.md`: Core decision and plan, sources-of-power inventory with labels, sustainability test, growth routes, gaps and risks.

## Quality criteria
- Each source of power cites evidence or is labelled as an assumption.
- The Core is a capability or asset, not a benefit.
- The isolating mechanism is named concretely.
- Weaknesses are as visible as strengths.

## Common mistakes
- Listing every strength as a moat.
- Confusing the Core with the value proposition.
- Assuming incumbents will be slow without evidence of their inertia.
- Ignoring the weakest link that caps performance.

## Dependencies
- Before: `competitive-alternatives`, `customer-profile`; helpful `value-proposition`.
- After: `strategy-kernel` (guiding policy draws on it), `positioning` (unique attributes), `business-model`.

## References
- [references/methodology.md](references/methodology.md): Aulet's Core; Rumelt's sources of power, advantage, isolating mechanisms, dynamics.
- [templates/output-template.md](templates/output-template.md).
