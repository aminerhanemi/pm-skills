# Catalog of test techniques

Pick by the kind of risk and how much evidence you need. Start at the cheap end.

| Technique | Main risk tested | What it is | Cost | Good for | Watch out |
|---|---|---|---|---|---|
| **Story-based interview** | Value (the need) | Ask about the last time they faced the problem (see `customer-interviews`) | Hours | Confirming the need behind an idea | Tells you about the problem, not your solution |
| **Data check** | Value, feasibility | Look in existing product data, logs, support tickets, sales notes for the behavior the assumption predicts | Hours | "Do people already try to do X?" | Absence of data isn't evidence of absence |
| **One-question survey** | Value (size) | A single in-product or email question to the relevant segment | Days | Sizing how many have a need | Opinions, not behavior; keep it about past facts |
| **Low-fidelity user prototype** | Usability, early value | Sketches or wireframes, clickable or on paper | Hours–days | Flow and concept, early | People may fill gaps with imagination |
| **High-fidelity user prototype** | Usability, value | Realistic, clickable simulation with fake data | Days | Detailed usability, value tests face to face | Looks real; make sure people know it's a prototype |
| **Live-data prototype** | Value | Limited working version with real data for a small set of users; not production quality | 1–2 weeks | Behavior with real data (does it change what they do?) | Don't let it slide into production without proper engineering |
| **Wizard of Oz** (hybrid) | Value, feasibility of the experience | Looks automated to the user; people do the work behind the scenes | Days–weeks | Testing a "smart" feature before building the smart part | Doesn't scale; protect data; be honest if asked |
| **Concierge** | Value | Team members do the job for a few customers by hand, openly, to learn what they really need | Days–weeks | Understanding the job deeply, for new products or internal tools | Not a test of software usability |
| **Fake door / feature stub** | Value (demand) | A link, button or menu item for a feature that doesn't exist yet; clicking explains it's coming and offers to notify | Days | Measuring interest in context | Disclose honestly; use sparingly to keep trust |
| **Landing page** | Value (demand), new products | A page describing the offer with a call to action (join waitlist, request demo, pre-order) | Days | Demand before a product exists | Traffic source shapes results; don't take payment |
| **Letter of intent / pre-commitment** | Value, viability (B2B) | A prospect signs a non-binding intent to buy if it works for them | Days–weeks | Serious B2B interest | Non-binding; still meaningful |
| **Usability test** | Usability, value | Participants do realistic tasks on a prototype while thinking aloud (see test-design) | Days per round | Finding where people get stuck | 5–8 people per round; repeat |
| **Invite-only / beta** | Value, usability, feasibility | Real product to a limited group | Weeks | Learning before a broad launch | Early adopters aren't typical users |
| **A/B test** | Value (effect size) | Randomly split live traffic between versions and compare a metric (see `impact-review`) | Weeks | Measuring the size of an effect with confidence | Needs enough traffic; fix sample size beforehand |
| **Feasibility prototype (spike)** | Feasibility | Throwaway code to answer one technical question | Days | Performance, data quality, new tech | Time-box it |
| **Viability review** | Viability | Walk stakeholders through a prototype before building (see test-design) | Hours each | Legal, finance, sales, support, security, brand | Bring a prototype, not a slide |
| **Hack day** | Value, feasibility (ideas) | Engineers and others build quick prototypes for a given problem in a day or two | 1–2 days | Generating and testing ideas, involving engineers | Results are prototypes, not products |

## Matching assumption to technique
| If the riskiest assumption is ... | Start with |
|---|---|
| "They have this need" | Interviews, data check |
| "Enough of them have it" | One-question survey, data check |
| "They'll want our solution" | Prototype value test (money, time, reputation, access), concierge |
| "They'll find and choose it in the product" | Fake door, prototype test |
| "They'll pay" | Pricing page fake door, letter of intent, pre-order |
| "They can use it" | Usability test with a prototype |
| "We can build it" | Engineers' judgment, feasibility spike |
| "It works with real data / at scale" | Live-data prototype, spike |
| "The business can support it" | Viability review |
| "It moves the metric by X" | Invite-only, then A/B test |

## Learning from what people do with the product already
Watch for customers using the product in unintended ways: workarounds, exported data reshaped in spreadsheets, fields used for something else, public APIs used for unexpected purposes. These are cheap evidence of unmet needs and of what people value. Make it easy to observe (product data, support conversations) and, where sensible, support the behavior rather than block it.
