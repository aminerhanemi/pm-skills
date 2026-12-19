# Surfacing assumptions

## Story-mapping an idea
Assume the idea already exists. Map what people (and systems) do for someone to get value, not what the team does to build it.

Example: idea "automatic payment reminders" for a small-business invoicing product.

| Actor | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 |
|---|---|---|---|---|---|
| Owner | Sends an invoice as usual | Turns reminders on (once, or per invoice) | | | Sees which reminders went out and who paid |
| Product | | | On the due date, checks whether it's paid | Sends a polite reminder if not | Marks the invoice paid when payment arrives |
| Client | | | | Reads the reminder, pays | |

Walking it:
- Step 2, owner: *value* "owners want the product to chase on their behalf"; *usability* "owners find and understand the reminder setting"; *feasibility* "we can store a schedule per invoice".
- Step 3, product: *feasibility* "we know within a day whether an invoice is paid".
- Step 4, client: *value* "a reminder from the owner's product makes clients pay sooner than no reminder"; *ethical* "clients find the reminders fair and reasonable"; *viability* "reminder emails reach inboxes and keep our sender reputation intact".
- Step 5, owner: *value* "owners trust the paid status enough not to check the bank".

If there are alternative paths, map the main successful one first.

## Prompts for each kind
**Value**
- Do they have this need at the moment we address it?
- Will they choose this over what they do today (including doing nothing)?
- Will they do what we need them to (set up, invite, share data, pay)?
- Will they trust us with this?

**Usability**
- Will they notice it? Understand what it does? Know what to do next?
- Can they complete it without help, on the devices and in the situations they use?
- Is it accessible (screen readers, keyboard, color, language level)?

**Feasibility**
- Can we build it with our technology and skills, in reasonable time?
- Will it perform and scale? Does the data exist and is it good enough?
- Do dependencies (other teams, partners, third-party services) allow it?
- Will security, privacy and legal allow it?

**Viability**
- Will it make or save more than it costs to build, run, support and sell?
- Can marketing position it and sales sell it? Does it fit pricing and packaging?
- Can support and success teams handle it?
- Is it compliant with contracts, regulation, partner agreements? Does it fit the brand?
- Does leadership support it?

**Ethical**
- What data do we collect, keep and use? Would customers be comfortable if they saw exactly that?
- Who else is affected (people receiving messages, employees monitored by the tool, children)?
- Could it encourage unhealthy habits, unfair treatment or exclusion? How could it be misused?

## Other ways to find assumptions
- **Pre-mortem**: imagine it failed six months after launch; each person writes why, alone, then share.
- **Walk the tree**: "this idea addresses the opportunity", "the opportunity matters to enough customers", "addressing it moves the outcome".
- **Ask other roles**: support, sales, legal and finance will see assumptions the team doesn't.

## Phrasing
Write what must be **true** for the idea to work:
- Not "clients won't read reminders" but "clients read the reminders".
- Not "it might be hard to set up" but "owners can set up reminders in under two minutes without help".
Positive phrasing makes the test obvious: find out whether clients read them.

## Placing assumptions
Two questions, answered relative to the other assumptions, not in absolute terms:
- **Importance**: if this is false, does the idea fail, or can we work around it?
- **Evidence**: what do we already know (data, research, past tests, others' experience)?

Go fast; precision doesn't improve the result. It doesn't matter if everything clusters in one corner; what matters is the relative order. Start with the two or three most important, least-known per idea: the leap-of-faith assumptions.
