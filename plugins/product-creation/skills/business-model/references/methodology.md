# Methodology: business model and unit economics

## Aulet (original)
- **Business model (Step 15)**: the framework for capturing part of the value you create. Look at what the customer is used to, how they budget, how competitors charge, and what creates the best long-term relationship. Be creative; the model can be a competitive weapon.
- **Pricing framework (Step 16)**: price based on the value to the customer (from the quantified value proposition), not on your costs. Consider the DMU, alternatives and benchmarks. Early customers may get special terms, ideally in exchange for being references. Prices are easier to lower than to raise.
- **Lifetime value (Step 17)**: the net present value of the profits an average new customer generates over about five years. Inputs include one-time and recurring revenue streams, upsell, gross margin per stream, retention rate, product life and repurchase rate, and the business's cost of capital (high for a new venture).
- **Cost of customer acquisition (Step 19)**: total sales and marketing expense in a period divided by new customers acquired, estimated for short, medium and long term; drivers to reduce it include better targeting, sales efficiency, and word of mouth. Aulet quotes David Skok's rule of thumb that LTV should be at least about 3 times CoCA for SaaS, with room for error.

## Business model options (list adapted from common practice and Aulet's discussion)
One-time sale (+ maintenance) · subscription · usage/metered · consumables · upsell of higher-margin add-ons · transaction or brokerage fee · licensing · franchise · advertising or data (careful with privacy) · shared savings · freemium · parking-meter or penalty charges · cost-plus · hourly.

## Business Model Canvas (Osterwalder)
Nine blocks: customer segments, value propositions, channels, customer relationships, revenue streams, key resources, key activities, key partnerships, cost structure. *Testing Business Ideas* uses the canvas to shape an idea and pull out three kinds of hypotheses: **desirability** (do they want it: segments, value propositions, channels, relationships), **feasibility** (can we do it: resources, activities, partners), **viability** (should we do it: revenue and costs).

## How they differ
Aulet's steps compute and test the economics for one beachhead in detail; the canvas gives a one-page view of the whole model and a map of where hypotheses sit. We compute with Aulet and display and extract hypotheses with the canvas.

## Script input
`scripts/unit_economics.py` reads JSON with low and high cases:
```json
{"currency": "$", "years": 5, "cases": {
  "low":  {"one_time": 0, "one_time_margin": 0, "annual_recurring": 6000, "recurring_margin": 0.75,
           "annual_upsell": 0, "upsell_margin": 0.8, "retention": 0.70, "cost_of_capital": 0.5,
           "coca": 9000},
  "high": {"annual_recurring": 12000, "recurring_margin": 0.85, "retention": 0.85, "cost_of_capital": 0.35,
           "coca": 5000}}}
```
Retention is the share of customers who keep paying each year; profits in year t (from year 1) are weighted by retention^(t-1) and discounted by (1 + cost of capital)^t; one-time revenue counts in year 0; `repurchase_rate` and `product_life_years` add repeat one-time purchases. Missing keys in "high" fall back to "low". Add `"labels": {"retention": "assumption", ...}` to have unlabelled inputs flagged.
