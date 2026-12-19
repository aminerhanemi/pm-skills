# Changelog

## product-creation 0.17.1 (2026-12-19)

Documentation for the plugin:
- `docs/workflow.md`: the product creation workflow with decision points (Mermaid).
- `docs/dependency-map.md`: skill dependency diagram and what each skill consumes and produces.
- `docs/artifacts.md`: the shared `product/` files and evidence labels.
- `docs/methodology-mapping.md`: each skill mapped to its book, original framework and our adaptation, plus where frameworks differ (including overlaps with `product-management`).
- `docs/end-to-end-example.md`: a fictional idea taken from intake to a final recommendation, with every number labelled hypothetical.
- `docs/qa-report.md`: checks run, review against the brief, known limitations.
- Plugin and root READMEs link the docs, add example prompts and credit all eight books.

## product-creation 0.17.0 (2026-12-19)

New skill `product-creation-orchestrator` (our own adaptation): reads existing files first and asks only for missing information, a seven-stage model with exit evidence, a routing table from goals to skills (and which to skip), prerequisite checks, artifact contracts, cross-artifact consistency checks, conflict rules (stronger and newer evidence wins; values decisions go to the user), and the opportunity brief with a next most valuable action. `scripts/opportunity_status.py` infers the stage from the product folder, counts evidence labels per artifact and flags inconsistencies (refuted hypotheses still relied on, MVBP before validation, positioning without alternatives, later artifacts before earlier evidence).

## product-creation 0.16.0 (2026-12-19)

New skill `mvbp-definition` (Aulet Steps 22–24): a readiness check against the validation report, an MVBP scoped by Aulet's three conditions (value, payment, feedback loop) with a scope test, MVBP vs MVP explained, delivery form and terms, adoption and payment metrics with thresholds set before launch (Aulet's "dogs eat the dog food" proof), the feedback loop, and a product plan into follow-on markets.

## product-creation 0.15.0 (2026-12-19)

New skill `experiment-evaluation` (Bland and Osterwalder, *Testing Business Ideas*, Learn and Decide): checking that experiments ran as designed, verdicts against the pre-set criteria (supported, refuted, unclear), evidence strength on the book's four dimensions, the Learning Card, combining evidence per hypothesis, persevere/pivot/kill decisions, a validation report, and a read-only audit of past experiments. `scripts/experiments.py` checks Test and Learning Cards (missing criteria, audience or invalidation, verdict on weak evidence, criteria possibly written after the run) and summarises status.

## product-creation 0.14.0 (2026-12-19)

New skill `experiment-design` (Bland and Osterwalder, *Testing Business Ideas*; Aulet Step 21): one hypothesis per experiment, the Test Card (hypothesis, test, metric, criteria) extended with audience and "we're wrong if" lines, discovery vs validation experiments, evidence strength, a selection guide, a library of experiments with our own rough cost/time/evidence ratings (labelled as approximations), sequences from cheap to strong, and ethics of fake doors and pre-sales; template and fictional example.

## product-creation 0.13.0 (2026-12-19)

New skill `assumption-mapping` (Bland and Osterwalder, *Testing Business Ideas*; Aulet Step 20): collecting beliefs from every artifact, desirability/feasibility/viability types tied to canvas areas, "We believe that..." hypotheses that are testable, precise and discrete, team scoring of importance and evidence, the Assumptions Map, and the ordered list handed to experiment design; explains how it differs from `assumption-testing` in the other plugin. `scripts/assumption_map.py` checks wording, discreteness, precision, scores, statuses and type coverage, and prints the quadrants and the next hypotheses to test.

## product-creation 0.12.0 (2026-12-19)

New skill `business-model` (Aulet Steps 15–17 and 19; Business Model Canvas): business model options and fit, a value-based pricing framework with early-adopter terms, LTV as the present value of a customer's gross profit over about five years, CoCA by horizon, the LTV:CoCA comparison (with the 3:1 rule of thumb Aulet relays from David Skok), the nine-block canvas with evidence labels, and desirability/feasibility/viability hypotheses handed to assumption mapping; read-only review mode. `scripts/unit_economics.py` computes LTV, CoCA, ratio and payback for low and high cases and flags unrealistic or unlabelled inputs.

