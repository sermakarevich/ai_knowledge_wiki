[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experiment Setup and Cross-Dataset Results
**In one sentence:** With one RSI run per condition and five rollouts per task, full SIM finishes highest in all six cross-dataset transitions and all four cross-model-family domains, beating harness-only continuation by 2.43–4.35 and 3.60–11.33 points respectively.
## Key points
- Each condition is one complete RSI run, and its five rollouts per task estimate execution performance rather than optimization variance.
- Individual settings are reported descriptively; variation across independent source runs is assessed with the ten-pair coding study (§4.4).
- In all six dataset transitions, full SIM finishes highest, exceeding Harness Transfer by 2.43–4.35 points and Problem-Only Memory by 0.20–6.06 points.
- Problem-Only Memory has mixed effects, ranging from 1.82 points below Harness Transfer to 2.40 points above it, so keeping edit history and evaluation evidence helps beyond retaining the diagnosis alone.
- Source improvement does not ensure a better target start: source RSI raises held-out source scores by 2.75–6.41 points in all six settings, yet the FewShotAll harness starts target RSI at 72.92 versus 75.72 for the seed.
- On FewShotAll target RSI, harness-only continuation reaches 74.12 and stays below Cold Start at 75.92, while Full SIM reaches 77.92; on NoMemory, Cold Start gains more (3.40 vs 2.20 points) but finishes lower (72.00 vs 73.60).
- When the Opus-evolved harness is first run with Gemini, it scores below Gemini's seed harness in every domain, with deficits from 0.60 points in text classification to 5.48 in workspace, and Harness Transfer still finishes below Cold Start in three domains.
- In the Gemini generation chain on TB2.1, continuation with inherited harness and SIM beats fresh RSI by 3.5 points on 3.5 Flash and 1.6 points on 3.8 Flash, but finishes 0.8 points lower on 4 Argon.
---
## Evaluation protocol
**Covers:** §4.1 tail–§4.2 opening (scoring and controls)

Except for the dedicated paired study, each condition is one complete RSI run, with five rollouts per task estimating execution performance rather than optimization variance. Individual settings are reported descriptively, and the ten-pair coding study is used to assess variation across independent source runs (§4.4).

Because source-evolved and seed harnesses can start target RSI at different scores, both endpoints are reported, and Harness Transfer — which shares Full SIM's initialization — is the direct control for the memory procedure.

## Cross-dataset CRSI and memory ablation
**Covers:** §4.2, Figure 3

The memory ablation in Figure 3 compares continued optimization from the same evolved harness with no SIM, root causes only, or the full record. Full SIM finishes highest in all six settings, exceeding Harness Transfer by 2.43–4.35 points and Problem-Only Memory by 0.20–6.06 points.

| Comparison | Margin (points) |
|---|---|
| Full SIM over Harness Transfer | 2.43–4.35 |
| Full SIM over Problem-Only Memory | 0.20–6.06 |
| Problem-Only Memory vs Harness Transfer | −1.82 to +2.40 |
| Full SIM over strongest alternative | 0.20 on NoMemory to 4.35 on engineering |

Quoted finding: "Keeping the edit history and evaluation evidence thus helps beyond retaining the diagnosis alone (Appendix E.4.1)."

Section 4.4 tests whether the benefit recurs across independently evolved source harnesses; Appendix E.2 lists the exact starting and final scores for both transfer settings.

### Source gains do not guarantee a better target start
Source RSI raises held-out source scores by 2.75–6.41 points in all six settings (Appendix E.1), yet:

- FewShotAll harness starts target RSI below the seed: 72.92 versus 75.72.
- Harness-only continuation reaches 74.12 and remains below Cold Start at 75.92, while Full SIM reaches 77.92.
- On NoMemory, Cold Start gains more than Full SIM (3.40 versus 2.20 points) but finishes lower (72.00 versus 73.60).

## Cross-model transfer and generation chain
**Covers:** §4.3–§4.3.2, Table 1, Figure 4

Table 1 reports success rates on held-out TB2.1 across Gemini generations. Seed uses the unevolved harness; Fresh RSI optimizes it independently. CRSI adds SIM in the first generation and inherits the previous generation's harness and SIM thereafter.

| Gemini model | Seed | Fresh RSI | CRSI |
|---|---:|---:|---:|
| 2.5 Flash | 17.8 | 21.4 | 22.4 |
| 3.5 Flash | 70.2 | 73.3 | 76.8 |
| 3.8 Flash | 87.2 | 88.9 | 90.5 |
| 4 Argon | 89.7 | 95.6 | 94.8 |

### Harness transfer across model families
When the Opus-evolved harness is first run with Gemini, it scores below Gemini's seed harness in every domain (Figure 4), with deficits ranging from 0.60 points in text classification to 5.48 in workspace. Target RSI does not always overcome this disadvantage: Harness Transfer still finishes below Cold Start in three domains. Full SIM finishes highest in all four and exceeds harness-only continuation by 3.60–11.33 points, and also finishes above Problem-Only Memory in all four domains (Appendix E.4.1).

Largest difference (workspace): both begin at 68.41, but Full SIM reaches 84.75 while Harness Transfer reaches 73.42.

### Continual improvement across model generations
The generation chain carries the evolved harness and SIM through successive Gemini models on TB2.1 (Table 1; setup in Appendix C.5). Fresh RSI starts from the seed at each generation. In the first generation both procedures use the same seed, so that comparison tests SIM during the initial run. Continuation improves over fresh RSI in two of the three subsequent generations: by 3.5 points on Gemini 3.5 Flash and 1.6 on Gemini 3.8 Flash, while finishing 0.8 points lower on 4 Argon (94.8 vs 95.6).
