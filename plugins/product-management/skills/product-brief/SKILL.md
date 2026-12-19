---
name: product-brief
description: Write a lean product brief instead of a heavy PRD - opportunity assessment (objective, key result, customer problem, target customer), evidence from discovery, an optional customer letter for larger efforts, a story map sliced into releases, and user stories with testable acceptance criteria - and export the stories for any tracker. Use when a team needs requirements, a spec, a PRD, a one-pager, an epic or user stories for something it has decided to build; when turning a tested solution into delivery work; when slicing a large feature into releases; when writing or refining user stories and acceptance criteria; or when reviewing an existing PRD, spec or set of stories (read-only). Writes product/briefs/<name>.md. Includes a script that checks stories and exports them to CSV.
---

# Product brief

A long requirements document written before discovery tries to answer questions nobody can answer yet, goes stale the moment the team learns something, and turns engineers and designers into order-takers. A brief does less, on purpose: it states **why** (outcome and customer problem), **for whom**, **what we learned** (evidence), and **what we'll deliver first** (a sliced story map and stories), and points to the prototype for the details. It's written with the designer and engineers, not handed to them.

## Where the file lives
`product/briefs/<short-name>.md`, one per piece of work, from [templates/brief.md](templates/brief.md). Link it from the opportunity tree and the backlog.

## Sizes
| Effort | Use |
|---|---|
| Small change (days) | Opportunity assessment + a few stories. Half a page |
| Typical feature (weeks) | The full brief |
| Large effort (redesign, new product line, several problems at once) | The full brief + a customer letter ([how](references/customer-letter.md)) + a story map with several release slices |

## Procedure: write the brief
1. **Collect the inputs.** Read `product/outcomes.md`, the target opportunity and chosen solution in `product/opportunity-tree.md`, the assumption tests in `product/tests/`, and any prototype. If discovery hasn't happened, say so in the brief's evidence section rather than filling it with guesses, and suggest `assumption-testing` for the riskiest open assumptions.
2. **Opportunity assessment**, four answers in a few lines each:
   - *Objective*: which team objective or outcome this serves.
   - *Key result*: how we'll know it worked (metric, baseline, target, when we'll measure). What size of change would count as success, and what would mean it wasn't worth it?
   - *Customer problem*: the opportunity, in the customer's words.
   - *Target customer*: the specific segment or persona. Not "all users".
   If any of the four is missing, stop and resolve it with the user before writing stories.
3. **Evidence and open risks**: what interviews and tests showed (with links), and which assumptions are still untested. Be honest about weak evidence.
4. **Solution overview**: a short description and a link to the prototype. The prototype carries the interaction and visual detail; don't re-describe every screen in prose.
5. **Story map** ([how](references/story-mapping.md)): the user's activities left to right, the tasks under each, and stories under the tasks, most essential at the top. Draw lines across it for **release slices**: slice 1 is the smallest set that lets the target customer get the core value end to end (and lets you measure the key result). Later slices add breadth or polish.
6. **User stories** for slice 1 (later slices can stay as one-line stories until they're next): each with the user, the need, the benefit, and **acceptance criteria** written as concrete examples ([how](references/user-stories.md)).
7. **Constraints and quality needs** that apply across stories: performance, accessibility, security and privacy, localization, compliance, supported platforms. Only real ones, with numbers where possible.
8. **Out of scope**: what we decided not to do now, so nobody assumes it.
9. **Measurement**: the events or data needed to measure the key result and guardrails, added as stories or acceptance criteria so it ships with slice 1.
10. **Launch and rollout**: who needs to know or prepare (support, sales, marketing, legal), and the rollout approach (internal first, a percentage of users, one segment).
11. **Done means the outcome moved**: the brief records when the impact will be checked (date or volume of usage). Shipping slice 1 isn't the end; `impact-review` decides what happens next.
12. Run the script, fix what it reports, then walk through the brief with the whole team. Engineers and the designer should be able to say how they'd build and test each story; if not, rewrite it together.

## The script
`scripts/brief_stories.py` (Python 3 standard library only) reads the stories in a brief:
```bash
python3 scripts/brief_stories.py product/briefs/reminders.md            # check stories, summary by slice
python3 scripts/brief_stories.py product/briefs/reminders.md --csv out.csv   # export for any tracker's CSV import
```
It flags stories without a benefit ("so that"), without acceptance criteria, with vague criteria ("fast", "easy", "intuitive", "etc."), with too many criteria (a sign to split), and briefs missing any of the four opportunity-assessment answers. The CSV has one row per story (id, title, story, acceptance criteria, activity, slice) and uses no tool-specific fields, so it can be mapped in any tracker's import screen.

## When the organization requires a PRD
Use the brief as the PRD: its sections cover what a PRD is meant to answer. If a mandatory template exists, map the brief onto it and keep the extra sections short; add a "decisions log" rather than freezing details that discovery may still change. Point out, once, any template section that asks for solutions before the problem is understood.

## Procedure: review an existing PRD, spec or stories (read-only)
Don't edit the user's documents unless asked. Report findings with the quoted text and a suggested rewrite. Checklist:
- [ ] The four opportunity-assessment answers are present and specific.
- [ ] The success measure is an outcome with a baseline and target, not "launch by date".
- [ ] There's evidence the customer problem is real, or the risk is stated.
- [ ] Solutions aren't specified in more detail than the evidence supports; open questions are listed.
- [ ] A first slice delivers value end to end and is small.
- [ ] Each story names a user, a need and a benefit, and is small enough for a few days' work.
- [ ] Acceptance criteria are concrete examples a tester could check; no "fast", "easy", "user-friendly".
- [ ] Measurement ships with the first slice.
- [ ] Out-of-scope items are explicit.
- [ ] Engineers and design contributed (look for their questions and decisions), rather than receiving a finished spec.

## How this connects to the other skills
- **Reads** `product/outcomes.md`, `product/opportunity-tree.md`, `product/tests/`.
- **Writes** `product/briefs/<name>.md`.
- `backlog-prioritization` ranks the slices and stories; `outcome-roadmap` shows the brief's slices under their outcome; `impact-review` checks the key result after release.
