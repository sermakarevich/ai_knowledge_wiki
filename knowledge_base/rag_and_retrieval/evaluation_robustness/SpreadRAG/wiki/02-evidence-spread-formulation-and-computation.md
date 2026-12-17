> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evidence Spread: Formulation and Computation
**In one sentence:** Evidence spread $\rho(E_q)$ is the smallest angular radius of a spherical cap covering all gold passages — minimized by a geometry-determined center direction $\mathbf{u}_\star$ — and SpreadRAG is built to vary that radius broadly within each evidence count $m$ so its effect on retrieval can be isolated from $m$ and from distractor competition.

## Key points
- A minimizer $\mathbf{u}_\star$ is the center direction of a minimum enclosing spherical cap (Welzl 1991; Bădoiu and Clarkson 2003): it minimizes the largest angular deviation from the gold passages, is determined solely by their geometry, and $\rho(E_q)$ therefore characterizes the smallest radius with which a single vector can cover the complete gold set.
- Computation uses the minimum-norm point in the convex hull of the gold embeddings (Wolfe 1976): with $\mathbf{V}=[\mathbf{v}_1,\ldots,\mathbf{v}_m]\in\mathbb{R}^{p\times m}$ and simplex $\Delta_m=\{\boldsymbol{\alpha}\in\mathbb{R}^m_+:\mathbf{1}^\top\boldsymbol{\alpha}=1\}$, $\boldsymbol{\alpha}_\star\in\arg\min_{\boldsymbol{\alpha}\in\Delta_m}\|\mathbf{V}\boldsymbol{\alpha}\|_2^2$ and $\mathbf{c}_\star=\mathbf{V}\boldsymbol{\alpha}_\star$ (Eq. 3).
- When $\rho(E_q)<\pi/2$, the minimum-radius center is $\mathbf{u}_\star=\mathbf{c}_\star/\|\mathbf{c}_\star\|_2$; if $\|\mathbf{c}_\star\|_2\approx 0$, Eq. (2) is optimized directly on the unit sphere instead, and the reported $\hat{\rho}(E_q)=\arccos\left(\min_{i\in[m]}(\mathbf{u}_\star)^\top\mathbf{v}_i\right)$ (Eq. 4) ensures the reported cap covers the complete gold set.
- For a learned query vector $\mathbf{q}$, the worst-case angular distance to gold is $r_q=\max_{i\in[m]}\arccos(\mathbf{q}^\top\mathbf{v}_i)$ (Eq. 5), so $r_q\ge\rho(E_q)$ because $\rho$ is minimized over all unit directions; aligning $\mathbf{q}$ with $\mathbf{u}_\star$ minimizes worst-case distance but need not maximize Recall@$K$, because the spread objective ignores distractor locations.
- With $C_q$ the number of distractors ranked ahead of the least similar gold passage (Eq. 6), Recall@$K(\mathbf{q})=1\iff C_q\le K-m$ (Eq. 7, ignoring score ties): spread captures the minimum geometric coverage burden on a single query vector, but actual retrieval also depends on the learned query direction and distractor competition, so large spread is not by itself sufficient for retrieval failure.
- SpreadRAG provides broad variation in $\rho(E_q)$ within each evidence count $m=|E_q|$ — rather than reproducing the natural distribution of existing benchmarks — with 31,089 queries over a fixed 369,281-passage corpus, each query paired with $m\in\{2,\ldots,7\}$ gold passages drawn from distinct Wikipedia articles.
- Passage selection (Step 1) combines uniform random sampling with high-spread mining, stratified within each $m$, producing 69,459 provisional evidence sets spanning approximately $2^\circ$–$64^\circ$ (5th–95th-percentile range of about $25^\circ$ within every $m$; attainable upper range rising from approximately $48^\circ$ at $m=2$ to $64^\circ$ at $m=7$), without using query text or retrieval outcomes; after validation $\mathrm{corr}(\rho,m)=0.54$, so primary analyses compare spread levels within fixed $m$.
- Steps 2–3 fix the geometry before wording and labels are checked: Qwen3.5-27B generates one natural, self-contained multi-hop question requiring all $m$ passages, then two-sided validation discards (never repairs) queries with valid-but-unlabeled evidence (false negatives) or labeled passages that do not support the question (false positives), leaving the 31,089 released queries.

---
## Computing evidence spread

A minimizer $\mathbf{u}_\star$ is the center direction of a minimum enclosing spherical cap. It minimizes the largest angular deviation from the gold passages and is determined solely by their geometry. Consequently, $\rho(E_q)$ characterizes the smallest radius with which a single vector can cover the complete gold set.

Let $\mathbf{V}=[\mathbf{v}_1,\ldots,\mathbf{v}_m]\in\mathbb{R}^{p\times m}$ and $\Delta_m=\{\boldsymbol{\alpha}\in\mathbb{R}^m_+:\mathbf{1}^\top\boldsymbol{\alpha}=1\}$. The computation finds the minimum-norm point in the convex hull of the gold embeddings (Wolfe 1976):

