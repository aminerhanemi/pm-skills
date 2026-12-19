# Skill dependency map

An arrow A → B means B reads A's artifact (required or strongly helpful). The orchestrator reads and writes the opportunity brief and can call any skill.

```mermaid
flowchart LR
  subgraph Market
    SEG[market-segmentation]
    SIZE[market-sizing]
    ALT[competitive-alternatives]
  end
  subgraph Customer
    PROF[customer-profile]
    CONV[customer-conversations]
    REV[conversation-review]
  end
  subgraph Strategy
    KER[strategy-kernel]
    ADV[advantage-analysis]
    VAL[value-proposition]
    POS[positioning]
  end
  subgraph Business
    ACQ[customer-acquisition]
    BIZ[business-model]
  end
  subgraph Validation
    MAP[assumption-mapping]
    EXD[experiment-design]
    EXE[experiment-evaluation]
    MVBP[mvbp-definition]
  end
  ORC((product-creation-orchestrator))
  SEG --> SIZE
  SEG --> PROF
  SEG --> ALT
  CONV --> REV
  REV --> PROF
  REV --> VAL
  REV --> ALT
  REV --> MAP
  PROF --> VAL
  PROF --> POS
  PROF --> ACQ
  ALT --> POS
  ALT --> ADV
  ALT --> VAL
  ALT --> KER
  ADV --> KER
  ADV --> POS
  VAL --> POS
  VAL --> BIZ
  ACQ --> BIZ
  SIZE --> BIZ
  POS --> ACQ
  KER --> MAP
  VAL --> MAP
  BIZ --> MAP
  POS --> EXD
  MAP --> EXD
  EXD --> EXE
  EXE --> MAP
  EXE --> MVBP
  VAL --> MVBP
  BIZ --> MVBP
  ORC -.-> SEG & CONV & MAP & MVBP
```

## Consumes and produces
| Skill | Consumes | Produces |
|---|---|---|
| market-segmentation | idea, team | market-research.md (segments, beachhead) |
| market-sizing | beachhead | market-research.md (sizing) |
| competitive-alternatives | target customer, conversations | competitive-alternatives.md |
| customer-profile | beachhead, conversations | customer-profile.md |
| customer-conversations | who, what to learn | conversations/plan.md, notes |
| conversation-review | notes | conversations/review-*.md |
| strategy-kernel | situation, alternatives, advantage | strategy-kernel.md |
| advantage-analysis | alternatives, team | advantage.md |
| value-proposition | persona, conversations, alternatives | value-proposition.md |
| positioning | alternatives, value, best customers | positioning.md |
| customer-acquisition | DMU, value, positioning | acquisition.md |
| business-model | value, acquisition, sizing | business-model.md |
| assumption-mapping | all artifacts | assumption-map.csv/.md |
| experiment-design | top hypotheses | experiments/*-test-card.md |
| experiment-evaluation | test cards, results | experiments/*-learning-card.md, validation-report.md |
| mvbp-definition | value, profile, model, validation | mvbp.md |
| product-creation-orchestrator | everything | opportunity-brief.md |
