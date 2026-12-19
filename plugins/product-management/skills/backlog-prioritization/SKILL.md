---
name: backlog-prioritization
description: Prioritize a product backlog by outcome and cost of delay instead of by opinion, loudness or gut feel - trace every item to an outcome or opportunity, separate discovery, delivery, health and committed work, rank delivery work by cost of delay divided by duration (CD3), balance capacity, and turn stakeholder requests into problems. Use when deciding what to build next, ordering a backlog or a release, choosing between competing feature requests, handling a flood of stakeholder or customer requests, deciding what to cut from a release, splitting capacity between features and technical debt, or reviewing an existing backlog (read-only). Works with a CSV exported from any tracker or a plain list. Includes a cost-of-delay ranking script.
---

# Backlog prioritization

A backlog sorted by who asked loudest, or by a points formula nobody believes, produces a lot of shipped features and little movement on the outcome. Prioritize in two steps: **first decide which problem matters most** (the target opportunity, from the tree), **then order the work** that addresses it by how much waiting costs.

## Kinds of work
Sort every item into one of these before ranking:

| Kind | What it is | How it's prioritized |
|---|---|---|
| **Discovery** | Interviews, prototypes, assumption tests | By the opportunity tree: tests for the target opportunity's riskiest assumptions first |
| **Delivery** | Validated slices and stories from a brief | By cost of delay ÷ duration (below) |
| **Health** | Technical debt, reliability, security, tooling, upgrades | A protected share of capacity, ordered by the engineers by risk |
| **Commitment** | A deliverable promised by a date (contract, regulation, dependency) | Scheduled to meet the date, with buffer; kept few |
| **Request** | Something asked for by a stakeholder or customer, not yet linked to an outcome | Not ranked until turned into a problem (below) |

## Where the files live
Work from whatever the team uses: an export (CSV) from their tracker, a pasted list, or `product/backlog.csv` ([template](templates/backlog.csv)). Don't assume any particular tool. The ranking and the reasoning go in `product/prioritization.md` ([template](templates/prioritization.md)), dated.

## Procedure: prioritize
1. **Get the context**: the primary outcome (`product/outcomes.md`), the target opportunity (`product/opportunity-tree.md`), briefs and their slices (`product/briefs/`), commitments, and the team's capacity for the period.
2. **Get the items** into a table with at least: id, title, kind, the outcome or opportunity it serves, and a duration estimate (weeks of team time, rough is fine).
3. **Trace each item.** If it doesn't serve the current outcome or a commitment, and it isn't health work, ask why it's there. Don't delete; move it to "not now" with a reason, or treat it as a request.
4. **Turn requests into problems** ([how](references/requests.md)): what is the person trying to achieve, for which customers, and what happens if we don't do it? The resulting need goes to the opportunity tree; only the need's priority decides, not the request.
5. **Set capacity shares** for the period, e.g. delivery 60%, discovery 20%, health 20%, adjusted for the situation (a system in trouble needs more health work; a new product more discovery). Agree them with the engineering lead and the product leader.
6. **Estimate cost of delay for delivery items** ([how](references/cost-of-delay.md)): what does each week of not having it cost, in money if possible (revenue gained or protected, cost reduced or avoided), otherwise as a relative score of value × urgency. Note the urgency profile: standard, urgent (value decays fast), fixed date, or intangible (low now, high later).
7. **Rank by CD3** (cost of delay ÷ duration): small, valuable, urgent items first. Check fixed-date items: when must they start to finish in time?
8. **Run the script**, then sanity-check the order with the team. The numbers are a conversation tool; if the order looks wrong, find out which estimate is off rather than overriding silently.
9. **Limit work in progress.** Pull from the top; finish (and measure) before starting more. A long list of started items is worse than a short list of finished ones.
10. **Write `product/prioritization.md`**: the order, the capacity split, what was deferred and why, and when you'll revisit (usually every few weeks, or when evidence changes).

```bash
python3 scripts/cost_of_delay.py product/backlog.csv                       # rank and check
python3 scripts/cost_of_delay.py product/backlog.csv --capacity delivery=60,discovery=20,health=20 --weeks 12
python3 scripts/cost_of_delay.py product/backlog.csv --today 2027-01-10 --csv ranked.csv
```
It ranks items by CD3, shows the start-by date for fixed-date items, compares the planned work with the capacity shares, and flags items with no outcome link, no duration, durations over six weeks (slice them), requests not yet turned into problems, and a mix of money and score estimates that can't be compared.

## Deciding scope of a release
Within one brief, apply the same thinking to its stories: which parts can ship sooner and capture most of the value? A part used by few people that takes a long time to build often belongs in a later slice. A release so thin that it disappoints early customers costs more than the time it saves. Shipping isn't the end: the item is done when the outcome is checked (`impact-review`).

## Saying no
Most requests should get "not now", with the reason tied to the outcome and strategy. Make it easy for people to see the reasoning (`product/prioritization.md`) and what would change the answer (new evidence, a change in strategy). See [references/requests.md](references/requests.md#saying-no-well).

## Procedure: review an existing backlog (read-only)
Don't change the user's backlog or tracker unless asked. Report:
- items with no link to an outcome, opportunity, commitment or health need;
- solutions with no problem stated;
- items too large to finish in a few weeks;
- too much in progress at once;
- stale items (untouched for months) and duplicates;
- capacity skewed (no health work, no discovery, or all commitments);
- an order that contradicts the stated outcome or strategy;
- a scoring formula producing precise-looking numbers from guesses.
Give the list with suggested actions (link, split, merge, move to "not now", delete) for the user to apply.

## How this connects to the other skills
- **Reads** `product/outcomes.md`, `product/opportunity-tree.md`, `product/briefs/`, `product/tests/`.
- **Writes** `product/prioritization.md`.
- `outcome-roadmap` shows the top of the ranking by outcome and confidence; requests that become needs go to `opportunity-solution-tree`; finished items go to `impact-review`.
