# Outcomes as OKRs, and how they connect to strategy

Many companies express goals as **objectives and key results (OKRs)**. This skill fits that format: an objective is the qualitative direction, and its key results are the product outcomes, measured. If the company doesn't use OKRs, use the same file with one objective and treat the key results as "outcomes".

## Rules for product teams
1. **Objective: qualitative and motivating.** "Make getting paid effortless for small firms." No numbers here.
2. **Key results: measurable results, never tasks or deliverables.** If a key result can be done with a checkbox, it's a task.
3. **Few.** One to three objectives per team, one to three key results each. One primary focus is better.
4. **Owned by the cross-functional team, not by individuals or departments.** If design, engineering and QA each get their own goals (re-platforming, a design system, test tooling) on top of the team's goal, the same people get pulled three ways. Functional initiatives should be prioritized by leadership with the business goals and, if chosen, become part of a team's goals. Personal learning goals are fine if they're small.
5. **Roll up, not down.** Leadership sets the company or business-unit objectives; teams propose the key results that contribute to them; leadership reconciles, finds gaps and adjusts. Expect a round or two of back and forth each period.
6. **Cadence.** Company objectives roughly yearly, team key results roughly quarterly, progress checked weekly.
7. **Visible.** Every team's goals and progress should be visible to every other team.
8. **Accountable.** When a team misses badly, hold a blameless retrospective with peers: was the outcome wrong, the target unrealistic, or the approach?

## Scoring
Agree one scale for the whole organization, so teams know what a score means when they depend on each other. A common one:

| Score | Meaning |
|---|---|
| 0.0 | No real progress |
| 0.3 | The minimum that was almost certain |
| 0.7 | What we hoped for: a good, ambitious result |
| 1.0 | Well beyond what anyone expected |

With ambitious targets, about 0.7 is success. Consistently scoring 1.0 means targets are too timid. Learning goals are scored on whether the question was answered with evidence and a performance target was proposed.

## Commitments
Sometimes a team must promise a specific deliverable by a date: a contract, a regulation, a partner launch, a dependency another team is waiting for. Treat these differently from outcomes:
- Label them explicitly as **commitments**, with what will be delivered and the date.
- Make them only after enough discovery to know the solution is feasible and roughly how long it takes; the team, not only the leader, agrees to the date.
- Score them as met or missed, not on a 0–1 scale.
- Keep them few. If most of a team's goals are commitments, it is working from a feature roadmap again.

## Connecting to strategy
A useful chain, from long to short time spans:

| Level | Time span | Example | Owned by |
|---|---|---|---|
| Company vision | Years | Every independent professional gets paid on time without chasing | Leadership |
| Strategic intent | 1–3 years | Become the default billing tool for firms with 2–20 people | Leadership |
| Product initiative / business outcome | Quarters to a year | Raise 12-month retention of small firms from 70% to 80% | Product leadership |
| Team outcome (key result) | A quarter, checked weekly | Share of invoices paid within 14 days, 38% → 50% | Product team |
| Experiments and releases | Days to weeks | Try reminder schedules with 30 customers | Product team |

Each level should explain the one below it ("we work on paid-within-14-days because late payments are the top reason small firms leave"). If a team can't explain its outcome from the level above, either the strategy is missing or the outcome is wrong. Flag it; don't fill the gap with invented strategy.

## At scale
With many teams:
- leadership decides which teams contribute to which company objective; not every team works on every objective;
- platform or shared-services teams serve other teams; their outcomes are about making those teams faster or more reliable (time to integrate, incidents caused by the platform), and leadership coordinates their dependencies;
- leadership reconciles the proposed key results against the company objectives, finds gaps, and moves people or priorities;
- commitments between teams need active tracking, often by delivery managers or the equivalent.

## Anti-patterns to flag
- Many outcomes at once, each moved a little.
- A new outcome every quarter, so the team never learns enough to move one.
- Outcomes per person or per department instead of per team.
- An output written as a goal ("launch", "ship", "migrate", "build", "complete").
- One metric pursued at any cost, without guardrails.
- Goals set entirely top-down, or entirely by the team without business context.
- Key results that are dates ("by June 2027") rather than measures.
