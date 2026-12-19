# Quality assurance report

Date: 2026-12-19  |  Scope: all 17 skills of `product-creation` 0.17.x and this docs folder.

## Automated checks (run before every commit)
| Check | Result |
|---|---|
| Agent Skills spec: `name` format and length, matches folder, `description` 1–1024 characters, SKILL.md under 500 lines, relative links resolve | Pass for all 17 (descriptions 606–821 characters; SKILL.md 58–69 lines) |
| House format: every SKILL.md has Objectives, Inputs, Steps, Decision framework, Outputs, Quality criteria, Common mistakes, Dependencies, References | Pass |
| `claude plugin validate .` (marketplace) and on the plugin | Pass |
| Copy check: no run of 7+ words shared with any of the eight source books (the five used here and the three used by `product-management`) | Pass (step titles and lists that matched were reworded) |
| Cross-references: every skill named in a skill or doc exists; every `product/` artifact named is in the artifact list | Pass |
| Scripts: run on sample data, including malformed input, before commit | Pass: `market_size.py`, `conversation_log.py`, `unit_economics.py` (hand-checked LTV), `assumption_map.py`, `experiments.py`, `opportunity_status.py` |
| Read-only scripts leave files unchanged | Pass (checksums before and after for `conversation_log.py`) |

## Review against the brief
| Criterion | How it's met |
|---|---|
| Clear invocation conditions | Each description says what the skill does and lists "use when" situations and the artifact it writes |
| Actionable instructions | Numbered steps with concrete outputs; decision rules; templates for every artifact |
| Consistent input/output contracts | Artifact contracts in the orchestrator reference; each skill lists what it reads and writes |
| No unnecessary duplication | Segmentation and beachhead choice combined; sizing separate; overlaps with the `product-management` plugin explained in the methodology mapping |
| Correct attribution | Each SKILL.md opens with "Method source" and "Our adaptations"; see methodology-mapping.md |
| No unsupported claims | Evidence labels in every template; rules against invented data; the example is labelled hypothetical |
| Compatibility | Shared `product/` folder, plain Markdown and CSV, standard-library Python 3.8+ scripts, no LLM- or tool-specific dependencies |

## Known limitations
- The e-book of *Testing Business Ideas* is image-heavy; its text extraction lost most card layouts. The Test Card, Learning Card, evidence-strength and Assumptions Map content is based on the readable text and on the cards' well-known published structure; the experiment library ratings are our own approximations and are labelled as such.
- Dunford's process assumes an existing product with customers who love it; our pre-launch mode is an adaptation and marks positioning as a hypothesis.
- SAM and SOM are not part of Aulet's method; they're included as an optional, labelled adaptation.
- The official `skills-ref` validator wasn't run; the spec rules it checks were checked with our own script.
- The end-to-end example is a document walk-through with hypothetical data, not a live run with a real team.
- Jobs-to-be-done as a separate method and advanced pricing research are not covered (not in the five sources).
