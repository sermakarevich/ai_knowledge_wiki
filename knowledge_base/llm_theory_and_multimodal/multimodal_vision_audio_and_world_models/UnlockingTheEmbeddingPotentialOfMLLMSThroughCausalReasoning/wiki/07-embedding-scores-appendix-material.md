> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Embeddings $S_+$, $S_-$ — credit-weight algorithm, MMEB-V2 per-task table, and qualitative pruning cases
**In one sentence:** The chunk specifies detached token-attribution weights for a weighted clipped GRPO loss (the sequence advantage supplies the sign, and $\sigma=0$ recovers Uniform-Credit GRPO), reports per-task scores for all 78 MMEB-V2 tasks, and shows in two offline pruning cases that shorter reasoning can improve positive-target alignment without establishing better retrieval rank.
## Key points
- For group size $G$, the algorithm samples $G$ outputs $o_i$ from the old policy $\pi_{\mathrm{old}}(\cdot \mid x)$, computes and detaches retrieval rewards $R_i$ (Sec. B.4), and sets the sequence advantage $A_i \leftarrow \mathrm{sg}((R_i-\mu_R)/\max(s_R,\delta))$, where $\mu_R$ and $s_R$ are the mean and standard deviation of the $R_i$ and $\delta>0$ is a stabilizer.
- It forms the detached positive centroid $\bar d_+ \leftarrow \mathrm{sg}(\mathrm{mean}(S_+))$; when $\sigma>0$ and $N_i>0$, it replays $(x,o_i)$ with gradients enabled to obtain $z_i$ and token embeddings $e_{i,t}$, samples $\epsilon_i \sim \mathcal N(0,\sigma^2 I/d)$, and uses the renormalized noisy embedding $\tilde z_i \leftarrow \mathrm{norm}(z_i+\epsilon_i)$ to form $\Delta_i$ from $z_i$, $\tilde z_i$, and $\bar d_+$ (the exact $\Delta_i$ expression is garbled across extraction lines 12–27).
- For each valid generated position $t\in V_i$ it computes $c_{i,t}\leftarrow\langle\nabla_{e_{i,t}}\Delta_i, e_{i,t}\rangle$; only if the scores $\{c_{i,t}:t\in V_i\}$ are finite and nonconstant does it set $w_{i,t}\leftarrow c_{i,t}/\bar c_i$ with $\bar c_i$ their mean, otherwise the initialization $w_{i,t}\leftarrow 1$ stands, and all $w_{i,t}$ are detached before policy optimization.
- Optimization then minimizes the weighted clipped GRPO loss in Eq. (9) of the main paper with $A_i$ and $w_{i,t}$ fixed, using current-to-old policy ratios and reference-policy KL on valid generated positions; the same procedure is applied in both query and target directions with the opposite-side representations held fixed, and the two policy losses are averaged.
- Table 6 reports all 78 MMEB-V2 tasks — 36 image, 18 video, and 24 visual-document tasks — using Hit@1 for image/video tasks and NDCG@5 for visual-document tasks, across ColPali v1.3, GME 7B, VLM2Vec 7B, VLM2Vec-V2 2B, UME-R1 2B, UME-R1 7B, Embed-RL 4B, and Causal-R1 [S] 2B/7B.
- In the excerpted Table 6 rows below, Causal-R1 [S] is not uniformly ahead: e.g. on ImageNet-1K (Hit@1) Causal-R1 [S] 7B scores 81.7 vs. 79.5 for the 2B variant, on ImageNet-R it reverses (91.5 vs. 93.4), and Embed-RL 4B scores higher than both Causal-R1 [S] variants on ObjectNet (75.4 vs. 56.0/43.1), MSCOCO (GD) (93.6 vs. 73.3/75.3), K700 (56.8 vs. 36.4/44.8), and ViDoSeek-page (84.4 vs. 30.8/28.9).
- Case 1 (MSCOCO motorcycle grounding, sample `P_MSCOCO_98_85bad120`): deleting steps 0 and 2 cuts reasoning from 79 to 41 tokens (−38, −48.1%) and raises positive-target cosine similarity from 0.82550 to 0.83163, i.e. $U(\tilde C)-U(C)=-0.00613$.
- Case 2 (NIGHTS interior-image retrieval, sample `P_NIGHTS_18_dcc7fd1e`): deleting steps 0 and 3 cuts reasoning from 87 to 47 tokens (−40, −46.0%) and raises positive-target cosine similarity from 0.80025 to 0.80405, i.e. $U(\tilde C)-U(C)=-0.00380$; both displayed edits are direct verbatim deletions under a frozen SFT backbone (0824-RIME-2B-SFT) for offline data refinement, not the final GRPO checkpoint, and neither case reports rankings, negative-target similarities, or masking scores.
---
## Algorithm fragment: embeddings $S_+$, $S_-$
The chunk opens mid-procedure (extraction begins at the input line "embeddings $S_+$, $S_-$; group size $G$; noise scale $\sigma$; stabilizer $\delta>0$"). Steps as given:

