# End-to-end example (fictional)

**Everything in this example is hypothetical.** The company, people, conversations, numbers and results are invented to show how the skills work together. Every claim still carries the label it would have in a real project, so you can see how evidence builds up. Don't reuse any number here as market data.

## 0. Initial idea (orchestrator intake)
Two former restaurant managers want to "use cameras and AI to cut food waste in restaurants". They have kitchen experience, contacts among chefs in one city, savings for nine months, and no customers. Session goal: decide within three months whether to pursue it full time.
Orchestrator: no `product/` files → stage 0. Plan: segmentation and conversations first; skip business model and positioning for now. Biggest unknown [Unknown]: who feels this pain enough to pay.

## 1. Market opportunity and segmentation (`market-segmentation`, `customer-conversations`)
- 22 candidate end-user groups brainstormed; split into 7 segments that pass the "real segment" test.
- Primary research: 19 conversations across 4 finalist segments over three weeks [Research].
- Scoring on the eight beachhead questions (extract):

| | Independent restaurants | Groups of 4–20 sites | Hotel kitchens | School cafeterias |
|---|---|---|---|---|
| Well funded | L | M | M | M |
| Reachable by us | H | M | L | L |
| Compelling reason to buy | M | H (food-cost targets per site) | M | M |
| Whole product now | M | M | L | L |
| Time to win | M | M | L | L |

- **Beachhead: restaurant groups with 4–20 sites in one metropolitan area.** Runner-up: independent restaurants.

## 2. Market sizing (`market-sizing`)
- End users: 180–260 groups [Research: trade association register accessed 2027-01-08 plus own list].
- Revenue per group per year: $6k–12k [Estimate: current spend on inventory tools ×1.5, from 8 conversations].
- **Beachhead TAM: $1.1m–3.1m a year** [Estimate]. Top-down check: within 1.1× of bottom-up.
- Follow-on markets: hotel kitchens in the same area ($1.2m–4.8m [Estimate]), then other metro areas.
- Orchestrator flag: the beachhead is small; acceptable as an entry point only if margins are high and follow-on markets are real. Recorded as risk R1.

## 3. Customer discovery (`customer-profile`, `conversation-review`, `competitive-alternatives`)
- Persona: "Marta" (alias), ops director of a 7-site group, interviewed twice [Research]. Purchasing criteria in order: (1) see each site's food cost weekly, (2) no extra work for chefs, (3) works with the existing inventory tool.
- DMU: ops director (economic buyer and champion), head chefs (end users), finance director (veto on new subscriptions).
- Conversation review of 11 conversations [Research]:
  - Facts: 8 of 11 described a food-cost overrun discovered weeks late; 6 described chefs weighing bins weekly and posting photos in a chat (workaround).
  - Compliments recorded and discounted: 9. "Would use it daily" statements: 5 (treated as fluff).
  - Commitments: 4 time (sessions with chefs), 1 reputation (introduction to a finance director), 0 money.
  - Verdict: problem evidenced for ops directors of groups; the "AI camera" idea had no pull, and chefs resisted cameras [Research].
- Competitive alternatives: do nothing; weekly bin weighing + chat; unused waste module of the inventory suite; a consultant once a year. Chart axes from the persona's top two criteria: "freshness of site-level figures" and "effort for chefs".

## 4. Strategic diagnosis and advantage (`strategy-kernel`, `advantage-analysis`)
- Diagnosis: the crux is capturing waste data during service **without adding work for chefs**; analytics are not the bottleneck [Research].
- Guiding policy: effortless capture at the bin for groups in one metro area, integrated with existing inventory tools. We won't build cameras, a full inventory suite, or sell to single restaurants this year.
- Coherent actions: one-tap logging station; integration with the two common inventory tools; founder-led onboarding on site; weekly site report to the ops director; per-site pricing with a 60-day pilot.
- Proximate objective: five groups logging on 80% of service days by 30 June [Hypothesis].
- Core (Aulet): operational know-how of kitchen routines turned into a capture process chefs accept, built into the product and onboarding. Isolating mechanism: hard-won kitchen adoption playbook and integrations [Assumption]. Gap: no technical moat.

