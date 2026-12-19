# Methodology: market sizing

## Aulet's approach (original)
- TAM is the **annual revenue** you would earn if you had 100% share of the beachhead.
- Build it **bottom-up**: count the end users in the beachhead using sources you can verify, multiply by the annual revenue each end user represents.
- Use **top-down** analysis (start from a big published market and filter it) and **comparables** (similar products in nearby markets) to sanity-check.
- Consider factors beyond the single number: growth of the segment, how easy it is to capture, and whether winning it gives you credibility to expand.
- Step 14 repeats a lighter version for **follow-on markets**, to confirm the beachhead is a doorway to something bigger.

## Top-down vs bottom-up
| | Bottom-up | Top-down |
|---|---|---|
| Starts from | Counted end users × revenue each | A published total market, narrowed by filters |
| Strength | Grounded in your actual customers; reveals assumptions | Quick, gives a ceiling |
| Weakness | Needs counting work | Filters are guesses; totals include irrelevant spend |
| Use for | The decision | A cross-check |

## SAM and SOM (common practice, not Aulet)
Many investors and planners expect them. Define them explicitly:
- **SAM** (serviceable available market): the part of TAM your current product and channels can serve (e.g. only English-speaking, only one region).
- **SOM** (serviceable obtainable market): what you can realistically win in a stated time, based on your sales capacity and competition.
Show the reasoning for each share. Never present SOM as a forecast without a sales plan behind it.

## Evidence rules
- [Fact]: from a source you can cite (name, link or document, date).
- [Research]: from your own conversations or studies (cite the notes).
- [Estimate]: computed or judged, with the method.
- [Assumption]: believed, not yet checked. [Unknown]: no basis yet.
- When sources disagree, show both and explain which you use.

## Script input
`scripts/market_size.py` reads a CSV, one market per row:
```
market,kind,users_low,users_high,users_label,users_source,arpu_low,arpu_high,arpu_label,arpu_source,sam_share,som_share,topdown_total,topdown_share
Restaurant groups 4-20 sites (metro area),beachhead,180,260,research,"Association register 2026-11; our list",6000,12000,estimate,"Current spend on inventory tools x 1.5 (8 conversations)",0.8,0.15,,
```
`kind` is `beachhead` or `follow-on`. Labels: fact, research, estimate, assumption, unknown. Shares are fractions. `topdown_total` and `topdown_share` (optional) produce the top-down cross-check.
