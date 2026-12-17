# **Causal Reasoning in MLLMs.** CoT prompting,

**Causal Reasoning in MLLMs.** CoT prompting, self-consistency, and structured search support explicit reasoning (Wei et al., 2022; Kojima et al., 2022; Wang et al., 2023b; Yao et al., 2023), while verifiable outcome rewards,
step supervision, and progress measured by changes in future answer success guide optimization (DeepSeek-AI
et al., 2025; Lightman et al., 2024; Wang et al., 2023a; Setlur et al., 2024). Fluent CoTs can nevertheless
obscure prediction mechanisms, motivating perturbation-based faithfulness analysis (Turpin et al., 2023;
Lanham et al., 2023). Causal methods mitigate knowledge bias through front-door adjustment (Wu et al.,
2024), complete or prune steps through necessity and sufficiency analysis (Yu et al., 2025b), and support
correction and credit assignment through localized interventions and intervention-validated information-flow
hubs, respectively (Yang et al., 2026; Dong et al., 2026). In MLLMs, visual inspection and perception-aware
policy optimization strengthen dependence on visual evidence (Wang et al., 2025a,b; Yu et al., 2026). Our
method extends intervention-guided analysis to multimodal embeddings, connecting CoT compression and
token credit assignment to reasoning’s influence on the final representation.

**3**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

![](../images/source-p4-1.png)

![](../images/source-p4-2.png)

**Figure 2** **Overview of our training framework.** (a) Joint SFT combines contrastive supervision of discriminative and
generative embeddings with autoregressive learning on refined CoT traces. (b) Causal-credit GRPO integrates format
and retrieval rewards with token-level credit assignment. We perturb the final generative embedding with Gaussian
noise and trace the positive-alignment signal back to reasoning tokens through gradient attribution. The resulting
weights redistribute sequence-level advantages, preserving their optimization direction while adjusting update strength
according to token sensitivity.

##### **3 Method**

**3.1** **Preliminaries and Overview**

**Preliminaries.** Given an instruction-conditioned multimodal input _x_, a shared backbone produces a direct
embedding _zθ_ _[D]_ [(] _[x]_ [)] [at] [<disc_emb>] [and] [a] [generative] [embedding] _[z]_ _θ_ _[G]_ [(] _[x, C]_ [)] [at] [<gen_emb>] [after] [a] [reasoning] [trace]

_C_ = ( _s_ 1 _, . . ., sT_ ). Both embeddings are _ℓ_ 2-normalized, and retrieval candidates are ranked by dot-product
similarity. For a query _q_ with annotated positive _d_ [+], we aim to improve representation quality through
reasoning while reducing redundant computation.

**Overview.** As illustrated in Figure 2, our framework connects supervision refinement and policy optimization
through two intervention-guided components. Step-level attention interventions prioritize edits to supervised
CoTs, while verification of the complete edited chain retains shorter traces with controlled alignment loss.
The refined traces then support joint SFT of direct embeddings, generative embeddings, and autoregressive
reasoning. During reinforcement learning, embedding perturbations and gradient attribution estimate token
sensitivity to guide credit assignment, while sequence advantages determine the update direction.

**3.2** **Causal-Driven CoT Compression**

We refine supervised reasoning traces by removing low-utility steps while bounding the loss in positive

alignment, as illustrated in Figure 3. Given a query _q_, its positive _d_ [+], and a CoT _C_, we define the refinement
utility as

_θ_ _[D]_ [(] _[x]_ [)] [at] [<disc_emb>] [and] [a] [generative] [embedding] _[z]_ _θ_ _[G]_

_θ_ _[G]_ [(] _[q, C]_ [)] _[⊤][z]_ _θ_ _[D]_

_U_ ( _C_ ) = _z_ _[G]_

_θ_ _[D]_ [(] _[d]_ [+][)] _[.]_ (1)

The backbone remains frozen throughout data refinement, and the positive embedding is computed once and
reused across all interventions and editing proposals.