## 5. Value proposition and positioning (`value-proposition`, `positioning`)
- Quantified value on criterion 1: as-is, site-level waste known 3–4 weeks late; possible, next morning [Hypothesis]. Secondary: an estimated 1–2 points of food cost recovered per site [Estimate: from two groups' overrun history; unvalidated].
- Value Proposition Canvas: main pains addressed (late figures, chef effort); not addressed: supplier over-delivery.
- Positioning (pre-launch hypothesis): "daily food-cost control for restaurant groups", big fish in a small pond within restaurant operations software; unique attributes: one-tap capture at the bin, site-level daily report, inventory integrations.

## 6. Business model (`customer-acquisition`, `business-model`)
- Acquisition: ops director meeting → chef session → 60-day pilot at 2 sites → finance approval → contract. Sales cycle 6–12 weeks [Assumption]; founder effort ~25–40 hours per customer [Estimate].
- Model: per-site annual subscription. Price range $500–1,000 per site per year [Hypothesis].
- Unit economics (`unit_economics.py`): low case LTV $5.5k vs CoCA $9k (0.6:1); high case LTV $18.4k vs CoCA $5k (3.7:1) [Estimate]. The result depends heavily on retention and CoCA → both on the assumption map.

## 7. Assumption mapping (`assumption-mapping`)
Top of the map (important, little evidence):
| Id | Hypothesis | Type |
|---|---|---|
| H2 | We believe that head chefs will log waste on at least 80% of service days without reminders | desirability |
| H4 | We believe that groups will pay at least $500 per site per year after a pilot | viability |
| H5 | We believe that 70% of groups renew after year one | viability |
| H3 | We believe that we can integrate with the two common inventory tools within 6 weeks | feasibility |

## 8. Experiment design (`experiment-design`)
| Test | Hypothesis | Method | Right if | Wrong if |
|---|---|---|---|---|
| E1 | H2 | Paper prototype of the logging station with 6 chefs | 5/6 log a bin in < 10 s unaided | < 4/6 |
| E2 | H2 | Wizard of Oz: tablet at the bins at 2 sites for 3 weeks, reports compiled by hand | ≥ 80% of service days logged in weeks 2–3 | < 60% |
| E3 | H4 | Pre-sale: paid 60-day pilot at $300/site offered to 5 groups | ≥ 2 groups sign | 0 sign |
| E4 | H3 | Technical spike against both inventory tools' APIs, 1 week | both read/write in a week | neither |

## 9. Validation results (`experiment-evaluation`)
| Test | Observed (hypothetical) | Verdict | Evidence strength |
|---|---|---|---|
| E1 | 6/6 in under 10 s | supported | weak (lab) |
| E2 | 86% of service days (36/42) | supported | medium (real use, small investment) |
| E3 | 2 of 5 groups signed paid pilots | supported (at threshold) | strong (money) |
| E4 | one tool integrated; the other's API lacks waste entries | unclear | medium |
Decision: **persevere** on capture and pricing; **pivot** the integration approach (export file for the second tool). H5 (renewal) remains untested; it can only be tested after a year, so the MVBP metrics include a 90-day retention proxy.

## 10. Final recommendation (`mvbp-definition`, orchestrator)
- Stage reached: 5 (key desirability and pricing hypotheses supported; retention untested).
- MVBP: logging station + next-morning site report + integration with one inventory tool + CSV export for the other; sold per site after a paid 60-day pilot. Metrics set before launch: pilot → paid ≥ 50%; ≥ 80% service days logged at day 60; 3 referrals among the first 5 groups [Hypothesis].
- Recommendation: **pursue, with conditions**: (1) reach 5 paying groups by 30 June; (2) watch CoCA, which must fall below ~$5k as onboarding becomes repeatable; (3) revisit the beachhead size risk (R1) with hotel kitchens as the first follow-on market.
- Next most valuable action: founders run the two paid pilots, measuring logging rate and the ops director's weekly use of the report, and review with `experiment-evaluation` at day 30.