1. Sample $\{o_i\}_{i=1}^{G}$ from $\pi_{\mathrm{old}}(\cdot\mid x)$.
2. Compute and detach rewards $\{R_i\}_{i=1}^{G}$ using the retrieval reward in Sec. B.4.
3. $\mu_R \leftarrow \mathrm{mean}_i R_i$; $s_R \leftarrow \mathrm{std}_i R_i$.
4. $A_i \leftarrow \mathrm{sg}((R_i-\mu_R)/\max(s_R,\delta))$ for all $i$.
5. $\bar d_+ \leftarrow \mathrm{sg}(\mathrm{mean}(S_+))$.
6. For $i=1$ to $G$: initialize $w_{i,t}\leftarrow 1$ at every generated position.
7. If $\sigma>0$ and $N_i>0$: replay $(x,o_i)$ with gradients enabled to obtain $z_i$ and $\{e_{i,t}\}$; sample $\epsilon_i\sim\mathcal N(0,\sigma^2 I/d)$; $\tilde z_i\leftarrow\mathrm{norm}(z_i+\epsilon_i)$; form $\Delta_i$ from $\mathrm{sg}(z_i^\top \bar d_+)$ and the noisy embedding terms (extraction of this line is scrambled, so no closed form is reproduced here).
8. For $t\in V_i$: $c_{i,t}\leftarrow\langle\nabla_{e_{i,t}}\Delta_i, e_{i,t}\rangle$.
9. If $\{c_{i,t}:t\in V_i\}$ are finite and nonconstant: $\bar c_i\leftarrow\frac{1}{N_i}\sum_{t\in V_i}c_{i,t}$ and $w_{i,t}\leftarrow c_{i,t}/\bar c_i$ for $t\in V_i$.
10. Detach all $w_{i,t}$ before policy optimization.
11. Compute current-to-old policy ratios and reference-policy KL on valid generated positions; minimize the weighted clipped GRPO loss in Eq. (9) of the main paper, with $A_i$ and $w_{i,t}$ fixed.

The fragment immediately following the pseudocode (chunk lines 51–55, beginning mid-sentence) reads verbatim:

> "the sequence advantage supplies the update sign. Attribution weights are detached, so policy optimization does not differentiate through the attribution computation. At $\sigma = 0$, we explicitly use unit weights to recover Uniform-Credit GRPO. The same procedure is applied in both query and target directions, holding the opposite-side representations fixed for each direction and averaging the two policy losses."

The preceding clause establishes that the attribution is not "a token-deletion effect" — the token scores only reweight credit within a sequence whose update direction is set by $A_i$.

## C.1 Per-Task Results on MMEB-V2

> "We use Hit@1 for image and video tasks and NDCG@5 for visual-document tasks. Table 6 reports all 78 tasks in one table, grouped into 36 image, 18 video, and 24 visual-document tasks."

