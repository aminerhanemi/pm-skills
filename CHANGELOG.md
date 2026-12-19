# Changelog

## product-management 0.2.0 (2026-12-18)

New skill `product-strategy` (from *Escaping the Build Trap* ch. 10–14, *INSPIRED* ch. 24–27 and 37):

- Strategy as a decision framework: company vision, strategic intents, product vision, product strategy (one target market at a time), product principles, product initiatives, portfolio balance.
- Diagnosing the knowledge, alignment and effects gaps before writing anything.
- Choosing the next target market by size, go-to-market fit, time to market, fit with intents and evidence.
- Product principles written as trade-off rules, tested against past decisions.
- Product initiatives as problem statements with a business result, handed to `product-outcomes`.
- Canvas for brand-new products, with the value risk tackled first.
- Applying the strategy to a request (fits / park / doesn't fit) and a read-only review checklist.
- `templates/strategy.md`, the shared `product/strategy.md` file with a change log.

## product-management 0.1.0 (2026-12-18)

New plugin and first skill, `product-outcomes` (from *Escaping the Build Trap* ch. 15–16, *INSPIRED* ch. 28–30 and *Continuous Discovery Habits* ch. 3):

- Business outcomes, product outcomes, traction metrics and outputs, with five tests to tell them apart and a table of common rewrites.
- Procedure to set outcomes: from strategy to business outcome, candidate product outcomes, metric definitions, one primary focus, guardrails, learning vs performance goals, baselines, targets.
- Turning a feature request or "build X by date" into an outcome, and keeping real deadlines as labelled commitments.
- Preparing the goal-setting conversation with leadership.
- Weekly check-ins, end-of-period scoring and decisions.
- Read-only review of existing goals and OKRs, with a checklist.
- References: outcome types, AARRR and HEART metrics, metric definitions, sizing targets, OKRs, scoring, commitments, the chain from vision to experiments, OKRs at scale.
- `templates/outcomes.md`, the shared `product/outcomes.md` file.
- `scripts/outcomes_lint.py`: lints an outcomes file (human-readable or `--json`, exit 1 on errors).
