---
name: product-outcomes
description: Set, rewrite, negotiate, track and review the outcomes a product team is accountable for (product outcomes, OKRs, success metrics, team goals), so the team is measured on changes in customer behavior that drive the business instead of on features shipped. Use when planning a quarter or a new initiative, turning a feature request or "build X by date" into a measurable goal, choosing product metrics (AARRR, HEART, leading vs lagging, guardrails), preparing a goal-setting conversation with leadership, scoring or checking progress on OKRs, or reviewing existing goals or OKRs (read-only). Writes product/outcomes.md, which the other product-management skills read. Includes a script that lints an outcomes file.
---

# Product outcomes

A team that is given a list of features can finish the list and still fail the business. A team that is given an **outcome** (a measurable change in what customers do, which in turn moves a business number) can choose, test and drop solutions until the number moves. This skill produces those outcomes and keeps them honest.

Everything here is tool-agnostic: the result is a Markdown file. If the team's goals live in a tracker or a goals tool, the user pastes or exports them, and you work from that.

## Vocabulary
| Term | Meaning | Example (a small-business invoicing product) |
|---|---|---|
| **Business outcome** | A number that shows the business is healthy. Usually lagging and shared by many departments | Net revenue retention, gross margin |
| **Product outcome** | A change in customer behavior the product team can influence directly, believed to lead the business outcome | Share of invoices paid within 14 days |
| **Traction metric** | Use of one specific feature. Fine for optimizing something proven, but too narrow for discovery | Number of payment reminders scheduled |
| **Output** | Something the team builds or ships. Never a goal on its own | "Launch automatic reminders" |
| **Guardrail** | A metric that must not get worse while chasing the outcome | Unsubscribes from reminder emails |
| **Learning goal** | "Find out what drives X", used when nobody yet knows how to move the metric | "Find the top 3 reasons invoices are paid late" |
| **Performance goal** | "Move X from A to B by date", used once the team knows what moves it | "From 38% to 50% by end of Q2" |

More detail, with tests for telling them apart: [references/outcome-types.md](references/outcome-types.md).

## Where the file lives
Default: `product/outcomes.md`, next to the other shared files (`product/strategy.md`, `product/opportunity-tree.md`, ...). If the team keeps docs elsewhere, ask once and use that folder for all product files. One file per team and period. When the period ends, rename the old one (`outcomes-2026-Q4.md`) and start a new one, so the history stays.

