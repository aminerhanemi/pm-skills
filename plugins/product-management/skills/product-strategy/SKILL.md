---
name: product-strategy
description: Create, update, apply and review a product strategy as a decision-making framework - company vision, strategic intents, product vision, target-market sequence, product principles, product initiatives and portfolio balance - instead of a feature plan. Use when a team or company has no clear direction or keeps re-planning every year, when writing or refreshing a vision or strategy, deciding which market or persona to focus on next, framing a brand-new product or business (startup canvas), checking whether a request or idea fits the strategy, explaining "why are we building this?", or reviewing an existing strategy or vision doc (read-only). Writes product/strategy.md, which product-outcomes turns into measurable outcomes.
---

# Product strategy

A strategy is not a list of things to build. It's a small set of choices that lets people at every level decide what to work on and what to leave aside, without asking. A plan says "build A, B and C by December". A strategy says "this year we win with clinics of 2–10 vets in Spain, through self-serve sign-up, and when convenience for the clinic conflicts with the pet owner's, the owner wins". The plan breaks the first time reality differs; the strategy still guides the next decision.

## The layers
| Layer | Answers | Time span | Typical owner |
|---|---|---|---|
| **Company vision** (with the mission) | Why we exist, where we're going, and how we intend to win | Many years | CEO and leadership |
| **Strategic intents** | The 1–3 biggest moves the whole company makes now to approach the vision | 1–3 years | Leadership |
| **Product vision** | The future the product creates for customers; persuasive, not a spec | 2–5 years (longer for hardware) | Head of product |
| **Product strategy** | The sequence of target markets, personas or milestones on the way to that vision, and which one is the focus now | 1–2 years, revisited quarterly | Heads of product, technology, product marketing |
| **Product principles** | What we believe about the product; how we resolve recurring trade-offs | Stable | Head of product with teams |
| **Product initiatives** | The customer or business problems the product will solve to serve an intent, each with a business result | Quarters to a year | Product leadership |

Below this, `product-outcomes` turns each initiative into team outcomes, and discovery finds the solutions (options). Each layer explains the one below it. Detail: [references/strategy-framework.md](references/strategy-framework.md).

## Where the file lives
`product/strategy.md` (or the folder the team chose for product files). One per product or product line. When a layer changes, update it, note the date and the reason in the change log at the bottom, and keep the old wording there so people can see what changed.

## Procedure: create or refresh a strategy
Work top-down, but treat it as a conversation: leadership states intent, teams bring back what they learn, and the document changes when the evidence does.

1. **Gather what exists.** Read any existing vision, mission, strategy, planning or board documents the user points to, and `product/outcomes.md` if present. Ask the user for: the business situation (stage, revenue model, main numbers), customers and segments, what is working and what isn't, and any commitments already made. Don't invent facts about the business; mark guesses as assumptions.
2. **Diagnose first.** Before writing anything, check the three common gaps ([details](references/strategy-framework.md#three-gaps-to-diagnose)): do leaders ask for more and more detail (knowledge gap)? Can teams explain why they work on what they do, and do leaders give the same answer (alignment gap)? When results miss, does the response add control instead of freedom to adjust (effects gap)? Report what you see; it shapes which layers need the most work.
3. **Company vision.** One or two sentences: what the company does, for whom, why, and how it wins. Avoid "be the leader in X" with nothing about how. If a mission exists, combine it rather than adding a second statement.
4. **Strategic intents.** Ask: given where we are now, what are the few biggest things that would move us toward the vision? One for a small company, three at most for a large one. Each is about the whole company (new market, new revenue stream, doubling down on a segment), with a business goal and a time frame. Features don't belong here.
5. **Product vision.** Write it as a short story of the customer's world once the vision is real (see [references/vision-and-principles.md](references/vision-and-principles.md)): the problem today, life after, the main capabilities that make the difference. Ambitious, inspiring, centered on the problem, not a feature list.
6. **Product strategy.** List candidate target markets or personas (or ordered milestones). Compare them on market size, fit with existing sales and distribution channels, rough time to market, and fit with the intents ([how](references/strategy-framework.md#choosing-the-next-target-market)). Pick **one focus** now and write the sequence after it. Ideas for other markets go to a "later" list.
7. **Product principles.** 3–7 statements of belief, most of them written as trade-off rules: "When A and B conflict, we choose A, because ...". Test each against a real past dispute: would it have settled the dispute?
8. **Product initiatives.** For each strategic intent, name the problems the product must solve, in the form: *"We believe that by solving <problem> for <who>, we can achieve <business result>, measured by <metric>."* Include the evidence and what is still unknown. Keep the solution out; that's for discovery.
9. **Portfolio balance** (more than one product or team): how the products work together as a system, what each uniquely contributes, how capacity is split between core work, growth bets and exploration, and what we will **stop** doing.
10. **Write `product/strategy.md`** from [templates/strategy.md](templates/strategy.md). Then hand over: each initiative becomes input to `product-outcomes`.

## Procedure: a brand-new product or business
When there is no existing product, business model or channel, use the canvas in [references/new-product-canvas.md](references/new-product-canvas.md) instead of steps 5–9: problem, target customers, value proposition, solution, channels, revenue, costs, key metrics, and the riskiest assumptions. Then insist on one thing: the biggest risk is almost always whether customers will choose the solution over what they use today. Plan discovery on that first; pricing optimization, sales tooling and cost cutting can wait until there's a product people want.

## Procedure: apply the strategy to a decision
When someone brings a request, idea, deal or opportunity, check it against `product/strategy.md`:
1. Which strategic intent and initiative does it serve? If none, say so.
2. Is it for the current focus market or persona? If not, it goes to the "later" list unless there's a strong reason.
3. Does it respect the product principles?
4. What would we stop or delay to do it?

Answer with **fits / park / doesn't fit**, the reasoning, and what evidence would change the answer. The decision stays with the user; you make the trade-off visible.

## Procedure: review an existing strategy (read-only)
Don't edit the user's documents unless they ask. Report findings, each with the quoted text, the problem, why it matters, and a suggested rewrite.

Checklist:
- [ ] The vision says how the company intends to win, not only that it wants to lead.
- [ ] Strategic intents are few (1–3), company-wide, outcome-based, with a goal and a time frame; none is a feature.
- [ ] The product vision describes a customer problem and a future state; it isn't a spec or a roadmap.
- [ ] The product strategy names one current focus market or persona and an order for the rest.
- [ ] Principles resolve real trade-offs; they aren't generic values ("quality", "simplicity") with nothing at stake.
- [ ] Initiatives are problems with business results, not solutions; each traces to an intent.
- [ ] There's an explicit "stop doing" or "not now" list.
- [ ] Nothing commits teams to unvalidated solutions for a long time.
- [ ] The strategy hasn't been rewritten from scratch every planning cycle without new evidence.
- [ ] People at different levels would give the same answer to "what matters most now?" (check by asking, if you can).

## How this connects to the other skills
- **Writes** `product/strategy.md`.
- `product-outcomes` turns each product initiative into team outcomes; `outcome-roadmap` shows the intents and initiatives as themes; `backlog-prioritization` and `product-review` check work against the intents and principles.
- When teams learn something that contradicts an initiative (from interviews, tests or impact reviews), record it in the change log and revisit the initiative; strategy is informed from below as well as set from above.
