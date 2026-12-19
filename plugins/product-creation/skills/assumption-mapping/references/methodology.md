# Methodology: hypotheses and the Assumptions Map

## Original concepts
- **Business hypotheses** (Bland and Osterwalder): statements about what must be true for the idea to work, written in a "We believe that..." form. A good hypothesis is **testable** (it can be proven true or false with evidence), **precise** (it states who, what and when, so you know what success looks like) and **discrete** (it covers one testable thing).
- **Types**: **desirability** (do customers want it?), **feasibility** (can we build and deliver it?), **viability** (can we make more money than we spend?). The book links them to areas of the Business Model Canvas and Value Proposition Canvas.
- **Assumptions Map**: a 2x2 with *importance* (how critical the hypothesis is to the idea's success) and *evidence* (how much observable, relevant evidence you have). The upper-right area, important with no evidence, is where to start testing.
- **Key assumptions** (Aulet, Step 20): after working through the earlier steps, list the critical assumptions the business depends on before investing heavily in building.

## Types
| Type | Canvas areas | Example prompts |
|---|---|---|
| Desirability | Customer segments, value propositions, channels, customer relationships | Do they have this job and pain? Will they choose us? Can we reach them through this channel? |
| Feasibility | Key resources, key activities, key partners | Can we build it? Will partners deliver? Can we get the data, licences, skills? |
| Viability | Revenue streams, cost structure | Will they pay this price? Is LTV > CoCA? Are costs within reach? |

## Scoring guide (adaptation)
Importance: 5 = the idea fails if this is false; 3 = we'd need a significant change; 1 = minor.
Evidence: 1 = none or our opinion; 2 = what a few people said; 3 = consistent statements from several, or desk research; 4 = observed behavior or small commitments; 5 = behavior at scale or money paid.
Score relative to each other, quickly; the order matters more than the numbers.

## CSV format
```
id,hypothesis,type,source,importance,evidence,evidence_source,status,experiment
H1,"We believe that ops directors of 4-20 site restaurant groups review food cost per site at least monthly",desirability,customer-profile,4,3,"11 conversations Jan 2027",untested,
```
`type`: desirability | feasibility | viability. `status`: untested | testing | supported | refuted | unclear.

## How it differs from `assumption-testing` (product-management plugin)
That skill follows Torres and Cagan: five risk types (value, usability, feasibility, viability, ethical), assumptions surfaced by story-mapping solution ideas for a target opportunity in an existing product. This skill follows Bland and Osterwalder: three hypothesis types derived from the business model and value proposition canvases of a new venture. Both use an importance-by-evidence map; their inputs, vocabulary and scope differ.
