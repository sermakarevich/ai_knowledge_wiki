[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# One Relevance Judgment on CONFLICTS, RAMDocs and NQ Open
**In one sentence:** One relevance judgment beats unfiltered retrieval on every benchmark with a third of the assessment calls, and the gain comes from selecting which documents enter the context rather than from repeating judgments or reordering them.
## Key points
- Sampled judgments use temperature 0.7; every sampled Mistral-7B recipe runs three times (table reports the first run unless it states the mean), other sampled recipes run once, and five documents fit in the answer context unless stated otherwise.
- Answer-match accuracy (AM) counts a match after normalization when both strings are nonempty and one contains the other; RAMDocs requires matching every gold answer and containing no listed wrong answer.
- Table 1 shows assessment beats unfiltered retrieval (NF) in most model-benchmark blocks from 4B to 70B parameters including the reasoning-distilled model, while RAMDocs leaves less room because its released order already favors NF.
- Between the two assessed recipes there is no consistent difference: repeated quality scoring leads on NQ Open but trails in most CONFLICTS rows, and the paired 95% interval of their difference includes zero in every row.
- Pooled over five models, relevance scoring improves on NF with a 95% interval above zero on every benchmark, while repeated quality scoring is not reliably more accurate than relevance scoring on CONFLICTS or RAMDocs.
- On NQ Open the ~1-point lead of repeated scoring does not come from repeating: a single quality judgment matches three judgments for Llama-3.1-70B and exceeds it for Mistral-7B (Appendix C).
- The gain comes from document selection: on CONFLICTS it reaches 7.6 points for Mistral-7B and 11.4 for Llama-3.1-70B with three documents, but falls to 1.3 and 2.1 points with ten documents where 233 of 237 pools fit entirely and assessment can only reorder.
---
## Evaluation setup
**Covers:** Evaluation paragraph of the chunk

- Answer-match accuracy (AM): "After normalization, a prediction matches a gold answer when both strings are nonempty and one contains the other."
- RAMDocs "follows its benchmark definition, under which a prediction must match every gold answer and contain no listed wrong answer (Wang et al., 2025a)."
- Because most RAMDocs questions have several gold answers, the authors also test an answer instruction asking for every supported answer; with Mistral-7B it raises NF, RelScore, and RepeatScore by one to three points, and "RelScore remains the most accurate."
- For R1, "we evaluate the text after the final reasoning delimiter."
- NQ Open uses 497 questions for Mistral-7B, Llama-3.1-70B, and R1, and 500 for Qwen3.
- Recipes are compared on the same questions with "paired bootstrap intervals over 10,000 resamples and exact McNemar tests"; "Appendix E gives every paired effect."
- "We call a difference reliable when its 95% interval excludes zero."
- "A pooled contrast averages the paired differences of the five models on a benchmark and resamples questions as clusters."
- Robustness check: "exact match and token F1 preserve the sign of every difference from NF on CONFLICTS and NQ Open."

## 5. How Much Assessment Is Needed?
**Covers:** Section 5 framing

- "We first compare a single relevance judgment with unfiltered retrieval and with three quality judgments across models. We then locate the source of its gain and test whether additional calls add to it."

## 5.1 One Relevance Judgment across Settings
**Covers:** Section 5.1 and Table 1

- "Table 1 shows that assessment improves on unfiltered retrieval in most model and benchmark blocks, from 4B to 70B parameters and for the reasoning-distilled model."
- "RAMDocs leaves less room because its released order already favors NF and because the gain depends on how many documents fit in the context, as Section 5.2 shows."
- "Between the two assessed recipes, however, we find no consistent difference. Repeated quality scoring leads on NQ Open and trails in most CONFLICTS rows, and the paired 95% interval of their difference includes zero in every row."
- "Pooled over the five models, as Appendix E.5 reports, relevance scoring improves on NF with a 95% interval above zero on every benchmark, and repeated quality scoring is not reliably more accurate than relevance scoring on CONFLICTS or RAMDocs."
- "On NQ Open, repeated scoring leads by about one point, but the lead does not come from repeating the judgment, since a single quality judgment matches the accuracy of three for Llama-3.1-70B and exceeds it for Mistral-7B, as Appendix C shows."
- "Because one relevance judgment improves on NF on every benchmark with a third of the assessment calls, we use it as the reference below."

Table 1: Answer-match accuracy (%) with five documents in the answer context; same checkpoint assesses and answers in each row.

| Assessor and answerer | CONFLICTS NF | CONFLICTS RelScore | CONFLICTS RepeatScore | RAMDocs NF | RAMDocs RelScore | RAMDocs RepeatScore | NQ Open NF | NQ Open RelScore | NQ Open RepeatScore |
|---|---|---|---|---|---|---|---|---|---|
| Mistral-7B | 65.8 | 63.7 | 62.9 | 18.2 | 20.6 | 19.2 | 32.6 | 33.8 | 35.6 |
| Llama-3.1-70B-AWQ | 69.6 | 76.4 | 75.1 | 21.6 | 22.8 | 22.4 | 40.6 | 42.7 | 42.9 |
| Qwen3-4B† | 67.1 | 72.6 | 72.2 | 18.2 | 19.8 | 19.6 | 33.8 | 37.6 | 38.4 |
| Qwen3-8B | 70.0 | 73.8 | 71.3 | 14.6 | 14.2 | 14.4 | 36.0 | 38.0 | 38.8 |
| R1-Distill-Llama-8B | 54.4 | 57.0 | 59.5 | 14.0 | 14.4 | 14.2 | 29.4 | 33.8 | 35.6 |

Table notes from the chunk: "Bold marks the most accurate recipe for each model and benchmark, and shading marks relevance scoring. † Instruct-2507 on RAMDocs and NQ Open."

## 5.2 Where the Gain Comes From
**Covers:** Section 5.2 and Figure 2

- "We find that the gain of relevance scoring comes from document selection, as Figure 2 shows."
- Panel (a): "the gain on CONFLICTS is largest when only three documents fit, reaching 7.6 points for Mistral-7B and 11.4 for Llama-3.1-70B."
- "With ten documents, 233 of the 237 pools fit entirely, so assessment can only reorder them, and the gain falls to 1.3 points for Mistral-7B and 2.1 for Llama-3.1-70B."
- Panel (b) separates selection from presentation order: "sending the selected documents in their initial order yields at least the gain of sending them in score order, and on NQ Open it yields more."
- "More than half of the RAMDocs pools fit within five documents and leave only the order to change, so the panel keeps its 238 larger pools, where selection gains 3.8 points in either order."
- "Pooled over the five models on NQ Open, relevance scoring still improves on NF with a 95% interval above zero when its selected documents keep their initial order."
- "Deciding which documents enter the context is therefore the main source of the benefit."
- Selection-only control: "Sent in their initial order, the documents selected by RelScore, RepeatScore, and QualityOnce reach 36.2, 36.4, and 36.4, although the recipes select different sets for about three quarters of the questions."
- "The lead thus reflects the order of presentation and not a better selection" — explaining the repeated-scoring lead on NQ Open for Mistral-7B in Table 1.

Figure 2 (as captioned in the chunk): "Gain of relevance scoring over NF in answer-match points, with paired 95% bootstrap intervals. Panel (a) varies the number of documents in the answer context, and panel (b) sends the selected documents in initial or score order. N counts pool candidates." Panel (a): CONFLICTS with Mistral-7B and Llama-3.1-70B at 3, 5, 10 documents. Panel (b): Mistral-7B on CONFLICTS (3 documents), NQ Open (5 documents), RAMDocs with N > 5 (5 documents), comparing selected-initial-order vs selected-score-order.

**Covers:** chunk 04-4-for-relevance-judgments-on-conflicts (Evaluation; Sections 5, 5.1, 5.2; Table 1; Figure 2)