**4**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||

Rank

**Result**

**Figure 3** Causal-driven CoT compression pipeline.

**Interventional** **proposal** **prioritization.** We first estimate each step’s incremental contribution by blocking
attention from subsequent positions to that step across all language-model layers and attention heads:

∆ [mask] _t_ = _U_ ( _C_ ) _−_ _U_ ( _C_ ; mask( _st_ )) _._ (2)

The intervention preserves the input sequence and fixes the remaining reasoning text; consequently, ∆ [mask] _t_

measures the contribution of accessing _st_ conditional on the retained context. Negative scores identify steps
whose suppression improves positive alignment, whereas near-zero scores identify potential redundancy. We
therefore prioritize candidates in ascending order of ∆ [mask] _t_ . Crucially, deleting a step also changes sequence

length, positional encoding, and subsequent contextualization. The mask score thus guides proposal selection,
while the effect of each proposed edit is established through a separate forward pass.

**Deletion** **with** **constrained** **local** **rewriting.** For each selected step, we construct a proposal by deleting its
corresponding text span from the current CoT. Direct deletion is retained whenever the remaining reasoning is
coherent. When deletion disrupts anaphoric references, discourse transitions, or explicit dependencies between
retained steps, we use the frozen backbone as a constrained local editor to repair neighboring spans. The
editor receives the query, current CoT, and designated deletion, and is instructed to restore continuity through
minimal edits while preserving retained facts and step order. Proposals that introduce new factual claims,
restore deleted content, or require substantive reconstruction are rejected.

**Verification under cumulative edits.** After each deletion or local rewrite, we re-encode the complete candidate
CoT using the original SFT preprocessing, preserving query instructions, visual inputs, answer segments,
and embedding markers. We accept an edit only if it reduces the reasoning token count, satisfies format,
coherence, and editing constraints, and limits the positive-alignment loss relative to the original CoT to
_ε_, i.e., _U_ ( _C_ ) _≥_ _U_ ( _C_ ) _−_ _ε_ . Using the original utility as a fixed reference prevents small degradations from

[˜︁]
accumulating across accepted edits. We scan steps once in the order determined by their original mask scores,
applying each proposal to the currently accepted chain. Accepted edits update the chain, while rejected edits
leave it unchanged. Thus, mask scores guide proposal selection, whereas acceptance depends on re-encoding
the complete edited chain, accounting for interactions among edits.

**3.3** **Joint Optimization of Reasoning and Embedding**

We formulate supervised fine-tuning as the joint optimization of two complementary representation views and

an autoregressive reasoning objective. The pre-reasoning view captures instruction-conditioned semantics

**5**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

directly from the input, whereas the post-reasoning view incorporates the intermediate computation expressed
by the CoT. Supervising both views in the retrieval space anchors representation learning to discriminative
semantics while allowing reasoning-conditioned refinement.

Consider a mini-batch of paired inputs _B_ = _{_ ( _xi, yi, ci_ ) _}_ _[B]_ _i_ =1 [,] [where] _[x][i]_ [denotes] [an] [instruction-conditioned]

multimodal query, _yi_ its positive target, and _ci_ the reference reasoning trajectory. From the shared backbone,
we extract two normalized representations at the designated embedding positions:

**z** _[D]_

(︁

_θ_ [(] _[x][i]_ [)]

)︁

_i_ [= norm]

(︁

_f_ _[G]_

_θ_ [(] _[x][i][, c][i]_ [)]

)︁

_,_ (3)

_i_ [= norm]

_f_ _[D]_

_,_ **z** _[G]_

where _D_ and _G_ denote the pre- and post-reasoning readouts, respectively. Let **v** _j_ _[b]_ [be] [the] [normalized] [candidate]

representation used by branch _b_ _∈{D, G}_ . Each branch is independently supervised against the positive
target and in-batch negatives:

_j_ =1 [exp]

_[b]_ _i_ _[,]_ **[ v]** _i_ _[b]_

)︁

