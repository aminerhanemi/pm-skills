# User stories and acceptance criteria

A story is a small piece of value for a specific user, a placeholder for a conversation between product, design and engineering, and a promise to check it with concrete examples. It isn't a mini-specification written alone.

## Format
```markdown
### S3: Send a reminder on the due date
Activity: Follow up | Slice: 1
As a small-firm owner, I want unpaid invoices to get a polite reminder on their due date, so that I get paid without having to chase clients myself.

Acceptance criteria:
- Given reminders are on and an invoice is unpaid on its due date, when the daily run happens, then the client gets one reminder email using the default wording.
- Given an invoice was marked paid before its due date, when the daily run happens, then no reminder is sent.
- Given a reminder was sent, when the owner opens the invoice, then they see the date and time it went out.
Notes: wording approved by support; prototype frame 4.
```
Fields the script reads: the `### S<n>: title` heading, `Activity:`, `Slice:`, the "As a ..., I want ..., so that ..." sentence, and the bullets under `Acceptance criteria:`.

An alternative to "As a ..." when the user type is obvious and the situation matters more: *"When <situation>, I want to <motivation>, so I can <expected outcome>."* The script accepts both, as long as there's a "so that" / "so I can" benefit.

## Good stories
- **Independent** enough to be built and released in any order within a slice.
- **Negotiable**: details are agreed in conversation; the story records the result.
- **Valuable** to a user or customer (or clearly enabling something that is). "Set up the database table" is a task, not a story.
- **Estimable**: the team understands it well enough to size it.
- **Small**: a few days of work. More than five or six acceptance criteria usually means it should be split.
- **Testable**: someone can check each criterion and say yes or no.

## Acceptance criteria
Write them as concrete examples: **Given** a starting situation, **when** something happens, **then** an observable result. Include the important edge cases and what the user sees when something goes wrong.

| Vague | Concrete |
|---|---|
| The reminder is sent quickly | Given an unpaid invoice on its due date, when the daily run happens at 09:00 in the owner's time zone, then the reminder is sent before 10:00 |
| Easy to turn on | Given a new owner on the invoice list, when they open settings, then the reminders switch is visible without scrolling and turning it on needs one click |
| Handles errors | Given the client's email bounces, when the reminder fails, then the owner sees "Reminder not delivered" on the invoice with the bounce reason |
| Works on mobile | Given a phone 360 px wide, when the owner opens an invoice, then the reminder history is readable without horizontal scrolling |

Words to avoid in criteria: fast, quick, easy, simple, intuitive, user-friendly, seamless, robust, appropriate, etc., and so on, as needed. Replace each with the observable thing it means.

## Quality needs that cut across stories
Performance, accessibility, security, privacy, localization and compliance needs that apply everywhere go in the brief's "Constraints" section once, not in every story. When a story has a specific one, add it as a criterion.

## Measurement stories
Add the instrumentation needed for the key result and guardrails to slice 1, e.g.:
> As the product team, we want to record when a reminder is sent and when the invoice is paid, so that we can measure the share of invoices paid within 14 days for owners with reminders on.

## Writing them together
Draft stories with the designer and at least one engineer. Engineers often see a simpler way, a hidden dependency or a risk; designers see missing states. A story the engineers can't explain how to test isn't ready.
