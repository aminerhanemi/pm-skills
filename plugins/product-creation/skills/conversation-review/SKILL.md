---
name: conversation-review
description: Review notes from customer conversations with the team - separate facts and commitments from compliments, fluff and feature ideas, score the commitment each conversation produced, spot signs the conversations are going through the motions, update beliefs and assumptions, and choose the next three big questions. Use after any customer conversation, interview or sales call, when someone says "everyone loves the idea", when deciding whether a problem is validated, before updating the customer profile or assumption map, or when auditing a set of interview notes (read-only). Reads product/conversations/; writes product/conversations/review-<date>.md. Includes a script that summarises tagged notes and flags weak evidence.
license: MIT
metadata:
  plugin: product-creation
  source: "The Mom Test (Fitzpatrick): reviewing, writing it down, commitment and advancement"
---

# Conversation review

**Method source.** Fitzpatrick, *The Mom Test*: reviewing notes with the team after conversations, writing things down with signal symbols, judging meetings by **facts, commitment and advancement**, and the signs you're just going through the motions. **Our adaptations**: the text tags that stand in for Fitzpatrick's symbols, the evidence labels, the summary script, and the hand-off to the assumption map. This skill **only reads** the conversation notes; it writes its own review file.

## Objectives
- Turn raw notes into evidence the team agrees on.
- Make it obvious when "positive feedback" is just politeness.
- Update beliefs, the customer profile and the assumption map from facts only.
- Decide what to learn next.

## Inputs
Required: notes in `product/conversations/` (or pasted notes / transcripts).
Optional: `product/conversations/plan.md` (big 3), `product/assumption-map.csv`, `product/customer-profile.md`.

## Steps
1. **Collect** the notes since the last review. If notes are untagged prose, tag a copy in the review file; don't edit the originals.
2. **Run the summary**: `python3 scripts/conversation_log.py product/conversations --since <date>`. It counts signals per conversation, lists pains, workarounds, money and commitments, and flags meetings without commitment or next step, compliment-heavy notes, and notes with no facts.
3. **Classify each key statement** ([rules](references/methodology.md#classifying-statements)): fact (past, specific), commitment, compliment, fluff (generic, hypothetical, future), idea/request, emotion. Only facts and commitments count as evidence.
4. **Score commitment and advancement** per conversation: none, time, reputation or money, and whether it moved them to a real next step. Compare with what was planned.
5. **Check for "going through the motions"** ([signs](references/methodology.md#going-through-the-motions)): you talked more than they did, they complimented you, no next step, no notes, nobody reviewed them, a surprise that changed nothing, no scary questions.
6. **Synthesize** across conversations: recurring pains and workarounds (with counts and quotes), spending and budgets, people and companies mentioned, contradicting evidence. Keep interpretation separate from evidence.
7. **Update beliefs**: for each big question and each linked assumption, state whether the evidence supports, refutes or doesn't address it; propose the new evidence label (**[Research]** with the conversation dates). Record proposals for `assumption-mapping`, `customer-profile` and `value-proposition`; change those files only if the user asks.
8. **Decide the next big 3** and whether to keep going with this slice, change slice, or move to experiments.
9. **Write `product/conversations/review-<YYYY-MM-DD>.md`** ([template](templates/review.md)).

## Decision framework
- A problem is **validated** for a slice only when several people describe it from their own recent past *and* show they already spend time or money on it (workarounds, purchases). Compliments and "I would" don't count.
- Demand is indicated only by **commitments** proportionate to the stage.
- If conversations stopped producing surprises, stop interviewing that slice: switch to experiments (`experiment-design`) or a new slice.
- Contradictory evidence is reported, not averaged away.

## Outputs
`product/conversations/review-<date>.md`: summary table, evidence by big question, commitments, warning signs, proposed updates (assumptions, profile, value proposition), next big 3.

## Quality criteria
- Every claimed finding points to specific conversations and quotes.
- Compliments and hypotheticals are never reported as validation.
- The team (not one person) reviewed the notes.
- Proposed updates carry the new evidence label and source.

## Common mistakes
- "Everyone we talked to loved it" as a conclusion.
- Counting feature requests as demand.
- Reviewing only the conversations that went well.
- Silently rewriting the original notes.
- Inventing quotes or conversations to fill gaps.

## Dependencies
- Before: `customer-conversations`.
- After: `customer-profile`, `value-proposition`, `competitive-alternatives`, `assumption-mapping`, `experiment-evaluation` (as evidence), `product-creation-orchestrator`.

## References
- [references/methodology.md](references/methodology.md): classifying statements, tags vs Fitzpatrick's symbols, warning signs.
- [templates/review.md](templates/review.md).
- `scripts/conversation_log.py`: summary of tagged notes (read-only).
