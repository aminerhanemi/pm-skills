---
name: outcome-roadmap
description: Create, update, communicate and review an outcome-based product roadmap - problems and outcomes arranged as now / next / later with confidence stages, dates only for real commitments, and separate views for the team, leadership and sales or customers - and move an organization away from feature-and-date roadmaps. Use when someone asks for a roadmap, a quarterly or annual plan, a release plan for stakeholders or sales, a "what are we building and when" answer, a way to handle date commitments, or wants an existing roadmap reviewed (read-only). Reads outcomes, strategy and prioritization; writes product/roadmap.md. Includes a script that checks the roadmap and produces audience-specific views.
---

# Outcome roadmap

A list of features with dates is read as a promise, whatever disclaimers it carries. Yet many of those features won't deliver the hoped-for result, and the ones that do usually need several rounds before they pay off. Teams then either ship things that don't work, to keep the promise, or break the promise. A roadmap of **problems to solve and the outcomes they should move**, with honest confidence levels and dates only where they're truly needed, answers the questions roadmaps exist for without that trap.

## What a roadmap has to answer
Leadership and the rest of the company need roadmaps for two legitimate reasons. An alternative must answer both:
1. **Are teams working on the most valuable things?** → each item names the outcome it serves and why it's first.
2. **What can the business count on, and when?** → a short list of explicit commitments with dates, made responsibly.
Plus a third, for sales and customers: **what is real enough to talk about?** → only items far enough along.

## Structure
`product/roadmap.md` ([template](templates/roadmap.md)), three horizons:

| Horizon | Meaning | Detail |
|---|---|---|
| **Now** | Teams are working on it | Problem, outcome, current stage, what we've learned |
| **Next** | Likely to start within a few months | Problem and outcome; solution ideas optional |
| **Later** | Important, not yet | Theme or problem only |

Each item:
- **Problem / theme**: the customer or business problem, not a feature name.
- **Outcome**: the metric it should move, linked to `product/outcomes.md`.
- **Strategy link**: the strategic intent or initiative it serves.
- **Hypothesis**: "We believe <solving this> will <move the metric> because <evidence>."
- **Stage** ([definitions](references/stages-and-commitments.md#stages)): exploring → early access → limited rollout → available to all.
- **Confidence**: low / medium / high, with the reason.
- **Commitment**: none, or the deliverable and date (only for real commitments).

## Procedure: build or refresh the roadmap
1. **Read the inputs**: `product/strategy.md` (intents, focus market), `product/outcomes.md`, `product/opportunity-tree.md`, `product/prioritization.md`, `product/briefs/`. If the strategy or outcomes are missing, say so and suggest `product-strategy` or `product-outcomes`; a roadmap without them is a feature list.
2. **Now**: the target opportunities and in-flight slices for each team, with stage and what's been learned.
3. **Next**: the next opportunities or initiatives by priority; mark confidence.
4. **Later**: themes from the strategy that are not yet being worked on.
5. **Commitments**: list each real date dependency (contract, regulation, partner, event, another team waiting). For each, follow the [commitment process](references/stages-and-commitments.md#high-integrity-commitments): commit only once discovery shows it's feasible and roughly how long it takes, and the team agrees. Keep them few.
6. **Check** with the script; fix items without outcomes, dates on non-commitments, too many items in Now.
7. **Produce audience views** and share them (below).
8. **Update** at least monthly and after any significant learning; keep a change log so people see why things moved.

## Audiences
| Audience | Show | Leave out |
|---|---|---|
| **Team** | Everything: hypotheses, evidence, stages, open questions | Nothing |
| **Leadership** | Outcomes and progress against them, why items are in this order, commitments and their status, risks | Story-level detail |
| **Sales, support, customers** | Items at "limited rollout" or "available to all", plus commitments; problems being worked on, phrased as benefits | Unvalidated ideas, internal hypotheses, dates that aren't commitments |

Agree with sales which stages they may talk about. That agreement prevents most product–sales friction: sales gets something reliable to sell; the team isn't held to ideas still being tested.

```bash
python3 scripts/roadmap.py check product/roadmap.md
python3 scripts/roadmap.py view product/roadmap.md --audience sales > roadmap-sales.md
python3 scripts/roadmap.py view product/roadmap.md --audience leadership
```

## Procedure: move away from a feature-and-date roadmap
Don't fight it head-on; replace it step by step ([details](references/transition.md)):
1. For each feature on the current roadmap, add the problem it solves and the outcome it should move.
2. After each release, report the outcome, not just the delivery.
3. When a feature ships and the outcome doesn't move, show it, and propose iterating on the problem instead of moving to the next feature.
4. Introduce stages and confidence; keep dates only for commitments.
5. Once leadership trusts the outcome reports, switch the roadmap's main view to problems and outcomes.

## Procedure: review an existing roadmap (read-only)
Don't edit the user's roadmap unless asked. Run the script if it follows the template; otherwise read it and check:
- [ ] Items are problems or outcomes, not feature names; each links to a metric and a strategic intent.
- [ ] Dates appear only on genuine commitments, which were made after enough discovery and with the team's agreement.
- [ ] Confidence and stage are honest; later items are less detailed.
- [ ] The order matches the strategy and prioritization; nothing important to the strategy is missing.
- [ ] The number of items in "now" matches the number of teams (one target per team).
- [ ] The version shown to customers contains only what's real enough to promise.
- [ ] It's been updated recently and has a change log.
Report findings with the quoted item and a suggested rewrite.

## Review rhythm
Match communication to the strategy's time spans ([details](references/stages-and-commitments.md#review-rhythm)): a quarterly business review on intents and financial outcomes, a quarterly product review on initiatives and what teams learned, a monthly release review on what's shipping and its success metrics. These meetings surface progress and red flags; decisions happen as soon as they're needed, not only there.

## How this connects to the other skills
- **Reads** `product/strategy.md`, `product/outcomes.md`, `product/opportunity-tree.md`, `product/prioritization.md`, `product/briefs/`.
- **Writes** `product/roadmap.md` and audience views.
- `impact-review` updates items' results and stages; `discovery-updates` uses the leadership view in stakeholder updates.
