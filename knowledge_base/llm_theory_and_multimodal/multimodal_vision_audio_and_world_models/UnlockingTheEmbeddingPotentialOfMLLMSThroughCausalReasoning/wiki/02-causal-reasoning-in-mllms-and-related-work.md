> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Causal Reasoning in MLLMs and Related Work
**In one sentence:** CoT methods can produce fluent reasoning that obscures how predictions are made, so this work extends intervention-guided causal analysis to multimodal embeddings by compressing CoTs under a bounded alignment-loss constraint and using embedding perturbations to assign token-level credit for the final representation.
## Key points
- Chain-of-thought prompting, self-consistency, and structured search support explicit reasoning (Wei et al., 2022; Kojima et al., 2022; Wang et al., 2023b; Yao et al., 2023), while verifiable outcome rewards, step supervision, and progress measured by changes in future answer success guide optimization (DeepSeek-AI et al., 2025; Lightman et al., 2024; Wang et al., 2023a; Setlur et al., 2024).
- Fluent CoTs can nevertheless obscure prediction mechanisms, which motivates perturbation-based faithfulness analysis (Turpin et al., 2023; Lanham et al., 2023) rather than trusting the surface reasoning text alone.
- Cited causal approaches mitigate knowledge bias through front-door adjustment (Wu et al., 2024), complete or prune steps through necessity and sufficiency analysis (Yu et al., 2025b), and support correction and credit assignment through localized interventions and intervention-validated information-flow hubs, respectively (Yang et al., 2026; Dong et al., 2026).
- In MLLMs, visual inspection and perception-aware policy optimization strengthen dependence on visual evidence (Wang et al., 2025a,b; Yu et al., 2026), and the authors extend intervention-guided analysis to multimodal embeddings, connecting CoT compression and token credit assignment to reasoning's influence on the final representation.
- A shared backbone produces a direct embedding $z_\theta^D(x)$ at `<disc_emb>` and a generative embedding $z_\theta^G(x,C)$ at `<gen_emb>` after a reasoning trace $C=(s_1,\ldots,s_T)$; both embeddings are $\ell_2$-normalized and retrieval candidates are ranked by dot-product similarity.
- Causal-driven CoT compression freezes the backbone, computes the positive embedding once and reuses it across proposals, prioritizes steps in ascending order of the attention-mask score $\Delta_t^{\mathrm{mask}} = U(C)-U(C;\mathrm{mask}(s_t))$, and accepts an edit only after re-encoding the complete edited chain if the token count falls and positive-alignment loss relative to the original CoT stays within $\epsilon$.
- Joint SFT (Eq. 6) combines the pre-reasoning and post-reasoning contrastive losses with autoregressive CoT imitation as $\mathcal{L}_{\mathrm{SFT}}=\lambda_D\mathcal{L}_{\mathrm{con}}^D+\lambda_G\mathcal{L}_{\mathrm{con}}^G+\lambda_{\mathrm{CoT}}\mathcal{L}_{\mathrm{CoT}}$, so the coefficients balance representation discrimination and reasoning imitation in one update of the shared parameters.
- Causal-credit GRPO perturbs the final generative embedding with Gaussian noise and traces the positive-alignment signal back to reasoning tokens through gradient attribution, redistributing sequence-level advantages so the optimization direction is preserved while update strength is adjusted according to token sensitivity.
---
## Causal Reasoning in MLLMs

> "CoT prompting, self-consistency, and structured search support explicit reasoning (Wei et al., 2022; Kojima et al., 2022; Wang et al., 2023b; Yao et al., 2023), while verifiable outcome rewards, step supervision, and progress measured by changes in future answer success guide optimization (DeepSeek-AI et al., 2025; Lightman et al., 2024; Wang et al., 2023a; Setlur et al., 2024)."

> "Fluent CoTs can nevertheless obscure prediction mechanisms, motivating perturbation-based faithfulness analysis (Turpin et al., 2023; Lanham et al., 2023)."

The chunk positions the method against three causal uses already in the literature:

- **Knowledge-bias mitigation:** front-door adjustment (Wu et al., 2024).
- **Step completion or pruning:** necessity and sufficiency analysis (Yu et al., 2025b).
- **Correction and credit assignment:** localized interventions and intervention-validated information-flow hubs, respectively (Yang et al., 2026; Dong et al., 2026).

For MLLMs specifically, visual inspection and perception-aware policy optimization strengthen dependence on visual evidence (Wang et al., 2025a,b; Yu et al., 2026). The authors' extension is intervention-guided analysis of multimodal embeddings, linking CoT compression and token credit assignment to the influence of reasoning on the final representation.

## Figure 2: Overview of the training framework

![Figure 2](images/source-p4-1.png)

![Figure 2](images/source-p4-2.png)

