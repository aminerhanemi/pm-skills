---
name: assumption-testing
description: Find the hidden assumptions behind solution ideas, decide which ones are riskiest, and design, run and interpret small, fast tests (prototypes, usability and value tests, concierge and Wizard of Oz, demand tests, data checks, A/B tests, feasibility spikes, viability reviews) before building. Use when a team has one or more solution ideas and wants to know whether they will work, is about to commit engineering time to an unvalidated idea, needs a prototype or usability test plan, wants success criteria for an experiment, is choosing between several ideas, or wants experiment plans or results reviewed (read-only). Covers value/desirability, usability, feasibility, viability and ethical risks. Writes product/assumptions.csv and product/tests/. Includes a script that ranks assumptions and checks test plans.
---

# Assumption testing

Testing whole ideas is slow: building three versions to compare takes months, and the longer a team invests in one idea, the more it wants that idea to win. Every idea rests on assumptions ("owners will switch reminders on", "clients won't find automatic reminders rude", "we can read payment status from the bank feed"). Most are harmless; a few would sink the idea if false. Test those few, quickly, for all ideas at once.

## Five kinds of risk
| Kind | Question | Example assumption (automatic payment reminders) |
|---|---|---|
| **Value** (desirability) | Will customers want it and choose it? | Owners will turn reminders on for most clients |
| **Usability** | Can they figure out how to use it? | Owners can set a reminder schedule without help |
| **Feasibility** | Can we build and run it, with our technology, skills, time, and within legal and security limits? | We can detect payments within a day |
| **Viability** | Does it work for the business: revenue, cost, sales, support, legal, brand, partners? | Reminders don't raise support contacts enough to cost more than they save |
| **Ethical** | Could it cause harm: to users, the people affected by them, society? | Clients receiving reminders find them fair and reasonable; we only email addresses owners have the right to use |

## Where the files live
- `product/assumptions.csv`: every assumption for the current ideas ([template](templates/assumptions.csv)).
- `product/tests/YYYY-MM-DD-<slug>.md`: one plan-and-result file per test ([template](templates/test-plan.md)).
- Story maps per idea, if useful: `product/tests/story-map-<idea>.md` ([template](templates/story-map.md)).

## Procedure: surface assumptions
Do this for **each** of the ideas being compared (usually the three solutions under the target opportunity in `product/opportunity-tree.md`).
1. **Story-map the idea** as if it already existed: who the actors are (several users, other parties, the system itself), and the steps each takes, one after another, until someone benefits. Agree on one version; vague ideas hide assumptions.
2. **Walk the map step by step.** At every step where someone has to do something, write the value, usability and feasibility assumptions it implies. Then ask the viability and ethical questions for the whole idea ([prompts](references/assumptions.md#prompts-for-each-kind)).
3. **Pre-mortem**: "It's six months later and this failed. What happened?" Turn each reason into an assumption.
4. **Walk up the tree**: "addressing the opportunity will move the outcome" and "this idea addresses the opportunity" are assumptions too.
5. **Write each as something that must be true** for the idea to work ("owners remember to check the reminder log"), not as a worry ("owners won't check it"). Expect 20 or more per idea.
6. Record them in `product/assumptions.csv`. Note when one assumption is shared by several ideas.

## Procedure: choose what to test
1. For each assumption, place it **relative to the others** on two scales (quickly, a few minutes per idea): **importance** (how badly the idea fails if it's false and can't be worked around, 1–5) and **evidence** (how much we already know, 1 = guess, 5 = strong evidence).
2. Run the script to rank them:
   ```bash
   python3 scripts/assumptions.py map product/assumptions.csv            # ranking, grid, checks
   python3 scripts/assumptions.py map product/assumptions.csv --idea reminders
   ```
3. Test the **two or three most important, least-known** assumptions per idea first. Shared assumptions are worth testing early: one test informs several ideas.

## Procedure: design a test
For each chosen assumption, write a plan in `product/tests/` **before** running anything ([details and examples](references/test-design.md)):
1. **Simulate the moment** that matters and watch what people **do** (choose, click, pay, sign, return), not what they say they would do.
2. **Pick the technique** that fits the risk and the stage ([catalog](references/test-catalog.md)): for example a clickable prototype for usability, a fake door or landing page for demand, a concierge or Wizard of Oz trial for value, a quick spike for feasibility, a review with legal or finance for viability.
3. **Define success up front**: how many participants or events, and what result counts as support, e.g. "at least 4 of 10 owners pick 'send reminders for me' over 'remind me to chase'". Agree as a team; adjust thresholds for a simulation's known biases. Without this, everyone reads the results as they wish.
4. **Make it as small as possible** while still giving a result the team would act on. Start with a handful of people; scale up (a live experiment, an A/B test) only once an early signal justifies the cost.
5. Note how to protect participants: consent, no misleading that harms them, data handling, and how a fake door is explained afterwards.

## Procedure: run and interpret
1. Run the test; record the raw result next to the criteria, plus anything surprising.
2. Update the assumption's evidence score and status (`supported`, `refuted`, `unclear`). A passed test makes an assumption better known, not proven.
3. Decide the next step: test the next riskiest assumption; run a larger test if this one still carries too much risk; change the idea; or drop it.
4. **Compare the ideas**: after a few rounds one usually pulls ahead. Often the best final idea combines parts of several. Update the `T:` nodes and the solutions in `product/opportunity-tree.md`.
5. If all ideas fail on a shared assumption about the opportunity itself, go back to the tree and reconsider the target.

Check test plans and results with:
```bash
python3 scripts/assumptions.py tests product/tests
```
It flags tests with no success criteria, criteria without numbers, results recorded without a decision, and plans with no participants or sample size.

## When not to test much
- The solution is a well-known pattern for something that isn't core to your value (a standard sign-up or checkout): use the best practice, measure it, move on.
- The decision is cheap to reverse and the risk is low: ship to a small group and watch.
- Spend testing effort on what makes or breaks your value proposition.

## Harder contexts
- **Regulated or high-stakes products** (health, finance, safety): test with prototypes and simulations, staff-operated trials and closed pilots rather than live experiments; involve compliance early; never test something unsafe on real users.
- **Internal tools**: the users are colleagues; watch them work, test with prototypes on their real tasks, and measure time, errors and adoption.
- **B2B with few customers**: rely on a reference-customer group (see `customer-interviews`) and deeper qualitative tests rather than statistics.

## Procedure: review experiment plans or results (read-only)
Don't change the user's documents unless asked. Check:
- [ ] The assumption is explicit and phrased as must-be-true; it's among the riskiest.
- [ ] The test observes behavior, not stated intentions or opinions.
- [ ] Success criteria (sample and threshold) were set before the results.
- [ ] The test is the smallest that would change a decision; it isn't a full build in disguise.
- [ ] Several ideas are being compared, not one idea being confirmed.
- [ ] Results are interpreted against the criteria, with a recorded decision.
- [ ] Ethical and privacy aspects are handled.
- [ ] Feasibility and viability were checked during discovery, not left to after the build.
Report findings with the quoted text and a suggested change.

## How this connects to the other skills
- **Reads** the target opportunity and its solutions from `product/opportunity-tree.md`; recruits participants with `customer-interviews`.
- **Writes** `product/assumptions.csv` and `product/tests/`; adds `T:` nodes to the tree.
- The winning solution goes to `product-brief`; tests still running are visible to `backlog-prioritization` as discovery work; post-release measurement is `impact-review`.
