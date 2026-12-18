# Outcome types and how to tell them apart

## The ladder
```
business outcome      (lagging, shared across departments)       e.g. renewal rate
   ▲ led by
product outcome       (customer behavior the team can move)        e.g. weekly active teams using shared calendars
   ▲ supported by
traction metric       (use of one feature)                         e.g. calendar invites sent from the new sharing dialog
   ▲ produced by
output                (what we build)                              e.g. the sharing dialog
```

Product teams should normally own the **product outcome**. Go up a level only for a small team that really controls the whole result (an early startup with one team). Go down a level only when the feature is already proven valuable and the job is to optimize it, or to give a new team a narrow first goal while it learns discovery.

## Five tests
Apply them in order to any proposed goal.

1. **The "so what" test.** Ask "and what happens because of that?" If the answer is another thing the team does, it's an output. Continue until the answer is something a customer does or a number the business cares about.
   - "Redesign onboarding" → so what? → "new users finish setup" → *outcome*: share of new accounts that complete setup in their first session.
2. **The alternative-solution test.** Could two quite different solutions both move this metric? If only one solution can move it, the metric is a traction metric in disguise and the team has no room to discover.
   - "Number of users who enable two-factor login via the new banner" (only the banner counts) vs "share of active accounts with two-factor login on" (a banner, a setup step, an admin policy or an email could all move it).
3. **The span-of-control test.** If the team did excellent work, could the number still fail because of pricing, sales, support or marketing? Then it's a business outcome: find the part this team drives.
4. **The speed test.** Will the metric show movement within days or a few weeks of a change? If it takes a quarter (annual renewal, 90-day retention), find a leading indicator: an early behavior that predicts it. Check the link with past data if you can (do people who do X in week one renew more?), and say when the link is only a belief.
5. **The number test.** Can it be written as "from A to B"? If you don't know A, the first job is to measure it. If no number makes sense, it's probably a theme or an objective, not a key result.

## Common rewrites
| Written as | Problem | Rewritten |
|---|---|---|
| Launch the Android app | Output | Share of mobile sessions from Android users that end in a completed order, from 22% to 35% |
| Reach feature parity on the new platform | Output | Share of customers fully running on the new platform, from 10% to 60% |
| Increase the number of reviews | Output-shaped: reviews may all go to items nobody looks at | Share of product page views that show at least 3 reviews |
| Grow revenue 20% | Business outcome, many departments | The part the product drives, e.g. trial-to-paid conversion, from 8% to 11% |
| 1 million sign-ups | Vanity: a total that only grows | Sign-ups per week from the target segment, and the share that activate in week one |
| Reduce churn (measured at 12 months) | Too slow to steer weekly work | Share of new teams that invite a second member within 7 days (a leading indicator of renewal, to be checked) |
| Improve NPS | Vague cause, slow | Share of support tickets resolved without a second contact, with NPS as a guardrail |
| Deliver 40 story points per sprint | Productivity, not product | Not a product goal; drop it from the outcomes file |

## Leading and lagging indicators
- **Lagging**: tells you the result after the fact (revenue, renewal, long-term retention). It's the score, not the steering wheel.
- **Leading**: changes earlier and predicts the lagging one (activation, frequency of the core action, task success, satisfaction right after a key moment).
- Pair them: the team works on the leading indicator and watches the lagging one to check the link still holds. If the leading indicator improves and the lagging one doesn't follow after a reasonable delay, the link was wrong: go back and find another behavior.

## Learning goals
Use a learning goal when:
- the team has never worked on this metric;
- nobody can name three plausible things that would move it;
- the metric itself isn't measured or defined yet.

Write it as a question with a deadline and a deliverable: *"By 15 February, identify the main reasons invoices are paid late, with evidence from at least 12 customer interviews and payment data, and propose a performance target."* Set the date to convert it into a performance goal. A learning goal that never converts is a sign of avoidance.

## Guardrails
Any single metric can be gamed or achieved in a harmful way: more sign-ups from people who never use the product, faster support by closing tickets early, more engagement through annoying notifications. Pair each outcome with what must not get worse:

| Outcome | Typical guardrails |
|---|---|
| Acquisition, sign-ups | Activation rate, refund requests, cost per acquisition |
| Engagement, frequency | Opt-outs and unsubscribes, satisfaction, complaints |
| Conversion to paid | Refunds, cancellations in the first month |
| Speed of a workflow | Error rate, rework, support contacts |
| Cost reduction | Satisfaction, quality incidents |

Write the threshold: "activation stays above 45%".
