---
name: impact-review
description: Plan and run the measurement of what a release or experiment actually changed - instrumentation, success criteria and guardrails set before launch, the right comparison (A/B test, holdout, staged rollout, cohorts, before/after), sample sizes, reading results honestly - and decide whether to keep iterating, roll out, roll back or stop. Use before launching anything meant to move a metric, when setting up an A/B test or rollout, when results come in, when someone claims a feature "worked", when a release shipped but nobody checked its effect, at the end of a quarter, or when reviewing a launch report or experiment readout (read-only). Writes product/impact/ and feeds results back to outcomes, the opportunity tree and the roadmap. Includes a statistics script (sample size, two-proportion test, sample-ratio check, guardrails).
---

# Impact review

Shipping isn't done. A feature is done when it has moved the outcome it was built for, or when the team has learned that it won't and decided what to do instead. Without a review, "version 2" never comes, the next feature starts, and nobody knows whether anything worked.

## Where the files live
`product/impact/YYYY-MM-DD-<slug>.md`, one per release or experiment ([template](templates/impact-review.md)): the plan written before launch and the readout after. Link it from the brief and the roadmap item.

## Procedure: before launch
1. **Name the outcome** this release should move (from the brief's key result and `product/outcomes.md`), plus the leading indicators you expect to move first, and the guardrails that must not get worse.
2. **Instrument only what the decision needs** ([how](references/measurement.md)): the events that compute the success criteria and guardrails. Decide for each whether to count **people** (how many did X) or **actions** (how many X happened). Test the events before launch; broken tracking is the most common reason a review is impossible.
3. **Choose how to compare** ([options](references/measurement.md#ways-to-compare)): a randomized split (A/B) or a holdout is best; otherwise staged rollout, cohort comparison, or before/after with explicit caveats.
4. **Size it**: for a randomized test, compute the sample needed to detect the smallest change worth having (`ab_test.py size`); if traffic can't reach it in a reasonable time, choose a different comparison or a bigger change.
5. **Write the success criteria and the decision rule**: what result leads to roll out, iterate, roll back or stop. Write the review date (or the sample size that triggers it). Do this before seeing any data.

## Procedure: after launch
1. **Check the data first**: are events firing as expected? Is the split close to what was planned (sample-ratio check)? Any outages, campaigns, seasonality or pricing changes in the window?
2. **Wait for the planned sample or date.** Looking early and stopping when it looks good inflates false wins; if you must look, don't decide on it.
3. **Compute** the primary metric, leading indicators and guardrails per group (`ab_test.py compare` or `ab_test.py csv`). Report the change with its uncertainty (a range, not just a single number).
4. **Interpret** ([details](references/reading-results.md)): did the leading indicator move? Did the outcome follow? If the leading indicator moved and the outcome didn't, the link between them is weaker than thought; revisit it in `product/outcomes.md`. Look at segments only to generate new questions, not to rescue a failed test.
5. **Decide** with the rule written before launch:
   - **Roll out** (and keep monitoring guardrails);
   - **Iterate**: the direction is right, the effect too small; go back to discovery on the same opportunity;
   - **Roll back**: it hurt the outcome or a guardrail;
   - **Stop**: no effect and no promising direction; choose another solution or opportunity.
6. **Record and feed back**: write the readout; add a row to the check-ins in `product/outcomes.md`; update the `T:` and `S:` nodes in `product/opportunity-tree.md`; move the roadmap item's stage; tell the people who asked for it what happened (`discovery-updates`).

## The script
`scripts/ab_test.py` (Python 3 standard library only):
```bash
python3 scripts/ab_test.py size --baseline 0.36 --mde 0.05             # people per group to detect +5 points
python3 scripts/ab_test.py size --baseline 0.36 --mde 0.10 --relative  # +10% relative
python3 scripts/ab_test.py compare --a 180/500 --b 215/500 --expected-split 0.5 --planned 1000
python3 scripts/ab_test.py csv product/impact/results.csv              # primary metric and guardrails together
```
`compare` reports both rates, the absolute and relative difference with a 95% interval, the p-value, a sample-ratio check, and whether the planned sample was reached. `csv` does the same for several metrics, flags guardrails that got worse beyond their allowed threshold, and refuses to call a result before the planned sample. It handles conversion-type metrics (share of people who did something); for averages such as revenue per user, use the team's analytics tools and record the result in the readout.

## When there isn't enough traffic
Many B2B and internal products can't run statistically meaningful A/B tests. Then: compare cohorts before and after with care; roll out to a few accounts first and follow them closely; combine the numbers with interviews ("did reminders change how you chase clients?"); and accept a lower bar of evidence for reversible decisions. Say plainly how confident the conclusion is.

## Procedure: review a launch report or experiment readout (read-only)
Don't change the user's documents unless asked. Check:
- [ ] Success criteria and the decision rule were set before launch.
- [ ] The metric is the outcome (or a stated leading indicator of it), not just usage of the new feature.
- [ ] Tracking was verified; the split matched the plan.
- [ ] The planned sample or duration was reached; no stopping at the first good-looking day.
- [ ] The result is reported with uncertainty; small differences aren't called wins.
- [ ] Guardrails were checked.
- [ ] Segment findings are presented as hypotheses, not conclusions.
- [ ] Other changes in the period (campaigns, seasonality, pricing, outages) are considered.
- [ ] There's a decision, and it follows from the result.
Report each finding with the quoted claim and what would make it sound.

## How this connects to the other skills
- **Reads** the brief's key result and the outcome in `product/outcomes.md`.
- **Writes** `product/impact/`; updates outcome check-ins, the opportunity tree, and roadmap stages.
- A result that says "iterate" or "stop" sends the team back to `opportunity-solution-tree` and `assumption-testing`: discovery and delivery feed each other continuously.
