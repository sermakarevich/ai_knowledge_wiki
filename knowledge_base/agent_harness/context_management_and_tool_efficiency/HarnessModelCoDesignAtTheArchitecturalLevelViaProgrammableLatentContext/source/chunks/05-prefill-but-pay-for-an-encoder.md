# prefill but pay for an encoder

prefill but pay for an encoder pass. With the 0.6B and 1.7B
encoders, ACs reach the first token in 48 and 65 ms, against
81 ms for text. A 4B encoder is slower than text at this short
context (114–117 ms for every write mode). Note that the
1 _._ 9 _×_ speedup of Section 3.1 comes from an encoder smaller
than the reader and ten times more documents. When the
documents are turned into ACs in advance, as in corpus
compression, All-Layer KVs reach the first token in 26 ms.

**Takeaway.** Reconstruction before task training is necessary
for Input Embeddings and Hidden Residuals. With enough

task data, the reader can stay fully frozen: All-Layer KVs
come within 0.5 points of a reader LoRA on text, and Hidden
Residuals within 1.9 points, while Input Embeddings need
the reader adapted. The encoder size then sets the tradeoff between accuracy and speed for the same amount of
training.

**4** **RELATED WORK**

**Harness design and harness/model co-design.** Automated
harness design keeps the model fixed and searches over
agent code or workflows (Hu et al., 2025; Zhang et al.,
2025b;a; Lee et al., 2026) or over prompts (Agrawal et al.,
2026); Tressoir unifies online, offline and human-in-theloop design and evolution of multi-agent systems (Ngom
et al., 2026). Agent post-training instead fine-tunes or RLtrains the model inside a given harness (Chen et al., 2023;
Pan et al., 2025; Jin et al., 2025). Joint methods alternate
weight updates with harness search (Kim et al., 2026) or optimize weights and prompts together (Soylu et al., 2024; Bo
et al., 2026). All of these change code, prompts or weights
but keep the token interface. ACs add AC encoders and
write modes to this design space and are complementary;
our reader model can also take a LoRA adapter.

**Multimodal and structured-data encoders.** Multimodal
models (Li et al., 2023; Liu et al., 2023a) and models for
graphs, tables, point clouds and molecules (Perozzi et al.,
2024; Su et al., 2024; Xu et al., 2024; Liu et al., 2023b)
connect a side encoder to the language model for each input
modality. Most write the encoder’s outputs to the input embeddings; Flamingo instead adds gated cross-attention layers (Alayrac et al., 2022), and Qwen3-VL also adds visual
features to the hidden states of the first three LLM layers
(Bai et al., 2025), similar to Hidden Residuals. ACs apply
this mechanism to the harness’s own data, with encoders
declared by the harness.

**Compressing context into latent values.** Context compressors train a model to turn text into a few tokens, vectors
or per-layer keys and values that it then conditions on (Mu
et al., 2023; Ge et al., 2024; Zhang et al., 2025d), or to read
a small encoder’s output through cross-attention (Yen et al.,
2024). Closest to our experiments are xRAG, which maps a
retriever’s embedding of each document into the model as
one token (Cheng et al., 2024), as in our retrieval QA setting,
and LLoCO, which compresses long contexts offline and
adds in-domain LoRA fine-tuning (Tan et al., 2024), as in
corpus compression. Each method fixes the encoder, what
it compresses and where the result is written; with ACs, the
harness makes these choices at any turn.

**Trained,** **fitted** **and** **evicted** **KV** **caches.** Prefix-Tuning,
Cartridges and Attention Matching learn or fit compact
KVs for a fixed task or document (Li & Liang, 2021;

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**

**(a) Reconstruction frst?**

80

60

40

20

**(c) Encoder size**
80

**(d) Time to first token**

80

**(b) Train the reader?**

|48 ms|Load Encode Reader pre|efill|
|---|---|---|
|**65 m**|**s**<br>**115 ms**<br>**117 ms**<br>**114 ms**<br>1 ms<br><br>Reader pr|fll|
||||
||||
||||
|**26 ms**|**26 ms**|**26 ms**|
|<br>8|<br>8|<br>8|

0 100 200
ms, one request

60

40

20

0

![](../images/source-p11-1.png)

0 2000 4000
Training steps

![](../images/source-p11-2.png)

0 2000 4000
Training steps

Input, 0.6B enc.

Input, 1.7B enc.

Input, 4B enc.

Resid., 4B enc.

KVs, 4B enc.

KVs, precomputed

Text (+ LoRA)

![](../images/source-p11-3.png)

0

0 4k 8k 11.2k
Training steps (~90k questions)

60

40

20

0

_Figure 7._ Training and ablations on controlled HotpotQA (200 dev questions, gold documents in the top 20; Qwen3-4B-Instruct-2507

reader). (a) Reconstruction first vs. task training from scratch. (b) Reader trained vs. frozen, trained on about 90k questions (1,000 dev
questions; the text + LoRA curve is trained on the same questions). (c) Input-Embedding encoder sizes. (d) Time to first token, one
request.

Eyuboglu et al., 2025; Zweiger et al., 2026). All-Layer KVs
include this case (our corpus compression experiment refines the Attention Matching fit by gradient descent) and
add KVs computed online by AC encoders. Methods that
shrink an existing cache by evicting entries (Zhang et al.,
2023; Li et al., 2024; Kim et al., 2025) are orthogonal.

