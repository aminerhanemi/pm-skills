---
name: customer-conversations
description: Plan, find, frame and run customer conversations that produce facts and commitments instead of compliments, following The Mom Test - learn about the customer's life and past behavior rather than pitching an idea, decide the three big questions first, keep it casual, and push for commitment and advancement. Use before talking to potential customers or users, when validating a problem or an idea, when someone asks "do you think this is a good idea?", when writing interview or discovery questions, when finding people to talk to (cold, warm intros, advisory framing), or when early sales calls keep ending in "sounds great, keep me posted". Writes a plan and one notes file per conversation in product/conversations/, which conversation-review analyses.
license: MIT
metadata:
  plugin: product-creation
  source: "The Mom Test (Fitzpatrick)"
---

# Customer conversations (Mom Test)

**Method source.** Rob Fitzpatrick, *The Mom Test*. Its core: everyone (your mother included) will lie to you about your idea out of kindness, so ask questions that even someone who loves you can't lie about: questions about their life, their specific past, and what they actually do. **Our adaptations**: the file formats, the question-rewriting table and the evidence labels. For a different, team-based interviewing habit focused on story excavation for an existing product, see the `customer-interviews` skill in the `product-management` plugin; the two can coexist.

## Objectives
- Learn facts about the customer's problems, behavior and spending, not opinions about your idea.
- Leave each conversation with a commitment or a clear next step, or with the knowledge that there isn't one.
- Keep the whole team learning, not one "customer person".

## Inputs
Required: who you want to learn from (segment, or a who-where pair), what you need to learn.
Optional: `product/market-research.md`, `product/customer-profile.md`, `product/assumption-map.csv` (riskiest assumptions), your current idea.

## Steps
1. **Slice the segment into who-where pairs** ([how](references/methodology.md#choosing-who-to-talk-to)): a specific type of person and a place you can find them. If you can't say where to find them, slice further.
2. **Decide the big 3** with the team: the three most important things you don't know, including the scary ones (would they pay? is this the real problem? are we the right team?). If a question can be answered by desk research, do that instead.
3. **Write questions that pass the Mom Test** ([question bank](references/methodology.md#rewriting-bad-questions)): about their life, about specific past events, about what they did, spent and tried. Start broad: understand the context before zooming into your problem ("look before you zoom").
4. **Plan commitments**: decide what next step would show real interest at this stage (more time, an introduction, a pilot, a letter of intent, a deposit). Write it in the plan.
5. **Find people** ([channels](references/methodology.md#finding-conversations)): warm introductions first, then communities and events, cold outreach, or "advisory" framing. When asking for a meeting, use Fitzpatrick's framing: a half-sentence **vision**, **framing** of where you are, the **weakness** you need help with, the **pedestal** (why them), and the **ask**.
6. **Run it casually.** Often no "interview" at all: a conversation at an event, a call, a coffee. Talk less, listen more. Don't mention your idea until you've learned what you need, if at all.
7. **Steer away from bad data** as it happens: **deflect compliments** ("thanks, but how do you handle this today?"), **anchor fluff** (generic or future statements → "when was the last time that happened?"), **dig beneath** feature requests and emotions (ask what the request is for and how they manage without it).
8. **Close with the ask**: request the commitment you planned. A compliment and "keep me posted" is not a result.
9. **Take notes** in `product/conversations/YYYY-MM-DD-<alias>.md` ([template](templates/notes.md)) using the signal tags, exact quotes for key statements, and the commitment line. Then run `conversation-review`.

## Decision framework
- **Facts over compliments**: only past behavior, spending and commitments count as evidence. "I would buy that" is [Hypothesis] at best.
- **Stop talking to a segment** when conversations stop surprising you about your big 3; change the questions or the segment.
- **Pitch only after learning**, and only to ask for a commitment.
- If you're afraid of a question, it's probably one of the big 3.

## Outputs
`product/conversations/plan.md` (segment slices, big 3, questions, planned commitments, outreach text) and one notes file per conversation.

## Quality criteria
- Every planned question is about the customer's life or past, not your idea's future.
- The big 3 include at least one uncomfortable question.
- Each conversation ends with a commitment, a next step, or an explicit "none".
- Notes separate what was said (quotes) from your interpretation.

## Common mistakes
Fitzpatrick's list, in short: fishing for compliments; exposing your ego so people go easy on you; pitching instead of listening; being too formal (questionnaires and rating scales); one person doing all the learning; counting compliments as if they were facts or commitments. Plus: never fabricate or "imagine" a conversation; only real ones count.

## Dependencies
- Before: `market-segmentation` or `customer-profile` (who). Helpful: `assumption-mapping` (what to learn).
- After: `conversation-review` (analyse notes), which feeds `customer-profile`, `value-proposition`, `competitive-alternatives`, `assumption-mapping`, `experiment-evaluation`.

## References
- [references/methodology.md](references/methodology.md): the Mom Test rules, bad data, important questions, commitment and advancement, finding and framing conversations.
- [templates/plan.md](templates/plan.md), [templates/notes.md](templates/notes.md).
- [examples/example.md](examples/example.md): bad questions rewritten, and a short (fictional) note.