Table 6 caption (verbatim): "**Table 6** Per-dataset scores on MMEB-V2 (78 tasks). Image and video tasks use Hit@1, and visual-document tasks use NDCG@5."

Selected rows from Table 6 (excerpt; the source table reports all 78 tasks). Columns: ColPali v1.3, GME 7B, VLM2Vec 7B, VLM2Vec-V2 2B, UME-R1 2B, UME-R1 7B, Embed-RL 4B, Causal-R1 [S] 2B, Causal-R1 [S] 7B.

| Dataset | ColPali v1.3 | GME 7B | VLM2Vec 7B | VLM2Vec-V2 2B | UME-R1 2B | UME-R1 7B | Embed-RL 4B | Causal-R1 [S] 2B | Causal-R1 [S] 7B |
|---|---|---|---|---|---|---|---|---|---|
| ImageNet-1K | 42.4 | 64.6 | 80.1 | 80.8 | 75.3 | 80.4 | 79.5 | 79.5 | 81.7 |
| DocVQA | 11.3 | 41.4 | 89.7 | 90.1 | 92.2 | 93.8 | 94.3 | 96.5 | 95.3 |
| ImageNet-R | 64.6 | 83.9 | 73.9 | 89.3 | 88.7 | 90.1 | 88.2 | 93.4 | 91.5 |
| ObjectNet | 45.6 | 69.0 | 40.1 | 65.2 | 52.0 | 42.3 | 75.4 | 56.0 | 43.1 |
| MSCOCO (GD) | 36.7 | 31.4 | 75.7 | 67.1 | 69.5 | 72.7 | 93.6 | 73.3 | 75.3 |
| K700 | 23.4 | 39.7 | 35.5 | 38.0 | 35.8 | 42.8 | 56.8 | 36.4 | 44.8 |
| UCF101 | 49.4 | 54.7 | 61.8 | 60.0 | 67.2 | 70.0 | 78.5 | 68.3 | 72.5 |
| ViDoRe_tabfquad | 86.9 | 94.6 | 78.2 | 89.2 | 86.1 | 90.2 | 94.7 | 96.0 | 97.9 |
| VisRAG_SlideVQA | 85.1 | 92.6 | 54.7 | 84.1 | 87.1 | 91.5 | 92.6 | 95.1 | 99.8 |
| ViDoSeek-page | 38.1 | 32.6 | 16.3 | 29.1 | 21.2 | 21.3 | 84.4 | 30.8 | 28.9 |

Reading notes confined to these rows: Causal-R1 [S] 7B is the row maximum on ImageNet-1K (81.7), ViDoRe_tabfquad (97.9), and VisRAG_SlideVQA (99.8), and Causal-R1 [S] 2B is the row maximum on DocVQA (96.5) and ImageNet-R (93.4); Embed-RL 4B is the row maximum on ObjectNet (75.4), MSCOCO (GD) (93.6), K700 (56.8), UCF101 (78.5), and ViDoSeek-page (84.4). Metrics differ by task group (Hit@1 vs. NDCG@5), so scores are comparable within a row, not across groups.

## C.2 Qualitative Analysis

The cases (supplied pages 21–22) illustrate compression under a frozen SFT scoring backbone (0824-RIME-2B-SFT), reporting original and pruned reasoning in full with reasoning-token counts and positive-target cosine similarities. The displayed difference is computed after actual pruning, "rather than a step-masking score. Negative values therefore indicate improved positive alignment." The cases concern offline data refinement, not the final GRPO checkpoint.

### Case 1: MSCOCO motorcycle grounding

![CoT pruning: motorcycle grounding, panel 1](images/source-p21-1.png)
![CoT pruning: motorcycle grounding, panel 2](images/source-p21-2.png)
![CoT pruning: motorcycle grounding, panel 3](images/source-p21-3.png)
![CoT pruning: motorcycle grounding, panel 4](images/source-p21-4.png)
![CoT pruning: motorcycle grounding, panel 5](images/source-p21-5.png)

