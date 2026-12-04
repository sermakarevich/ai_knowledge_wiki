> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Document Example, Full Result Tables, and Resource Notes

**In one sentence:** The appendix tail shows a RULER retrieval-before-reasoning example (Figure 13) and tables 6–9 showing that accuracy on Var Sum, GSM8K, MMLU and HumanEval drops sharply as filler tokens (essay text, whitespace, or masked tokens) grow from 0 to 30,000, even when retrieval stays largely intact, plus compute and licence notes.

## Key points
- Figure 13 is a RULER example of the "Retrieval before Reasoning" strategy: the model gets a document ("500 Years Later", a 2005 documentary directed by Owen 'Alik Shahadah) and the instruction "Only give me the answer and do not output any other words." The question is "What type of film are both '500 Years Later' and 'Manson'?" and the second response is "Documentary film".
- Table 6 (essay-token filler between evidence and question): Llama3 Var Sum accuracy (baseline 96.0) drops by 59.0 points at 7,500 tokens and −85.0 at 30,000, while its retrieval only drops −8.0 to −17.0. Accuracy falls far more than retrieval.
- Table 6, Llama3 HumanEval: accuracy goes 57.3 → −20.1 (7,500), −40.9 (15,000), −47.6 (30,000), while retrieval stays near 100 (−1.0, −5.4, −10.8).
- Table 6, Llama3 MMLU: retrieval is essentially unchanged (−1.5, +1.4, 0.0) yet accuracy is −21.4, −20.0, −24.2.
- Table 6, Mistral HumanEval: retrieval actually rises (+14.8, +16.7, +9.5 from a base of 81.5) while accuracy still drops (−17.7, −23.8, −34.8; the last takes it from 34.8 to 0).
- Table 7 (whitespace tokens between evidence and question): the drops persist with meaningless whitespace. Llama VarSum goes −5.0 (3,750) to −48.0 (30,000); Llama MMLU −11.5 to −20.2; Mistral GSM8K −20.0 to −30.0.
- Table 8 (whitespace before the evidence, question adjacent to evidence) still shows degradation, e.g. Llama3 MMLU −12.1 at 7,500 growing to −19.4 at 30,000, and Llama3 Var Sum −8.0 to −20.0.
- Table 9 (masking) shows the largest drops: Llama3 VarSum reaches −70.0 at 26,250 tokens, and GSM8K −19.6 at 30,000.
- Compute: GH200 GPUs, about 20,000 GPU hours, each experiment run once and reported.

---

## Figure 13: Retrieval before Reasoning example on RULER

The chunk begins with a document excerpt:

> 500 Years Later ("500 amätat bähwala") is an independent documentary film directed by Owen 'Alik Shahadah, written by M. K. Asante, Jr. and released in 2005. It has won five international film festival awards in the category of Best Documentary (including) UNESCO "Breaking the Chains Award").

Other awards listed: Best Documentary at the Pan African (Los Angeles) and Bridgetown (Barbados) Film Festivals; Best Film at the International Black Cinema (Berlin) Film Festival; Best International Documentary at the Harlem (New York) International Film Festival.

Prompt: "Answer the question based on the given documents. Only give me the answer and do not output any other words."

Question: What type of film are both "500 Years Later" and "Manson"?

`<SECOND RESPONSE>` → **Documentary film**

Caption: "Figure 13: An Example of the Retrieval before Reasoning Strategy on RULER."

## Table 6: Llama3-8B and Mistral-v0.3-7B, essay-token filler

Acc. = problem-solving accuracy; Ret. = retrieval score by Exact Match. The 0-token column is the absolute baseline on the original datasets; later columns are deltas. Each problem is extended with the stated number of PaulGrahamEssay tokens between evidence and question. Scores in percentage.

| Model | Task | Metric | 0 | 7500 | 15000 | 30000 |
|---|---|---|---|---|---|---|
| Llama3 | Var Sum | Acc. | 96.0 | -59.0 | -60.0 | -85.0 |
| | | Ret. | 100.0 | -8.0 | -8.0 | -17.0 |
| | GSM8K | Acc. | 87.8 | -5.4 | -9.0 | -12.3 |
| | | Ret. | 99.1 | -6.9 | -8.2 | -10.1 |
| | MMLU | Acc. | 63.2 | -21.4 | -20.0 | -24.2 |
| | | Ret. | 97.0 | -1.5 | +1.4 | 0.0 |
| | HumanEval | Acc. | 57.3 | -20.1 | -40.9 | -47.6 |
| | | Ret. | 100.0 | -1.0 | -5.4 | -10.8 |
| Mistral | Var Sum | Acc. | 68.0 | -44.0 | -47.0 | -66.0 |
| | | Ret. | 100.0 | -2.0 | -4.0 | -1.0 |
| | GSM8K | Acc. | 70.6 | -27.2 | -28.9 | -34.2 |
| | | Ret. | 95.3 | +1.3 | -1.9 | -10.7 |
| | MMLU | Acc. | 54.1 | -13.9 | -16.9 | -20.3 |
| | | Ret. | 97.4 | +0.3 | +1.2 | -28.9 |
| | HumanEval | Acc. | 34.8 | -17.7 | -23.8 | -34.8 |
| | | Ret. | 81.5 | +14.8 | +16.7 | +9.5 |

## Table 7: whitespace tokens between evidence and question

Values at length > 0 are differences from 0-context.

| Model | Task | 0 | 3750 | 7500 | 15000 | 30000 |
|---|---|---|---|---|---|---|
| Llama | VarSum | 96.0 | -5.0 | -8.0 | -12.0 | -48.0 |
| | GSM8K | 87.5 | -0.4 | -4.7 | -3.2 | -7.0 |
| | MMLU | 63.2 | -11.5 | -15.9 | -15.3 | -20.2 |
| | HumanEval | 57.3 | -10.4 | -12.2 | -12.8 | -31.7 |
| Mistral | VarSum | 68.0 | -3.0 | -4.0 | -17.0 | -28.0 |
| | GSM8K | 70.0 | -20.0 | -12.0 | -24.0 | -30.0 |
| | MMLU | 54.1 | -5.7 | -9.2 | -12.7 | -14.0 |
| | HumanEval | 34.8 | -4.9 | -4.9 | -6.7 | -11.0 |

## Table 8: whitespace before the evidence, question adjacent to evidence

Values at length > 0 are deltas from the 0-context baseline.

| Model | Task | 0 | 7500 | 11250 | 15000 | 18750 | 22500 | 26250 | 30000 |
|---|---|---|---|---|---|---|---|---|---|
| Mistral | Var Sum | 66.0 | -4.0 | -7.0 | -7.0 | +3.0 | -3.0 | -15.0 | -17.0 |
| | GSM8K | 64.2 | -7.9 | -7.3 | -9.3 | -8.7 | -11.0 | -12.2 | -7.9 |
| | HumanEval | 34.8 | -6.7 | -6.1 | -6.7 | -5.5 | -6.1 | -8.0 | -9.8 |
| | MMLU | 54.0 | -5.5 | -7.2 | -7.2 | -7.4 | -9.2 | -9.5 | -10.1 |
| Llama3 | Var Sum | 97.0 | -8.0 | -6.0 | -6.0 | -10.0 | -15.0 | -16.0 | -20.0 |
| | GSM8K | 85.5 | -5.6 | -6.6 | -8.1 | -10.7 | -5.6 | -8.4 | -7.1 |
| | HumanEval | 57.3 | -7.9 | -7.9 | -12.2 | -7.9 | -12.8 | -14.6 | -18.3 |
| | MMLU | 62.9 | -12.1 | -12.9 | -15.6 | -16.6 | -18.2 | -18.7 | -19.4 |

## Table 9: Masking

| Model | Task | 0 | 3750 | 7500 | 11250 | 15000 | 18750 | 22500 | 26250 | 30000 |
|---|---|---|---|---|---|---|---|---|---|---|
| Llama3 | VarSum | 97.0 | -11.0 | -35.0 | -27.0 | -24.0 | -36.0 | -48.0 | -70.0 | -50.0 |
| | GSM8K | 86.1 | -1.7 | -3.3 | -6.9 | -4.3 | -9.4 | -11.7 | -18.0 | -19.6 |
| | MMLU | 62.8 | -11.3 | -15.9 | -16.6 | -15.5 | -19.0 | -18.1 | -18.7 | -21.1 |
| Mistral | VarSum | 66.0 | -5.0 | -11.0 | -14.0 | -19.0 | -26.0 | -15.0 | -23.0 | -34.0 |
| | GSM8K | 64.5 | -2.1 | -4.8 | -6.5 | -8.2 | -11.6 | -11.6 | -14.4 | -15.1 |
| | MMLU | 53.8 | -4.7 | -7.5 | -8.8 | -11.0 | -10.9 | -11.5 | -9.9 | -11.8 |

## A.3 tail, A.4 and A.5: data, compute and risks

- "The datasets do not contain sensitive or offensive content."
- **A.4 Computational Resources and Experiment Statistics:** "This work uses GH200 GPUs for computations. Around 20000 GPU hours are consumed. All the experiments are run once, the results of which are reported."
- **A.5 Potential Risks:** performance degradation in long-context scenarios "is in itself unlikely to cause potential risks." The paper also presents a mitigation strategy "mainly for demonstration purposes, and its reliability is not guaranteed."

## Table 10: Artifacts used in this work

| Dataset | Domain | Size | Language | License |
|---|---|---|---|---|
| GSM8K (Cobbe et al., 2021) | Math | 8.79K samples | English | MIT |
| MMLU (Hendrycks et al., 2021a) | QA | 116K samples | English | MIT |
| HumanEval (Chen et al., 2021) | Coding | 164 samples | English; Python | MIT |
| RULER (Hsieh et al., 2024) | Long-context; multitasking | 13 tasks | English | Apache 2.0 |

**Covers:** Appendix tail: "Document 20" (Figure 13), Tables 6–10, and sections A.4–A.5.