**Latent** **communication** **between** **agents.** Latent multiagent methods replace text messages between models with
expected output embeddings (Pham et al., 2024), KV caches
(Fu et al., 2026; Shi et al., 2026; Zou et al., 2026), last-layer
hidden states (Du et al., 2026) or latent thoughts extracted
from agent states (Zheng et al., 2025), all derived from the
sender’s internal states. In our multi-agent experiment, a
harness-declared AC encoder instead reads each subagent’s
full trajectory, so the subagents run unchanged.

**Context** **management** **in** **agents.** Long-horizon agents
often summarize their history as it grows, which can lose
critical details. Context-Folding and AgentFold train agents
to fold completed sub-tasks into a condensed record (Sun
et al., 2025; Ye et al., 2025), ACON optimizes compression
guidelines (Kang et al., 2026), and MEM1 trains agents to
keep a compact internal state (Zhou et al., 2025). These
methods improve what the agent keeps in its context; ACs
change how it is represented, and the two compose.

**5** **CONCLUSION**

In conclusion, we argued that harness/model co-design
should extend to the architectural level, allowing a harness to communicate with a model beyond its native token channel. ACs let the harness program encoders that
turn arbitrary information into latent values written as input
embeddings, hidden residuals, or KV pairs. Our method
remains compatible with the completions API and applies

to any harness. Across four workloads, ACs make visible
information that harnesses currently discard, be it retrieval
results, long-context documents, compactions or subagent
trajectories, while keeping the model itself frozen. We also
provide insights for training ACs with each write mode, including when the model itself can stay frozen, and judging
accuracy/efficiency tradeoffs.

**REFERENCES**

Adams, L., Busch, F., Han, T., Excoffier, J.-B., Ortala, M.,

