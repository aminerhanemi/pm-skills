---
name: strategy-kernel
description: Write or review a product strategy using Richard Rumelt's kernel - a diagnosis that names the critical challenge, a guiding policy for dealing with it, and coherent actions that carry it out, with proximate objectives - and detect the hallmarks of bad strategy (fluff, not facing the challenge, goals mistaken for strategy, bad objectives). Use when a new product or venture needs a strategy, when a "strategy" is really a list of goals, values or slogans, when priorities conflict, when deciding what to focus on and what to give up, or when reviewing an existing strategy document (read-only). Writes product/strategy-kernel.md, read by positioning, business-model, mvbp-definition and the orchestrator.
license: MIT
metadata:
  plugin: product-creation
  source: "Good Strategy/Bad Strategy (Rumelt), especially chapters 3-5, 7, 16-18"
---

# Strategy kernel

**Method source.** Richard Rumelt, *Good Strategy/Bad Strategy*. The **kernel** of a strategy has three parts: a **diagnosis** that makes sense of the challenge, a **guiding policy** that sets an overall approach to it, and **coherent actions** that are coordinated to carry out the policy. Rumelt also describes **proximate objectives** (targets close enough to be achievable) and the **hallmarks of bad strategy**. He treats a strategy as a **hypothesis** to be tested. **Our adaptations**: applying the kernel to a new product, the evidence labels, the review rubric, and the link to experiments.

## Objectives
- Name the single most important challenge the product faces, based on evidence.
- Choose an approach that concentrates effort where it gives an advantage.
- Commit to a short list of actions that reinforce each other.
- Catch strategies that are only ambitions, slogans or lists.

## Inputs
Required: the product idea and situation (market, customer, team, resources).
Optional: `product/market-research.md`, `product/customer-profile.md`, `product/competitive-alternatives.md`, `product/conversations/review-*.md`, `product/business-model.md`, an existing strategy document.

## Steps
1. **Gather the situation**: what the team knows about the market, customers, alternatives, its own strengths and constraints, with evidence labels. Missing basics (who the customer is) → run the relevant skill first or ask.
2. **Diagnose** ([how](references/methodology.md#diagnosis)): list the obstacles and forces at play; find the **crux**, the challenge that is most critical *and* that you can do something about. Write the diagnosis in a few sentences that simplify the situation and point to where action matters. Label the evidence behind it.
3. **Set the guiding policy**: an approach that deals with the crux by drawing on a source of advantage (see `advantage-analysis`). It rules things out: write what the policy means you will **not** do.
4. **Define coherent actions**: 3–7 concrete actions (resources, people, product decisions, partnerships) that support each other and the policy. Test each: does it serve the policy? does it conflict with another action? Remove anything that's just a wish.
5. **Set proximate objectives**: near-term targets the team can actually hit that make the next step possible (e.g. "five paying groups using it weekly by June"), not a distant aspiration.
6. **Treat it as a hypothesis**: write what you believe will happen if the strategy is right, the evidence that would show it's wrong, and hand the key beliefs to `assumption-mapping`.
7. **Run the bad-strategy check** on your own draft ([rubric](references/methodology.md#hallmarks-of-bad-strategy)).
8. **Write `product/strategy-kernel.md`** ([template](templates/output-template.md)).

## Procedure: review an existing strategy (read-only)
Read the document; don't edit it. For each part, quote the text and say whether it is a diagnosis, a guiding policy, a coherent action, a goal, or fluff. Apply the four hallmarks. Report: what is missing from the kernel, which "strategies" are really goals, which actions conflict, and a suggested kernel in your own words for the authors to consider.

## Decision framework
- **No diagnosis, no strategy.** If you can't state the challenge, stop and investigate.
- **Focus beats breadth**: a policy that tries to serve every segment or goal is not a policy.
- Prefer a policy that uses an existing or buildable advantage over one that needs everything to go right.
- If two actions pull in different directions, choose; incoherence wastes the team's scarce resources.
- A goal ("be the market leader", "grow 50%") is an aspiration, never the strategy itself.

## Outputs
`product/strategy-kernel.md`: situation summary, diagnosis (crux), guiding policy and what it rules out, coherent actions, proximate objectives, the strategy as a hypothesis, bad-strategy self-check, open questions.

## Quality criteria
- The diagnosis is specific to this product and its evidence, not generic.
- The guiding policy excludes real options.
- Actions are concrete, resourced and mutually reinforcing.
- Proximate objectives are achievable and dated.
- Claims carry evidence labels.

## Common mistakes
- Fluff: impressive words with no content.
- Ignoring the hard problem and listing pleasant initiatives instead.
- Calling a goal or a vision a strategy.
- A long list of "strategic priorities" that don't connect.
- Copying what everyone else in the market does without a reason.

## Dependencies
- Before (helpful): `market-segmentation`, `customer-profile`, `competitive-alternatives`, `conversation-review`, `advantage-analysis`.
- After: `positioning`, `business-model`, `assumption-mapping`, `mvbp-definition`.

## References
- [references/methodology.md](references/methodology.md): the kernel, diagnosis, guiding policy, coherent action, proximate objectives, hallmarks of bad strategy, strategy as hypothesis.
- [templates/output-template.md](templates/output-template.md).
- [examples/example.md](examples/example.md): a fictional kernel and a bad-strategy rewrite.