> "**Figure 2** **Overview of our training framework.** (a) Joint SFT combines contrastive supervision of discriminative and generative embeddings with autoregressive learning on refined CoT traces. (b) Causal-credit GRPO integrates format and retrieval rewards with token-level credit assignment. We perturb the final generative embedding with Gaussian noise and trace the positive-alignment signal back to reasoning tokens through gradient attribution. The resulting weights redistribute sequence-level advantages, preserving their optimization direction while adjusting update strength according to token sensitivity."

## 3 Method

### 3.1 Preliminaries and Overview

**Preliminaries.** Given an instruction-conditioned multimodal input $x$, a shared backbone produces a direct embedding $z_\theta^D(x)$ at `<disc_emb>` and a generative embedding $z_\theta^G(x,C)$ at `<gen_emb>` after a reasoning trace $C=(s_1,\ldots,s_T)$. Both embeddings are $\ell_2$-normalized, and retrieval candidates are ranked by dot-product similarity. For a query $q$ with annotated positive $d_+$, the aim is to improve representation quality through reasoning while reducing redundant computation.

**Overview.** The framework connects supervision refinement and policy optimization through two intervention-guided components (Figure 2):

1. Step-level attention interventions prioritize edits to supervised CoTs, while verification of the complete edited chain retains shorter traces with controlled alignment loss.
2. The refined traces then support joint SFT of direct embeddings, generative embeddings, and autoregressive reasoning.
3. During reinforcement learning, embedding perturbations and gradient attribution estimate token sensitivity to guide credit assignment, while sequence advantages determine the update direction.

### 3.2 Causal-Driven CoT Compression

The goal is to refine supervised reasoning traces by removing low-utility steps while bounding the loss in positive alignment (Figure 3 in the source; no image file for Figure 3 is referenced in this chunk). Given a query $q$, its positive $d_+$, and a CoT $C$, the refinement utility $U(C)$ is defined in Eq. (1) from the generative embedding of $(q,C)$ and the positive $d_+$. The backbone remains frozen throughout data refinement, and the positive embedding is computed once and reused across all interventions and editing proposals.

**Interventional proposal prioritization.** Each step's incremental contribution is estimated by blocking attention from subsequent positions to that step across all language-model layers and attention heads:

$$\Delta_t^{\mathrm{mask}} = U(C) - U(C;\mathrm{mask}(s_t)). \tag{2}$$

Because the intervention preserves the input sequence and fixes the remaining reasoning text, $\Delta_t^{\mathrm{mask}}$ measures the contribution of accessing $s_t$ conditional on the retained context. Negative scores identify steps whose suppression improves positive alignment, whereas near-zero scores identify potential redundancy, so candidates are prioritized in ascending order of $\Delta_t^{\mathrm{mask}}$. Deleting a step also changes sequence length, positional encoding, and subsequent contextualization, so the mask score only guides proposal selection; the effect of each proposed edit is established through a separate forward pass.

**Deletion with constrained local rewriting.** For each selected step, a proposal is constructed by deleting its corresponding text span from the current CoT. Direct deletion is retained whenever the remaining reasoning is coherent. When deletion disrupts anaphoric references, discourse transitions, or explicit dependencies between retained steps, the frozen backbone acts as a constrained local editor: it receives the query, current CoT, and designated deletion, and is instructed to restore continuity through minimal edits while preserving retained facts and step order. Proposals that introduce new factual claims, restore deleted content, or require substantive reconstruction are rejected.

**Verification under cumulative edits.** After each deletion or local rewrite, the complete candidate CoT is re-encoded using the original SFT preprocessing, preserving query instructions, visual inputs, answer segments, and embedding markers. An edit is accepted only if it:

- reduces the reasoning token count;
- satisfies format, coherence, and editing constraints; and
- limits the positive-alignment loss relative to the original CoT to $\epsilon$, i.e. $\tilde{U}(C) \ge U(C)-\epsilon$.

Using the original utility as a fixed reference prevents small degradations from accumulating across accepted edits. Steps are scanned once in the order determined by their original mask scores, applying each proposal to the currently accepted chain; accepted edits update the chain and rejected edits leave it unchanged:

> "Thus, mask scores guide proposal selection, whereas acceptance depends on re-encoding the complete edited chain, accounting for interactions among edits."

### 3.3 Joint Optimization of Reasoning and Embedding

Supervised fine-tuning is formulated as joint optimization of two complementary representation views plus an autoregressive reasoning objective. The pre-reasoning view is read out directly from the input, whereas the post-reasoning view incorporates the intermediate computation expressed by the CoT; supervising both views in retrieval space anchors representation learning to discriminative semantics while allowing reasoning-conditioned refinement.

For a mini-batch of paired inputs $\mathcal{B}=\{(x_i,y_i,c_i)\}_{i=1}^{B}$, where $x_i$ is an instruction-conditioned multimodal query, $y_i$ its positive target, and $c_i$ the reference reasoning trajectory, the two normalized representations are extracted at the designated embedding positions (Eq. 3), with $D$ and $G$ denoting the pre- and post-reasoning readouts:

$$\mathbf{z}_i^D = \mathrm{norm}\big(f_\theta^D(x_i)\big), \qquad \mathbf{z}_i^G = \mathrm{norm}\big(f_\theta^G(x_i,c_i)\big). \tag{3}$$

Let $\mathbf{v}_j^b$ be the normalized candidate representation used by branch $b\in\{D,G\}$. Each branch is independently supervised against the positive target and in-batch negatives with temperature $\tau$ (Eq. 4):

$$\mathcal{L}_{\mathrm{con}}^b = -\frac{1}{B}\sum_{i=1}^{B}\log\frac{\exp(\langle\mathbf{z}_i^b,\mathbf{v}_i^b\rangle/\tau)}{\sum_{j=1}^{B}\exp(\langle\mathbf{z}_i^b,\mathbf{v}_j^b\rangle/\tau)}, \quad b\in\{D,G\}. \tag{4}$$

The pre-reasoning objective establishes a direct discriminative anchor, while the post-reasoning objective shapes the geometry of reasoning-conditioned representations through target–negative separation, preserving retrieval supervision at both stages of semantic computation.

For a reference trajectory $c_i=(c_{i,1},\ldots,c_{i,T_i})$, standard teacher-forced next-token prediction is applied (Eq. 5). Only reasoning tokens contribute to this cross-entropy objective:

$$\mathcal{L}_{\mathrm{CoT}} = -\frac{1}{B}\sum_{i=1}^{B}\frac{1}{T_i}\sum_{t=1}^{T_i}\log p_\theta(c_{i,t}\mid x_i,c_{i,<t}). \tag{5}$$

This supervision transfers the semantic decomposition and inferential structure of the reference trajectories, while the post-reasoning contrastive objective evaluates their resulting representations in retrieval space. The complete SFT objective is (Eq. 6):

$$\mathcal{L}_{\mathrm{SFT}} = \lambda_D\mathcal{L}_{\mathrm{con}}^D + \lambda_G\mathcal{L}_{\mathrm{con}}^G + \lambda_{\mathrm{CoT}}\mathcal{L}_{\mathrm{CoT}}, \tag{6}$$

where the coefficients balance representation discrimination and reasoning imitation, and all three objectives jointly update the shared model parameters.

### 3.4 Reinforcement Learning with Causal-Credit

The stated motivation is that successful retrieval does not establish that the generated reasoning contributes to the final representation: the model may rely primarily on the original input while producing plausible but ineffective reasoning. Broadcasting a terminal reward uniformly across tokens further reinforces useful evidence, redundant descriptions, and semantic interference together, so the authors introduce intervention-guided credit assignment connecting token-level policy updates with the dependence of embedding–positive alignment on the generated reasoning.

**Intervening on the reasoning outcome.** For each input, $G$ responses are sampled and their normalized final embeddings obtained. The retrieval reward combines format validity, positive–negative separation, and improvement over the direct-embedding gap, and rewards are normalized within each group to obtain the sequence advantage $A_i$.

To probe the pathway from reasoning tokens to the embedding outcome, the final embedding is perturbed while keeping the generated trajectory and positive representations fixed (Eq. 7):

$$\tilde{z}_i = \mathrm{norm}(z_i+\epsilon_i), \qquad \epsilon_i\sim\mathcal{N}(0,\sigma^2 I/d). \tag{7}$$

The chunk ends partway through the following definition of $\Delta_i$ (the change in positive alignment under this perturbation), so the remainder of §3.4 is not present in this chunk.

## Table 1 caption fragment

The chunk ends with the caption of Table 1, without the table body or results:

> "**Table 1** Comparison of baseline methods on MMEB-V2. Given the diversity of model backbones, we aggregate results by model size. Models with 2B–3B parameters are categorized as small, while those with 4B–7B parameters are categorized as medium. Methods using dual models or additional data are listed separately. † indicates that for the TTE model, we adopt the student variant to ensure a fair comparison without relying on a large external teacher model. Metrics are abbreviated as follows: CLS (classification), QA (question answering), RET (retrieval), GD (grounding), MRET (moment retrieval), VDR (ViDoRe), VR (VisRAG), and OOD (out-of-domain)."

| Abbreviation | Meaning in the caption |
|---|---|
| CLS | classification |
| QA | question answering |
| RET | retrieval |
| GD | grounding |
| MRET | moment retrieval |
| VDR | ViDoRe |
| VR | VisRAG |
| OOD | out-of-domain |

**Covers:**_related-work paragraph "Causal Reasoning in MLLMs" (CoT prompting, self-consistency, structured search, rewards, and perturbation-based faithfulness), Figure 2 training-framework overview, §3 Method through §3.1 Preliminaries and Overview, §3.2 Causal-Driven CoT Compression (Eqs. 1–2), §3.3 Joint Optimization of Reasoning and Embedding (Eqs. 3–6), §3.4 Reinforcement Learning with Causal-Credit up to Eq. (7) where the chunk truncates, and the Table 1 caption fragment on MMEB-V2 baseline comparison.