Loser,¨ A., Aerts, H. J. W. L., Kather, J. N., Truhn, D.,
and Bressem, K. LongHealth: A Question Answering
Benchmark with Long Clinical Documents. _Journal_
_of_ _Healthcare_ _Informatics_ _Research_, 9:280–296, 2025.
doi: 10.1007/s41666-025-00204-w. URL [https://](https://arxiv.org/abs/2401.14490)
[arxiv.org/abs/2401.14490.](https://arxiv.org/abs/2401.14490)

Agrawal, L. A., Tan, S., Soylu, D., Ziems, N., Khare, R.,

Opsahl-Ong, K., Singhvi, A., Shandilya, H., Ryan, M. J.,
Jiang, M., Potts, C., Sen, K., Dimakis, A. G., Stoica, I.,
Klein, D., Zaharia, M., and Khattab, O. GEPA: Reflective
Prompt Evolution Can Outperform Reinforcement Learning. In _International Conference on Learning Represen-_
_tations_ _(ICLR)_, 2026. URL [https://arxiv.org/](https://arxiv.org/abs/2507.19457)
[abs/2507.19457.](https://arxiv.org/abs/2507.19457)

Alayrac, J.-B., Donahue, J., Luc, P., Miech, A., Barr,

I., Hasson, Y., Lenc, K., Mensch, A., Millican, K.,
Reynolds, M., Ring, R., Rutherford, E., Cabi, S., Han,
T., Gong, Z., Samangooei, S., Monteiro, M., Menick, J.,
Borgeaud, S., Brock, A., Nematzadeh, A., Sharifzadeh,
S., Binkowski, M., Barreira, R., Vinyals, O., Zisserman,
A., and Simonyan, K. Flamingo: a Visual Language
Model for Few-Shot Learning. In _Advances_ _in_ _Neural_

**Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**

_Information Processing Systems (NeurIPS)_, 2022. URL
[https://arxiv.org/abs/2204.14198.](https://arxiv.org/abs/2204.14198)

Almeida, D. Introducing System One Models & Jev.
[TypeSafe AI blog, https://typesafe.ai/blog/](https://typesafe.ai/blog/introducing-system-one-models-and-jev)
[introducing-system-one-models-and-jev,](https://typesafe.ai/blog/introducing-system-one-models-and-jev)
2026.

Bai, S., Cai, Y., Chen, R., Chen, K., Chen, X., Cheng, Z.,

Deng, L., Ding, W., Gao, C., Ge, C., Ge, W., Guo, Z.,
Huang, Q., Huang, J., Huang, F., Hui, B., Jiang, S., Li,
Z., Li, M., Li, M., Li, K., Lin, Z., Lin, J., Liu, X., Liu,
J., Liu, C., Liu, Y., Liu, D., Liu, S., Lu, D., Luo, R., Lv,
C., Men, R., Meng, L., Ren, X., Ren, X., Song, S., Sun,
Y., Tang, J., Tu, J., Wan, J., Wang, P., Wang, P., Wang,

Q., Wang, Y., Xie, T., Xu, Y., Xu, H., Xu, J., Yang, Z.,
Yang, M., Yang, J., Yang, A., Yu, B., Zhang, F., Zhang,

H., Zhang, X., Zheng, B., Zhong, H., Zhou, J., Zhou,
F., Zhou, J., Zhu, Y., and Zhu, K. Qwen3-VL Technical
Report. arXiv preprint arXiv:2511.21631, 2025. URL
[https://arxiv.org/abs/2511.21631.](https://arxiv.org/abs/2511.21631)

Bo, X., Li, R., Sun, Z., Dai, Q., Zhang, Z., Tian, Z., Chen,

X., and Dong, Z. Prompt and Parameter Co-Optimization
for Large Language Models. In _International_ _Confer-_
_ence on Learning Representations (ICLR)_, 2026. URL
[https://arxiv.org/abs/2509.24245.](https://arxiv.org/abs/2509.24245)

Bogomolov, E., Eliseeva, A., Galimzyanov, T., Glukhov,

E., Shapkin, A., Tigina, M., Golubev, Y., Kovrigin, A.,
van Deursen, A., Izadi, M., and Bryksin, T. Long Code
Arena: a Set of Benchmarks for Long-Context Code
Models. arXiv preprint arXiv:2406.11612, 2024. URL
[https://arxiv.org/abs/2406.11612.](https://arxiv.org/abs/2406.11612)

Chen, B., Shu, C., Shareghi, E., Collier, N., Narasimhan,

K., and Yao, S. FireAct: Toward Language Agent Finetuning. arXiv preprint arXiv:2310.05915, 2023. URL
[https://arxiv.org/abs/2310.05915.](https://arxiv.org/abs/2310.05915)

Cheng, X., Wang, X., Zhang, X., Ge, T., Chen, S.-Q.,

Wei, F., Zhang, H., and Zhao, D. xRAG: Extreme Context Compression for Retrieval-augmented Generation
with One Token. In _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_ _(NeurIPS)_, 2024. URL [https:](https://arxiv.org/abs/2405.13792)
[//arxiv.org/abs/2405.13792.](https://arxiv.org/abs/2405.13792)

Chu, Y., Xu, J., Yang, Q., Wei, H., Wei, X., Guo, Z.,

Leng, Y., Lv, Y., He, J., Lin, J., Zhou, C., and Zhou,
J. Qwen2-Audio Technical Report. arXiv preprint
arXiv:2407.10759, 2024. URL [https://arxiv.](https://arxiv.org/abs/2407.10759)
[org/abs/2407.10759.](https://arxiv.org/abs/2407.10759)

Cobbe, K., Kosaraju, V., Bavarian, M., Chen, M., Jun,

H., Kaiser, L., Plappert, M., Tworek, J., Hilton, J.,
Nakano, R., Hesse, C., and Schulman, J. Training Verifiers to Solve Math Word Problems. arXiv preprint

arXiv:2110.14168, 2021. URL [https://arxiv.](https://arxiv.org/abs/2110.14168)
[org/abs/2110.14168.](https://arxiv.org/abs/2110.14168)

Dong, H., Xiong, W., Goyal, D., Zhang, Y., Chow, W., Pan,

R., Diao, S., Zhang, J., Shum, K., and Zhang, T. RAFT:
Reward rAnked FineTuning for Generative Foundation
Model Alignment. _Transactions on Machine Learning_
_Research_, 2023. [URL https://arxiv.org/abs/](https://arxiv.org/abs/2304.06767)
[2304.06767.](https://arxiv.org/abs/2304.06767)

Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn,