_⟨_ **z** _[b]_

(

_[b]_ con [=] _[ −]_ [1]

(︁

_L_ _[b]_

_B_

_B_
∑︂

_i_ =1

exp
log

∑ _B_

_i_ _[b][⟩][/τ]_

_[b]_ _i_ _[,]_ **[ v]** _j_ _[b]_

_j_ _[b][⟩][/τ]_

_,_ _b ∈{D, G},_ (4)
)

_⟨_ **z** _[b]_

where _τ_ is the temperature. The pre-reasoning objective establishes a direct discriminative anchor, while the
post-reasoning objective shapes the geometry of reasoning-conditioned representations through target–negative
separation. Together, they preserve retrieval supervision at both stages of semantic computation.

For a reference trajectory _ci_ = ( _ci,_ 1 _, . . ., ci,Ti_ ), we apply standard teacher-forced next-token prediction:

1
_L_ CoT = _−_ ∑ _B_

_i_ =1 _[T][i]_

_B_
∑︂

_i_ =1

_Ti_
∑︂

_t_ =1

log _pθ_ ( _ci,t_ _| xi, ci,<t_ ) _._ (5)

Only reasoning tokens contribute to this cross-entropy objective. This supervision transfers the semantic
decomposition and inferential structure of the reference trajectories, while the post-reasoning contrastive
objective evaluates their resulting representations in the retrieval space.

The complete SFT objective is

_[D]_ con [+] _[ λ][G][L][G]_

_L_ SFT = _λDL_ _[D]_

_[G]_ con [+] _[ λ]_ [CoT] _[L]_ [CoT] _[,]_ (6)

where the coefficients balance representation discrimination and reasoning imitation. All three objectives
jointly update the shared model parameters. This formulation couples linguistic supervision of intermediate
reasoning with geometric supervision of its representation readout, establishing complementary pathways for
direct semantic encoding and reasoning-conditioned retrieval.

**3.4** **Reinforcement Learning with Causal-Credit**

Successful retrieval does not establish that the generated reasoning contributes to the final representation: the
model may rely primarily on the original input while producing plausible but ineffective reasoning. Broadcasting
a terminal reward uniformly across tokens further reinforces useful evidence, redundant descriptions, and
semantic interference together. We therefore introduce intervention-guided credit assignment to connect
token-level policy updates with the dependence of embedding–positive alignment on the generated reasoning.

**Intervening on the reasoning outcome.** For each input, we sample _G_ responses and obtain their normalized
final embeddings. We retain the retrieval reward combining format validity, positive–negative separation, and
improvement over the direct-embedding gap, and normalize rewards within each group to obtain the sequence
advantage _Ai_ .

To probe the pathway from reasoning tokens to the embedding outcome, we perturb the final embedding
while keeping the generated trajectory and positive representations fixed:

_z_ ˜ _i_ = norm( _zi_ + _ϵi_ ) _,_ _ϵi_ _∼N_ (0 _, σ_ [2] _I/d_ ) _,_

(7)

_i_ _[⊤][d]_ [¯][+][)] _[ −]_ _[z]_ [˜] _i_ _[⊤]_

∆ _i_ = sg( _zi_ _[⊤]_

_i_ _[⊤]_ [sg( ¯] _[d]_ [+][)] _[,]_

**6**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

**Table 1** Comparison of baseline methods on MMEB-V2. Given the diversity of model backbones, we aggregate results
by model size. Models with 2B–3B parameters are categorized as small, while those with 4B–7B parameters are
categorized as medium. Methods using dual models or additional data are listed separately. _†_ indicates that for the
TTE model, we adopt the student variant to ensure a fair comparison without relying on a large external teacher model.
Metrics are abbreviated as follows: CLS (classification), QA (question answering), RET (retrieval), GD (grounding),
MRET (moment retrieval), VDR (ViDoRe), VR (VisRAG), and OOD (out-of-domain).
