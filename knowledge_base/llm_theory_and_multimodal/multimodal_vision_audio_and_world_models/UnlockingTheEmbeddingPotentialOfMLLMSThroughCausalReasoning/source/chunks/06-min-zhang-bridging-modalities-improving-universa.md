# Min Zhang. Bridging Modalities: Improving Universal

Min Zhang. Bridging Modalities: Improving Universal Multimodal Retrieval by Multimodal Large Language Models.
In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vision_ _and_ _Pattern_ _Recognition_, pages 9274–9285, June
2025. URL [https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Bridging_Modalities_Improving_](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Bridging_Modalities_Improving_Universal_Multimodal_Retrieval_by_Multimodal_Large_Language_CVPR_2025_paper.html)
[Universal_Multimodal_Retrieval_by_Multimodal_Large_Language_CVPR_2025_paper.html.](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Bridging_Modalities_Improving_Universal_Multimodal_Retrieval_by_Multimodal_Large_Language_CVPR_2025_paper.html) Introduces the General Multimodal Embedder (GME); first posted on arXiv in 2024.

Bin Zhu, Bin Lin, Munan Ning, Yang Yan, Jiaxi Cui, HongFa Wang, Yatian Pang, Wenhao Jiang, Junwu Zhang,

Zongwei Li, Wancai Zhang, Zhifeng Li, Wei Liu, and Li Yuan. LanguageBind: Extending Video-Language Pretraining
to N-modality by Language-based Semantic Alignment, October 2023. URL [https://arxiv.org/abs/2310.01852.](https://arxiv.org/abs/2310.01852)

**14**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

##### **A Data**

This section details the CoT compression procedure, data-refinement prompts, and final training-data
composition. All embedding readouts are _ℓ_ 2-normalized. We define _U_ ( _C_ ) = _z_ _[G]_ [(] _[q, C]_ [)] _[⊤][z][D]_ [(] _[d]_ [+][)] [and] [use] _[L]_ [(] _[C]_ [)]

_θ_ _[G]_ [(] _[q, C]_ [)] _[⊤][z]_ _θ_ _[D]_

composition. All embedding readouts are _ℓ_ 2-normalized. We define _U_ ( _C_ ) = _zθ_ _[G]_ [(] _[q, C]_ [)] _[⊤][z]_ _θ_ _[D]_ [(] _[d]_ [+][)] [and] [use] _[L]_ [(] _[C]_ [)]

to count reasoning tokens with the backbone tokenizer.

**A.1** **Causal-Driven CoT Compression**

Algorithm 1 uses the original step-masking scores only to order proposals. Masking blocks attention from
subsequent positions to the designated step across all language-model layers and heads, while preserving
sequence length and the remaining text. This score is evaluated on the fixed supervised trace, without
resampling a continuation. Each edited chain is independently re-encoded with the original SFT preprocessing.
Both direct deletions and locally repaired proposals must strictly reduce reasoning length and satisfy the same
utility bound against the fixed original chain.

**Algorithm** **1** Causal-Driven CoT Compression

**Require:** Frozen backbone _θ_ ; query _q_ ; positive _d_ [+] ; segmented CoT _C_ = ( _s_ 1 _, . . ., sT_ ); tolerance _ε_ _≥_ 0;

accepted-deletion budget _K_ _≥_ 0
1: Cache _zθ_ _[D]_ [(] _[d]_ [+][)][;] _[u]_ [0] _[←]_ _[U]_ [(] _[C]_ [)]
2: **for** _t_ = 1 **to** _T_ **do**
3: ∆ [mask] _t_ _←_ _u_ 0 _−_ _U_ ( _C_ ; mask( _st_ ))

4: **end** **for**
5: _O_ _←_ argsort _t_ ∆ _t_ [mask] (ascending)

6: _C_ _←_ _C_ ; _k_ _←_ 0

[˜︁]
7: **for** each original step identity _t ∈O_ **do**
8: **if** _k_ _< K_ and step _t_ is still present in _C_ **then**

[˜︁]
9: _C_ _[′]_ _←_ delete( _C, t_ )

[˜︁]
10: **if** deletion disrupts references or discourse **then**

11: _C_ _[′]_ _←_ LocalRepair( _q,_ _C, C_ _[′]_ _, t_ )

[˜︁]
12: **end** **if**
13: **if** _L_ ( _C_ _[′]_ ) _< L_ ( _C_ ) and ValidEdit( _C, C_ _[′]_ _, t_ ) **then**

[˜︁] [˜︁]
14: _u_ _[′]_ _←_ _U_ ( _C_ _[′]_ ) _▷_ full-chain re-encoding
15: **if** _u_ _[′]_ _≥_ _u_ 0 _−_ _ε_ **then**

16: _C_ ˜︁ _←_ _C_ _[′]_ ; _k_ _←_ _k_ + 1
17: Update retained step spans and identities
18: **end** **if**
19: **end** **if**
20: **end** **if**
21: **end** **for**

22: **return** _C_

[˜]

LocalRepair uses the frozen backbone to repair only the spans adjacent to the deletion. ValidEdit requires
well-formed, coherent reasoning, unchanged non-reasoning inputs and markers, preserved retained facts and
order, and no new facts or restoration of deleted content. A failed repair or invalid proposal is rejected.
Retained step identities are tracked through local edits; scores are not recomputed. Rejection leaves the
accepted chain unchanged. Consequently, every accepted state satisfies _U_ ( _C_ [˜︁] ) _≥_ _u_ 0 _−_ _ε_, without accumulating
a separate tolerance for each edit. This bounds positive-alignment loss on the refinement pair; it does not
guarantee unchanged retrieval ranks or downstream benchmark scores.

**A.2** **Data Refinement Prompts**

We use the following instruction for local repair after deleting a reasoning step. TARGET denotes the remaining

reasoning chain supplied to the editor.

**15**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

**Table 5** Final training-data composition. Counts refer to retained training pairs; modality denotes the query–target
mapping.

Dataset Final count Modality

_Image-based_ _(MMEB-Train)_
A-OKVQA 15,304 Text-Image _→_ Text
CIRR 22,189 Text-Image _→_ Text-Image
ChartQA 25,479 Text-Image _→_ Text
DocVQA 37,049 Text-Image _→_ Text
HatefulMemes 7,352 Text-Image _→_ Text
ImageNet-1K 43,607 Text-Image _→_ Text
InfographicsVQA 21,059 Text-Image _→_ Text
MSCOCO 23,417 Text-Image _→_ Text-Image
MSCOCO-i2t 44,630 Text-Image _→_ Text
MSCOCO-t2i 43,229 Text _→_ Text-Image
N24News 40,960 Text-Image _→_ Text
NIGHTS 12,615 Text-Image _→_ Text-Image
OK-VQA 8,022 Text-Image _→_ Text
SUN397 18,879 Text-Image _→_ Text
VOC2007 6,456 Text-Image _→_ Text
Visual7W 44,382 Text-Image _→_ Text
VisDial 39,557 Text _→_ Text-Image
VisualNews-i2t 41,177 Text-Image _→_ Text
VisualNews-t2i 39,823 Text _→_ Text-Image
WebQA 12,978 Text _→_ Text-Image
_Video-based_ _(LLaVA-Hound)_
Caption Retrieval 232,044 Video _→_ Text
Video QA 207,829 Video-Text _→_ Text
Video Retrieval 244,327 Text _→_ Video
_Document-based_
ViDoRe 90,415 Text-Image _→_ Text
VisRAG 81,086 Text _→_ Image

**Image-based** **548,164** Image-centric
**Video-based** **684,200** Video-centric
**Document-based** **171,501** Document-centric
**Total** **1,403,865** Multimodal

Repair only local transitions/pronouns in TARGET after pruning. Preserve its factual claims.
Do not reconstruct deleted information.

**A.3** **Final Training-Data Composition**

Table 5 lists the final number of training pairs and the query–target modality for each data source. The table
reports retained counts only.

##### **B Training Parameters**

**B.1** **CoT Compression**

We use a frozen SFT-initialized backbone to score and verify edits. Step interventions mask attention across

all language-model layers and heads. The positive-alignment tolerance is _ε_ = 0 _._ 005, and the budget permits
at most _K_ = 8 accepted deletions per trace. Original mask scores determine a single ascending-order scan.
Local rewriting repairs only neighboring spans, preserves retained facts and order, and introduces no new
facts. Every accepted proposal must shorten the reasoning and satisfy the fixed-reference utility constraint in
Algorithm 1.

**16**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

**B.2** **Joint Supervised Fine-Tuning**

We use Qwen2-VL-2B-Instruct and Qwen2-VL-7B-Instruct as backbones. Joint SFT runs for one epoch on the

retained multimodal pairs in Table 5, using AdamW with a learning rate of 5 _×_ 10 _[−]_ [5], an effective batch size of
512, a cosine learning-rate schedule, and a warmup ratio of 0.03. The loss weights are _λD_ = _λG_ = _λ_ CoT = 1 _._ 0,
with contrastive temperature _τ_ = 0 _._ 02. The maximum sequence length is 12,288 tokens, and the image pixel
budget ranges from 768 to 2,359,296. We uniformly sample eight frames per video. Training uses bfloat16,
DeepSpeed ZeRO-3, and gradient checkpointing; the vision encoder is frozen.

**B.3** **Causal-Credit GRPO**

GRPO runs for one epoch on approximately 15K samples, equally drawn from image, video, and visualdocument tasks. We sample _G_ = 8 responses per input with temperature 1.0 and a maximum generation length
of 1,024 tokens. The learning rate is 10 _[−]_ [6], with a per-device batch size of eight and two gradient-accumulation
steps. The lower and upper clipping thresholds are ( _ϵl, ϵh_ ) = (0 _._ 2 _,_ 0 _._ 28), and the KL coefficient is _β_ = 0 _._ 04.
We use noise scale _σ_ = 0 _._ 05 and gradient _×_ input attribution. Credit weights are normalized to mean one over

eligible positions and detached before policy optimization. Experiments use 16 A800 GPUs.

**B.4** **Reward Definitions**

For one encoding direction, let _S_ [+] and _S_ _[−]_ be nonempty sets of fixed, normalized positive and negative target
embeddings. Define their arithmetic means as _d_ [¯][+] = _|S_ [+] _|_ _[−]_ [1][ ∑︁] [+] _[ s]_ [and] _[d]_ [¯] _[−]_ [=] _[ |][S][−][|][−]_ [1][ ∑︁] _[−]_ _[s]_ [;] [these] [mean]

_s∈S_ [+] _[ s]_ [and] _[d]_ [¯] _[−]_ [=] _[ |][S][−][|][−]_ [1][ ∑︁]

embeddings. Define their arithmetic means as _d_ [¯][+] = _|S_ [+] _|_ _[−]_ [1][ ∑︁] _s∈S_ [+] _[ s]_ [and] _[d]_ [¯] _[−]_ [=] _[ |][S][−][|][−]_ [1][ ∑︁] _s∈S_ _[−]_ _[s]_ [;] [these] [mean]

vectors are not renormalized. For a sampled response _oi_, the format reward is

_R_ fmt( _oi_ ) = **1** [ValidFormat( _oi_ )] _,_ (10)

where format validity is determined by the output parser. The positive–negative separation reward is

_R_ gap( _oi_ ) = _zθ_ _[G]_ [(] _[q, o][i]_ [)] _[⊤]_ [( ¯] _[d]_ [+] _[ −]_ _[d]_ [¯] _[−]_ [)] _[.]_ (11)

The process bonus compares this generative gap against the direct-embedding gap using the same fixed
candidate representations:

_θ_ _[D]_ [(] _[q]_ [)] _[⊤]_ [( ¯] _[d]_ [+] _[ −]_ _[d]_ [¯] _[−]_ [)]] _[.]_ (12)

