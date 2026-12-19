---
name: product-creation-orchestrator
description: Coordinate the product-creation skills to take a software product idea from vague to validated - understand the idea and the goal of the session, determine the current stage from the evidence that exists, check prerequisites, run only the skills that are needed in the right order, keep the shared product files consistent, track unresolved assumptions and risks, resolve conflicting recommendations, and recommend the next most valuable action. Use when someone brings a new product or startup idea, asks "where do I start?", "what should we do next?", "is this idea worth pursuing?", wants an end-to-end validation plan, or returns to an idea after a break. Maintains product/opportunity-brief.md. Includes a script that reports the stage and inconsistencies across the product files.
license: MIT
metadata:
  plugin: product-creation
  source: "Adaptation combining Aulet, Fitzpatrick, Rumelt, Dunford, Bland & Osterwalder"
---

# Product creation orchestrator

This skill is **our own adaptation**: it does not come from one book. It sequences the methods of the other skills, which do. It never runs every skill by default; it works out what this idea, at this stage, needs next.

## Objectives
- Understand the idea, the people behind it and what they want from this session.
- Know the stage the idea is at, based on evidence rather than enthusiasm.
- Run the smallest set of skills that moves the idea forward, in a sensible order.
- Keep all product files consistent and every claim labelled.
- End each session with a clear next action and the open risks.

## Inputs
Required: the idea in the user's words.
Optional: anything already in `product/` (read it first), documents, notes, data, constraints (time, budget, team), the session goal (e.g. "decide whether to quit my job", "prepare an investor meeting", "plan this month's validation").

## Steps
1. **Read what exists**: run `python3 scripts/opportunity_status.py product` (or read the folder). Don't ask for anything already established.
2. **Intake** (only what's missing, a few targeted questions at a time; [question bank](references/orchestration.md#intake)): the idea and its origin; who might use it; what evidence exists (conversations, users, revenue); the team's strengths and constraints; the goal of this session.
3. **Determine the stage** ([stage model](references/orchestration.md#stages)) from the evidence in the files, not from claims: 0 idea → 1 beachhead chosen → 2 customer and problem evidenced → 3 value and positioning defined → 4 business model shaped → 5 key hypotheses tested → 6 MVBP defined. A later artifact built on missing earlier evidence doesn't count.
4. **Pick the next skills** using the routing table ([routing](references/orchestration.md#routing)): the session goal plus the stage's gaps. Prefer the skill that addresses the riskiest unknown blocking progress. State which skills you'll skip and why.
5. **Check prerequisites** for each chosen skill (its "Inputs"). If a required input is missing, either run the prerequisite skill first or ask a targeted question; never fill gaps with invented facts.
6. **Run the skills** in order, letting each write its artifact. Between skills, summarize what changed in one or two lines.
7. **Check consistency** across artifacts ([checks](references/orchestration.md#consistency-checks)): the same beachhead everywhere; ICP, persona and DMU aligned; value quantified on the persona's top criterion; price consistent with value and alternatives; LTV inputs consistent with acquisition; positioning alternatives match the competitive alternatives; every key belief on the assumption map.
8. **Resolve conflicts** ([rules](references/orchestration.md#conflicts)): stronger evidence beats weaker; behavior beats opinion; newer evidence beats older when equally strong; when the conflict is a values or risk-appetite choice, present the options to the user instead of choosing.
9. **Update `product/opportunity-brief.md`** ([template](templates/opportunity-brief.md)): stage, artifact status, decisions, open assumptions and risks, next action.
10. **Recommend the next most valuable action**: one concrete step (who, what, by when) and why it beats the alternatives. At stage 5–6 (or when asked), give an overall recommendation: pursue, pivot (what), or stop, with the evidence.

## Decision framework
- **Evidence gates**: don't move to business-model detail while the beachhead's problem lacks evidence; don't define an MVBP while the riskiest desirability hypothesis is untested.
- **Skip what isn't needed**: e.g. a founder preparing customer conversations needs `customer-conversations`, perhaps `market-segmentation`; not `business-model`.
- **Loop back on bad news**: a refuted key hypothesis sends the idea back to the stage it belongs to (segment, value, model).
- **Be explicit about uncertainty**: label every claim; report counts of [Assumption] and [Unknown] per artifact.
- **The user decides** go/no-go and values trade-offs; the orchestrator recommends with reasons.

## Outputs
`product/opportunity-brief.md` (the shared index of the venture), plus whatever the chosen skills produce. At the end of a session: what was done, the stage, the next action, the open risks.

## Quality criteria
- The stage is justified by artifacts and labels, not optimism.
- Only necessary skills were run, and skipped ones are explained.
- No fact, quote, interview or result was invented.
- Artifacts agree with each other, or conflicts are listed.
- The next action is specific and owned.

## Common mistakes
- Running all skills in sequence regardless of need.
- Asking users to repeat information already in the files.
- Letting a polished artifact hide that its inputs are assumptions.
- Treating a refuted hypothesis as a detail.

## Dependencies
Coordinates: `market-segmentation`, `market-sizing`, `competitive-alternatives`, `customer-profile`, `customer-conversations`, `conversation-review`, `strategy-kernel`, `advantage-analysis`, `value-proposition`, `positioning`, `customer-acquisition`, `business-model`, `assumption-mapping`, `experiment-design`, `experiment-evaluation`, `mvbp-definition`. After launch, hand over to the `product-management` plugin.

## References
- [references/orchestration.md](references/orchestration.md): intake questions, stage model, routing table, artifact contracts, consistency checks, conflict rules.
- [templates/opportunity-brief.md](templates/opportunity-brief.md).
- `scripts/opportunity_status.py`: stage, artifact status, label counts and inconsistencies (read-only).
