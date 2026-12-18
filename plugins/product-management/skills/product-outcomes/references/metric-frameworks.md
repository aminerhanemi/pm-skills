# Choosing product metrics

Two frameworks cover most needs. Use them to find candidates, not as a checklist to fill in.

## AARRR: the customer journey
Five stages a customer goes through. Measure the conversion from each stage to the next to see where people drop out; the biggest leak that the team can influence is usually a good outcome.

| Stage | Question | Example metrics |
|---|---|---|
| **Acquisition** | Do the right people arrive and sign up? | Sign-ups per week from the target segment; visit-to-sign-up rate |
| **Activation** | Do they reach the first moment of real value? | Share of new accounts that complete the first core task within N days |
| **Retention** | Do they come back and keep using it? | Share of a sign-up cohort still active in week 4 / month 3 |
| **Referral** | Do they bring others? | Invites sent per active account; share of new accounts that came from an invite |
| **Revenue** | Do they pay, and keep paying? | Trial-to-paid conversion; expansion revenue per account |

Adjust the order to the business: in sales-led B2B, revenue (a signed contract) comes before activation, and the critical stage is often activation of the users inside the paying company. In internal tools there may be no revenue; replace it with the cost or time the tool saves.

**Defining activation** is the hardest and most valuable part. Look for an early action that customers who stay do and customers who leave don't. Check it with data when possible: compare retention of users who did the action in their first week with those who didn't. Until it's checked, write it down as an assumption.

## HEART: the experience
Five qualities of an experience, useful for a feature, a flow or a whole product, and for internal tools where adoption isn't optional.

| Quality | Question | Example metrics |
|---|---|---|
| **Happiness** | Do people like it? | Satisfaction score right after the task; share of positive ratings |
| **Engagement** | How much do they use it? | Core actions per active user per week |
| **Adoption** | Do new people start using it? | Share of eligible users who used it at least once this month |
| **Retention** | Do they keep using it? | Share of last month's users who used it again this month |
| **Task success** | Can they do what they came for, easily? | Completion rate, time to complete, error rate |

To go from a quality to a metric: name the **goal** (what success looks like for the user), then the **signal** (what behavior or feedback would show it), then the **metric** (how to count the signal). Skip qualities that don't matter for this product.

## Metric definitions
A metric is only usable when two people computing it get the same number. Write:
- **Population**: who is counted (all accounts? paying accounts in the EU? new users since date X?).
- **Event**: what exactly counts (an invoice "paid" = payment received, not marked as paid).
- **Window**: per day, per week, within N days of sign-up, by cohort.
- **Source**: where the data comes from, in general terms (product analytics, billing, survey). Don't assume a particular tool.
- **Known gaps**: what isn't tracked yet, and whether instrumentation is needed first.

## Turning vanity metrics into actionable ones
A vanity metric only grows and can't tell you what to do next (total users, total page views, total downloads). Make it actionable by:
- dividing it (per active user, per visit, as a share of the eligible population);
- slicing it by time and cohort (this month vs last month; users who joined in March);
- tying it to a decision (if this goes down, what would we change?).

## A system, not a single number
Pick a small set: one primary outcome, one or two leading indicators if the primary is slow, and the guardrails. Several metrics that push against each other (growth vs satisfaction, speed vs quality) make the primary one hard to game.

## Qualitative signals count
Not everything worth knowing is in analytics. Interview findings, survey answers and support tickets can set the direction and size a problem (for example: what share of people who cancelled gave reason X). Use them to choose and size an outcome, then track the outcome with a behavior metric.

## Sizing a realistic target
1. Start from the baseline and its recent trend.
2. Estimate how much of the gap is addressable: how many people actually have the problem the team will work on (from research, surveys, funnel data).
3. Assume you'll fix only part of it.
4. Compare with past improvements of similar size.
5. State the target as a range with its reasoning; the team commits to it in the negotiation with leadership.