_R_ proc( _oi_ ) = **1** [ _R_ gap( _oi_ ) _> zθ_ _[D]_

The total reward is the unweighted sum

_R_ ( _oi_ ) = _R_ fmt( _oi_ ) + _R_ gap( _oi_ ) + _R_ proc( _oi_ ) _._ (13)

All three coefficients are one. The strict inequality gives no process bonus when the two gaps are equal. These
three terms provide format, retrieval-separation, and direct-to-generative improvement signals, respectively.
Rewards are held fixed during the corresponding policy update and group-normalized to obtain sequence
advantages. The same definitions apply after swapping the query and target directions.

**B.5** **Optimization Procedure**

Algorithm 2 describes one update for one encoding direction. Responses are sampled from the frozen rollout
policy _π_ old. Rewards and target embeddings are held fixed during the update. A differentiable teacher-forced
replay of each sampled trajectory, with its original multimodal inputs, provides the final embedding and the
token-input embeddings needed for attribution.

Let _Vi_ contain valid generated positions before <gen_emb>, excluding <disc_emb>, and let _Ni_ = _|Vi|_ . We use
mean-one normalization on these positions; other generated positions retain unit weights. Constant attribution
scores retain uniform weights, as specified in the main paper. The numerical stabilizer _δ_ _>_ 0 prevents division
by zero in advantage normalization.

For every nonempty _Vi_, the weights satisfy _N_ _[−]_ [1]

For every nonempty _Vi_, the weights satisfy _Ni_ [1] ∑︁ _t∈Vi_ _[w][i,t]_ [= 1] [and] _[ w][i,t]_ _[≥]_ [0][.] [Thus,] [the] [mean] [token] [advantage]

is preserved and its sign is not reversed. This normalization does not imply an unchanged parameter-gradient
direction or norm. Absolute gradient _×_ input scores measure local sensitivity, rather than signed token utility

_i_

∑︁

**17**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

**Algorithm** **2** Causal-Credit GRPO (one direction, one update)

**Require:** Current policy _πθ_ ; frozen rollout/reference policies _π_ old _, π_ ref ; input _x_ ; fixed normalized target
