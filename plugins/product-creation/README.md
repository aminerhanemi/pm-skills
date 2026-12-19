# product-creation

Skills that help a founder or product team take a vague software product idea to a validated first product: who exactly the first customers are, whether their problem is real, how the product will be positioned and make money, which assumptions could sink it, and what the minimum viable business product is. An orchestrator skill works out where you are and runs only the skills you need.

The skills put into practice the methods of five books (see [Credits](#credits)). Each skill names the book and framework it comes from and marks where it adds its own operational steps. Nothing here reproduces the books; read them for the full reasoning.

## Skill catalog

| Skill | Responsibility | Use when | Needs | Produces | Source |
|---|---|---|---|---|---|
| [`market-segmentation`](skills/market-segmentation/SKILL.md) | Candidate segments, segmentation matrix, primary market research, beachhead choice | Start of a new venture; "everyone" is the customer; choosing or re-choosing who to sell to first | Idea or technology, team values and network | `product/market-research.md` (segments, scores, beachhead) | Aulet, Disciplined Entrepreneurship, Steps 0–2 |
| [`market-sizing`](skills/market-sizing/SKILL.md) | Beachhead and follow-on TAM ranges, cross-checks, optional SAM/SOM | A beachhead is chosen; "how big is this market?"; a market number looks invented | Beachhead definition; sources for end-user counts and spending | Sizing section of `product/market-research.md`; `market_size.py` table | Aulet, Steps 4 and 14 (SAM/SOM: common practice, labelled as adaptation) |
| [`competitive-alternatives`](skills/competitive-alternatives/SKILL.md) | True competitive alternatives, sourced research, competitive position chart | Listing competitors; before positioning; "we have no competition" | Target customer; what they do today (conversations) | `product/competitive-alternatives.md` | Dunford, Obviously Awesome Step 4; Aulet Step 11 |
| [`customer-profile`](skills/customer-profile/SKILL.md) | End-user profile, persona, decision-making unit, next 10 customers, ICP line | After choosing a beachhead; vague customer descriptions; designing an ICP; deals stall on the wrong contact | Beachhead; conversation evidence | `product/customer-profile.md` | Aulet, Steps 3, 5, 9, 12 |
| [`customer-conversations`](skills/customer-conversations/SKILL.md) | Conversation plan, Mom Test questions, finding and framing meetings, notes with signal tags | Before talking to potential customers; validating a problem or idea; writing discovery questions; early calls end in "keep me posted" | Who to learn from; what to learn | `product/conversations/plan.md` and one notes file per conversation | Fitzpatrick, The Mom Test |
| [`conversation-review`](skills/conversation-review/SKILL.md) | Evidence from conversations, commitment scoring, warning signs, belief updates, next big 3 | After customer conversations; "everyone loves it"; deciding if a problem is validated; auditing interview notes | Notes in `product/conversations/` | `product/conversations/review-<date>.md`; `conversation_log.py` summary | Fitzpatrick, The Mom Test |
| [`strategy-kernel`](skills/strategy-kernel/SKILL.md) | Diagnosis, guiding policy, coherent actions, proximate objectives, bad-strategy check | A new product needs a strategy; a "strategy" is goals or slogans; deciding focus; reviewing a strategy doc | Situation: market, customer, alternatives, team, resources | `product/strategy-kernel.md` | Rumelt, Good Strategy/Bad Strategy |
| [`advantage-analysis`](skills/advantage-analysis/SKILL.md) | Core, sources of power, isolating mechanisms, routes to grow the advantage, gaps | "What's our moat?"; "why won't a big company copy this?"; patent or first-mover claims; before the guiding policy | Idea, target customer, team capabilities; competitive alternatives | `product/advantage.md` | Rumelt, Good Strategy/Bad Strategy (Part II); Aulet Step 10 |
| [`value-proposition`](skills/value-proposition/SKILL.md) | Life cycle use case, high-level spec, quantified value, Value Proposition Canvas, fit status | Defining what the product does for the customer; features but no measurable benefit; before positioning or pricing | Persona with ranked criteria; conversation evidence | `product/value-proposition.md` | Aulet Steps 6–8; Value Proposition Canvas (Osterwalder) via Testing Business Ideas |
| [`positioning`](skills/positioning/SKILL.md) | Positioning canvas, market frame, positioning statement, claims needing proof | Confusing messaging; "so what is it?"; launch or repositioning; choosing a category | Product or prototype; competitive alternatives; best customers or committed prospects | `product/positioning.md` | Dunford, Obviously Awesome |
| [`customer-acquisition`](skills/customer-acquisition/SKILL.md) | Acquisition process map, sales cycle, windows and triggers, revenue engine plan | Planning go-to-market or first sales; deals stall; estimating sales cycle or acquisition cost; choosing channels | DMU and persona; value proposition | `product/acquisition.md` | Aulet, Steps 13, 13A, 18 |
| [`business-model`](skills/business-model/SKILL.md) | Business model, pricing framework, LTV, CoCA, LTV:CoCA, Business Model Canvas, hypotheses | Choosing a revenue model; setting prices; unit economics for a plan; reviewing a model | Value proposition, DMU, acquisition map | `product/business-model.md`; `unit_economics.py` results | Aulet, Steps 15–17, 19; Business Model Canvas (Osterwalder) via Testing Business Ideas |
| [`assumption-mapping`](skills/assumption-mapping/SKILL.md) | Business hypotheses, Assumptions Map, ordered list to test | After shaping value proposition and business model; before building or fundraising; choosing what to test next | Product artifacts (value proposition, business model, others) | `product/assumption-map.csv` and `.md` | Bland & Osterwalder, Testing Business Ideas; Aulet Step 20 |
| [`experiment-design`](skills/experiment-design/SKILL.md) | Test Cards, experiment choice and sequence | The team knows what to test; before building an MVP; an experiment has no pass/fail criteria | Top hypotheses from the assumption map; target audience | `product/experiments/<id>-test-card.md` | Bland & Osterwalder, Testing Business Ideas; Aulet Step 21 |
| [`experiment-evaluation`](skills/experiment-evaluation/SKILL.md) | Verdicts, evidence strength, Learning Cards, persevere/pivot/kill, validation report | An experiment has finished; results are "mostly positive"; declaring an idea validated; auditing past experiments | Test Cards and raw results | `product/experiments/<id>-learning-card.md`, `product/validation-report.md` | Bland & Osterwalder, Testing Business Ideas |
| [`mvbp-definition`](skills/mvbp-definition/SKILL.md) | MVBP scope, delivery form, price, success metrics, feedback loop, product plan | Key hypotheses tested; scoping an MVP or first release; an MVP has no paying customers | Value proposition, profile, business model, validation report | `product/mvbp.md` | Aulet, Steps 22–24 |
| [`product-creation-orchestrator`](skills/product-creation-orchestrator/SKILL.md) | Intake, stage, skill routing, consistency, conflicts, next action, opportunity brief | A new product idea; "where do I start?", "what next?", "is this worth pursuing?"; returning to an idea | The idea; whatever is already in `product/` | `product/opportunity-brief.md`; `opportunity_status.py` report | Our adaptation, sequencing the five books' methods |

## How the skills work together

The orchestrator (`product-creation-orchestrator`) reads what exists, works out the stage (idea → beachhead → customer and problem evidenced → value and positioning → business model → key hypotheses tested → MVBP) and runs only the skills needed next.

- [Workflow with decision points](docs/workflow.md)
- [Skill dependency map](docs/dependency-map.md)
- [Methodology mapping: each skill's book, framework and our adaptations](docs/methodology-mapping.md)
- [End-to-end example (fictional)](docs/end-to-end-example.md)
- [Quality assurance report](docs/qa-report.md)

## Shared files

All skills read and write plain Markdown or CSV in a `product/` folder (or another folder the team chooses), so later skills never ask again for what earlier ones established. See [docs/artifacts.md](docs/artifacts.md).

## Evidence labels

Every claim in every output is labelled: **[Fact]** (verified, with source and date), **[Research]** (a finding from research, with source and date), **[Estimate]** (with the method), **[Assumption]**, **[Hypothesis]** (testable, with how) or **[Unknown]**. The skills never invent market numbers, interviews or experiment results.

## Credits

- *Disciplined Entrepreneurship: 24 Steps to a Successful Startup* (expanded and updated edition) by Bill Aulet (Wiley, 2024)
- *The Mom Test* by Rob Fitzpatrick (2013)
- *Good Strategy/Bad Strategy* by Richard Rumelt (Crown Business, 2011)
- *Testing Business Ideas* by David J. Bland and Alexander Osterwalder (Wiley, 2019)
- *Obviously Awesome* by April Dunford (Ambient Press, 2019)

The Business Model Canvas and Value Proposition Canvas are by Alexander Osterwalder and Strategyzer. This project is not affiliated with the authors or publishers.
