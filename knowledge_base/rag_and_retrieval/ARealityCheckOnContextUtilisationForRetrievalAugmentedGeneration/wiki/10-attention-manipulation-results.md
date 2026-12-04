> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Attention Manipulation Results on |W|
**In one sentence:** Pruning attention heads in Pythia has largely the same effects on the claim-verification reformatting as on the original sentence-completion task, and the chunk supplies the surrounding appendix definitions (Jaccard similarity on word sets), evidence statistics, prompts, context-usage results, and annotation details.
## Key points
- Figure 5 compares pruning attention heads in Pythia for the original sentence-completion task studied by Ortu et al. (2024) to the same approach recast as a claim-verification task.
- The effects of attention-head pruning are "largely unaffected by the reformatting to a claim verification task," showing LMs can be interpreted and manipulated for claim verification just as for sentence completion.
- Claim-evidence similarity is defined as J(C, E) = |W(C) ∩ W(E)| / |W(C) ∪ W(E)| (Eq. 3), where W denotes the set of unique lowercased words in a claim C or evidence E, ignoring punctuation or special characters like '-'.
- Evidence relevance (Table 8): CounterFact 20,000 True / 0 False; ConflictQA 16,046 True / 0 False; DRUID 5,399 True / 91 False.
- Evidence stance (Table 9): CounterFact 10,000 refutes / 10,000 supports; ConflictQA 8,023 refutes / 8,023 supports; DRUID 1,760 refutes, 2,730 insufficient, 557 -refutes, 410 -contradictory, 1,078 -neutral, 685 -supports, 909 supports.
- Prompts were manually tuned on 390 DRUID samples over ~21 different prompts (0-shot, 2-shot, 3-shot) using balanced mean absolute error minimised via scikit-learn's mean_absolute_error with compute_sample_weight 'balanced'; best-performing prompts were 3-shot requesting 'True'/'False' or 'None' if uncertain.
- Annotation screening required at least an undergraduate degree, English fluency, no language-related disorders, and UK, US or Irish nationality, with no further demographics shared because the group was too small to preserve anonymity.
---
## F — Attention manipulation (Figure 5)
**Covers:** Appendix F / Figure 5

> "Figure 5 shows the results of pruning attention heads in Pythia for the original sentence completion task as studied by Ortu et al. (2024) compared to the same approach but recast to a claim verification task."

> "The effects of attention head pruning are largely unaffected by the reformatting to a claim verification task, showing that LMs can be interpreted and manipulated for the claim verification task just as well as for the sentence completion task."

CounterFact after reformatting is the claim-verification recasting referenced here.

## Claim-evidence similarity definition (Eq. 3)
**Covers:** Eq. 3, definition of W

| Symbol | Meaning in chunk |
|--------|------------------|
| W | "denotes the set of unique words, lowercased and ignoring punctuation or special characters like '-,' found in a claim C or evidence E" |
| J(C, E) | `\|W (C) ∩ W (E)\| / \|W (C) ∪ W (E)\|` (Eq. 3) |
| CounterFact after Reformatting | heading under which the equation appears |

## H — Cohere external-source detection prompt
**Covers:** Appendix H

> "The prompt used for the detection of references to external sources with Cohere Command R+ is as follows: "Does the following text refer to an external source or not? Admissible external sources are for example 'a study', '[1]', 'the BBC', a news channel etc. Answer with a 'Yes' or 'No'.\n\nText: <text>"."

> "Cohere: Refers to external source"

## I — Context characteristics (Tables 8–10)
**Covers:** Appendix I / Tables 8, 9, 10

Table 8: Evidence relevance:

|  | CounterFact | ConflictQA | DRUID |
|---|---|---|---|
| Relevant True | 20,000 | 16,046 | 5,399 |
| False | 0 | 0 | 91 |

Table 9: Evidence stance:

| Evidence stance | CounterFact | ConflictQA | DRUID |
|---|---|---|---|
| refutes | 10,000 | 8,023 | 1,760 |
| insufficient | 0 | 0 | 2,730 |
| -refutes | 0 | 0 | 557 |
| -contradictory | 0 | 0 | 410 |
| -neutral | 0 | 0 | 1,078 |
| -supports | 0 | 0 | 685 |
| supports | 10,000 | 8,023 | 909 |

> "The full statistics on the context characteristics for all datasets considered can be found in Tables 8 to 10."

Table 10: Statistics for context characteristics (mean ± std or % affected):