$$\boldsymbol{\alpha}_\star \in \arg\min_{\boldsymbol{\alpha}\in\Delta_m} \|\mathbf{V}\boldsymbol{\alpha}\|_2^2, \qquad \mathbf{c}_\star=\mathbf{V}\boldsymbol{\alpha}_\star. \tag{3}$$

When $\rho(E_q)<\pi/2$, a minimum-radius center is $\mathbf{u}_\star=\mathbf{c}_\star/\|\mathbf{c}_\star\|_2$. If $\|\mathbf{c}_\star\|_2\approx 0$, Eq. (2) is instead optimized directly on the unit sphere. The reported quantity is

$$\hat{\rho}(E_q)=\arccos\left(\min_{i\in[m]}(\mathbf{u}_\star)^\top\mathbf{v}_i\right), \tag{4}$$

which ensures that the reported cap covers the complete gold set.

## Connection to top-$K$ retrieval

For the learned query vector, define

$$r_q=\max_{i\in[m]}\arccos(\mathbf{q}^\top\mathbf{v}_i). \tag{5}$$

Since $\rho(E_q)$ is minimized over all unit directions, $r_q\ge\rho(E_q)$. Aligning the query with a minimum-radius center would minimize its worst-case distance to the gold passages. However, this need not maximize Recall@$K$, because the spread objective does not consider the locations of distractors.

Let $C_q$ be the number of distractors ranked ahead of the least similar gold passage (Eq. 6). Ignoring score ties,

$$\text{Recall@}K(\mathbf{q})=1 \iff C_q\le K-m. \tag{7}$$

Evidence spread therefore captures the minimum geometric coverage burden imposed on a single query vector. Actual retrieval additionally depends on the learned query direction and distractor competition, so large spread is not by itself sufficient for retrieval failure.

## Constructing SpreadRAG

SpreadRAG is designed for controlled analysis of the spread–recall relationship. Rather than reproducing the natural distribution of existing benchmarks, it provides broad variation in $\rho(E_q)$ (Eq. 2) within each evidence count $m=|E_q|$, supporting comparisons across spread levels while holding the number of required passages fixed.

The benchmark contains **31,089** queries over a fixed **369,281**-passage corpus. Each query is paired with $m\in\{2,\ldots,7\}$ gold passages drawn from distinct Wikipedia articles. Construction proceeds in three stages: geometry-based passage-set selection, multi-hop query generation, and two-sided evidence validation. Passage selection uses neither query text nor retrieval outcomes, and later stages do not modify the selected evidence geometry.

**Figure 2** (described in the chunk) compares query counts across evidence-spread bins: existing benchmarks concentrate at low-to-moderate spread and contain few examples in the shaded high-spread region ($\rho(E_q)\ge 55^\circ$), with few queries beyond $\rho\approx45^\circ$ and nearly empty coverage above $55^\circ$ under the same encoder, whereas SpreadRAG retains compact cases while providing substantial coverage of the upper tail.

![Constructing SpreadRAG in three steps](images/source-p4-1.png)

*Figure 3, as captioned in the chunk: Step 1 selects passage sets with broad spread variation within each evidence count, combining random sampling with high-spread mining. Step 2 expresses each fixed evidence set as a coherent, natural multi-hop question requiring all selected passages. Step 3 removes queries with valid but unlabeled evidence or labeled passages that do not support the question. Rejected examples are discarded rather than repaired.*

| Stage | Mechanism | Fixed / not changed |
|---|---|---|
| Step 1: Spread-controlled evidence selection | Random sampling + high-spread mining, stratified within each $m$; 69,459 provisional sets | Geometry fixed before any query text exists |
| Step 2: Multi-hop query generation | Qwen3.5-27B writes one question requiring all $m$ passages | $m$ and construction-time $\rho(E_q)$ cannot be altered by wording |
| Step 3: Two-sided validation | False-negative and false-positive judges; discard, never repair | Leaves 31,089 released queries |

### Step 1: Spread-Controlled Evidence Selection

The 20231101.en Wikipedia snapshot is processed by removing boilerplate and short pages and chunking articles at paragraph boundaries, yielding **463,437** passages. A curated **400-topic** taxonomy provides a diverse source pool, while article identity enforces at most one passage per evidence set and supports the later audit of same-article alternatives. After exact- and near-duplicate canonicalization, the released gold passages and retained distractors form the fixed **369,281**-passage evaluation corpus.

Eligible passages are embedded using Qwen3-Embedding-4B, and candidate sets are constructed separately for each $m$. Uniform random sampling yields few highly dispersed sets, whereas selecting only the most dispersed sets would remove compact controls and narrow the benchmark to extreme cases. Combining random sampling with high-spread mining and stratifying selection within each evidence count produces **69,459** provisional evidence sets without using query text or retrieval performance.

