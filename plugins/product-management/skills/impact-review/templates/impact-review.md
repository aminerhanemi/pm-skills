# Impact review: <release or experiment>

Brief: <product/briefs/...>  |  Roadmap item: <...>  |  Owner: <who>

## Plan (written before launch, <YYYY-MM-DD>)
Outcome: <metric from product/outcomes.md, baseline>
Leading indicators: <what should move first>
Guardrails: <metric and the most it may worsen>
Comparison: <A/B | discovery split x% | holdout | staged rollout | cohorts | before/after>
Who is included: <population, how assigned>
Sample / duration: <people per group from ab_test.py size, or review date>
Events needed: <list; verified on <date> by <who>>
Success criteria: <e.g. B at least 3 pts higher with the 95% interval above zero>
Decision rule:
- Roll out if: <...>
- Iterate if: <...>
- Roll back if: <...>
- Stop if: <...>
Other things happening in the window: <campaigns, seasonality, pricing, releases>

## Readout (after, <YYYY-MM-DD>)
Decision: <roll out | iterate | roll back | stop>, because <one sentence>.

Data checks: <tracking verified, split as planned (sample-ratio check), anomalies>

| Metric | Role | A | B | Difference (95% interval) | Verdict |
|---|---|---|---|---|---|
| | primary | | | | |
| | guardrail | | | | |

What we learned (numbers and conversations):
-

Leading indicator → outcome: <did the outcome follow? If not, why might that be?>

Next steps:
- product/outcomes.md check-in added: <yes/no>
- Opportunity tree updated: <yes/no>
- Roadmap stage: <old → new>
- Told: <who asked for this, stakeholders>
