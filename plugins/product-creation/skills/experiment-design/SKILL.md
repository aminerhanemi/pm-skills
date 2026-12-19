---
name: experiment-design
description: Design experiments that test a business idea's riskiest hypotheses - write a Test Card (hypothesis, test, metric, success criteria) with the target audience, method and the evidence that would invalidate the hypothesis defined before running, choose discovery or validation experiments from a library (interviews, landing pages, fake doors, concierge, Wizard of Oz, mock sales, pre-sales, letters of intent and more) by cost, time and evidence strength, and sequence them from cheap and fast to strong. Use when the team knows what it needs to test, before building an MVP, when planning validation for a startup idea, when an experiment has no clear pass/fail criteria, or when choosing between experiment types. Writes product/experiments/<id>-test-card.md, evaluated later by experiment-evaluation.
license: MIT
metadata:
  plugin: product-creation
  source: "Testing Business Ideas (Bland, Osterwalder): Test, experiment library; Disciplined Entrepreneurship (Aulet) Step 21"
---

# Experiment design

**Method sources.** Bland and Osterwalder, *Testing Business Ideas*: turn important hypotheses into experiments, write each on a **Test Card** (the belief, how you'll test it, what you'll measure, and the criteria for being right), pick from a library of **discovery** experiments (finding out whether your general direction is right) and **validation** experiments (confirming it with stronger evidence), weigh **cost, setup and run time, and evidence strength**, and run sequences of experiments from cheap and fast to stronger. Aulet's Step 21, **test key assumptions**: small, quick, cheap tests, one assumption at a time, before building. **Our adaptations**: the required target-audience and invalidation fields, the evidence labels, the selection table and the file format. The experiment ratings in our library are our own rough guide; the book has its own detailed card for each experiment.

## Objectives
- Every experiment is a fair test of one important hypothesis, decided before data arrives.
- The cheapest experiment that can produce the evidence needed now.
- A sequence that builds evidence strength as confidence grows.

## Inputs
Required: the hypotheses to test (top of `product/assumption-map.md`, or given by the user).
Optional: `product/customer-profile.md` (audience), `product/positioning.md` (claims), `product/value-proposition.md`, budget and time limits, previous experiments.

## Steps
1. **Take one hypothesis** from the top of the map. If it isn't testable, precise and discrete, send it back to `assumption-mapping`.
2. **Decide what evidence would change your mind**: what result would make you abandon or change the hypothesis? Write it down first.
3. **Choose the experiment type** ([library](references/experiment-library.md)): early on, discovery experiments (interviews, search and traffic analysis, explainer videos, paper prototypes, fake doors) that are cheap and fast; once the direction holds, validation experiments (landing pages with sign-ups, mock sales, pre-sales, letters of intent, concierge, Wizard of Oz, single-feature MVP, split tests) that produce stronger evidence. Use [the selection guide](references/methodology.md#choosing-an-experiment).
4. **Fill the Test Card** ([template](templates/test-card.md)):
   - **Hypothesis**: We believe that ...
   - **Test**: To verify that, we will ... (method, with the exact stimulus)
   - **Audience**: who exactly, how many, how recruited (must match the target customer)
   - **Metric**: And measure ... (behavior, not opinion)
   - **Criteria**: We are right if ... (a number and threshold), and **we are wrong if** ... (the invalidating result)
   - Cost, duration, owner, deadline, and how reliable the data will be.
5. **Check fairness**: does the experiment observe what people do or pay rather than what they say? Is the sample the right audience? Could the stimulus itself bias the result? Is it ethical (honest about fake doors, no taking money you can't honor, privacy)?
6. **Plan the sequence**: what you'll run next if it passes or fails, increasing evidence strength each time. Run several experiments per important hypothesis rather than betting on one.
7. **Save** to `product/experiments/<id>-test-card.md`, set the hypothesis status to "testing", and run it. Evaluation happens in `experiment-evaluation`.

## Decision framework
- **Cheap and fast first** while uncertainty is high; spend more only when earlier evidence justifies it.
- Prefer experiments that produce **behavioral evidence** (clicks, sign-ups, payments, usage) over stated preferences.
- **One hypothesis per experiment**; if several are tested at once, results become ambiguous.
- Criteria are set before the run and not adjusted afterwards.
- If no experiment can test the hypothesis within your constraints, say so and record the risk.

## Outputs
One Test Card file per experiment in `product/experiments/`, a sequence plan, and status updates in `product/assumption-map.csv`.

## Quality criteria
- Hypothesis, audience, method, metric, success and invalidation criteria all present before the start date.
- The metric observes behavior and can be counted.
- The audience matches the target customer.
- Cost and duration fit the evidence needed.

## Common mistakes
- Building a full product as "the experiment".
- Surveys asking if people would buy, treated as demand.
- Moving the goalposts after seeing results.
- Testing on friends or the wrong audience.
- One experiment, then declaring victory.

## Dependencies
- Before: `assumption-mapping` (what to test); helpful `customer-conversations` (recruiting), `positioning` (claims).
- After: `experiment-evaluation`; `mvbp-definition` once key hypotheses hold.

## References
- [references/methodology.md](references/methodology.md): Test Card, discovery vs validation, choosing an experiment, sequences, Aulet Step 21, ethics.
- [references/experiment-library.md](references/experiment-library.md): experiments by category with rough cost, time and evidence strength.
- [templates/test-card.md](templates/test-card.md).
- [examples/example.md](examples/example.md): a fictional sequence.
