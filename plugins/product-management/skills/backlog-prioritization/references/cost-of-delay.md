# Cost of delay

**Cost of delay** is what it costs, per unit of time, not to have something yet. It combines value and urgency into one number, which is what an ordering decision needs. Dividing it by how long the item takes (**CD3**: cost of delay divided by duration) gives the order that loses the least value overall: short, valuable, urgent items first.

## Why divide by duration
Two items, each worth 10,000 per week once shipped:
- A takes 1 week; B takes 4 weeks.
- A then B: B waits 1 week (10,000 lost). B then A: A waits 4 weeks (40,000 lost).
CD3: A = 10,000 / 1 = 10,000; B = 10,000 / 4 = 2,500. A goes first.

## Estimating value per week
Think about four kinds of value; an item can have several.

| Kind | Question | Example |
|---|---|---|
| Increase revenue | What new revenue per week will it bring? | Upgrade conversion +0.5% on 4,000 weekly trial ends × 30 = 600/week |
| Protect revenue | What revenue would we lose per week without it? | 3 accounts a month at risk of leaving, 400/month each ≈ 280/week |
| Reduce cost | What cost would it remove per week? | 20 support hours a week × 35 = 700/week |
| Avoid cost | What likely future cost does it prevent? | A compliance fine with a 10% chance per year × 200,000 ≈ 380/week |

Rough is fine; ranges are fine (use the middle). Write the assumptions next to the number so others can challenge them. The point is to compare items on the same scale, not to forecast precisely.

## Urgency profiles
How value changes with time:

| Profile | Shape | Example | Treatment |
|---|---|---|---|
| **Standard** | Value lost at a steady rate while we wait | Reducing support load | Use the weekly estimate |
| **Urgent / decaying** | Value is high now and drops fast (a window closes, a competitor moves) | A seasonal campaign | Higher urgency; if late, may be worth nothing |
| **Fixed date** | Little cost until a date, then a large cost | Regulation, contract deadline, event | Schedule to finish before the date with buffer; compute the latest start |
| **Intangible** | Little cost now, rising later | Upgrading an old framework | Use a modest value now; revisit regularly so it doesn't turn into an emergency |

## When money is hard to estimate
Use a relative score: value 1–5 (how much it helps the outcome or the customer) × urgency 1–5 (how much worse waiting makes it). Discuss each item in those two terms with the team.

| | Low urgency | High urgency |
|---|---|---|
| **High value** | Plan it | Do it now |
| **Low value** | Probably not | Do it only if it's quick |

Don't mix money and scores in the same ranking: the script refuses.

## Durations
Weeks of the team's time until it can ship, roughly. If the team is unsure, use the larger of two guesses. Anything over about six weeks is too big to rank sensibly: slice it (see `product-brief`).

## Cautions
- The numbers are inputs to a conversation, not a verdict. If the ranking surprises the team, look for the estimate that's off.
- Don't spend more time estimating than the decision is worth: a 20-minute session for a dozen items is typical.
- Re-estimate when evidence changes (a test fails, a deal appears, a deadline moves).
- Prioritize the problem first: ranking solutions to the wrong opportunity precisely doesn't help.
