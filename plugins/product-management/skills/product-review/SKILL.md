---
name: product-review
description: Read-only review of existing product documents (strategy, vision, OKRs and goals, roadmaps, PRDs and specs, user stories, backlogs, research notes, experiment readouts, status decks) and of a team's or company's product practice, to find signs of feature-factory work (output over outcomes, solutions without problems, no customer contact, nothing ever killed) and recommend the few changes that matter most. Use when someone asks to review, audit, assess, critique or give feedback on product docs or on how a product team works, when joining a new team or company, before a planning cycle, or when a team suspects it is busy but not moving results. Never edits the reviewed files unless the user explicitly asks; writes only its own report. Includes a script that scans a folder of documents for warning signs.
---

# Product review

This skill reads and reports; it doesn't change anything it reviews. Its purpose is to tell a team, plainly and with evidence, where its documents and habits are likely to produce output without results, and which few changes would help most.

## Ground rules
- **Read-only.** Don't edit, move, rename or delete the reviewed documents, tickets or files, even to fix an obvious typo. Write findings to a separate report (`product/reviews/YYYY-MM-DD-<subject>.md`, or only in the reply if the user prefers). Make changes only if the user explicitly asks, and then only the ones they approve.
- **Evidence for every finding**: quote the passage or point to the file and line. No finding without evidence.
- **Severity, not volume**: lead with the few findings that most affect results. A list of fifty nitpicks gets ignored.
- **Kind and specific**: describe the document, not the people. Suggest a concrete rewrite or next step for each finding.
- **Tool-agnostic**: work from files, exports or pasted text from any tool.

## Procedure: review documents
1. **Collect** what the user points to: files, a folder, pasted text, exports. If there are many, run the scan first:
   ```bash
   python3 scripts/doc_scan.py path/to/docs            # per-file signals with line numbers
   python3 scripts/doc_scan.py path/to/docs --json
   ```
   The scan reads Markdown and text files and reports heuristic signals: feature-plus-date commitments, launch/ship/build goals, goals without numbers, vanity metrics, solution language far outweighing problem language, no mention of customers or evidence, and missing success measures. It's a pointer to where to look; read the passages before reporting anything.
2. **Identify each document's type** and apply its checklist from [references/doc-checklists.md](references/doc-checklists.md): strategy and vision, goals and OKRs, roadmap, PRD/spec/brief, user stories, backlog, research notes and interview guides, experiment and launch readouts, stakeholder updates.
3. **If a document follows one of the plugin's templates** and the matching skill's script is available, run it as well (`outcomes_lint.py`, `ost.py`, `brief_stories.py`, `roadmap.py check`, `cost_of_delay.py`, `assumptions.py`, `ab_test.py`). Otherwise apply the checklist by reading.
4. **Look across documents** for consistency: do the roadmap items trace to the goals? Do the goals trace to the strategy? Does the backlog match the roadmap? Do briefs cite evidence from research? Breaks in this chain are usually the most important findings.
5. **Write the report** ([template](templates/review-report.md)): a short summary (what's working, the top three issues, the recommended first step), then findings by severity with evidence and suggested fix, then a "what we didn't review" note.

## Procedure: review a team's practice
When asked how a team or company works (not just its documents):
1. **Gather evidence**: documents (as above), the backlog or tracker export, recent release notes, and short conversations with people in different roles if the user can arrange them. Use the questions in [references/practice-health.md](references/practice-health.md#questions-to-ask): where did the last thing you built come from? What was the last idea you dropped? When did you last talk to a customer? What is your goal right now? What are you working on, and why?
2. **Compare with the signs** in [references/practice-health.md](references/practice-health.md): how ideas arrive, how goals are set, how close the team is to customers, whether engineers and designers take part in discovery, whether anything gets killed, release frequency, how decisions are made, whether priorities change constantly.
3. **Name the pattern**, if there is one (for example: a roadmap of stakeholder requests built by order-taking product managers, with success measured by delivery), with the evidence.
4. **Recommend a small start**: one or two changes the team can make in the next few weeks, mapped to the skills that help (e.g. "set one product outcome with `product-outcomes`; interview one customer a week with `customer-interviews`"). Changing everything at once fails; build one habit, then the next.

## Severity
| Level | Meaning | Examples |
|---|---|---|
| **High** | Likely to waste a large amount of effort or miss the goal | No outcome behind the roadmap; features committed with dates before any discovery; no customer contact for months |
| **Medium** | Weakens decisions or slows learning | Goals without baselines; one solution per problem; tests without success criteria |
| **Low** | Clarity and hygiene | Vague acceptance criteria; stale items; missing change log |

## How this connects to the other skills
Each finding points to the skill that helps fix it: strategy gaps → `product-strategy`; goals → `product-outcomes`; no customer contact → `customer-interviews`; solutions without problems → `opportunity-solution-tree`; untested ideas → `assumption-testing`; heavy specs → `product-brief`; backlog chaos → `backlog-prioritization`; feature-date roadmaps → `outcome-roadmap`; nobody checks results → `impact-review`; stakeholders steering by opinion → `discovery-updates`. Recommend them; don't run them on the user's files unless asked.
