# Product creation workflow

How the skills connect from idea to minimum viable business product. Diamonds are decision points; dashed lines are loops back after bad news. The orchestrator decides which boxes a given idea actually needs; it never runs all of them by default.

```mermaid
flowchart TD
  A([Idea]) --> O[product-creation-orchestrator<br/>intake + stage]
  O --> S[market-segmentation<br/>segments, research, beachhead]
  S <--> CC[customer-conversations]
  CC --> CR[conversation-review]
  S --> MS[market-sizing]
  MS --> D1{Beachhead big enough<br/>and winnable?}
  D1 -- no --> S
  D1 -- yes --> CP[customer-profile<br/>persona, DMU, next 10]
  CR --> CP
  CP --> CA[competitive-alternatives]
  CR --> D2{Problem evidenced by<br/>facts and commitments?}
  D2 -- no --> CC
  D2 -- yes --> VP[value-proposition]
  CA --> VP
  CA --> AA[advantage-analysis]
  AA --> SK[strategy-kernel]
  VP --> PO[positioning]
  CA --> PO
  CP --> AQ[customer-acquisition]
  PO --> AQ
  VP --> BM[business-model]
  AQ --> BM
  BM --> D3{LTV comfortably<br/>above CoCA?}
  D3 -- no --> VP
  D3 -- yes --> AM[assumption-mapping]
  SK --> AM
  PO --> AM
  AM --> ED[experiment-design]
  ED --> EE[experiment-evaluation]
  EE --> D4{Decision}
  D4 -- persevere --> D5{Riskiest hypotheses<br/>supported?}
  D5 -- no --> ED
  D5 -- yes --> MV[mvbp-definition]
  D4 -- pivot --> AM
  D4 -. pivot segment .-> S
  D4 -- kill --> X([Stop or new idea])
  MV --> R([Recommendation<br/>and next action])
```

## Decision points
| Decision | Evidence used | If no |
|---|---|---|
| Beachhead big enough and winnable? | Beachhead scores, TAM range | Re-segment or narrow differently |
| Problem evidenced? | Facts and commitments in conversation reviews | More conversations or a new slice |
| LTV comfortably above CoCA? | Business model ranges | Revisit value, price, channel or segment |
| Persevere / pivot / kill | Learning Cards, validation report | Pivot back to the right stage, or stop |
| Riskiest hypotheses supported? | Assumption map, validation report | More experiments before building |