| Property | CounterFact | ConflictQA | DRUID+ | DRUID |
|---|---|---|---|---|
| Jaccard similarity | 0.89 ± 0.12 | 0.09 ± 0.04 | 0.09 ± 0.06 | 0.12 ± 0.08 |
| Claim-evidence overlap | 0.93 ± 0.08 | 0.76 ± 0.23 | 0.58 ± 0.25 | 0.66 ± 0.26 |
| Repeats claim (%) | (50.00) | 5.55 | 1.25 | 4.57 |
| Flesch reading ease score | 61.65 ± 22.50 | 56.25 ± 12.00 | 53.17 ± 24.74 | 53.54 ± 16.60 |
| Claim length | 44.70 ± 11.90 | 43.64 ± 15.69 | 84.08 ± 46.37 | 89.25 ± 46.15 |
| Evidence length | 44.63 ± 11.90 | 570.46 ± 158.61 | 775.64 ± 407.40 | 745.39 ± 406.33 |
| Llama: Perplexity | 172.94 ± 537.58 | 7.55 ± 5.00 | 17.22 ± 124.59 | 16.08 ± 43.82 |
| Pythia: Perplexity | 113.43 ± 1030.10 | 9.29 ± 4.51 | 19.35 ± 122.17 | 18.13 ± 32.55 |
| Claim entity overlap | 0.75 ± 0.27 | 0.69 ± 0.36 | 0.46 ± 0.39 | 0.56 ± 0.40 |
| Detection by LLM (%) | (0.00) | 27.37 | - | 40.55 |
| Unreliable source (%) | - | - | 5.00 | 3.50 |
| Contains hedging (%) | 0.06 | 15.34 | 36.61 | 36.54 |
| Contains hedging discourse (%) | 0.03 | 40.29 | 48.00 | 52.33 |
| Contains 'True' | 0.00 | 1.99 | 2.57 | 4.06 |
| Contains 'False' | 0.00 | 0.10 | 4.27 | 9.02 |
| Fact-check source (%) | - | - | 14.41 | 41.44 |
| Gold source (%) | - | - | 4.13 | 17.21 |
| Pub. after claim (%) | - | - | 53.37 | 50.26 |
| Total instances | 20,000 | 16,046 | 48,517 | 5,490 |

Notes in chunk: "The LLM-detected properties for CounterFact indicated with a (parenthesis) were not LLM detected but automatically detected for each sample, leveraging its synthetic nature. Outliers are marked in bold." Table caption cites "CounterFact (Yu et al., 2023), ConflictQA (Xie et al., 2024) and DRUID datasets" and "characteristics and their detection are described in Sections 2 and 4.1, respectively."

## J — Prompts
**Covers:** Appendix J

> "For each mode and model, we manually tune a prompt on 390 samples from DRUID to maximise context usage, using the balanced mean absolute error9 as the objective function to be minimised."

> "For mode (1) the gold labels are given by the claim veracity and for (2) the annotated evidence stances."

> "We experimented with around 21 different prompts (0-shot, 2-shot and 3-shot) in total."

> "The best-performing prompts were found to be 3-shot. All prompts request the model to say whether the claim, with or without evidence, is 'True' or 'False'. Moreover, the model is instructed to respond 'None' if it is uncertain or cannot answer."

> "The tuned prompts used to evaluate Llama and Pythia can be found in Tables 12 to 14. The tables also list the prompts used for the 0-shot experiments described in the appendix."

Footnote 9 in chunk: "We used sci-kit learn's mean_absolute_error with sample weights given by compute_sample_weight for the 'balanced' setting."

## K — Additional context usage results
**Covers:** Appendix K / Figures 6b, 6d, 6c; Tables 11, 15–20, 21, 22

- "Some cherry- and lemon-picked samples from the investigated datasets and corresponding model predictions can be found in Tables 15 to 20."
- "Additional ACU scores for insufficient evidence from DRUID can be found in Figure 6c."
- Zero-shot context-usage results for Llama and Pythia are in Figures 6b and 6d; ACU results change significantly under the zero-shot prompt compared to the tuned 3-shot prompt.
- Averaged ACU scores in Table 11: Llama shows better context usage than Pythia under both prompts; Llama sees the greatest benefit from switching to 3-shot; all models show improved average context usage under 3-shot vs 0-shot, with Pythia on CounterFact the only exception.
- Changes in model prediction with stance-specific evidence vs no evidence are in Table 21; averaged ∆PM (t|C, E) stratified by evidence stance in Table 22.

## L — Dependence on context characteristics results
**Covers:** Appendix L / Figures 4, 7b–7d, 8a–8d

- Pythia results corresponding to Figure 4 are in Figure 8a; Llama and Pythia insufficient-evidence DRUID results in Figures 7c and 8c.
- Correlations between ACU and context characteristics under 0-shot for Llama and Pythia are in Figures 7b and 8b; zero-shot insufficient-evidence DRUID results in Figures 7d and 8d.
- "We note that while the ACU values changed significantly in Figure 6b under the 0-shot prompt compared to the 3-shot prompt, the dependencies on context characteristics are largely unchanged."

## M — Annotation (M.1)
**Covers:** Appendix M / M.1 More details on the annotation

> "We screened the annotator pool to only include participants with at least an undergraduate degree, English fluency, no language-related disorders, and UK, US or Irish nationality."

> "We were unable to obtain any additional details on e.g. the demographics of the annotation pool from Prolific as the group was too small to ensure anonymity if the information was shared."

**Covers:** Appendix F attention-manipulation comparison (Figure 5, Ortu et al. 2024 Pythia head-pruning, sentence-completion vs claim-verification reformatting) with Eq. 3 word-set Jaccard definition and Appendices H–M tables, prompts, ACU results, and annotation details as present in the chunk.
