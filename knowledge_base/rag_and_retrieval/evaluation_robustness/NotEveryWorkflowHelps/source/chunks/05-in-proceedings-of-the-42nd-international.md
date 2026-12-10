# In _Proceedings_ _of_ _the_ _42nd_ _International_

In _Proceedings_ _of_ _the_ _42nd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 267 of
_Proceedings of Machine Learning Research_, pp. 63897–63911. PMLR, 2025b.

Johannes Welbl, Pontus Stenetorp, and Sebastian Riedel. Constructing datasets for multi-hop reading

comprehension across documents. _Transactions of the Association for Computational Linguistics_,
6:287–302, 2018.

Peilin Wu, Mian Zhang, Kun Wan, Wentian Zhao, Kaiyu He, Xinya Du, and
Zhiyu Chen. HiPRAG: Hierarchical process rewards for efficient agentic retrieval
augmented generation. In _International_ _Conference_ _on_ _Learning_ _Representations_,
2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/hash/](https://proceedings.iclr.cc/paper_files/paper/2026/hash/85255cf8f2d2318cc7cffd0b1bc66625-Abstract-Conference.html)
[85255cf8f2d2318cc7cffd0b1bc66625-Abstract-Conference.html.](https://proceedings.iclr.cc/paper_files/paper/2026/hash/85255cf8f2d2318cc7cffd0b1bc66625-Abstract-Conference.html)

Peng Xia, Jianwen Chen, Hanyang Wang, Jiaqi Liu, Kaide Zeng, Yu Wang, Siwei Han, Yiyang Zhou,

Xujiang Zhao, Haifeng Chen, Zeyu Zheng, Cihang Xie, and Huaxiu Yao. SkillRL: Evolving agents
via recursive skill-augmented reinforcement learning. _arXiv preprint arXiv:2602.08234_, 2026a.
[URL https://arxiv.org/abs/2602.08234.](https://arxiv.org/abs/2602.08234)

Tianle Xia, Ming Xu, Lingxiang Hu, Yiding Sun, Wenwei Li, Linfang Shang, Liqun Liu, Peng Shu,

Huan Yu, and Jie Jiang. Search-P1: Path-centric reward shaping for stable and efficient agentic
RAG training. In _Proceedings of the 64th Annual Meeting of the Association for Computational_
_Linguistics (Volume 6:_ _Industry Track)_, pp. 517–534. Association for Computational Linguistics,
2026b.

Guangzhi Xiong, Qiao Jin, Xiao Wang, Yin Fang, Haolin Liu, Yifan Yang, Fangyuan Chen, Zhixing

Song, Dengyu Wang, Minjia Zhang, Zhiyong Lu, and Aidong Zhang. RAG-Gym: Optimizing
reasoning and search agents with process supervision. _arXiv preprint arXiv:2502.13957_, 2025.
[URL https://arxiv.org/abs/2502.13957.](https://arxiv.org/abs/2502.13957)

Shi-Qi Yan, Jia-Chen Gu, Yun Zhu, and Zhen-Hua Ling. Corrective retrieval augmented generation.

_arXiv preprint arXiv:2401.15884_, 2024. [URL https://arxiv.org/abs/2401.15884.](https://arxiv.org/abs/2401.15884)

An Yang, Anfeng Li, Baosong Yang, et al. Qwen3 technical report. _arXiv preprint arXiv:2505.09388_,

2025. [URL https://arxiv.org/abs/2505.09388.](https://arxiv.org/abs/2505.09388)

Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan Salakhutdinov,

and Christopher D. Manning. HotpotQA: A dataset for diverse, explainable multi-hop question
answering. In _Proceedings of the 2018 Conference on Empirical Methods in Natural Language_
_Processing_, pp. 2369–2380. Association for Computational Linguistics, 2018.

Zijun Yao, Weijian Qi, Liangming Pan, Shulin Cao, Linmei Hu, Weichuan Liu, Lei Hou, and Juanzi

Li. SeaKR: Self-aware knowledge retrieval for adaptive retrieval augmented generation. In
_Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume_
_1:_ _Long Papers)_, pp. 27022–27043. Association for Computational Linguistics, 2025.

13

Under review as a conference paper at ICLR 2027

Hua Ye, Siyuan Chen, Ziqi Zhong, Canran Xiao, Haoliang Zhang, Yuhan Wu, and Fei Shen. Seeing

through the conflict: Transparent knowledge conflict handling in retrieval-augmented generation.
In _Proceedings of the AAAI Conference on Artificial Intelligence_, volume 40, pp. 34423–34431,
2026.

Wenlin Zhang, Xiangyang Li, Kuicai Dong, Yichao Wang, Pengyue Jia, Xiaopeng Li, Yingyi

Zhang, Derong Xu, Zhaocheng Du, Huifeng Guo, Ruiming Tang, and Xiangyu Zhao. Process vs.
outcome reward: Which is better for agentic RAG reinforcement learning. In _Advances in Neural_
_Information Processing Systems_, volume 38, pp. 58701–58729. Curran Associates, Inc., 2025.

Zhiwei Zhang, Yudi Lin, Nikki Lijing Kuang, Linlin Wu, Xiaomin Li, Songtao Liu, and Fenglong

Ma. Co-evolving skill generation and policy optimization. _arXiv preprint arXiv:2606.08755_, 2026.
[URL https://arxiv.org/abs/2606.08755.](https://arxiv.org/abs/2606.08755)

Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, and Gao Huang. ExpeL: LLM

agents are experiential learners. In _Proceedings of the AAAI Conference on Artificial Intelligence_,
volume 38, pp. 19632–19642, 2024.

Zhengyuan Zhou, Susan Athey, and Stefan Wager. Offline multi-action policy learning: Generalization

and optimization. _Operations Research_, 71(1):148–183, 2023.

14

Under review as a conference paper at ICLR 2027

![](../images/source-p15-1.png)

A TECHNICAL DETAILS

A.1 EVIDENCE-STATE EXTRACTION

The top-3 E5 probe returns passages _D_ 0 = _{p_ 1 _, p_ 2 _, p_ 3 _}_ and scores _zj_ . The frozen feature map is

- _∈_ [0 _,_ 1] [4] _,_ _x_ 0 = ( _q, D_ 0) _,_ (5)

_e_ 0 = State( _q, D_ 0) =

�SNR0 _,_ Cov0 _,_ Con0 _,_ Conf 0

SNR, Cov, and Con describe retrieval relevance, coverage, and contradiction; Conf is the executor’s
closed-book confidence. Extraction uses no reference answer, answer alias, or supporting-fact
annotation.

15

Under review as a conference paper at ICLR 2027

**Retrieval relevance.** E5 embeddings are _ℓ_ 2-normalized, so _zj_ is a cosine similarity. For _k_ 0 = 3
and _rj_ = clip(( _zj_ + 1) _/_ 2 _,_ 0 _,_ 1),

SNRraw( _q, D_ 0) =

_ϵ_ + [�] _[k]_ _j_ =1 [0] _[r][j]_

_ϵ_ + [�] _j_ _[k]_ =1 [0] [(1] _[ −]_ _[r][j]_ [)]

_,_

SNR� 0 = 1 + SNRSNRrawraw( _q, D_ ( _q, D_ 0)0) [=] _ϵ_ +2 _ϵ_ [�] + _j_ _[k]_ _k_ =1 [0] 0 _[r][j]_ _,_ SNR0 = _F_ [�] disc(SNR [�] 0) _._

(6)

Here _ϵ_ = 10 _[−]_ [6] and _F_ [�] disc is the empirical CDF on the discovery pool, frozen before verification.
The pre-calibration statistic has 10th, 50th, and 90th percentiles 0 _._ 868, 0 _._ 894, and 0 _._ 919. Thus SNR
is a relevance percentile, approximately uniform on discovery up to ties; it is neither an absolute
similarity threshold nor an answer-presence probability. For fixed _k_ 0, this statistic is a positive affine
transform of [�] _j_ _[r][j]_ [.] [Calibrating a separate empirical CDF on that sum gives identical percentiles; it]

does not add information beyond aggregate relevance. All matched diagnostic arms use the stated
frozen transformation.

**Coverage and contradiction.** A shared DeBERTa-v3-base encoder (184M parameters) has two
sigmoid heads _πψ_ cov and _πψ_ con . The coverage head receives the question and numbered passages and
estimates whether they support an answer without unsupported assumptions:

Cov0 = _πψ_ cov ( _q, D_ 0) _,_ (7)

The contradiction head scores each unordered pair for incompatible claims relevant to the question,
_duv_ = _πψ_ con( _q, pu, pv_ ):

- _,_ (8)

Con0 = max
1 _≤u<v≤k_ 0

�min( _ru, rv_ ) _duv_

We set Con0 = 0 for fewer than two passages. The relevance weight limits the influence of off-topic
conflicts. With three passages, the coverage sequence and three passage pairs are padded and scored
in one batch.

**Distillation and freezing.** The contradiction head is initialized from an MNLI checkpoint. Both
heads minimize binary cross-entropy against the frozen executor’s normalized Yes probabilities
under the prompts in Appendix A.2. The distillation pool contains 2,000 unique discovery states,
one per question, disjoint from verification, certification, development, RL, and test questions. We
use 1,600 states for fitting and reserve 400 for held-out encoder evaluation. The two bare-protocol
traces per discovery question share the corresponding state and differ only in downstream execution.
Teacher targets use observed questions and passages, not benchmark answer labels. Both heads
are frozen before paired verification. On the 400-state held-out slice, student–teacher Spearman
correlations are 0 _._ 87 for coverage and 0 _._ 83 for contradiction. Substituting teacher scores in Verify
leaves all eight leaf actions unchanged (Table 6).

**Encoder** **optimization.** Initialize the shared backbone, tokenizer, and pooler from
MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli. For the sigmoid contradiction head, initialize its weight and bias as the contradiction row minus the mean of the entailment
and neutral rows of the NLI classifier; initialize coverage weights from _N_ (0 _,_ 0 _._ 02 [2] ) with zero bias.
Apply dropout 0.1 before both linear heads. Each complete encoder sequence has at most 512 tokens,
including the question, passage labels, and all special tokens. The first segment contains at most 64
question tokens; the second contains numbered evidence. After subtracting the retained question
length, label tokens, and the tokenizer’s special-token count from 512, divide the remaining positions
equally among passage texts, allocating remainder positions by retrieval rank. Right-truncate each
passage without redistributing unused positions, then pad with a corresponding attention mask.
Coverage and each contradiction pair follow this same total-length cap. Use the same retained text for
teacher targets and deployment. Within each discovery dataset, apply the fixed answer-independent
ordering described in Appendix B.1; assign the first 800 states to fitting and the remaining 200 to
evaluation, keeping all pairs together. Minimize half the coverage BCE plus half the mean BCE over
available contradiction pairs; omit the pair term when no pair exists. Update the entire backbone
and both heads for three epochs using AdamW, learning rate 2 _×_ 10 _[−]_ [5], ( _β_ 1 _, β_ 2) = (0 _._ 9 _,_ 0 _._ 999),
_ϵ_ = 10 _[−]_ [8], weight decay 0.01 excluding biases and normalization parameters, and gradient clipping

16

Under review as a conference paper at ICLR 2027

1.0. Use batches of 16 states (microbatch 8, accumulation 2), 300 updates, 30 linear warm-up updates,
then linear decay to zero; use a fixed initialization and shuffling stream. Use bfloat16 on one H100
and retain the final checkpoint without selecting on the 400-state evaluation slice. Freeze all extractor
parameters thereafter.

**Executor-specific confidence.** A question-only prompt asks whether the executor can answer from
internal knowledge, with _D_ 0 withheld. The exact serialized prompt is:

The Yes/No token strings and token IDs are the unprefixed, case-sensitive strings Yes and
No. For both Qwen/Qwen3-8B and Qwen/Qwen3-32B, their vocabulary IDs are 9454
and 2753, respectively; whitespace-prefixed alternatives are not pooled. For GPT-5.4, we
use /v1/chat/completions with gpt-5.4-2026-03-05, reasoning ~~e~~ ffort=none,
max ~~c~~ ompletion ~~t~~ okens=1, logprobs=true, and top ~~l~~ ogprobs=20. Temperature and
top- _p_ are both 1 for this diagnostic; continuation decoding retains the settings in Appendix B.1.
Labels are matched by the returned UTF-8 bytes (89 _,_ 101 _,_ 115) and (78 _,_ 111). Both labels must have
finite log probabilities at the first output position; a missing label invalidates the run. No substitute
score or question exclusion is used. First-position logits for Qwen3, or log probabilities for GPT-5.4,
give

![](../images/source-p17-1.png)

exp _ℓ_ Yes
Conf 0 =
exp _ℓ_ Yes + exp _ℓ_ No

_,_ (9)

Qwen3 reads the next-token logits in a forward pass without generating a token; GPT-5.4 generates
one diagnostic token. Input counts use the full serialized prompt, including model-specific chattemplate tokens. Conf is computed once per question and executor within each run, then cached
across paired continuations and repeated probes. The cache is reset when the executor, prompt, or
extraction settings change. Conf is not distilled because it measures the routed executor’s knowledge.
Cross-executor transfer recomputes Conf while retaining the other coordinates (Appendix C.8). The
fixed-routing post-training experiment retains its pre-training assignments (Appendix C.7).

Table 3: **State** **coordinates** **and** **dependencies.** Evidence dependence denotes a function of the
retrieved passages.
