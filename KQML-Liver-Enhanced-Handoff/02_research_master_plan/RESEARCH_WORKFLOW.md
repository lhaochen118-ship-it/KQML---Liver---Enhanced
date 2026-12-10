# Workflow
```mermaid
flowchart TD
 G0[User approval] --> P0[Initialize]
 P0 --> P1[Audit and reproduce]
 P0 --> P2[Literature and benchmark]
 P1 --> P3[Mechanism probes]
 P2 --> P3
 P3 --> P4[Questions hypotheses theory]
 P4 --> P5[Screen and iterate]
 P5 -->|refine| P4
 P5 --> P6[Consolidate and freeze]
 P6 --> P7[Independent confirmation]
 P7 --> P8[Claim evidence review]
 P8 --> P9[Paper readiness]
 P8 -->|critical flaw; new test| P4
```
Each loop logs evidence, decisions and negative results. No independent test reuse for tuning.
