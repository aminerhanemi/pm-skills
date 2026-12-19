---
name: business-model
description: Design how the new product makes money and check the unit economics - choose a business model that fits how customers get value, set a value-based pricing framework, estimate lifetime value (LTV) as the present value of profits from a customer, work out what it costs to win each customer (CoCA) over time, compare them, and lay it all out on a Business Model Canvas whose risky boxes become hypotheses. Use when choosing between subscription, licensing, usage, transaction or other models, setting prices, building unit economics for a plan or investor, when a team can't say whether customers will be profitable, or when reviewing an existing business model (read-only). Writes product/business-model.md. Includes a script for LTV, CoCA, LTV:CoCA and payback.
license: MIT
metadata:
  plugin: product-creation
  source: "Disciplined Entrepreneurship (Aulet) Steps 15-17, 19; Business Model Canvas (Osterwalder) as used in Testing Business Ideas"
---

# Business model and unit economics

**Method sources.** Aulet: Step 15 (**design a business model**: how you capture part of the value you create, chosen creatively and to fit the customer), Step 16 (**pricing framework**: based on value to the customer, not on cost; informed by the DMU and alternatives), Step 17 (**lifetime value**: the net present value of the profits an average customer brings over about five years, using revenue streams, gross margins, retention, product life, repurchase rate and the cost of capital), Step 19 (**cost of customer acquisition**: all sales and marketing spending over a period divided by new customers, and how it falls from short to long term). Aulet relays David Skok's rule of thumb: aim for an LTV of roughly 3x CoCA or more. The **Business Model Canvas** by Alexander Osterwalder (Strategyzer), used in *Testing Business Ideas* to expose desirability, feasibility and viability hypotheses. **Our adaptations**: evidence labels, ranges, the script, and the hand-off to assumption mapping.

## Objectives
- A business model that matches how customers get value and how they buy.
- A pricing framework grounded in quantified value.
- Honest LTV and CoCA ranges, and the conditions under which the business works.
- The riskiest parts of the model visible as hypotheses.

## Inputs
Required: the value proposition (`product/value-proposition.md`), the DMU and acquisition process (`product/customer-profile.md`, `product/acquisition.md`).
Optional: `product/market-research.md` (TAM), `product/competitive-alternatives.md` (prices), `product/positioning.md`, cost estimates.

## Steps
1. **Generate model options** (Step 15) ([list](references/methodology.md#business-model-options)): one-time sale plus maintenance, subscription, usage or metered, consumables, transaction fee, licensing, advertising, shared savings, freemium and others. For each: does it match how this customer gets value and budgets? Pick one, and note why the others lost.
2. **Pricing framework** (Step 16): start from the quantified value (`value-proposition`), the alternatives' prices and the DMU's budget habits. Set a price range that captures a fair share of the value. Decide early-adopter terms (discounts in exchange for references or feedback, time-limited). It's easier to lower prices than raise them.
3. **LTV** (Step 17): gather inputs per revenue stream (one-time revenue, recurring revenue, upsell, gross margin, retention rate, product life and repurchase rate, cost of capital), label each, and compute the present value of profits per customer over ~5 years with `scripts/unit_economics.py` ([input format](references/methodology.md#script-input)). Use low and high cases.
4. **CoCA** (Step 19): estimate from the acquisition map (`product/acquisition.md`: effort and cost per customer) and as total sales and marketing spend ÷ new customers, for short, medium and long term. CoCA is usually very high at first and falls as word of mouth and repeatable channels kick in.
5. **Compare**: LTV:CoCA ratio and payback time. If LTV doesn't comfortably exceed CoCA in the medium term, change something: price, model, retention, channel or beachhead.
6. **Business Model Canvas**: fill the nine blocks (customer segments, value propositions, channels, customer relationships, revenue streams, key resources, key activities, key partnerships, cost structure) from the artifacts so far. Mark each block's content with an evidence label.
7. **Extract hypotheses**: for each risky block, write a desirability, feasibility or viability hypothesis and send it to `assumption-mapping`.
8. **Write `product/business-model.md`** ([template](templates/output-template.md)).

## Decision framework
- Value-based price ≥ cost-plus price; if customers won't pay well above cost, the value proposition is too weak.
- LTV:CoCA comfortably above 1 is the minimum for survival; Aulet relays a ~3:1 rule of thumb for healthy growth (it varies by business).
- If LTV depends on a retention rate nobody has measured, treat the whole result as an **[Estimate]** with the retention as the key assumption.
- Choose a model that's simple for the DMU to buy; complexity lengthens the sales cycle.

## Procedure: review an existing model (read-only)
Read the plan or spreadsheet; don't edit it. Check: price set on value; LTV inputs sourced; CoCA includes all sales and marketing costs; time horizons stated; the canvas blocks consistent with the other artifacts; risky assumptions named. Report findings with suggested corrections.

## Outputs
`product/business-model.md`: model choice and alternatives considered, pricing framework, LTV inputs and results, CoCA by horizon, LTV:CoCA and payback, Business Model Canvas, hypotheses handed over.

## Quality criteria
- Every input has a label; the calculation is reproducible.
- Low and high cases, not one optimistic number.
- CoCA is not understated by leaving out founders' time.
- The canvas matches the segment, value proposition and channels already defined.

## Common mistakes
- Cost-plus pricing for a high-value product.
- LTV with 100% retention or no discounting.
- CoCA counting only ad spend.
- Copying a competitor's model without checking fit.
- Treating the canvas as a finished plan rather than a set of hypotheses.

## Dependencies
- Before: `value-proposition`, `customer-profile`, `customer-acquisition`; helpful `market-sizing`, `competitive-alternatives`.
- After: `assumption-mapping` (viability hypotheses), `mvbp-definition`, `strategy-kernel` (if economics force a change).

## References
- [references/methodology.md](references/methodology.md): Aulet Steps 15–17 and 19, Business Model Canvas, script input.
- [templates/output-template.md](templates/output-template.md).
- `scripts/unit_economics.py`: LTV, CoCA, LTV:CoCA, payback.