## Procedure: set outcomes
1. **Collect the direction.** Read `product/strategy.md` if it exists (strategic intents, initiatives). Otherwise ask for the minimum: what the company is trying to achieve this year, which product or area this team owns, who its customers are, and any goal already handed down. Note what you were told and what you assumed.
2. **Name the business outcome(s)** the team serves. One or two. If the user only has a feature list, use [the conversion questions](#turn-an-output-into-an-outcome) first.
3. **Map candidate product outcomes.** For each business outcome, list the customer behaviors that would lead to it. Write them as a small tree (business outcome → behaviors → measurable product outcomes). Ask for each candidate: can this team move it mostly alone? Does it show movement within weeks, not quarters? Would a different solution also be able to move it? Keep the ones that pass all three.
4. **Choose metrics.** Use the customer journey ([AARRR](references/metric-frameworks.md#aarrr-the-customer-journey)) to find where the business outcome is leaking, and [HEART](references/metric-frameworks.md#heart-the-experience) when the outcome is about the quality of an experience. Write a precise definition: who is counted, what event, over what window. Turn any vanity metric into a rate or a comparison over time.
5. **Pick one primary outcome per team** (at most three key results under at most three objectives if the company uses OKRs, see [references/okrs.md](references/okrs.md)). More than that splits attention.
6. **Add guardrails.** For every outcome, name what could be harmed by chasing it (satisfaction, cost, support load, quality, trust) and the threshold that would stop the work.
7. **Decide learning or performance.** If the team is new to the metric or can't say what moves it, start with a learning goal and a date to convert it into a performance goal. Otherwise set a baseline and an ambitious target.
8. **Get the baseline.** Ask for the current value and how it was measured. If no one knows, the first key result is to measure it: say so rather than inventing a number. Never make up figures; leave `TBD` and list it under open questions.
9. **Prepare the conversation with leadership** (see [Negotiating](#negotiating-the-outcome-with-leadership)).
10. **Write `product/outcomes.md`** from [templates/outcomes.md](templates/outcomes.md), then run the linter and fix what it reports.

### Turn an output into an outcome
When the team is handed "build X" or "launch Y by June", ask, in this order:
1. Who is this for, and what will they do differently once it exists?
2. Which business number is that behavior supposed to move?
3. Why do we believe X will cause that behavior? What else could cause it?
4. How would we know in the first two weeks after release that it's working?

Then rewrite: the behavior from (1), measured as in (4), becomes the product outcome; X becomes one idea for reaching it, recorded in the notes and later in the opportunity tree. Keep repeating "and what happens because of that?" until you reach a behavior, not a deliverable. Example: "Ship a mobile app" → "field technicians submit job reports the same day" → "share of job reports submitted within 24 hours of the visit, from 41% to 70%".

If there is a real date-bound promise (a contract, a regulation, a partner launch), keep it, but label it as a **commitment**, not an outcome (see [references/okrs.md](references/okrs.md#commitments)).

### Negotiating the outcome with leadership
The outcome should be agreed both ways: leadership says what matters to the business and may narrow the scope (a segment, a region), and the team says how far it can realistically move the metric in the period and what it needs. Draft a one-page brief for the user, in the template's "Negotiation notes" section:
- The business context the team heard, in one paragraph, to confirm it.
- The proposed product outcome, and why it should lead the business outcome.
- What the team already knows (data, research) and doesn't know yet.
- A realistic range for the target, with the reasoning, and what a more ambitious target would require (people, fewer competing tasks, bigger bets with a higher chance of failure).
- Questions for leadership: which segment matters most? Are there commitments we must protect? Is a learning goal acceptable for the first period?

Don't decide for the leader or the team. Present the trade-off.

## Procedure: check progress
At least every few weeks during the period (weekly is better):
1. Add a row to the check-in table: date, current value, confidence that the target will be reached (high/medium/low), what was learned, what changes next.
2. If a guardrail is crossed, stop and raise it, whatever the main metric says.
3. If the metric doesn't move after several experiments, revisit the link between the product outcome and the business outcome before changing the outcome: the team may be measuring the wrong behavior.
4. Keep the outcome for several periods unless the business really changed. Switching outcomes every quarter resets what the team learned.

At the end of the period, score each key result (see [scoring](references/okrs.md#scoring)), write two or three lines on what was learned, and decide: keep, raise the target, convert learning into performance, or retire. Commitments are scored met or missed.

## Procedure: review existing goals (read-only)
When asked to look at someone's OKRs, goals, roadmap targets or success metrics, **do not edit their files** unless the user asks for changes. Report findings only.
1. If the file follows the template, run the linter. Otherwise read it and apply the checklist below.
2. For each finding, quote the goal, name the problem, explain the risk in one line, and propose a rewrite in the reply.
3. Sort findings by impact: output-as-goal and missing measurement first, wording last.

Review checklist:
- [ ] Each goal describes a change in behavior or a business result, not something to build, ship, launch or migrate.
- [ ] Each key result has a metric definition, a baseline (or an explicit plan to measure it), a target and a period.
- [ ] Goals sit at the right level: product outcomes for product teams, not business outcomes they can't move alone and not traction metrics on a feature not yet proven.
- [ ] A short-term (leading) metric exists for any long-term (lagging) one.
- [ ] Every outcome has at least one guardrail.
- [ ] At most three objectives with at most three key results each; one primary focus per team.
- [ ] Goals belong to the team, not to individuals or functions pulling the same people in different directions.
- [ ] New metrics start as learning goals; known ones have ambitious targets.
- [ ] Commitments are labelled and few.
- [ ] Vanity metrics (totals that only grow) are replaced by rates, cohorts or comparisons over time.
- [ ] The outcome didn't change every period without a reason.

## The script
`scripts/outcomes_lint.py` (Python 3 standard library only) checks an outcomes file written from the template:

```bash
python3 scripts/outcomes_lint.py product/outcomes.md          # human-readable report
python3 scripts/outcomes_lint.py product/outcomes.md --json   # for other tools or CI
```

It reports errors (missing period, metric, baseline or target; learning goal without a question or a review date; commitment without a date) and warnings (output verbs in a key result, more than three objectives or key results, no guardrail, business outcome or traction metric assigned to the team, performance goal without a number). Exit code 1 if there are errors. It doesn't judge whether the metric is the right one; that's your job.

## How this connects to the other skills
- **Reads** `product/strategy.md` (from `product-strategy`) when it exists.
- **Writes** `product/outcomes.md`. The opportunity tree, interview plans, prioritization, roadmap and impact reviews all start from the primary outcome in this file, and `impact-review` feeds its results back into the check-in table.
- If the conversation turns to *how* to reach the outcome, that's discovery work for the other skills: record the ideas under "Ideas raised (not commitments)" and move on.