## product-creation 0.11.0 (2026-12-19)

New skill `customer-acquisition` (Aulet Steps 13, 13A, 18): a map of how a customer is acquired, with DMU roles, durations, obstacles and effort per step, the sales cycle range handed to CoCA, windows of opportunity and triggers (including habits), and a short/medium/long-term revenue engine tied to lifetime value.

## product-creation 0.10.0 (2026-12-19)

New skill `positioning` (Dunford, *Obviously Awesome*): positioning as context, the five components plus trends, her ten-step process in sequence, the three market frame styles (head to head, big fish in a small pond, create a new game), a positioning canvas and statement, claims needing proof handed to experiments, and a pre-launch adaptation that marks positioning as a hypothesis; fictional example.

## product-creation 0.9.0 (2026-12-19)

New skill `value-proposition` (Aulet Steps 6–8; Value Proposition Canvas): full life cycle use case, a high-level product specification tested with customers, the as-is vs possible state quantified on the persona's top priority, the canvas (jobs, pains, gains; products and services, pain relievers, gain creators), problem-solution, product-market and business-model fit, and unproven claims handed to assumption mapping; explains how the two methods differ.

## product-creation 0.8.0 (2026-12-19)

New skill `advantage-analysis` (Rumelt's sources of power and isolating mechanisms; Aulet Step 10, the Core): candidate Cores and one chosen Core, an evidence-labelled inventory of leverage, chain-link limits, design, focus, dynamics and incumbent inertia, a sustainability test, Rumelt's four routes to grow an advantage, and explicit gaps; explains how Aulet's and Rumelt's views differ.

## product-creation 0.7.0 (2026-12-19)

New skill `strategy-kernel` (Rumelt, *Good Strategy/Bad Strategy*): diagnosis of the crux, a guiding policy that states what it rules out, coherent actions, proximate objectives, the strategy written as a testable hypothesis, the four hallmarks of bad strategy as a self-check, and a read-only review procedure for existing strategy documents; template and fictional example.

## product-creation 0.6.0 (2026-12-19)

New skill `conversation-review` (Fitzpatrick, *The Mom Test*): team review of notes, classifying statements (fact, commitment, compliment, fluff, idea, emotion), scoring commitment and advancement, the signs of going through the motions, updating beliefs only from facts and commitments, and choosing the next big 3; read-only on the original notes. `scripts/conversation_log.py` summarises tagged notes (Fitzpatrick's symbols also accepted), lists pains, workarounds and money mentions, and flags meetings without facts, commitment or next step, compliment-heavy notes and hypothetical statements tagged as facts.

## product-creation 0.5.0 (2026-12-19)

New skill `customer-conversations` (Fitzpatrick, *The Mom Test*): the three rules, the big 3 questions, look before you zoom, casual conversations, steering away from compliments, fluff, feature requests and emotions toward facts, commitment and advancement (time, reputation, money), customer slicing into who-where pairs, finding conversations and the Vision / Framing / Weakness / Pedestal / Ask framing; a table of bad questions rewritten, plan and notes templates with signal tags, and a fictional example. Explains how it differs from `customer-interviews` in the other plugin.

## product-creation 0.4.0 (2026-12-19)

New skill `customer-profile` (Aulet Steps 3, 5, 9, 12): end-user profile, a persona based on one real interviewed person with purchasing criteria in priority order, a consistency check, the decision-making unit (champion, economic buyer, influencers, veto power, purchasing), a next-10-customers tracker, and a one-line ICP reused by later skills.

## product-creation 0.3.0 (2026-12-19)

New skill `competitive-alternatives` (Dunford Step 4, Aulet Step 11): alternatives as customers see them (do nothing, manual work, people, stretched tools, direct and adjacent competitors), dated and sourced research, a two-axis position chart on the persona's top priorities, and implications; explains how the two authors' tools differ.

## product-creation 0.2.0 (2026-12-19)

New skill `market-sizing` (Aulet Steps 4 and 14): bottom-up beachhead TAM from counted end users × annual revenue per end user, top-down and comparable cross-checks, follow-on markets, optional SAM/SOM kept separate as a non-Aulet adaptation, strict evidence labels. `scripts/market_size.py` computes TAM/SAM/SOM ranges, compares top-down and bottom-up, and flags unlabelled, unsourced or very wide inputs.

## product-creation 0.1.0 (2026-12-19)

New plugin `product-creation` (zero-to-one product creation, five new source books) with its first skill, `market-segmentation` (Aulet, *Disciplined Entrepreneurship* Steps 0, 1, 1A, 2): segment brainstorm and definition test, segmentation matrix, primary market research, scoring on the eight beachhead questions, one beachhead with runners-up and open questions; template and fictional example. Marketplace lists the new plugin; plugin README with the skill catalog, shared files and evidence labels. (Also rewords one sentence in `product-management`'s `product-strategy`.)

## product-management 0.11.0 (2026-12-18)

New skill `product-review` (from *Escaping the Build Trap* ch. 1–9 and the appendix, *INSPIRED* ch. 6 and 64–67, *Continuous Discovery Habits* ch. 14), completing the planned set:

- Strictly read-only review of product documents and of a team's practice, with evidence for every finding, severity levels and a separate report.
- Checklists by document type (strategy, goals and OKRs, roadmaps, PRDs and briefs, user stories, backlogs, research notes, experiment readouts, stakeholder updates) and across documents (strategy → goals → roadmap → backlog → briefs → results).
- Practice health: questions to ask people in different roles, signs of a feature factory, unhelpful product manager patterns, why innovation fades and teams slow down, and how to turn findings into a small first step mapped to the other skills.
- `templates/review-report.md`.
- `scripts/doc_scan.py`: scans a folder of Markdown or text documents for heuristic warning signs (feature-plus-date items, deliverables as goals, goals without numbers, vanity metrics, solution-heavy specs, no customers, no evidence, no success measure), with line numbers; never modifies files.

Also: the README now lists all eleven skills; plugin description updated.

## product-management 0.10.0 (2026-12-18)

New skill `discovery-updates` (from *Continuous Discovery Habits* ch. 13, *INSPIRED* ch. 31, 56, 61 and 62, *Escaping the Build Trap* ch. 20):

- Showing the work instead of the conclusion: walking stakeholders through outcome, opportunity space, choice, target, solutions, assumptions and decision, asking for input at each step.
- Stakeholder mapping; previewing solutions one to one with realistic prototypes rather than group sign-offs with slides; turning opinion conflicts into small tests; handling stakeholders who want a specific solution and functions that resist a new direction.
- Update formats by audience: weekly, leadership, company-wide learning share, demos, closing the loop with requesters; writing tips and a read-only review checklist.
- Templates: stakeholder map, update, walkthrough agenda.
- `scripts/update_draft.py`: drafts a weekly, leadership or company update from recent changes in the shared product folder (outcome and latest check-in, target and solutions, interviews, tests, impact decisions, roadmap and brief decisions, commitments).

## product-management 0.9.0 (2026-12-18)

New skill `impact-review` (from *Continuous Discovery Habits* ch. 11, *Escaping the Build Trap* ch. 19, *INSPIRED* ch. 54):

- Done means the outcome was checked: plan before launch (outcome, leading indicators, guardrails, comparison method, sample size, success criteria, decision rule), read out after.
- Instrumenting only what the decision needs; counting people vs actions; verifying tracking.
- Ways to compare: A/B test, discovery split on a small share, holdout, staged rollout, cohorts, before/after, plus qualitative follow-up; what to do without enough traffic.
- Reading results honestly: intervals, p-values, peeking, many metrics, segment fishing, novelty, feature usage as success, sample-ratio mismatch, leading indicator vs outcome; blameless learning.
- Decisions (roll out, iterate, roll back, stop) fed back to outcomes, the opportunity tree and the roadmap; read-only review of launch reports.
- Templates: impact review, results CSV.
- `scripts/ab_test.py`: `size` (sample per group, unequal splits), `compare` (rates, interval, p-value, sample-ratio check, planned sample), `csv` (primary and guardrail metrics with allowed worsening).

## product-management 0.8.0 (2026-12-18)

New skill `outcome-roadmap` (from *INSPIRED* ch. 22–23, 30 and 60, *Escaping the Build Trap* ch. 20):

- Why feature-and-date roadmaps fail, and what any alternative must still answer (most valuable work first, dependable dates where truly needed).
- Now / next / later by problem and outcome, with strategy link, hypothesis, stage (exploring, early access, limited rollout, available to all) and confidence with a reason.
- High-integrity commitments: separate the request from the commitment, time-boxed discovery first, the team commits, tracked, few.
- Audience views for the team, leadership and sales or customers, and an agreement with sales on which stages they can sell.
- Moving step by step away from a feature roadmap, with answers to common objections; a quarterly and monthly review rhythm.
- Read-only roadmap review.
- `templates/roadmap.md`.
- `scripts/roadmap.py`: `check` (outcomes, stages, confidence reasons, dates only on commitments, commitments made while exploring, too much in Now) and `view --audience team|leadership|sales`.

## product-management 0.7.0 (2026-12-18)

New skill `backlog-prioritization` (from *Escaping the Build Trap* ch. 13 and 19, *Continuous Discovery Habits* ch. 7, *INSPIRED* ch. 22–23):

- Prioritize the problem first (the target opportunity), then the work; trace every item to an outcome, opportunity, commitment or health need.
- Five kinds of work (discovery, delivery, health, commitment, request), each prioritized its own way, with protected capacity shares.
- Cost of delay: four kinds of value, urgency profiles (standard, urgent, fixed date, intangible), a qualitative value × urgency fallback, and CD3 ranking.
- Scoping a release by cost of delay; "done" means the outcome was checked.
- Turning requests from sales, customers, executives and competitors into problems; saying no well; a request log.
- Read-only backlog review.
- Templates: backlog CSV, prioritization record.
- `scripts/cost_of_delay.py`: ranks by CD3, computes start-by dates for fixed-date items with a buffer, checks capacity shares and the cut-off, and flags unlinked items, unconverted requests, oversized items and mixed estimate scales.

## product-management 0.6.0 (2026-12-18)

New skill `product-brief` (from *INSPIRED* ch. 6, 35, 36 and 38, *Escaping the Build Trap* ch. 19):

- A lean brief instead of a heavy PRD: opportunity assessment (objective, key result, customer problem, target customer), evidence and open risks, a short solution overview pointing to the prototype.
- Customer letter (or press-release variant) for larger efforts.
- Story maps with release slices: the smallest end-to-end first slice, ways to make stories smaller, re-slicing after each release.
- User stories with concrete Given/When/Then acceptance criteria, cross-cutting quality needs, measurement stories that ship with slice 1.
- Out of scope, launch and rollout, a decisions log, and "done" meaning the outcome was checked.
- Using the brief where a PRD is mandatory; read-only review of existing PRDs, specs and stories.
- `templates/brief.md`.
- `scripts/brief_stories.py`: checks the four assessment answers and each story (who, benefit, criteria, vague words, size, slice 1) and exports stories to a tool-neutral CSV.

## product-management 0.5.0 (2026-12-18)

New skill `assumption-testing` (from *Continuous Discovery Habits* ch. 9–10, *INSPIRED* ch. 33–34 and 42–56, *Escaping the Build Trap* ch. 18):

- Testing assumptions instead of whole ideas, across a set of ideas, to avoid falling for the first one.
- Five kinds of risk: value, usability, feasibility, viability, ethical, with prompts for each.
- Surfacing assumptions: story-mapping each idea, walking each step, pre-mortems, walking up the tree; phrasing as must-be-true.
- Choosing what to test by importance and evidence; leap-of-faith and shared assumptions first.
- Test design: simulate a moment and observe behavior, success criteria before results, small first then larger; value tests that ask people to pay with money, reputation, time or effort; usability tests; feasibility spikes; viability reviews with each business function; ethics of testing.
- Catalog of techniques (prototypes of several fidelities, Wizard of Oz, concierge, fake doors, landing pages, letters of intent, beta, A/B, hack days) matched to the assumption being tested.
- When not to test much, regulated products, internal tools, B2B with few customers; read-only review of experiment plans.
- Templates: assumptions CSV, test plan, story map.
- `scripts/assumptions.py`: `map` ranks assumptions per idea, highlights shared ones, draws the quadrants and checks phrasing and coverage; `tests` checks plans for criteria, numbers, verdicts and decisions.

## product-management 0.4.0 (2026-12-18)

New skill `opportunity-solution-tree` (from *Continuous Discovery Habits* ch. 2, 4, 6–8 and 12):

- Experience maps: scoping from the outcome, drafting individually, merging into the moments that become the tree's top-level branches.
- Mapping opportunities from interview snapshots: three filters, one parent per opportunity, structuring branches, and the anti-patterns (company perspective, vertical chains, two parents, vague themes, solutions in disguise, feelings).
- Choosing one leaf target opportunity by comparing siblings level by level through size, market, company and customer lenses, without a scoring formula, as a reversible decision.
- Ideation: individually over several sessions, 15–20 ideas, narrowing to three by group voting, keeping three solutions to compare.
- A plain-text tree format (`Outcome:`, `O:`, `S:`, `T:` with tags, interview counts and a `{target}` marker), kept current weekly; read-only review.
- Templates: opportunity tree, experience map.
- `scripts/ost.py`: checks the tree's structural rules and common anti-patterns, and draws it as a Mermaid flowchart (`--mermaid`, `--json`).

## product-management 0.3.0 (2026-12-18)

New skill `customer-interviews` (from *Continuous Discovery Habits* ch. 5, *INSPIRED* ch. 39 and 41, *Escaping the Build Trap* ch. 17):

- Story-based interviewing: research questions vs interview questions, choosing the scope of the story, prompts for excavating it, turning generalizations and feature requests back into real behavior and needs.
- Weekly cadence with automated recruiting: in-product prompts, triggers for customer-facing colleagues, panels for hard-to-reach customers, landing pages for new products; screening, scripts, incentives, privacy.
- Interviewing as a team, and one snapshot per interview with opportunities tagged consistently.
- Validating and sizing a problem by combining interviews with surveys, product data and support or sales signals.
- Reference-customer program for B2B and large efforts, with variations for platforms, internal tools and consumer products.
- Read-only review of interview guides and notes.
- Templates: snapshot, interview guide, recruiting plan.
- `scripts/snapshots.py`: tallies opportunity tags across snapshots by segment and date, flags untagged opportunities, solutions written as needs and weeks without interviews.

## product-management 0.2.0 (2026-12-18)

New skill `product-strategy` (from *Escaping the Build Trap* ch. 10–14, *INSPIRED* ch. 24–27 and 37):

- Strategy as a decision framework: company vision, strategic intents, product vision, product strategy (one target market at a time), product principles, product initiatives, portfolio balance.
- Diagnosing the knowledge, alignment and effects gaps before writing anything.
- Choosing the next target market by size, go-to-market fit, time to market, fit with intents and evidence.
- Product principles written as trade-off rules, tested against past decisions.
- Product initiatives as problem statements with a business result, handed to `product-outcomes`.
- Canvas for brand-new products, with the value risk tackled first.
- Applying the strategy to a request (fits / park / doesn't fit) and a read-only review checklist.
- `templates/strategy.md`, the shared `product/strategy.md` file with a change log.

## product-management 0.1.0 (2026-12-18)

New plugin and first skill, `product-outcomes` (from *Escaping the Build Trap* ch. 15–16, *INSPIRED* ch. 28–30 and *Continuous Discovery Habits* ch. 3):

- Business outcomes, product outcomes, traction metrics and outputs, with five tests to tell them apart and a table of common rewrites.
- Procedure to set outcomes: from strategy to business outcome, candidate product outcomes, metric definitions, one primary focus, guardrails, learning vs performance goals, baselines, targets.
- Turning a feature request or "build X by date" into an outcome, and keeping real deadlines as labelled commitments.
- Preparing the goal-setting conversation with leadership.
- Weekly check-ins, end-of-period scoring and decisions.
- Read-only review of existing goals and OKRs, with a checklist.
- References: outcome types, AARRR and HEART metrics, metric definitions, sizing targets, OKRs, scoring, commitments, the chain from vision to experiments, OKRs at scale.
- `templates/outcomes.md`, the shared `product/outcomes.md` file.
- `scripts/outcomes_lint.py`: lints an outcomes file (human-readable or `--json`, exit 1 on errors).
