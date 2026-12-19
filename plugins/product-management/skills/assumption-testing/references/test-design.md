# Designing a good test

## Simulate a moment, observe behavior
A strong test recreates the specific moment where the assumption matters and lets the participant act, so you see whether they behave as the assumption predicts. What people say they would do is a weak signal: they're polite, optimistic, and bad at predicting themselves.

| Assumption | Moment to simulate | Behavior to observe |
|---|---|---|
| Owners want the product to chase late payers for them | An invoice is three days overdue; the owner opens the app | Which option they choose: "send a reminder for me", "remind me to chase", "do nothing" |
| Learners will practice in short breaks at work | Mid-afternoon on a workday | Whether they open a 3-minute exercise sent at that time, across a week |
| Warehouse leads can build next week's shift plan in the new screen | Friday afternoon, with real staff availability | Whether they finish, how long it takes, where they get stuck |
| Firms will pay extra for automatic reconciliation | Upgrade screen with a price | Whether they click "upgrade" (fake door) or sign a letter of intent |

## Success criteria before results
Write them before running: **how many** (participants, sessions, visitors) and **what result** counts as support.
- Vague: "Some owners choose automatic reminders."
- Clear: "At least 4 of 10 owners choose 'send a reminder for me'."

Why: if the team doesn't agree in advance, each person reads the same result differently, and nobody learns anything. Agreeing first also counters the tendency to notice only confirming evidence.

Choosing the numbers is a team judgment: the smallest sample whose result the team would act on. Adjust for known flaws in the simulation (if the prototype makes your option more visible than in reality, raise the bar).

Also write what you'll do if it passes, and if it fails.

## Small first, then larger
1. **Early signal**: 5–10 people, a prototype or a manual trial, a day or two.
2. **Stronger evidence** if the assumption is still the riskiest and the stakes are high: a live test with hundreds of users, a few days to two weeks.
3. **Statistical confidence** when the decision depends on a modest effect size: an A/B test with a pre-calculated sample size (see `impact-review`).

Most learning comes from tests that fail; small tests let you fail sooner and move on.

## Testing value face to face
People in a session tend to be nice. Ask them to "pay" with something that costs them, so politeness isn't enough:
- **Money**: would they buy now (stop before taking payment)? For expensive B2B products, a non-binding letter of intent.
- **Reputation**: would they recommend it to a colleague or their boss, introduce you, share it?
- **Time**: would they schedule a longer working session to try it on their real work?
- **Effort or access**: would they start moving their data over, invite their team, connect their account (stop before anything irreversible, and never collect credentials you don't need)?

## Usability tests
1. **Recruit** 5–8 people from the target segment per round (see `customer-interviews` for channels). More rounds beat more people per round.
2. **Prepare** realistic tasks ("You've just finished a job for a new client; send them the invoice") and a prototype that supports them. Don't say what's on the screen or how to do it.
3. **Run**: one facilitator, one note-taker, others observing. Ask the participant to think aloud. Stay quiet when they struggle; ask "what are you looking for?" rather than helping. At the end, a value question (would they use it instead of what they do now? What would stop them?).
4. **Note** for each task: completed without help, completed with difficulty, failed; and where they hesitated or misunderstood.
5. **Summarize** right after: the main problems, how many participants hit each, and what to change. Fix and test again with new people.

Combine a usability test with a short story-based interview first: you learn whether they have the need before testing whether they can use the solution.

## Feasibility tests
Engineers judge feasibility; ask them early, while ideas are still prototypes. For uncertain parts, a **feasibility prototype** (a quick spike: just enough code to answer one technical question such as performance, data quality, a third-party API, a machine-learning approach), time-boxed to a few days. Record the question, the answer and the remaining risk. Thrown away afterwards.

## Viability reviews
Show the people responsible for each part of the business a prototype early, before building, and ask for concerns:
- **Marketing**: positioning, brand, channels, competitive response.
- **Sales**: can they sell it, to whom, at what price; does it change the sales process.
- **Customer success and support**: onboarding, support load, documentation.
- **Finance**: cost to build and run, pricing, margins.
- **Legal and compliance**: privacy, terms, regulation, intellectual property.
- **Partners and business development**: contracts and partner agreements.
- **Security**: data protection, threats.
- **Leadership**: fit with strategy; willingness to support it.
The goal is to find blocking issues while changing the idea is still cheap.

## Ethics of testing
- Get consent for sessions and recordings; explain how data is used.
- Fake doors and landing pages: say promptly and honestly that the feature isn't available yet; don't take payment; offer to notify them.
- Concierge and Wizard of Oz: make sure people get what they were promised, even if done by hand; don't expose their data to more staff than necessary.
- Don't run tests that could harm people (finances, health, safety, relationships) or that manipulate them.
- Follow the company's research, data-protection and legal rules.
