# Orchestration reference

## Intake
Ask only what the files don't already answer, a few questions at a time:
1. What's the idea, in one or two sentences? Where did it come from (an idea, a technology, a passion, a problem you lived)?
2. Who do you imagine using it first? Who would pay?
3. What evidence do you have? (conversations, users, pilots, revenue, data)
4. What does the team bring (skills, network, assets), and what are the constraints (time, money, location, values)?
5. What do you want from this session? (decide whether to pursue, prepare conversations, size the market, prepare for investors, plan experiments, define a first product)

## Stages
| Stage | Exit evidence (in the files) | Typical skills |
|---|---|---|
| 0 Idea | Idea and team captured in the opportunity brief | intake |
| 1 Beachhead chosen | `market-research.md` with scored segments and one beachhead; sizing range | market-segmentation, market-sizing, customer-conversations |
| 2 Customer and problem evidenced | `customer-profile.md` with a real persona; conversation reviews with facts and commitments; competitive alternatives | customer-profile, customer-conversations, conversation-review, competitive-alternatives |
| 3 Value and positioning defined | `value-proposition.md` with quantified value; `positioning.md` (hypothesis); `strategy-kernel.md`; `advantage.md` | value-proposition, positioning, strategy-kernel, advantage-analysis |
| 4 Business model shaped | `acquisition.md`, `business-model.md` with LTV/CoCA ranges | customer-acquisition, business-model |
| 5 Key hypotheses tested | `assumption-map` with the top hypotheses tested; `validation-report.md` with verdicts and a decision | assumption-mapping, experiment-design, experiment-evaluation |
| 6 MVBP defined | `mvbp.md` with scope, price, metrics and thresholds | mvbp-definition |
Stages overlap in practice (conversations run throughout; assumption mapping can start at stage 1). The stage is the highest one whose exit evidence, and that of every earlier stage, is in place.

## Routing
| Goal or situation | Run | Usually skip |
|---|---|---|
| "Where do I start?" with only an idea | market-segmentation → customer-conversations | business-model, mvbp |
| Prepare customer conversations | customer-conversations (+ market-segmentation if no slice) | sizing, positioning |
| Just had conversations | conversation-review → update profile / assumptions | experiment-design until reviewed |
| "How big is the market?" | market-sizing (needs a beachhead) | positioning |
| "Who are our competitors?" | competitive-alternatives | — |
| Need a strategy / focus | strategy-kernel (+ advantage-analysis) | — |
| Messaging confusing | positioning (needs alternatives) | — |
| Pricing, unit economics | business-model (needs value, acquisition) | — |
| "Is this idea worth pursuing?" | status → assumption-mapping → experiment-design | building anything |
| Experiment finished | experiment-evaluation → assumption-mapping update | — |
| "What should we build first?" | mvbp-definition (only if stage 5 evidence exists; otherwise experiments) | — |
| Investor preparation | status; fill gaps in sizing, business-model, validation-report; never invent numbers | — |

## Artifact contracts
| Artifact | Written by | Read by |
|---|---|---|
| product/opportunity-brief.md | orchestrator | all |
| product/market-research.md | market-segmentation, market-sizing | customer-profile, competitive-alternatives, business-model, mvbp-definition |
| product/customer-profile.md | customer-profile | value-proposition, positioning, customer-acquisition, business-model, customer-conversations |
| product/conversations/ (plan, notes, reviews) | customer-conversations, conversation-review | customer-profile, value-proposition, competitive-alternatives, assumption-mapping, positioning |
| product/competitive-alternatives.md | competitive-alternatives | positioning, value-proposition, advantage-analysis, strategy-kernel, business-model |
| product/strategy-kernel.md | strategy-kernel | positioning, business-model, assumption-mapping, mvbp-definition |
| product/advantage.md | advantage-analysis | strategy-kernel, positioning, business-model |
| product/value-proposition.md | value-proposition | positioning, business-model, assumption-mapping, mvbp-definition |
| product/positioning.md | positioning | customer-acquisition, experiment-design, mvbp-definition |
| product/acquisition.md | customer-acquisition | business-model, assumption-mapping, mvbp-definition |
| product/business-model.md | business-model | assumption-mapping, mvbp-definition, strategy-kernel |
| product/assumption-map.csv / .md | assumption-mapping (updated after evaluation) | experiment-design, experiment-evaluation, orchestrator |
| product/experiments/ (test and learning cards) | experiment-design, experiment-evaluation | experiment-evaluation, orchestrator |
| product/validation-report.md | experiment-evaluation | mvbp-definition, orchestrator |
| product/mvbp.md | mvbp-definition | orchestrator |

## Consistency checks
- One beachhead, described the same way in market research, profile, sizing, positioning and MVBP.
- The persona's top purchasing criterion is the one quantified in the value proposition and used as an axis in the competitive chart.
- Price sits between the alternatives' cost and the quantified value.
- The sales cycle and effort in acquisition match the CoCA in the business model.
- Positioning's competitive alternatives equal those in `competitive-alternatives.md`.
- The guiding policy in the strategy kernel matches the beachhead and the Core.
- Every [Assumption] that matters appears on the assumption map.
- No artifact treats a refuted hypothesis as true.

## Conflicts
| Conflict | Rule |
|---|---|
| Two sources disagree on a fact | Prefer the stronger evidence (behavior > statements; real > lab; large commitments > small); if equal, the newer; record both |
| A skill's recommendation contradicts another's (e.g. biggest TAM vs best beachhead score) | Follow the method's own priority (Aulet: winnability over size); explain the trade-off |
| Evidence contradicts the founders' preference | Report the evidence; the user decides; record the decision and its risk |
| Values or risk appetite (e.g. the team's values criterion) | Present options; never decide for the user |
