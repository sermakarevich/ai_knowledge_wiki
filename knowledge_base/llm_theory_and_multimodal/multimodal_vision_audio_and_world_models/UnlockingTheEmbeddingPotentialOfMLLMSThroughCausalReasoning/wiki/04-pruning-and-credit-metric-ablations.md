> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Pruning and Credit Metric Ablations

**In one sentence:** Positive-similarity drop is the best criterion for causal credit assignment because it anchors attribution to target relevance, while embedding-similarity drop stays competitive and KL/JS vary more and score lower; step-masking in Figure 5 shows heterogeneous utility, with many CoT steps near zero or actively interfering.

## Key points

- In the illustrative comparison in Figure 4d, positive-similarity drop performs best for causal credit assignment, while embedding-similarity drop remains competitive.
- KL/JS vary more across subsets and modalities and yield lower aggregate scores than the similarity-drop criteria.
- KL/JS capture geometric or distributional changes without directly indicating whether masking a step improves or weakens positive alignment.
- Positive-similarity drop anchors attribution to target relevance, whereas geometric displacement and distributional shifts provide less direct measures of retrieval utility.
- Step-level reasoning utility is heterogeneous: negative masking effects identify steps that support target alignment, whereas positive effects indicate that suppressing the step improves alignment.
- Many step-masking effects cluster near zero, suggesting limited conditional influence, which motivates pruning low-impact or potentially interfering steps followed by constrained rewriting.
- The chunk's conclusion restates Causal-R1 as step-level attention interventions guiding CoT pruning and rewriting for joint SFT, plus embedding perturbations and gradient attribution redistributing sequence advantages during GRPO, with improved retrieval on MMEB-V2 and MRMR and reduced encoding latency.

---
## Metric choice for causal credit assignment

The chunk states the comparison directly:

> "In the illustrative comparison in Figure 4d, positive-similarity drop performs best, while embedding-similarity drop remains competitive. KL/JS show greater variation across modalities and lower aggregate scores. This ordering is consistent with the retrieval objective: positive-similarity drop anchors attribution to target relevance, whereas geometric displacement and distributional shifts provide less direct measures of retrieval utility."

The preceding fragment gives the same contrast for KL/JS:

> "whereas KL/JS vary more across subsets and yield lower aggregate scores. These alternatives capture geometric or distributional changes without directly indicating whether masking improves or weakens positive alignment."

| Pruning / credit criterion | Finding reported in the chunk |
|---|---|
| Positive-similarity drop | Performs best in Figure 4d; anchors attribution to target relevance |
| Embedding-similarity drop | Remains competitive |
| KL / JS | Greater variation across subsets/modalities; lower aggregate scores; capture geometric/distributional change without directly indicating effect on positive alignment |

![Ablation figure referenced in the chunk (Figure 4 / Figure 5 material)](images/source-p10-1.png)

## Step-level reasoning utility

> "Figure 5 reveals heterogeneous step-level utility. Negative masking effects identify steps that support target alignment, whereas positive effects indicate that suppressing the step improves alignment. Many effects cluster near zero, suggesting limited conditional influence. These observations motivate pruning low-impact or potentially interfering steps, followed by constrained rewriting."

Figure 5 is captioned in the chunk as:

> "**Figure 5** Distribution of step-masking effects on target alignment, approximately reconstructed from the experimental scatterplot."

Its x-axis is labelled "Utility change, _U_ mask − _U_ full" with ticks −0.10, −0.05, 0, +0.04 visible in the chunk, and the figure area carries the labels "**Masking hurts**" and "**Masking helps**".

## 5 Conclusion

The chunk ends with the paper's conclusion, which frames the ablations above as part of Causal-R1:

> "We presented Causal-R1 to address uneven CoT utility and coarse trajectory-level credit in multimodal embedding learning. Step-level attention interventions guide CoT pruning and rewriting, producing concise supervision that preserves target alignment for joint SFT. Building on this initialization, embedding perturbations and gradient attribution estimate token-level representation sensitivity and redistribute sequence advantages during GRPO, directing policy updates toward reasoning that influences the final representation. Experiments on MMEB-V2 and MRMR demonstrate improved retrieval quality, alongside reduced encoding latency. By grounding reasoning quality in its contribution to the final embedding, Causal-R1 enables concise, effective reasoning that strengthens multimodal representations with less computation."

## Limits of the figure text in this chunk

The opening of the chunk is garbled OCR from the ablation figure. Axis fragments visible include "(a) CoT pruning budget _K_", "(b) Embedding noise scale _σ_" with ticks 0 to 0.1, "(c) Pruning criterion", and "MMEB-V2 score (%)" with ticks 40 to 70, split by Image / Video / VisDoc. No exact per-criterion scores are readable in the chunk text, so this page reports only the textual ordering above and does not invent numeric scores for embedding drop, positive drop, KL, or JS.

**Covers:** Ablations comparing embedding-drop, positive-similarity-drop, KL and JS criteria for pruning / credit assignment (Figure 4d, Figure 5), followed by the "5 Conclusion" passage in this chunk.
