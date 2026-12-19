# Measuring impact

## Instrument what the decision needs
Trying to define every event up front leads to weeks of debate and still produces mistakes. Start with the events needed to compute this release's success criteria and guardrails; add more as questions arise. Expect to fix definitions as you learn what they really capture.

For each event, write:
- name and what triggers it (on the server or in the interface);
- who it's attributed to (person, account, device);
- properties needed for the decision (plan, segment, variant);
- how you'll verify it (test account, comparing counts with another source).

## People or actions?
Ask: if one person does something many times, is that as valuable as many people doing it once?
- **Count people** when breadth matters: "share of owners who turned reminders on", "share of new accounts that sent a first invoice in week one".
- **Count actions** when volume matters regardless of who: "invoices sent per week", "support tickets".
- **Ratios** for quality: "jobs viewed per application", "reminders sent per invoice paid". A high count of actions can mean success or struggle; a ratio often tells which.

## Ways to compare
| Method | How | Strength | Weak spots |
|---|---|---|---|
| **A/B test** (randomized split) | Randomly assign people to the old or new version at the same time | The best evidence of cause | Needs enough traffic; must not change during the test |
| **Discovery split** | Show a rough new version to a small share (1–10%), current product to the rest | Low risk, early real-world evidence | Small sample, slower to conclude |
| **Holdout** | Release to everyone except a random small group kept on the old version for a while | Measures long-term effect of a full release | Some customers wait; keep it short and ethical |
| **Staged rollout** | Release to segments or percentages in waves | Safe; compares waves | Waves may differ; time effects |
| **Cohort comparison** | Compare people who joined before and after the change, at the same age | Works without randomization | Other changes and seasonality confound |
| **Before / after** | Compare the period before and after release | Easy | Weakest; state the caveats |
| **Qualitative follow-up** | Interviews or session reviews with people who used it | Explains why | Not a measure of size |

Combine a number with a few conversations whenever you can: the number says what happened, the conversations say why.

## Sample size
For a conversion metric, the sample per group depends on the baseline rate, the smallest change worth detecting, and how sure you want to be. Smaller effects need far larger samples (halving the detectable change roughly quadruples the sample). Use `ab_test.py size`. If the needed sample takes months, test a bolder change, use a more sensitive leading indicator, or choose another method.

## Success criteria and decision rule (before launch)
Write, for example:
> Primary: share of invoices paid within 14 days, among owners in the test. Roll out if the new version is at least 3 points higher and the 95% interval excludes zero. Iterate if it's higher by less than 3 points. Roll back if it's lower.
> Guardrails: reminder unsubscribes stay under 1%; support contacts per 100 owners don't rise more than 10%.
> Review when each group has 2,400 invoices, or on 2027-03-15, whichever comes first.

## Discovery and delivery feed each other
A rough live version tested on a small share is both a discovery test and the start of delivery. Its results either send the team back to discovery (iterate, try another solution) or forward to a production-quality version. Instrument it from the start so there's no gap between "testing" and "measuring".

## Data checks before trusting a result
- Counts are plausible compared with another source (billing, support, database).
- Events aren't double-counted or missing for some platforms.
- The split matches the plan (sample-ratio check); a mismatch usually means a bug in assignment or tracking, and the result can't be trusted.
- The same person isn't in both groups.
- No unusual events in the window (outage, campaign, holiday, pricing change).
