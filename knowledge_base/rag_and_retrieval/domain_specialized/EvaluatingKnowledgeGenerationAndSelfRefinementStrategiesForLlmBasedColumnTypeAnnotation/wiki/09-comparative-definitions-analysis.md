[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Comparative Definitions and Self-Correction
**In one sentence:** A two-step self-correction pipeline feeds the first-step classification plus selected comparative definitions to a reviewer model, which does not improve Llama and gpt-mini but lifts gpt-4o by at least 1.7% F1 on Limaye and SOTAB when paired with demonstration definitions, at higher per-column cost than one-step zero-shot prompting.
## Key points
- The reviewer prompt passes the task description and format instructions in the system message, then the label set, the input test table, and the step-one classification response, and asks for a review in the following human message.
- Three reviewer scenarios are tested: (i) zero-shot with label set plus table plus zero-shot classification, (ii) knowledge prompting adding demonstration definitions plus that setup's classification, (iii) knowledge prompting adding selected comparative definitions instead.
- Selected comparative definitions are chosen from the first model's classification response, e.g. tips distinguishing "ProductDescription" from labels the first model could have confused it with.
- Self-correction generally does not improve one-step CTA on the Llama models and gpt-mini, but on gpt-4o it increases F1 by at least 1.7% on Limaye and SOTAB when paired with demonstration definitions.
- Token-wise, selective comparative definitions are cheaper than demonstration definitions: for gpt-4o self-correction the Cost/Column is $0.004 vs $0.012 on SOTAB V2, $0.005 vs $0.02 on WikiTURL, and $0.001 vs $0.009 on Limaye.
- Zero-shot self-correction costs more per column than one-step zero-shot prompting ($0.003 vs $0.004 on SOTAB V2, $0.004 vs $0.005 on WikiTURL, $0.001 vs $0.001 tied on Limaye) because the reviewer explains its changes, with similar F1 to self-consistency.
- Fine-tuning compares simple CTA-only tuning (target `{column_name: label}`) against tuning with definitions (target `{column_name: [label, explanation]}` with prefix "Label [label] is correct because the term [label definition]") and multi-task tuning (698 CTA tables + 50 definition generations = 748 examples for SOTAB V2).
---
## Self-correction reviewer setup
**Covers:** Figure 6 prompt; two-step pipeline

> "The prompt in the first step follows the same zero-shot prompt of Figure 2. An example of a prompt for the reviewer model in the second step is shown in Figure 6. In the system message, we pass the task description as well as some task instructions that detail in which format the model should answer. We then pass the label set, input table (from the test set) and the response from the classification model in step one. In the human message that follows we ask the model to give a review based on the information given in the previous message."

## Three reviewer scenarios
**Covers:** zero-shot vs demonstration definitions vs selected comparative definitions

- (i) Zero-shot scenario: reviewer sees the label set, the input table, and the zero-shot prompting classification from Section 4.
- (ii) Knowledge prompting with demonstration definitions: adds the previously generated demonstration definitions and that setup's classification from Section 5.
- (iii) Knowledge prompting with selected comparative definitions: provides comparative definitions instead of demonstration definitions.
- Selection logic: "We provide selected definitions based on the first model's classification response. For example, in Figure 6 the classification model of the first step has classified the columns in this table with the label 'ProductDescription'. Based on this classifiation we provide the comparative definition of the label 'ProductDescription' i.e. tips how to distinguish the 'ProductDescription' label from other labels."

## Self-correction results
**Covers:** Table 9 differences (Δ0-shot); model-dependent gain

- Table 9 reports each setup's difference to its one-step counterpart, e.g. 0-shot prompting vs 0-shot self-correction (Δ0-shot).
- "Generally, the self-correction pipeline does not improve one-step CTA when tested on the Llama and gpt-mini models."
- "On the larger gpt-4o model we observe in Limaye and in SOTAB an increase of at least 1.7% F1 when self-correction is paired with demonstration definitions."

## Self-correction costs (Table 10, gpt-4o)
**Covers:** Table 10 generation/inference tokens and costs

| Dataset | | 0-shot | demos | comp. |
|---|---|---|---|---|
| SOTAB V2 | Generation | - | 30K | 440K |
| | Inference | 608K | 2863K | 846K |
| | Gener. Cost | - | $0.07 | $1.10 |
| | Infer. Cost | $2.06 | $7.93 | $2.76 |
| | Cost/Column | $0.003 | $0.012 | $0.004 |
| WikiTURL | Generation | - | 17K | 645K |
| | Inference | 983K | 5897K | 1456K |
| | Gener. Cost | - | $0.04 | $1.61 |
| | Infer. Cost | $2.87 | $15.1 | $4.09 |
| | Cost/Column | $0.004 | $0.02 | $0.005 |
| Limaye | Generation | - | 4K | 39K |
| | Inference | 64K | 430K | 83K |
| | Gener. Cost | - | $0.01 | $0.10 |
| | Infer. Cost | $0.18 | $1.09 | $0.23 |
| | Cost/Column | $0.001 | $0.009 | $0.001 |

- "From the three setups, we notice that using selective comparative definitions is more efficient token-wise than the demonstration definitions as the cost per column (Cost/Column) is lower."
- "Comparing self-consistency (see Table 3) and 0-shot self-correction, we see that the cost per column of self-correction is higher as the model gives an explanation of the changes it makes to the previous classification."
- "The F1 score between these two methods is similar, however both methods are less efficient than one-step 0-shot prompting."

## Fine-tuning setups (Section 7 start)
**Covers:** Section 7, three training sets; Figure 7

- Goal: test fine-tuning the four LLMs from previous sections, and whether including previously generated definitions helps the model adapt to dataset-specific label meanings, versus simple CTA-only fine-tuning.
- (1) Simple fine-tuning: fine-tune on the CTA task with zero-shot prompts from Figure 2; instructions left out except when fine-tuning OpenAI models for SOTAB V2; target JSON format: `{column_name: label}`.
- (2) Fine-tuning with definitions: same set plus an explanation built as "Label [label] is correct because the term [label definition]" using the Section 5 demonstration definitions; example target: `{column_name: [label, explanation]}` with Column 1 classified as BookName.
- (3) Multi-task fine-tuning: CTA task plus a separate definition-generation task; SOTAB V2 set has 748 examples total (698 annotated CTA tables from Table 1 plus 50 definition generations matching the label count), including a "postal code" definition example; a "multi-task with demonstrations" variant adds demonstrations to the definition prompt; CTA target is `{column_name: label}` while definition generation is free text.
- Fine-tuned models are tested with zero-shot prompting (Figure 2 prompt) and knowledge generation prompting.

**Covers:** chunk 09 (self-correction reviewer + Table 10 costs + Section 7 fine-tuning setup through Table 11 header)
