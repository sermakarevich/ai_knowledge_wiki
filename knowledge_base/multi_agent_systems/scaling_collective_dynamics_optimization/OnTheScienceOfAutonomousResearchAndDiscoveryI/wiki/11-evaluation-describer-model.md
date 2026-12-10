[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation: describer-model description embeddings
**In one sentence:** Natural-language descriptions of bin-packing programs (Muse Spark 1.3 at medium effort, five descriptions per program) separate algorithm classes far better than source-code representations, with separation saturating by about five descriptions and no gain from verifier-based revision.
## Key points
- The describer is instructed to write ten independent descriptions per benchmark program using the describer instruction (Prompt B.1.2) with bin-packing task context and program interface (Prompt B.1.1); every description is embedded with DRAMA-1B and program pairs are compared by description similarity.
- Separation is measured by mean cosine separation — mean same-class similarity minus mean other-class similarity — and by pairwise accuracy, the fraction of programs classified to the correct class (correct when separation > 0).
- Description embeddings reach 0.528 mean separation and 99.7% pairwise accuracy (DRAMA-1B) and 0.572 / 99.7% (CodeRankEmbed), versus TF-IDF on code at 0.066 / 82.9%, CodeRankEmbed on code at 0.227 / 84.8%, and DRAMA-1B on code at 0.204 / 88.1%.
- With either embedding model, descriptions separate classes more than twice as well as code by mean cosine separation, so the gap comes from the descriptions, not the embedder.
- For Muse Spark 1.3, Claude Opus 5.5 and GPT-5.5, mean separation grows quickly to about n_des = 5 and slowly after; pairwise accuracy exceeds 99% from n_des = 3 except GPT-5.5 at low effort (~98%).
- Muse Spark 1.3 and Claude Opus 5.5 separate about equally and reasoning effort matters little, but Claude Opus 5.5 uses about nine times more tokens than Muse Spark 1.3 at medium effort for the same n_des, so the work uses Muse Spark 1.3 at medium effort with n_des = 5.
- Verifying descriptions (verifier checks factual support and instruction-following, describer revises up to ten times, otherwise regenerated) leaves separation and accuracy almost unchanged while roughly tripling tokens, so descriptions are not verified.
- The general description of Prompt B.1.2 separates algorithm classes best, ahead of algorithm-only, implementation-only, and raw code.
---
## Evaluation setup
**Covers:** Evaluation opening — describer instruction and embedding comparison

> "A good describer gives programs of the same class more similar descriptions than programs of different classes."

- The describer model writes ten independent descriptions of every benchmark program (later ablated over n_des = 1–10), using Prompt B.1.2 with bin-packing task context and program interface (Prompt B.1.1).
- Every description is embedded with DRAMA-1B (Section B.1); each pair of programs is compared by the similarity of their descriptions.

## Separation metrics
**Covers:** Mean cosine separation and pairwise accuracy, Equation (41)

- For program `x` of class `C` versus another class `C'`:

  Δ(x, C') = mean similarity of x to other programs of C minus mean similarity of x to programs of C'.

- Similarity `s(x,y)` is the cosine similarity of mean description embeddings `ē(x)` and `ē(y)`, each centered on the mean `μ` of all description embeddings of the bin-packing benchmark:

  s(x,y) = cos(ē(x) − μ, ē(y) − μ), with ē(x) = (1/n_des) Σ_m e_m(x).

- Δ is large and positive when `x` is closer to its own class than to `C'`; mean cosine separation averages Δ over all programs and class pairs.
- Pairwise accuracy classifies each `x` between its own class and each other class `C'` by average similarity; it is correct when Δ(x,C') > 0, averaged over all programs and other classes.

## Lexical and code-embedding baselines
**Covers:** Table 2 — description embeddings versus TF-IDF and code embeddings

| Representation | Mean cosine separation | Pairwise accuracy (%) |
|---|---|---|
| DRAMA-1B on descriptions | 0.528 | 99.7 |
| CodeRankEmbed on descriptions | 0.572 | 99.7 |
| TF-IDF on code | 0.066 | 82.9 |
| CodeRankEmbed on code | 0.227 | 84.8 |
| DRAMA-1B on code | 0.204 | 88.1 |

Table notes from the chunk: descriptions generated with Muse Spark 1.3 at medium effort, n_des = 5 per program; descriptions and code each embedded with DRAMA-1B or CodeRankEmbed; TF-IDF is the lexical baseline.

- TF-IDF represents a program by counts of its Python tokens (comments and layout removed), weighted by token rarity across the 70 programs; two programs are similar when they share tokens.
- The second baseline embeds source code directly with CodeRankEmbed, an embedding model trained for code retrieval.
- Cross-embedding check: descriptions with CodeRankEmbed reach 0.57 / 99.7%; code with DRAMA-1B reaches 0.20 / 88% — with either embedder, descriptions separate more than twice as well as code.

## Describer models and number of descriptions
**Covers:** Figure 18 discussion — Muse Spark 1.3 vs Claude Opus 5.5 vs GPT-5.5, n_des and cost

- Figure 18 compares Muse Spark 1.3, Claude Opus 5.5 and GPT-5.5 at different reasoning levels.
- Mean separation grows quickly with descriptions per program up to about n_des = 5 and more slowly beyond; averaging more descriptions reduces single-description noise so same-class programs move closer together.
- Pairwise accuracy saturates earlier: above 99% from n_des = 3 for every describer except GPT-5.5 at low effort, which levels off near 98%.
- Muse Spark 1.3 and Claude Opus 5.5 separate about equally; reasoning effort matters little for them; GPT-5.5 is almost as good at high effort but clearly worse at low effort.
- Cost differs strongly: for the same n_des, Claude Opus 5.5 uses about nine times more tokens than Muse Spark 1.3 at medium effort, so at equal cost Muse Spark 1.3 and GPT-5.5 separate much better.
- Decision: use Muse Spark 1.3 at medium effort with n_des = 5 for all descriptions in the work.

## Verification
**Covers:** Verifier–reviser loop and Figure 19

- A generated description may deviate from the instruction or include claims unsupported by the code.
- Variant tested: a verifier model (Prompts B.2.1 and B.2.2) checks factual support by the code and instruction-following; if rejected, the review goes back to the describer, which revises (Prompts B.2.3 and B.2.4); still rejected after ten revisions, the description is discarded and generated again, so every description is approved.
- Result: verifying and revising does not improve bin-packing performance — for Muse Spark 1.3 at medium effort, separation and accuracy are almost the same with and without verification, while verification roughly triples tokens; other describer models behave the same way.
- Decision: descriptions are not verified, to reduce computational cost.

![Figure 19a: mean cosine separation vs descriptions per program, verified vs unverified](images/source-p50-1.png)
![Figure 19b: mean cosine separation vs total tokens, verified vs unverified](images/source-p50-2.png)
![Figure 19c: pairwise accuracy vs descriptions per program, verified vs unverified](images/source-p50-3.png)
![Figure 19d: pairwise accuracy vs total tokens, verified vs unverified](images/source-p50-4.png)
**Figure 19.** *"Verification barely changes the performance on the bin packing benchmark. Mean cosine separation (a, b) and pairwise accuracy (c, d) of Muse Spark 1.3 at medium effort against the number of descriptions per program n_des (a, c) and against the total tokens (b, d), for descriptions verified and revised until approved (solid lines and filled markers, Prompts B.2.1 and B.2.3) and without verification (dashed lines and open markers)."*

## Description prompt and later appendix material in this chunk
**Covers:** Description-prompt comparison; Sections B.3–B.4 (semantic memory, clustering, diversity prompt and temperature) as present in chunk

- General description (Prompt B.1.2) separates algorithm classes best, ahead of algorithm-only descriptions, implementation-only descriptions, and raw-code embeddings; it is used throughout.
- B.3 restates semantic (agent-identity) memory: mean same-agent distance D_self versus cross-agent distance D_cross at waiting time t_w and lag t, with memory M = (D_cross − D_self)/D_cross, equal to one at zero lag and decaying when an agent is no closer to its own past than to others; relaxation time τ_r is the smallest lag with M = 1/2.
- B.3 reference-set note: Metropolis x_i(t) is the current program after the acceptance decision; IID x_i(t) is the program generated at step t; embeddings are centered on the first programs of IID and T = 0 Metropolis trajectories (diversity-prompt programs centered on that prompt's first programs).
- Figure 20 (15 panels in chunk, not embedded here): IID semantic distance stays at d_sem ≈ 1 at all times with and without the Diversity prompt; Metropolis curves lie well below.
- B.4 clustering: program vectors are mean description embeddings normalized around the set mean (Equation 42), clustered with k-means (best of ten initializations); cluster separation S(κ) (Equation 43, Rousseeuw 1987) peaks at the seven algorithm classes for six of seven describer models (κ = 8 for Claude Opus 5.5 at low effort).
- Cluster naming: each cluster is represented by 40 random programs (two of five descriptions each); GPT-6.1 Sol at high effort names all κ clusters in one call with two-to-four-word names plus one-to-two distinguishing sentences, given task and cluster sizes but not rewards.
- Diversity-prompt example: Claude Opus 5.5 bin-packing programs fall into Conservative Best-Fit, Sequential Score Differencing and Guarded Best-Fit; without the prompt 91% are Conservative Best-Fit, with it 80% are Sequential Score Differencing, 11% Guarded Best-Fit (vs 0.5% without), 10% Conservative Best-Fit.
- Temperature example: bin-packing walkers change cluster 3.6 times on average at T = 0, 7.3 at T = 0.2, 20 at T = 0.8 (all clusters visited by every walker at T = 0.8 vs 6 of 32 at T = 0); square-matrix-multiplication walkers change 1.1 / 44 / 34 times at T = 0 / 0.2 / 0.8, with all 32 T = 0 walkers ending in Pre-split BF16 GEMM.
