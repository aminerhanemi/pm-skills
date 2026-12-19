---
name: customer-profile
description: Define exactly who the first customers are - the end-user profile of the beachhead, one persona based on a real person, the decision-making unit (end user, champion, economic buyer, influencers, veto holders, purchasing) and a list of the next 10 real potential customers who match - using evidence from conversations, not imagination. Use after choosing a beachhead, when a team describes customers vaguely, when designing an ideal customer profile (ICP), before planning sales or acquisition, or when deals stall because the wrong person was targeted. Writes product/customer-profile.md, read by value-proposition, positioning, customer-acquisition and business-model.
license: MIT
metadata:
  plugin: product-creation
  source: "Disciplined Entrepreneurship (Aulet) Steps 3, 5, 9, 12"
---

# Customer profile

**Method source.** Aulet: Step 3 (**End User Profile**, a description of the typical end user in the beachhead), Step 5 (**Persona**, one actual end user chosen to represent the profile, with prioritized purchasing criteria), Step 9 (**Next 10 Customers**, real people who match the persona, contacted to check the profile), Step 12 (**Decision-Making Unit**, everyone who influences the purchase). **Our adaptations**: evidence labels on each field, the profile-vs-persona consistency check, and the ICP summary line used by other skills.

## Objectives
- A specific, evidence-backed picture of the end user and the buyer.
- One persona the whole team can design for, based on a real person.
- Confirmation from 10 real prospects that the profile holds.
- A map of who decides, pays, champions and can block the purchase.

## Inputs
Required: the beachhead (`product/market-research.md` or the user).
Optional: conversation notes (`product/conversations/`), sales notes, CRM or contact exports, LinkedIn-style public profiles (respecting privacy).

## Steps
1. **End User Profile** (Step 3): describe the typical end user as a group: demographics where relevant, role and responsibilities, goals, what they fear, what motivates them, where they get information and who they trust ("watering holes"), a typical day, what success looks like for them. Label each field.
2. **Persona** (Step 5): pick one *real* end user you have talked to who best represents the profile. Write their profile with permission (or anonymized) and, most important, their **purchasing criteria in priority order**, verified with them. Don't build a composite fictional person unless you label it so and plan to replace it.
3. **Check consistency**: does the persona fit the profile? If not, either the profile or the persona choice is wrong.
4. **Decision-making unit** (Step 12): for the beachhead purchase, identify the end user, the **champion** (pushes for it inside), the **primary economic buyer** (controls the budget), other **decision makers**, **primary and secondary influencers**, anyone with **veto power** (including standards, IT, legal), and **purchasing**. For each: what they care about, how to reach them, evidence label. Consumer products have DMUs too (a partner, a parent).
5. **Next 10 customers** (Step 9): list 10 real people or organizations matching the persona, outside friends and family. Contact them (use `customer-conversations`); record whether they confirm the persona's priorities and whether they show interest backed by commitment. Update the profile with what you learn.
6. **Write `product/customer-profile.md`** ([template](templates/output-template.md)), ending with a one-line ICP that other skills reuse.

## Decision framework
- If fewer than ~6 of the next 10 match the persona's top priorities, revisit the persona or the beachhead before building.
- If the economic buyer differs from the end user, the value proposition must speak to both; flag it to `value-proposition` and `customer-acquisition`.
- A veto holder you can't satisfy (e.g. security policy) is a blocker; record it as a key assumption for `assumption-mapping`.

## Outputs
`product/customer-profile.md`: end user profile, persona with ranked purchasing criteria, DMU map, next-10 tracker, ICP line, open questions. All fields labelled.

## Quality criteria
- The persona is a real, interviewed person (or clearly labelled as provisional).
- Purchasing criteria are ranked and confirmed by the persona.
- Every DMU role has a name or title and how to reach them.
- The next 10 are real, contactable, and not friends or family.

## Common mistakes
- Stereotyped personas with invented hobbies and no buying criteria.
- Treating the user as the buyer in B2B.
- Skipping veto holders until the deal is blocked.
- Filling fields from imagination instead of conversations.

## Dependencies
- Before: `market-segmentation`. Uses `customer-conversations` / `conversation-review` for evidence.
- After: `value-proposition`, `positioning`, `customer-acquisition`, `business-model`, `competitive-alternatives` (axes from purchasing criteria).

## References
- [references/methodology.md](references/methodology.md): Aulet's Steps 3, 5, 9, 12; personas vs profiles; privacy.
- [templates/output-template.md](templates/output-template.md).