**Figure:** "CoT pruning: motorcycle grounding" — MSCOCO | SFT-supervised CoT | 0824-RIME-2B-SFT, CASE 01 (supplied panels referenced in the chunk). The original CoT has 79 tokens; step 0 ("The image depicts a motocross rider performing an aerial stunt on a green motorcycle.") and step 2 are shown struck through, while step 1 ("The rider is wearing protective gear, including a helmet, gloves, and a full-body suit.") is retained.

For sample `P_MSCOCO_98_85bad120`, removing steps 0 and 2 reduces reasoning from 79 to 41 tokens (−38, 48.1%). Positive-target cosine similarity increases from 0.82550 to 0.83163, giving $U(\tilde C)-U(C)=-0.00613$. The retained steps describe protective gear and the sky, while the deleted steps explicitly mention the motorcycle and stunt. The chunk warns verbatim:

> "Thus, the result should not be read as evidence that the edited text is a better standalone explanation of the target object. Rather, the reasoning-conditioned embedding still has access to the original query image and instruction; the additional textual descriptions are not required to preserve positive alignment for this particular pair. This example illustrates why semantic relevance alone does not determine the conditional utility of a reasoning step."

### Case 2: NIGHTS interior-image retrieval

For sample `P_NIGHTS_18_dcc7fd1e`, removing steps 0 and 3 reduces reasoning from 87 to 47 tokens (−40, 46.0%). Positive-target cosine similarity increases from 0.80025 to 0.80405, corresponding to $U(\tilde C)-U(C)=-0.00380$. The pruned chain retains floor reflections, chandelier appearance, wall colors, and trim, while removing the broad room description and the conjecture about possible event use; a broad aesthetic summary also remains, so the retained text is not produced by a fixed rule removing every generic statement, and the gain is specific to the encoded pair and edited context.

### Scope and visual provenance

Both displayed edits are direct deletions: retained steps are reproduced verbatim, so they do not independently validate local rewriting. Both shorten reasoning and improve the recorded utility. Verbatim limit:

> "Neither case reports candidate rankings, negative-target similarities, or individual masking scores; consequently, the examples do not establish improved retrieval rank or validate the step-ordering mechanism on their own."

The visual panels are AI-assisted watermark-cleaned illustrations, whereas the reported metrics were computed on the original inputs; the chunk preserves that distinction when reproducing the case pages.

### Token-level credit allocation (qualitative highlights)

Page 23 of the supplied material reproduces three qualitative examples: in the memorandum case the explicit date strings, including 10/10/2010 and October, receive stronger displayed highlights than much of the surrounding description; in the imports case the value 30% is strongly highlighted in both the chart description and the answer; in the lunch-break case emphasis also falls on the low-information assessment and the absence of evidence needed to infer a time. Structural headings are also prominently highlighted, so the visualization does not establish that attribution is confined to task-specific facts.

The supplied PDF remaps relative intensities visible in screenshots: token boundaries and shades are approximate, and numerical credit weights were not provided, so the panels illustrate qualitative variation, not calibrated values of $w_{i,t}$. Neither sequence advantages nor update magnitudes are available, so color intensity alone cannot establish an update's sign or quantify its training effect, and no numerical weights are inferred from the shades.

**Covers:** Algorithm fragment for embeddings $S_+$, $S_-$ (steps 1–24, preceding Appendix C in extraction order); Appendix C.1 Table 6 (MMEB-V2 per-task scores, 78 tasks) and C.2 Qualitative Analysis — Cases 1–2, scope/visual provenance, token-level credit allocation, and the start of the "CoT pruning: motorcycle grounding" case page (paper pp. 18–20 as paginated in the chunk; the motorcycle case text is truncated mid-step-2 at the end of the chunk).
