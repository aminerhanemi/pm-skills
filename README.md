# pm-skills

Reusable [Claude](https://claude.ai) skills for product teams. The `product-management` plugin helps Claude set outcomes, run discovery, write lean briefs, prioritize, plan roadmaps and review existing product docs; the `product-creation` plugin takes a new product idea from zero to a validated first product. Both work for any product, any company size and any tool. Every shared file is plain Markdown or CSV, so nothing depends on a particular issue tracker, analytics tool or wiki.

The repository is a Claude Code **plugin marketplace**. Each plugin under `plugins/` is a group of related skills.

## Plugins and skills

### `product-management`

| Skill | What it does | Added |
|---|---|---|
| [`product-strategy`](plugins/product-management/skills/product-strategy/SKILL.md) | Writes a product strategy as a decision framework rather than a feature plan: company vision, 1–3 strategic intents, product vision, one focus market at a time, product principles as trade-off rules, product initiatives as problems with business results, portfolio balance. Includes a canvas for brand-new products, a fits/park/doesn't-fit check for requests, and a read-only review. Writes `product/strategy.md`. | since v0.2.0 |
| [`product-outcomes`](plugins/product-management/skills/product-outcomes/SKILL.md) | Sets, rewrites, negotiates, tracks and reviews the outcomes a product team is accountable for: business vs product outcomes vs traction metrics, turning "build X by June" into a measurable behavior change, AARRR and HEART metrics, leading indicators, guardrails, learning vs performance goals, OKRs and commitments. Writes `product/outcomes.md`, includes a linter for it, and reviews existing goals read-only. | since v0.1.0 |
| [`customer-interviews`](plugins/product-management/skills/customer-interviews/SKILL.md) | Plans, recruits for, runs and synthesizes weekly story-based interviews that reveal needs, pain points and desires from real past behavior: research vs interview questions, excavating the story, automated recruiting, team interviewing, one snapshot per interview, problem sizing, and a B2B reference-customer program. Reviews guides and notes read-only. Writes `product/interviews/`. | since v0.3.0 |
| [`opportunity-solution-tree`](plugins/product-management/skills/opportunity-solution-tree/SKILL.md) | Builds and maintains an opportunity solution tree from the outcome down: experience maps drafted individually then merged, opportunities from interview snapshots with one parent each, choosing one leaf target by comparing siblings (size, market, company, customer), and ideation that keeps three solutions to compare. Reviews existing trees read-only. Writes `product/opportunity-tree.md` and `product/experience-map.md`. | since v0.4.0 |
| [`assumption-testing`](plugins/product-management/skills/assumption-testing/SKILL.md) | Finds and tests the riskiest assumptions behind a set of solution ideas: value, usability, feasibility, viability and ethical risks; story maps and pre-mortems; ranking by importance and evidence; small tests that simulate a moment and observe behavior with success criteria set first; a catalog of techniques from prototypes and fake doors to Wizard of Oz, concierge and A/B tests. Reviews experiment plans read-only. Writes `product/assumptions.csv` and `product/tests/`. | since v0.5.0 |
| [`product-brief`](plugins/product-management/skills/product-brief/SKILL.md) | Writes a lean brief instead of a heavy PRD: opportunity assessment (objective, key result, customer problem, target customer), evidence and open risks, a customer letter for large efforts, a story map cut into release slices, and user stories with Given/When/Then acceptance criteria, measurement and rollout. Reviews existing PRDs and stories read-only. Writes `product/briefs/`. | since v0.6.0 |
| [`backlog-prioritization`](plugins/product-management/skills/backlog-prioritization/SKILL.md) | Orders a backlog by outcome and cost of delay instead of opinion: traces items to outcomes, separates discovery, delivery, health, commitments and requests, ranks delivery work by cost of delay ÷ duration (CD3), protects capacity shares, turns stakeholder requests into problems and explains "not now". Reviews existing backlogs read-only. Writes `product/prioritization.md`. | since v0.7.0 |
| [`outcome-roadmap`](plugins/product-management/skills/outcome-roadmap/SKILL.md) | Builds and maintains a roadmap of problems and outcomes (now / next / later) with stages and confidence, dates only for high-integrity commitments, separate views for the team, leadership and sales, and a step-by-step move away from feature-and-date roadmaps. Reviews existing roadmaps read-only. Writes `product/roadmap.md`. | since v0.8.0 |
| [`impact-review`](plugins/product-management/skills/impact-review/SKILL.md) | Plans and runs the measurement of what a release or experiment changed: instrumentation, success criteria, guardrails and a decision rule set before launch, the right comparison (A/B, holdout, staged rollout, cohorts), honest reading of results, and the decision to roll out, iterate, roll back or stop, fed back to outcomes, the tree and the roadmap. Reviews launch reports read-only. Writes `product/impact/`. | since v0.9.0 |
| [`discovery-updates`](plugins/product-management/skills/discovery-updates/SKILL.md) | Brings stakeholders along by showing the reasoning (outcome, opportunities, why this target, options, tests) rather than conclusions: stakeholder maps, one-to-one previews with prototypes, turning opinion fights into tests, and weekly, leadership and company-wide updates and demos. Reviews updates and decks read-only. Writes `product/updates/` and `product/stakeholders.md`. | since v0.10.0 |
| [`product-review`](plugins/product-management/skills/product-review/SKILL.md) | Read-only review of existing product documents (strategy, goals, roadmaps, PRDs, stories, backlogs, research, readouts, updates) and of a team's product practice: evidence for every finding, severity, checklists by document type and across documents, practice-health questions and signs of a feature factory, and a small first step mapped to the other skills. Writes only its own report. | since v0.11.0 |

### `product-creation`

From idea to validated first product, coordinated by `product-creation-orchestrator`. Full catalog with inputs, outputs and sources: [plugins/product-creation/README.md](plugins/product-creation/README.md). Workflow, dependency map, methodology mapping and an end-to-end example are in [plugins/product-creation/docs/](plugins/product-creation/docs/).

Install it the same way as below, with `product-creation@aminerhanemi-pm-skills`.

| Skill | What it does |
|---|---|
| [`market-segmentation`](plugins/product-creation/skills/market-segmentation/SKILL.md) | Lists concrete segments, researches them with real conversations, scores them on Aulet's eight beachhead questions and recommends one beachhead market. Writes `product/market-research.md`. |
| [`market-sizing`](plugins/product-creation/skills/market-sizing/SKILL.md) | Sizes the beachhead TAM bottom-up (end users × annual revenue each), cross-checks top-down and with comparables, sizes follow-on markets and optionally SAM/SOM, with every number labelled and sourced. Script included. |
| [`competitive-alternatives`](plugins/product-creation/skills/competitive-alternatives/SKILL.md) | Lists what customers would really do instead (status quo included), researches each alternative with dated sources, and charts your position on the persona's top two priorities. |
| [`customer-profile`](plugins/product-creation/skills/customer-profile/SKILL.md) | Builds the end-user profile, one persona based on a real person with ranked buying criteria, the decision-making unit and a tracked list of the next 10 real customers; ends with a one-line ICP. |
| [`customer-conversations`](plugins/product-creation/skills/customer-conversations/SKILL.md) | Plans and runs Mom Test conversations: who-where slices, the big 3 questions, questions about the customer's life and past, casual framing, steering away from compliments and fluff, and asking for commitment. Notes go to `product/conversations/`. |
| [`conversation-review`](plugins/product-creation/skills/conversation-review/SKILL.md) | Reviews conversation notes with the team: facts and commitments vs compliments, fluff and ideas, commitment scoring, signs of going through the motions, proposed updates to assumptions and profile, next big 3. Read-only on the notes; script included. |
| [`strategy-kernel`](plugins/product-creation/skills/strategy-kernel/SKILL.md) | Writes or reviews a strategy with Rumelt's kernel (diagnosis of the crux, guiding policy with what it rules out, coherent actions, proximate objectives) and checks for the hallmarks of bad strategy; review mode is read-only. |
| [`advantage-analysis`](plugins/product-creation/skills/advantage-analysis/SKILL.md) | Defines the startup's Core (Aulet) and inventories Rumelt's sources of power and isolating mechanisms, tests whether the advantage is real and sustainable, and plans how to deepen it; names the gaps honestly. |
| [`value-proposition`](plugins/product-creation/skills/value-proposition/SKILL.md) | Maps the persona's full life cycle with the product, sketches a high-level spec, quantifies as-is vs possible on the top priority, and checks coverage and fit with the Value Proposition Canvas; unproven claims go to assumptions. |
| [`positioning`](plugins/product-creation/skills/positioning/SKILL.md) | Positions the product with Dunford's components and process: alternatives, unique attributes, value themes with proof, who cares a lot, market category (head to head, big fish small pond, new game) and trend; pre-launch positioning is marked as a hypothesis. |
| [`customer-acquisition`](plugins/product-creation/skills/customer-acquisition/SKILL.md) | Maps how a beachhead customer goes from awareness to payment (DMU roles, durations, obstacles, cost per step), finds windows of opportunity and triggers, and plans the revenue engine from founder-led sales to scalable channels. |
| [`business-model`](plugins/product-creation/skills/business-model/SKILL.md) | Chooses a business model that fits how customers get value, sets a value-based pricing framework, estimates LTV and CoCA (script), compares them, and lays out a Business Model Canvas whose risky blocks become hypotheses; read-only review mode. |
| [`assumption-mapping`](plugins/product-creation/skills/assumption-mapping/SKILL.md) | Turns the canvases and plans into testable, precise, discrete desirability, feasibility and viability hypotheses, maps them by importance and evidence, and picks the few to test first (script checks wording and draws the map). |
| [`experiment-design`](plugins/product-creation/skills/experiment-design/SKILL.md) | Designs fair experiments for the riskiest hypotheses: a Test Card with audience, behavior metric, success and invalidation criteria set first, the cheapest suitable discovery or validation experiment from a library, and a sequence that builds evidence strength. |
| [`experiment-evaluation`](plugins/product-creation/skills/experiment-evaluation/SKILL.md) | Evaluates experiments against the criteria set beforehand, rates evidence strength, writes Learning Cards, proposes assumption-map updates and decides persevere, pivot or kill; keeps a validation report (script checks the cards). |
| [`mvbp-definition`](plugins/product-creation/skills/mvbp-definition/SKILL.md) | Scopes the minimum viable business product (customers get value, pay, and give feedback), sets adoption and payment metrics with go/no-go thresholds, plans the feedback loop and sketches the product plan beyond the beachhead. |
| [`product-creation-orchestrator`](plugins/product-creation/skills/product-creation-orchestrator/SKILL.md) | Coordinates the skills: reads what exists, asks only for what's missing, determines the stage from evidence, runs only the needed skills in order, checks consistency across files, resolves conflicts and recommends the next action (status script included). |

## How the product-management skills work together

Each skill can be used alone, but they follow the loop product teams work in, and they share files in a `product/` folder, so the output of one becomes the input of the next:

```
strategy → outcomes → interviews ⇄ opportunity tree → assumption testing → brief
              ▲                                                            │
              └── impact-review ◄── roadmap ◄── backlog prioritization ◄───┘
discovery-updates and product-review work across all of them
```

```
product/
  strategy.md             ← product-strategy
  outcomes.md             ← product-outcomes
  interviews/             ← customer-interviews
  experience-map.md       ← opportunity-solution-tree
  opportunity-tree.md     ← opportunity-solution-tree
  assumptions.csv, tests/ ← assumption-testing
  briefs/                 ← product-brief
  prioritization.md       ← backlog-prioritization
  roadmap.md              ← outcome-roadmap
  impact/                 ← impact-review
  updates/, stakeholders.md ← discovery-updates
  reviews/                ← product-review (its own reports only)
```

The folder can live in a code repository, a docs repository or a synced drive. If your team keeps docs somewhere else, tell Claude once and it will use that folder. If your goals or backlog live in a tool, paste or export them and the skills work from that.

**Review modes are read-only.** When a skill reviews existing work (goals, roadmaps, briefs, backlogs), it reports findings and proposed rewrites and doesn't change your files unless you ask.

Skills that include a small Python script (standard library only, Python 3.8+) let you run the same checks yourself or in CI:

| Script | Does |
|---|---|
| `product-outcomes/scripts/outcomes_lint.py` | Checks an outcomes file: period, metric definitions, baselines, targets, learning goals with a review date, guardrails, output verbs, too many goals, dated commitments. `--json` for tools; exit code 1 on errors |
| `customer-interviews/scripts/snapshots.py` | Tallies tagged opportunities across interview snapshots by segment and date, flags untagged opportunities and solutions written as needs, and lists weeks without interviews. `--since`, `--segment`, `--json` |
| `opportunity-solution-tree/scripts/ost.py` | Checks an opportunity tree written as an indented list (one outcome root, solutions under opportunities, tests under solutions, one leaf target, about three solutions, no duplicates, vertical chains, disguised solutions or feelings) and draws it as a Mermaid flowchart |
| `assumption-testing/scripts/assumptions.py` | `map`: ranks assumptions per idea by importance and evidence, highlights shared ones, quadrant view, phrasing and coverage checks. `tests`: checks test plans for success criteria with numbers, participants, verdicts and decisions |
| `product-brief/scripts/brief_stories.py` | Checks a brief's four assessment answers and its stories (who, benefit, acceptance criteria, vague words, size, a first slice) and exports the stories to a tool-neutral CSV with `--csv` |
| `backlog-prioritization/scripts/cost_of_delay.py` | Ranks a backlog CSV (from any tracker) by CD3 in money or value × urgency, computes start-by dates for fixed-date items, checks capacity shares and the cut-off, and flags unlinked items, unconverted requests, oversized items and mixed scales |
| `outcome-roadmap/scripts/roadmap.py` | `check`: outcomes, stages, confidence, dates only on commitments, commitments made while still exploring, too much in Now. `view --audience team|leadership|sales`: produces each audience's version |
| `impact-review/scripts/ab_test.py` | `size`: people per group for a given baseline and minimum change. `compare`: rates, difference with interval, p-value, sample-ratio check. `csv`: primary and guardrail metrics together, with allowed worsening and planned-sample checks |
| `discovery-updates/scripts/update_draft.py` | Drafts a weekly, leadership or company update from what changed in the shared product folder since a date: outcome and latest check-in, target and solutions, interviews, tests, impact decisions, roadmap and brief decisions, commitments |
| `product-review/scripts/doc_scan.py` | Scans a folder of Markdown or text documents for warning signs (features with dates, deliverables as goals, goals without numbers, vanity metrics, solution-heavy specs, no customers, evidence or success measure) with line numbers; read-only |

## Install

### Option 1: Claude Code plugin (recommended for teams)

In a terminal:

```bash
claude plugin marketplace add aminerhanemi/pm-skills
claude plugin install product-management@aminerhanemi-pm-skills
```

Or inside a Claude Code session:

```
/plugin marketplace add aminerhanemi/pm-skills
/plugin install product-management@aminerhanemi-pm-skills
```

Check it loaded:

```bash
claude plugin list
claude plugin details product-management
```

If you have no GitHub SSH key, set `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` in your environment first, so Claude Code clones over HTTPS.

Get updates later (each release bumps the plugin `version`):

```bash
claude plugin update product-management@aminerhanemi-pm-skills
```

or, inside a session, `/plugin marketplace update aminerhanemi-pm-skills`. You can also turn on auto-update for the marketplace under **Marketplaces** in `/plugin`.

**Share it with everyone working on a project.** Run this once in the project's folder and commit the `.claude/settings.json` it writes:

```bash
claude plugin marketplace add aminerhanemi/pm-skills --scope project
```

Teammates who trust the folder then get the marketplace registered automatically and can install the plugin from it.

### Option 2: Copy a single skill into Claude Code

Without the plugin system, copy a skill folder into one of these:

- `~/.claude/skills/` (just you, in every project)
- `<project>/.claude/skills/` (everyone working on that project; commit it)

```bash
git clone https://github.com/aminerhanemi/pm-skills.git
cp -r pm-skills/plugins/product-management/skills/product-outcomes ~/.claude/skills/
```

### Option 3: Claude app (web, desktop)

1. Zip the skill folder, so that the zip holds the `product-outcomes/` folder with `SKILL.md` inside:
   ```bash
   cd pm-skills/plugins/product-management/skills
   zip -r product-outcomes.zip product-outcomes
   ```
2. In Claude, open the skills settings and upload the zip. Skills must be enabled for your account or organization.

## Using the skills

Skills load automatically when your request matches their description; you don't need to name them. In Claude Code, plugin skills can also be called directly, for example `/product-management:product-outcomes`.

Example prompts:

- *"Leadership wants us to 'launch team workspaces by June'. Help us turn that into an outcome we can be measured on, and write `product/outcomes.md`."*
- *"Here's our activation funnel data. Which product outcome should our team own next quarter, and what guardrails do we need?"*
- *"Prepare my goal-setting conversation with our VP: what we know, a realistic target range, and what a bigger target would need."*
- *"Review these OKRs (pasted below). Don't change anything, just tell me what's wrong and how you'd rewrite each one."*
- *"It's week 6: add this week's numbers to the check-ins and tell me if we're still on track."*
- *"Here are the notes from yesterday's customer call. Write the interview snapshot and tell me what patterns we're seeing across all snapshots."*
- *"Build our opportunity solution tree from the snapshots in `product/interviews/` and help us pick a target opportunity."*
- *"We have three ideas for this opportunity. List the assumptions behind each and design the smallest tests for the riskiest ones."*
- *"Write a brief for the reminders solution, with a first slice and user stories, and export the stories to CSV."*
- *"Here's our backlog export. Rank it by cost of delay and tell me what doesn't trace to our outcome."*
- *"Turn our roadmap into a now/next/later outcome roadmap and give me the version I can share with sales."*
- *"We launch next week. Plan the impact review: what to measure, how big the sample must be, and the decision rule."*
- *"Draft this month's leadership update from the product folder."*
- *"Review our PRDs and roadmap in `docs/` and tell me the three biggest problems. Don't change anything."*

With `product-creation`:

- *"I have an idea for software that cuts food waste in restaurants. Where do I start?"* (orchestrator)
- *"Help me pick a beachhead market and size it bottom-up. Don't invent numbers; mark what we don't know."*
- *"Write Mom Test questions for ops directors, then review these notes from my first three conversations."*
- *"Draft our positioning and business model, map the riskiest assumptions and design the first three experiments."*

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## Repository layout

```
.claude-plugin/marketplace.json           marketplace catalog
plugins/
  product-management/
    .claude-plugin/plugin.json            plugin manifest
    skills/
      product-outcomes/
        SKILL.md                          instructions Claude follows
        references/                       loaded only when needed
        templates/                        output templates
        scripts/                          standard-library Python helpers
  product-creation/
    .claude-plugin/plugin.json
    README.md                             skill catalog
    docs/                                 workflow, dependency map, methodology mapping, example, QA
    skills/<17 skills>/                   SKILL.md, references/, templates/, examples/, scripts/
```

## Contributing

1. Add or change a skill under `plugins/<plugin>/skills/<skill-name>/`. Keep `SKILL.md` procedural and short; move detail to `references/`.
2. Keep skills tool-agnostic: no assumptions about a particular tracker, analytics product or document tool. Examples should cover different kinds of products (B2B, consumer, internal tools).
3. Scripts use the Python standard library only. Test them on sample data before committing.
4. Bump `version` in the plugin's `plugin.json` and add a CHANGELOG entry so installed copies pick up the change.
5. If you have Claude Code, validate before pushing:
   ```bash
   claude plugin validate .
   ```

## Credits

The `product-management` skills are inspired by the ideas in three books:

- *Escaping the Build Trap: How Effective Product Management Creates Real Value* by Melissa Perri (O'Reilly, 2018)
- *INSPIRED: How to Create Tech Products Customers Love*, 2nd edition, by Marty Cagan (Wiley, 2018)
- *Continuous Discovery Habits: Discover Products that Create Customer Value and Business Value* by Teresa Torres (Product Talk, 2021)

The `product-creation` skills are inspired by five more:

- *Disciplined Entrepreneurship: 24 Steps to a Successful Startup* (expanded and updated edition) by Bill Aulet (Wiley, 2024)
- *The Mom Test* by Rob Fitzpatrick (2013)
- *Good Strategy/Bad Strategy* by Richard Rumelt (Crown Business, 2011)
- *Testing Business Ideas* by David J. Bland and Alexander Osterwalder (Wiley, 2019)
- *Obviously Awesome* by April Dunford (Ambient Press, 2019)

The Business Model Canvas and Value Proposition Canvas are by Alexander Osterwalder and Strategyzer. The metric frameworks mentioned in the skills come from their original authors: AARRR ("pirate metrics") from Dave McClure, and HEART from Kerry Rodden and colleagues at Google.

The skills are written independently in our own words, with our own examples, and contain no text from the books; read the books for the full reasoning and stories. This project is not affiliated with any of the authors or publishers.

## License

[MIT](LICENSE)
