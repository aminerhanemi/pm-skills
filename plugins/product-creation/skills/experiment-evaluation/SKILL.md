---
name: experiment-evaluation
description: Evaluate the results of business-idea experiments honestly - compare the evidence with the success and invalidation criteria set beforehand, judge the strength of the evidence (said vs did, opinion vs fact, lab vs real world, small vs large investment), write a Learning Card, update the assumption map, and decide whether to persevere, pivot or kill. Use when an experiment has finished, when results are ambiguous or "mostly positive", when a team wants to declare an idea validated, at a validation review or investor update, or when auditing past experiments (read-only). Reads product/experiments/; writes learning cards and product/validation-report.md. Includes a script that checks test and learning cards and summarizes validation status.
license: MIT
metadata:
  plugin: product-creation
  source: "Testing Business Ideas (Bland, Osterwalder): Learn and Decide"
---

# Experiment evaluation

**Method source.** Bland and Osterwalder, *Testing Business Ideas*: **Learn** (analyze the evidence from one or more experiments, judge its strength, capture insights on a **Learning Card**: what we believed, what we observed, what we learned, what we'll do) and **Decide** (**persevere** with the idea, **pivot** a part of it, or **kill** it, based on the evidence, and update confidence in each hypothesis). The book judges evidence as stronger when it comes from what people do, from facts rather than opinions, from real-world settings, and from larger investments by the participants. **Our adaptations**: the verdict rules, the validation report, evidence labels and the script. Never fabricate or "fill in" results; an experiment without data has no result.

## Objectives
- A fair verdict on each tested hypothesis, using the criteria fixed before the run.
- A clear view of how strong the evidence really is.
- A decision with reasons, and updated priorities for what to test next.

## Inputs
Required: the Test Card(s) and the raw results.
Optional: `product/assumption-map.csv`, earlier learning cards, conversation reviews related to the same hypotheses.

## Steps
1. **Check the experiment ran as designed**: audience, sample size, duration, stimulus. Note deviations; a broken experiment produces "unclear", not "passed".
2. **Compare with the criteria** written on the Test Card: supported (met the "right if"), refuted (hit the "wrong if"), or unclear (between them, or too little data). Never change the thresholds afterwards.
3. **Rate evidence strength** ([rubric](references/methodology.md#evidence-strength)): say vs do; opinion vs fact; lab vs real world; small vs large commitment. Also data reliability (sample size, bias, measurement errors).
4. **Combine with other evidence** on the same hypothesis (earlier experiments, conversations). Report contradictions.
5. **Write the Learning Card** ([template](templates/learning-card.md)): We believed that ... / We observed ... / From that we learned that ... / Therefore, we will ... . Separate observation (data) from interpretation.
6. **Update the map**: proposed new evidence score and status for each hypothesis in `product/assumption-map.csv` (apply only with the user's agreement, or if they asked you to maintain it).
7. **Decide** ([guide](references/methodology.md#persevere-pivot-or-kill)): **persevere** (keep going, next test with stronger evidence), **pivot** (change one element: segment, value proposition, channel, revenue model, then re-test), or **kill** (stop the idea or this direction). Record who decided and why.
8. **Update `product/validation-report.md`** ([template](templates/validation-report.md)): status of every key hypothesis, evidence strength, decisions, and what to test next. Run `scripts/experiments.py product/experiments` to check the cards and build the summary table.

## Decision framework
- **Supported** needs behavioral evidence of adequate strength; positive opinions alone are at most weak support.
- One supported experiment rarely validates an important hypothesis; look for converging evidence from several.
- If the riskiest desirability hypothesis is refuted with strong evidence, pivot or kill before testing feasibility or viability details.
- Killing an idea on good evidence is a success of the process, not a failure.
- When evidence is unclear, the next step is a better experiment, not a reinterpretation.

## Procedure: audit past experiments (read-only)
Read the cards and results without editing them. Report: criteria missing or changed after the fact, wrong audience, evidence based only on opinions, decisions that don't follow from results, hypotheses declared validated on one weak test.

## Outputs
`product/experiments/<id>-learning-card.md` per experiment and `product/validation-report.md` (all key hypotheses with status, evidence strength, decisions, next tests).

## Quality criteria
- Each verdict refers to the pre-set criteria and the raw numbers.
- Evidence strength is rated and explained.
- Observation and interpretation are separated.
- Each decision states what was learned and what happens next.

## Common mistakes
- Moving the goalposts.
- Treating sign-ups or likes as revenue-grade evidence.
- Ignoring experiments that failed.
- Running more and more tests to avoid a decision.
- Recording results that never happened.

## Dependencies
- Before: `experiment-design` (Test Cards) and running the experiment.
- After: `assumption-mapping` (updated scores), `experiment-design` (next test), `mvbp-definition` (once key hypotheses are supported), `product-creation-orchestrator` (decision).

## References
- [references/methodology.md](references/methodology.md): evidence strength, Learning Card, persevere/pivot/kill, combining evidence.
- [templates/learning-card.md](templates/learning-card.md), [templates/validation-report.md](templates/validation-report.md).
- `scripts/experiments.py`: checks Test and Learning Cards; summarizes status.
