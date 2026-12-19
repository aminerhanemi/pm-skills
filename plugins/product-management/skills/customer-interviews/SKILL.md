---
name: customer-interviews
description: Plan, recruit for, run, synthesize and review customer interviews that uncover needs, pain points and desires (opportunities) from customers' real past behavior, as a weekly habit rather than a one-off research project. Use when a team wants to talk to customers or users, needs an interview guide or recruiting plan, has interview notes or transcripts to turn into snapshots, wants to know what customers keep mentioning, is validating that a problem is real, is setting up a B2B reference-customer (design partner) program, or wants feedback on existing interview guides or notes (read-only). Writes product/interviews/ (one snapshot per interview), which opportunity-solution-tree reads. Includes a script that tallies opportunities across snapshots and checks the weekly cadence.
---

# Customer interviews

The point of an interview is not to ask customers what to build. People are poor at describing their own behavior and good at inventing plausible reasons for it, so "what do you look for in an accounting tool?" gets you their ideal self. "Tell me about the last time you sent an invoice" gets you what actually happened, and the needs, workarounds and frustrations inside that story are the **opportunities** the team can work on.

## What you're always trying to learn
1. Are these customers who we think they are?
2. Do they actually have the problem we think they have, and how much does it matter to them?
3. How do they deal with it today (tools, workarounds, people)?
4. What would it take for them to switch from what they do now?

## Where the files live
`product/interviews/` (or the team's chosen product folder):
- `YYYY-MM-DD-<alias>.md`: one snapshot per interview, from [templates/snapshot.md](templates/snapshot.md). Use an alias, not the person's name, unless the team's privacy rules allow names.
- `guide.md`: the current interview guide, from [templates/interview-guide.md](templates/interview-guide.md).
- `recruiting.md`: how participants are found, from [templates/recruiting-plan.md](templates/recruiting-plan.md).

Never store recordings, contact details or sensitive personal data in these files. Keep them where the company's privacy rules say they belong and link to them if allowed.

## Procedure: prepare
1. **Start from the outcome.** Read `product/outcomes.md` (and `product/opportunity-tree.md` if it exists). The outcome tells you which part of customers' lives matters now.
2. **Write research questions** (what the team needs to learn): 3–5, for example "What makes small firms late with their own invoicing?" These are never asked aloud.
3. **Turn them into one or two story questions** (what you ask): *"Tell me about the last time you ..."*. Choose the scope deliberately ([how](references/story-interviewing.md#choosing-the-scope-of-the-story)): narrow (the last time you used our product to do X) to improve the product, broader (the last time you did X with any tool) to see competitors and workarounds, broadest (the last time you dealt with the underlying goal) to find new markets.
4. **List prompts** for digging into the story (what happened first, then, who else, what was hard) and the parts of the story you most care about.
5. **Write `guide.md`**: intro script with consent, the story question(s), prompts, a closing, and, if the team wants, a short slot for testing a prototype after the story part.

## Procedure: recruit, every week
The goal is that an interview appears on the calendar each week without anyone having to arrange it. Set up at least one automatic channel ([details and scripts](references/recruiting.md)):
- an in-product or website prompt offering a short call (with an incentive where appropriate);
- triggers for customer-facing colleagues (support, sales, success): "when a customer cancels / asks about X / requests a customization, offer them a 20-minute call with the product team";
- a small panel or advisory group of hard-to-reach customers interviewed one by one, monthly;
- for products without customers yet: ads or posts pointing to a landing page with a booking link.

Screen for the segment the outcome is about. Mix channels so the same few enthusiasts don't shape everything. Write it in `recruiting.md`.

## Procedure: run the interview
Details, question bank and examples: [references/story-interviewing.md](references/story-interviewing.md).
1. **Who**: ideally the product manager, the designer and an engineer, rotating who leads. Everyone hears different things; nobody becomes the only "voice of the customer".
2. **Set expectations**: ask for the whole story with as much detail as possible, and say you'll ask follow-up questions at the end.
3. **Ask the story question, then excavate**: guide them through the timeline ("where were you?", "what happened next?", "what happened before that?"), the people involved, obstacles and how they got around them.
4. **Bring generalizations back to the story**: when they say "I usually ..." or "in general ...", ask "and in this case, did that happen?"
5. **Turn feature requests into needs**: "If you had that, what would it do for you?" Record the need, not the feature.
6. **Follow what matters to them.** If they don't care about the topic you hoped for, learn what they do care about. Don't push; there's another interview next week.
7. **Don't pitch, defend or promise.** If you promise anything (a follow-up, a fix), keep it.
8. **Optional**: after the story, test a prototype (see `assumption-testing`), never before, so you don't bias the story.

## Procedure: synthesize after each interview
Right after the call, while it's fresh, the people who attended write **one snapshot together** ([template](templates/snapshot.md)):
- a memorable quote and quick facts (segment, how long a customer, relevant behavior) to put the story in context;
- their story drawn as a short sequence of steps;
- **opportunities**: needs, pain points and desires in the customer's words, each with a short tag in brackets (`[late-payments]`) reused across interviews when it's the same need;
- insights that aren't opportunities yet, and follow-ups.

From notes or a transcript the user provides, draft the snapshot yourself, then ask the team to check it. Don't invent quotes; use only what's in the notes.

Then run the script to see patterns across interviews:
```bash
python3 scripts/snapshots.py product/interviews                     # opportunity tally, cadence, checks
python3 scripts/snapshots.py product/interviews --since 2027-01-01 --segment "small firm"
python3 scripts/snapshots.py product/interviews --json              # for other tools
```
It lists each tag with how many interviews mentioned it, in which segments, and the latest date; flags untagged opportunities, opportunities written as solutions, and weeks without interviews. Frequency is a hint, not a vote: one vivid story can matter more than five mentions. Hand the tally to `opportunity-solution-tree`.

## Procedure: validate that a problem is real
When the question is "do enough customers have this problem?", interviews tell you what and why; other sources tell you how many. Combine: interviews to find and describe the problem, then a short survey to the relevant segment, product data (where people drop out, how long tasks take), support tickets and lost-deal reasons to size it. State the size as a range with its sources.

## Procedure: reference-customer program (B2B and large efforts)
For a new product, a new market or a major redesign sold to businesses, run discovery with a small group of prospective customers from **one** target market who badly need the solution, aiming for about six who end up paying, using the product in production, and willing to recommend it. See [references/reference-customers.md](references/reference-customers.md), including variations for platforms/APIs, internal tools and consumer products.

## Procedure: review interview guides or notes (read-only)
Don't change the user's files unless asked. Report findings with the quoted question or passage and a suggested rewrite. Check:
- [ ] Questions ask for specific past stories, not opinions, predictions or habits ("would you ...", "how often do you ...", "what do you look for ...").
- [ ] No leading questions or pitches; no "don't you think ..."
- [ ] One or two story questions, not a long questionnaire.
- [ ] Opportunities are needs in the customer's words, not features or the team's jargon.
- [ ] Each snapshot has context (segment) so patterns can be compared.
- [ ] Interviews happen weekly, across segments and recruiting channels, with more than one team member present.
- [ ] Consent and privacy are handled; no sensitive personal data in shared notes.
- [ ] Learning is shared as snapshots, not as raw recordings or pages of notes nobody will read.

## How this connects to the other skills
- **Reads** `product/outcomes.md` to choose what to learn.
- **Writes** `product/interviews/`. `opportunity-solution-tree` builds the opportunity space from the snapshots and the tally; `assumption-testing` reuses recruited participants for prototype tests; `discovery-updates` shares snapshots with stakeholders.
