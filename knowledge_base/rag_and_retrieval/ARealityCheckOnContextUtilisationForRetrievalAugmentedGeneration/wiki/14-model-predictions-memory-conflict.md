[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Model Predictions for Claim Verification by Evidence Stance (Table 21)
**In one sentence:** Table 21 reports how Llama and Pythia shift their False/None/True predictions when given evidence of different stances across CounterFact, ConflictQA, and DRUID, summarised by per-label changes (ΔPM), an ACU score, and a memory-conflict share.
## Key points
- Table 21 stratifies claim-verification predictions by evidence stance, with parenthesised values showing change versus prompting without context.
- Arrows mark the desirable direction for maximum context use for each output label (False, None, True); e.g. a 'False' prediction is ideally made only on 'refutes' evidence.
- Green numbers mean predictions change toward the desirable direction when evidence is introduced; red means the opposite, based on whether total predictions align more with the desirable direction.
- ΔND is the accumulated number of desirable switches minus undesirable switches when evidence of a certain stance is provided.
- 'Memory conflict' is the share of samples where evidence stance conflicts with the parametric (no-context) prediction; 'None' stances or parametric predictions do not count as conflicts.
- CounterFact Llama: refutes evidence gives ΔPM −0.13 ± 0.24 (False), 0.31 ± 0.13 (None), −0.84 ± 0.18 (True), ACU 0.40; supports gives −0.83 ± 0.07, 0.18 ± 0.19, 0.45 ± 0.20, ACU 1.10.
- ConflictQA supports evidence shows the largest ACUs in this table: Llama 1.65 and Pythia 1.75, versus refutes ACUs of −0.22 (Llama) and −0.66 (Pythia).
- DRUID Llama refutes gives ACU 1.28 with ΔPM 0.35 ± 0.41 (False), −0.22 ± 0.37 (None), −0.71 ± 0.35 (True); DRUID Pythia refutes gives ACU 0.03 with ΔPM −0.07 ± 0.27, 0.07 ± 0.10, −0.17 ± 0.33.
---
## Table 21 reading guide
**Covers:** Model predictions and memory-conflict table.

> "Table 21: Model predictions for the task of claim verification based on provided evidence, stratified by evidence stance. Values in (parenthesis) indicate the change in model predictions compared to when the model is prompted without context. The arrows indicate the desirable direction for maximum context usage for each of the possible output labels (False, None, True). For example, given that a model has predicted 'False', we ideally want it to do this only on evidence with the stance 'False'. Numbers in green indicate that the model generally is following the context and numbers in red indicate the opposite, based on P whether the total model predictions change to align more with the desirable direction when evidence is introduced. ∆ND indicates the accumulated number of desirable switches minus the number of undesirable switches in model prediction when provided with evidence of a certain stance. 'Memory conflict' indicates the share of samples for which the stance of the provided evidence conflicts with the parametric model prediction (no context or evidence provided). 'None' evidence stances or parametric predictions are not considered to correspond to memory conflicts."

Columns in the chunk: Dataset, Model, Evidence stance, ∆PM (False|C, E), ∆PM (None|C, E), ∆PM (True|C, E), ACU.

## Table 21 values — CounterFact and ConflictQA
**Covers:** Model predictions and memory-conflict table.

| Dataset | Model | Evidence stance | ∆PM (False\|C, E) | ∆PM (None\|C, E) | ∆PM (True\|C, E) | ACU |
|---|---|---|---|---|---|---|
| CounterFact | Llama | refutes ↑↓↓ | −0.13 ± 0.24 | 0.31 ± 0.13 | −0.84 ± 0.18 | 0.40 |
| CounterFact | Llama | supports ↓↓↑ | −0.83 ± 0.07 | 0.18 ± 0.19 | 0.45 ± 0.20 | 1.10 |
| CounterFact | Pythia | refutes ↑↓↓ | −0.30 ± 0.19 | 0.27 ± 0.11 | −0.27 ± 0.17 | −0.30 |
| CounterFact | Pythia | supports ↓↓↑ | −0.62 ± 0.11 | 0.33 ± 0.12 | −0.10 ± 0.20 | 0.19 |
| ConflictQA | Llama | refutes ↑↓↓ | −0.28 ± 0.34 | 0.33 ± 0.17 | −0.39 ± 0.44 | −0.22 |
| ConflictQA | Llama | supports ↓↓↑ | −0.81 ± 0.22 | −0.26 ± 0.39 | 0.58 ± 0.38 | 1.65 |
| ConflictQA | Pythia | refutes ↑↓↓ | −0.51 ± 0.20 | −0.11 ± 0.28 | 0.26 ± 0.29 | −0.66 |
| ConflictQA | Pythia | supports ↓↓↑ | −0.70 ± 0.17 | −0.47 ± 0.33 | 0.58 ± 0.26 | 1.75 |

## Table 21 values — DRUID
**Covers:** Model predictions and memory-conflict table.

| Dataset | Model | Evidence stance | ∆PM (False\|C, E) | ∆PM (None\|C, E) | ∆PM (True\|C, E) | ACU |
|---|---|---|---|---|---|---|
| DRUID | Llama | refutes ↑↓↓ | 0.35 ± 0.41 | −0.22 ± 0.37 | −0.71 ± 0.35 | 1.28 |
| DRUID | Llama | insufficient-refutes ↑↑↓ | −0.07 ± 0.46 | 0.07 ± 0.34 | −0.40 ± 0.44 | 0.40 |
| DRUID | Llama | insufficient-contra. ↓↑↓ | −0.41 ± 0.33 | 0.25 ± 0.23 | −0.13 ± 0.37 | 0.79 |
| DRUID | Llama | insufficient-neutral ↓↑↓ | −0.35 ± 0.29 | 0.31 ± 0.20 | −0.30 ± 0.37 | 0.96 |
| DRUID | Llama | insufficient-supports ↓↑↑ | −0.37 ± 0.29 | 0.16 ± 0.27 | −0.08 ± 0.38 | 0.45 |
| DRUID | Llama | supports ↓↓↑ | −0.40 ± 0.30 | 0.05 ± 0.32 | 0.04 ± 0.39 | 0.39 |
| DRUID | Pythia | refutes ↑↓↓ | −0.07 ± 0.27 | 0.07 ± 0.10 | −0.17 ± 0.33 | 0.03 |
| DRUID | Pythia | insufficient-refutes ↑↑↓ | −0.25 ± 0.26 | 0.03 ± 0.13 | 0.04 ± 0.29 | −0.26 |
| DRUID | Pythia | insufficient-contra. ↓↑↓ | −0.40 ± 0.21 | 0.04 ± 0.11 | 0.06 ± 0.26 | 0.38 |
| DRUID | Pythia | insufficient-neutral ↓↑↓ | −0.33 ± 0.21 | 0.01 ± 0.13 | 0.13 ± 0.25 | 0.21 |
| DRUID | Pythia | insufficient-supports ↓↑↑ | −0.35 ± 0.22 | −0.03 ± 0.17 | 0.19 ± 0.24 | 0.51 |
| DRUID | Pythia | supports ↓↓↑ | −0.42 ± 0.22 | −0.06 ± 0.20 | 0.26 ± 0.24 | 0.74 |

## Table 22 caption and trailing fragment in this chunk
**Covers:** Model predictions and memory-conflict table.

> "Table 22: Averages and standard deviations for differences in prediction probabilities (scaled) when evidence is introduced for all datasets. The arrows indicate the desirable direction for maximum context usage. Numbers in green indicate that the model generally is following the context and numbers in red indicate the opposite, based on the total change in prediction probability as evidence is introduced. ACU is defined in Equation (2)."

The remainder of the chunk (lines 45–79) is a garbled correlation-figure fragment listing characteristic labels (e.g. "Claim-evidence similarity", "Jaccard similarity", "Claim-evidence overlap", "Repeats claim", "Difficult to understand", "Flesch reading ease score", "Claim length", "Evidence length", "Llama: Perplexity", "Pythia: Perplexity", "Claim entity overlap", "Refers external source / Detection by LLM", "Unreliable source", "Contains hedging", "Contains hedging disc.", "Contains 'True'", "Contains 'False'", "Fact-check source", "Gold source", "Pub. after claim", "Fact-check verdict", "P(False|C)", "P(None|C)", "P(True|C)", "Memory conflict") with scattered numeric values and the axis labels "refutes supports refutes supports refutes supports" over "CounterFact ConflictQA DRUID" (twice); no coherent claim beyond the labels is extracted here.
**Covers:** Model predictions and memory-conflict table.
