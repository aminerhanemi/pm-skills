# Story mapping and slicing

A flat backlog of stories hides the big picture: nobody can see how a story fits the user's journey or which set of stories makes a useful release. A story map lays them out in two dimensions.

## Layout
- **Across (left to right)**: the user's activities, in the order they'd do them (or the order you'd explain them).
- **Down**: under each activity, the tasks; under each task, the stories, with the most essential at the top and the optional ones lower.
- **Horizontal lines** cut the map into release slices. Everything above the first line is slice 1.

## Example: automatic payment reminders
```
Activities:  Set up reminders        | Invoice goes out         | Follow up                  | Get paid
             ------------------------+--------------------------+----------------------------+------------------------
Slice 1      Turn reminders on for   | Due date stored on       | Send one polite reminder   | Stop reminders when
             all invoices (default   | invoice                  | on the due date if unpaid  | marked paid
             schedule)               |                          | Owner sees reminders sent  |
             ========================+==========================+============================+========================
Slice 2      Choose schedule         | Exclude a client         | Second reminder after      | Detect payment from
             (due date, +3, +7 days) |                          | 7 days                     | bank feed
             ------------------------+--------------------------+----------------------------+------------------------
Slice 3      Edit reminder wording   |                          | Reminder in client's       | Thank-you message
                                     |                          | language                   | on payment
```
Slice 1 is thin but complete: an owner can turn reminders on, a client receives one, the owner can see it happened, and reminders stop when paid. That's enough to measure "share of invoices paid within 14 days" for the owners who use it.

## Building one
1. Start from the chosen solution and its prototype.
2. Write the activities as verbs from the user's point of view. Check them with the experience map: do they follow how people actually work?
3. Under each, write the tasks; under the tasks, small stories.
4. Walk through it as a user from left to right, telling the story aloud. Gaps appear.
5. Mark what's essential for the core value (top) and what's nice to have (lower).

## Slicing
- **Slice 1** = the smallest end-to-end path that gives the target customer the core value and lets you measure the key result. It should cross every activity, even if thinly. Ask: if we shipped only this, would the target customer get value? Could we tell whether the outcome moved?
- Avoid slicing by layer (all the back end first, then the interface) or by activity (all of setup first): neither delivers value until everything is done.
- Each later slice should have its own purpose, written above the line ("slice 2: owners control when reminders go out").
- Re-slice after each release based on what the impact review shows.

## Ways to make a story smaller
- Fewer options: one default instead of a configurable schedule.
- One user type, one platform, one language first.
- Manual behind the scenes first (an internal tool or a person) instead of full automation.
- Simple rules before edge cases; handle the edge case with a clear message.
- Read-only before edit.
- Happy path first, error recovery second (but don't ship a path that loses data).

## Keeping it alive
The map lives in the brief (or a linked board). Update it when prototypes and tests change the solution; when stories move into delivery, they keep their activity and slice so everyone still sees the context.
