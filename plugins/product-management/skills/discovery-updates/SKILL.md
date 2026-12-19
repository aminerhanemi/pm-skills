---
name: discovery-updates
description: Keep stakeholders informed and on board by showing the reasoning behind product decisions - outcome, opportunities, why this target, solutions considered, tests and results - instead of presenting conclusions to argue over; plan stakeholder relationships, previews and demos; and write weekly, leadership and company-wide updates on what was learned. Use when preparing a stakeholder meeting, status update, leadership review, all-hands segment or demo, when a stakeholder pushes for a specific solution, when sales or executives resist a discovery finding, when mapping who needs to be involved, or when reviewing an existing update or deck (read-only). Reads the shared product files; writes product/updates/. Includes a script that drafts an update from recent changes in those files.
---

# Discovery updates

When a team presents only its conclusion (a roadmap, a release plan, a chosen solution), stakeholders respond with their own preferred solution, and the most senior opinion usually wins. When the team shows **how** it got there (the outcome, the customer needs found, why one was chosen, the options considered, the evidence), the conversation moves from opinions to evidence, stakeholders can add what they know, and they end up supporting a solution they might not have imagined.

## Where the files live
- `product/updates/YYYY-MM-DD-<audience>.md`: each update sent ([templates](templates/)).
- `product/stakeholders.md`: who matters, what they care about, how you keep in touch ([template](templates/stakeholder-map.md)).

## Procedure: map stakeholders
For the team's area, list the people whose support or constraints matter: typically leadership, sales, marketing, customer success and support, finance, legal and compliance, security, partners or business development, and other teams you depend on. For each: what they're responsible for, the constraints they care about, what they've asked for, how they prefer to hear from you, and how often. Write `product/stakeholders.md`.

## Procedure: walk a stakeholder through the work
Use the opportunity tree as the agenda ([details](references/showing-your-work.md)). Adjust depth to the person; ask for input at every step:
1. **Outcome**: remind them of the agreed outcome. Has anything changed?
2. **Opportunity space**: the main customer needs found, with a vivid snapshot or quote. Did we miss anything they know of?
3. **How we chose**: the comparisons at each level and why the target won. Would they have chosen differently?
4. **The target opportunity**: make sure they understand the need deeply before any solution appears; this is what keeps the next part from turning into a battle of preferences.
5. **Solutions**: the ideas considered and the three being tested. Invite their ideas; swap one in if it's genuinely different.
6. **Assumptions and tests**: what must be true, what we tested, what we found. Ask what assumptions they'd add (their expertise often adds viability risks the team missed).
7. **Decision and next step**, and what would change it.

## Procedure: preview solutions one to one
Before a solution goes into delivery, show it to each stakeholder whose area it touches, **individually**, using a realistic prototype rather than slides (a lawyer needs the actual wording, marketing the actual design, security the actual data flows). Ask for concerns and constraints. Group sign-off meetings with slides produce false agreement and design by committee. Budget a regular short slot with each key stakeholder (for example 30 minutes every week or two); it's less work than rework.

## Procedure: when it becomes your opinion versus theirs
Don't argue. Propose a quick test that would settle it (see `assumption-testing`), agree on what result would convince both of you, and share the result openly, even if it proves you wrong.

## Procedure: write updates
Pick the format by audience ([templates](templates/update.md)); keep each short and lead with what the reader needs:
| Update | Audience | Cadence | Content |
|---|---|---|---|
| **Team and close stakeholders** | People involved day to day | Weekly | Outcome progress, what we learned, what we're testing next, decisions needed |
| **Leadership** | Product and company leaders | Every 2–4 weeks | Outcome trend vs target, key learnings, decisions made and needed, risks and commitments |
| **Company learning share** | Everyone | Every 2–4 weeks, a few minutes per team | The big learnings across teams, especially what didn't work and what we'll try next |
| **Demo** | Customers, executives, sales | When there's something real | The value, not a tour of features ([tips](references/showing-your-work.md#demos)) |
| **Closing the loop** | People who asked for something | When it ships or is decided | What happened to their request or the need behind it |

Draft from the shared files:
```bash
python3 scripts/update_draft.py product --since 2027-01-01 --audience leadership > product/updates/2027-01-15-leadership.md
```
The script collects the current outcome and its latest check-in, the target opportunity, tests and impact reviews with results or decisions since the date, and roadmap and decision-log changes, and writes a draft in the chosen format. Edit it: add the story, remove what the audience doesn't need, check every number.

## Writing well for stakeholders
- Lead with the conclusion or decision needed in the first two lines; details below.
- Show customer evidence (a quote, a snapshot) rather than describing it.
- Report failures as plainly as successes; they're the most useful learning.
- Use the stakeholders' own terms (revenue, risk, cost, customers) rather than team jargon.
- Share credit with the team; take responsibility for misses.
- Never include personal data from interviews; use aliases.

## Procedure: review an update or deck (read-only)
Don't edit the user's document unless asked. Check:
- [ ] The first lines say what the reader needs: the decision, the result, or the ask.
- [ ] Progress is reported against the outcome, not as a list of shipped features.
- [ ] Learnings include what didn't work.
- [ ] Recommendations show the reasoning (opportunity, options, evidence), not just the conclusion.
- [ ] Claims about results have numbers with their uncertainty, or are labelled as qualitative.
- [ ] Commitments and their status are clear; no new dates are implied by accident.
- [ ] It's short enough for its audience; detail is linked, not pasted.
- [ ] No personal data from research.
Report findings with the quoted text and a suggested rewrite.

## How this connects to the other skills
- **Reads** `product/outcomes.md`, `product/opportunity-tree.md`, `product/interviews/`, `product/tests/`, `product/impact/`, `product/roadmap.md`, `product/briefs/`.
- **Writes** `product/updates/` and `product/stakeholders.md`.
- Stakeholder ideas go to `opportunity-solution-tree`; stakeholder concerns become viability assumptions in `assumption-testing`; requests are handled with `backlog-prioritization`.