The selected sets span approximately $2^\circ$–$64^\circ$, with a 5th–95th-percentile range of about $25^\circ$ within every $m$. The attainable upper range nevertheless increases with evidence count, from approximately $48^\circ$ at $m=2$ to $64^\circ$ at $m=7$. After validation, $\mathrm{corr}(\rho,m)=0.54$; accordingly, primary analyses compare spread levels within fixed values of $m$ rather than treating pooled spread as independent of evidence count.

### Step 2: Multi-Hop Query Generation

For each selected passage set, Qwen3.5-27B generates one natural, self-contained question whose answer requires combining facts supported by all $m$ passages. The prompt asks the model to express the passages as a single coherent information need rather than mechanically concatenating their facts or listing independent sub-questions, and to preserve the specific entities, relations, and qualifiers supported by the evidence.

This formulation is intended to make the question read as an ordinary information-seeking query, without exposing the number or structure of its source passages. An automatic validator rejects malformed outputs, flat enumerations, and questions that can be answered by treating each passage as an independent item, favoring compositional questions whose evidence requirements are integrated into a unified semantic request.

Because passage-set selection precedes query generation, the generated wording cannot alter $m$ or the construction-time value of $\rho(E_q)$. Query generation therefore adapts a natural question to a fixed evidence set rather than selecting evidence to match a generated query.

### Step 3: Two-Sided Validation

Generated questions may introduce two complementary evidence-label errors. A valid passage omitted from the gold set would be counted as an incorrect retrieval (evidence-label *false negative*), whereas a labeled passage that does not support the question would make complete gold-set retrieval an invalid target (evidence-label *false positive*). Each query is validated in both directions:

- The **false-negative judge** searches outside the provisional gold set for valid but unlabeled alternatives, with particular attention to sibling passages from the same article. An alternative is accepted only when it supports the specific fact requested from the corresponding gold passage, including its relevant entities, relations, and qualifiers; topical similarity alone is insufficient.
- The **false-positive judge** separately examines every labeled passage and rejects a query when any passage is irrelevant, fails to support the requested fact, or refers to an incorrect entity instance, year, edition, or scope.

A query is discarded when either judge confirms an error. Rejected examples are not repaired by rewriting the question or modifying the evidence set, since doing so could change the geometry established during passage selection. This leaves the **31,089** released queries, and because evidence selection is independent of retrieval scores and validation only removes invalid examples, no stage adapts the benchmark to the rankings of an evaluated retriever.

## Empirical Analysis

The analysis evaluates whether evidence spread is associated with lower retrieval recall, whether this relationship strengthens as the distractor corpus grows, and whether model-side or multi-query interventions reduce the resulting gap, then examines whether missing passages propagate to answer generation.

**Experimental setup.** Unless stated otherwise, experiments use all **31,089** SpreadRAG queries and the full corpus of **369,281** passages, with $m=|E_q|\in\{2,\ldots,7\}$ (mean **4.24**). Every passage is scored exactly rather than using an approximate nearest-neighbor index, so Recall@$K$ reflects the ranking induced by the retriever without approximation error. Qwen3-Embedding-4B (Zhang et al. 2025) is the default dense encoder; the main trends are replicated with Nemotron 3-Embed-1B (NVIDIA 2026), which was not used in benchmark construction, with 8 additional embedding models reported in the appendix. For a single encoder, angular spread is reported in degrees; for comparisons across encoders, equal-count spread percentiles account for differences in absolute angular scale.

### Retrieval Performance Across Evidence Spread

**Evidence spread across benchmarks.** Figure 4 shows a consistent negative relationship between evidence spread and Recall@20 within each benchmark — Recall@20 decreases with evidence spread within SpreadRAG and existing multi-hop benchmarks, and SpreadRAG extends this analysis into a high-spread regime that existing datasets scarcely cover. Because the datasets differ in query style, corpus composition, and overall difficulty, absolute recall levels and magnitudes of decline are not compared across benchmarks; the relevant comparison is within each dataset under the same retriever, where more dispersed gold passages recover a smaller fraction of the required passages within a fixed top-$K$ budget. Existing benchmarks establish this pattern in naturalistic data, while SpreadRAG provides dense coverage of the high-spread range in which prior datasets offer little resolution.

**Evidence spread at fixed evidence count.** Figure 5 controls for the confound that larger gold sets are both harder to retrieve and more likely to have high spread, by analyzing each evidence count separately: Recall@20 declines with spread for every $m\in\{2,\ldots,7\}$. *(The chunk ends mid-caption of Figure 5, at “…showing that the”.)*

**Covers:** Minimizer $\mathbf{u}_\star$ and computation of evidence spread (Eqs. 2–7); connection to top-$K$ retrieval; Constructing SpreadRAG Steps 1–3 (Figures 2–3, 69,459 provisional sets → 31,089 queries); Empirical Analysis setup and start of Retrieval Performance Across Evidence Spread (Figure 4, Figure 5 caption truncated in chunk).
