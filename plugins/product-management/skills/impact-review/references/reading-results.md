# Reading results honestly

## Uncertainty
Every measured difference has noise. Report it as a range: "the new version raised on-time payment by 4 points (95% interval: 1 to 7 points)". If the range includes zero, you haven't shown an effect, even if the point estimate looks good. If it's entirely above zero but below the change that matters, the effect is real but small.

The p-value is the probability of seeing a difference at least this large if there were truly no effect. Below 0.05 is the common convention; it isn't the probability the change works, and it says nothing about whether the effect is big enough to matter.

## Common traps
| Trap | What happens | Instead |
|---|---|---|
| **Peeking** | Checking daily and stopping when it looks significant | Fix the sample or date in advance; decide only then |
| **Many metrics** | Among twenty metrics, one moves by chance | Name one primary metric in advance; treat others as supporting |
| **Segment fishing** | "It didn't work overall, but it worked for Android users in March" | Treat as a new hypothesis to test, not a result |
| **Novelty effect** | People click the new thing because it's new | Look at the trend over time; check again after a few weeks |
| **Feature usage as success** | "40% used it!" without the outcome moving | Usage is a traction metric; judge by the outcome |
| **Survivorship** | Comparing users who chose to use the feature with those who didn't | They differ anyway; compare randomized groups or similar cohorts |
| **Ignoring guardrails** | Conversion up, refunds up more | Check guardrails before declaring success |
| **Confounding** | A marketing campaign started the same week | Note other changes; prefer randomized comparisons |
| **Sample-ratio mismatch** | 50/50 planned, 53/47 observed | Find the bug before trusting anything |

## From the leading indicator to the outcome
The release may move the leading indicator (more owners turn on reminders) without the outcome following (on-time payment unchanged). Possible reasons:
- the link between the two was wrong;
- the effect is real but needs more time to show in the outcome;
- the people affected are too few to move the overall number.
Check which, and update the outcome's "leading indicator for" reasoning in `product/outcomes.md`.

## Deciding
Use the rule written before launch. When the result is in a gray zone:
- If the decision is easy to reverse, lean toward acting and keep watching.
- If it's hard to reverse or costly, gather more evidence first.
- If the direction is promising but the effect is small, iterate on the same opportunity rather than moving on.

## Writing the readout
Lead with the decision and the reason in two sentences. Then: what was tested, with whom, for how long; the primary result with its range; guardrails; what we learned (including from interviews); what changes next. Keep it to a page; link the data. Share it with the people who asked for the work.

## Blameless learning
When a release doesn't work, the question is what the team will learn, not who to blame. Most ideas don't work on the first try; a team that hides failures stops testing. Hold a short retrospective: was the opportunity wrong, the solution, the execution, or the measurement? Record the answer.
