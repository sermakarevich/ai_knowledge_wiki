# **5 Empirical Validation**

### **5 Empirical Validation**

Ark stores a fraction of entries in the KV cache, so the central question is whether this saving costs quality, and whether it

speeds up inference. We show that Ark is competitive with Transformers and hybrids on recall and language modeling and

outperforms KV eviction at equal memory (§5.1), and that its smaller footprint makes it faster at long context (§5.2).


**Setup.** All models are trained from scratch on SlimPajama [Soboleva et al., 2023]: ∼400M and ∼800M models (24 layers)
on 15B and 32B tokens, following the recipe of Yang et al. [2024b], and ∼2B models (28 layers) on 200B tokens (Appendix A).

Hybrid baselines use 1:4 and 1:6 attention-to-recurrent ratios, within the range of the latest hybrids [Kimi Team et al.,

2025, Yang et al., 2025], and we report each model’s memory rather than equalizing it. Unless noted, Ark uses the same
grouped-query layout as the Transformer at each scale and targets 10% KV retention ( _𝑐_ [∗]

KV [=][ 0] _[.]_ [1). Ark also uses the] _[ simplest]_
_decay among the compared models_ : a single scalar data-dependent gate, whereas GLA uses a per-channel decay and GDN a

delta-rule update. Since decay also encodes position (§2.1), Ark competes with less memory and a simpler decay.


**Table conventions.** Scores are accuracy (%), with _contains_ matching for extraction, QA, and retrieval; memory columns

count millions of stored elements (recurrent state plus KV cache) at 8K context (Appendix A.4). Bold and underlining mark

the best and second-best values per column.


**5.1** **Quality–Memory Trade-off**


**Recall across scales (Table 1).** Ark is competitive with the 1:6 hybrids on recall while storing 25–42% fewer elements.

Its main gap is on the hardest needles at long context, where GDN 1:6 leads. We hypothesize that this gap stems from

GDN’s richer decay rather than from Ark’s memory budget, and that pairing routing with richer decays would close it.


**Type** **Model** **# Params** **State** **KV Cache** **Total** **Recall tasks** **NIAH-1** **NIAH-2** **NIAH-3**
(M) **numel (M)** SWDE FDA SQuAD 2k 4k 8k 2k 4k 8k 2k 4k 8k


∼ _**400M / 15B tokens**_







![](../images/source-p12-1.png)

∼ _**800M / 32B tokens**_







![](../images/source-p12-2.png)

∼ _**2B / 200B tokens**_







![](../images/source-p12-3.png)

Table 1: **Retrieval accuracy and cache size across architectures.** Baselines include MLA [DeepSeek-AI et al., 2024],

FoX [Lin et al., 2025], and NoPE [Kazemnejad et al., 2023]. Fully recurrent baselines appear in Table 18. Model configurations

and memory accounting are in Appendix A.4, and task details are in Appendix A.2.


12

**Synthetic long-context tasks (Tables 2 and 3).** The extended 2B suite, from RULER and BABILong, adds harder

retrieval (multi-key, multi-value, and multi-query needles), multi-hop tracing, aggregation, and QA at 2K–8K context. With

the smallest footprint of any model, Ark is the best model on several aggregation and QA tasks, but GDN 1:4 leads on

several multi-item NIAH tasks.


**Model** **# Params** **State** **KV Cache** **Total** **VT** **CWE** **FWE** **QA-Sq** **QA-Hp** **BABILong**
(M) **numel (M)** 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 **79.0** 3.1 11.0 27.5 46.7 12.2 58.3 22.7 3.2 36.0 34.2 28.4 32.6 30.6 30.8 29.2 21.6 7.1
_w. NoPE_ 2091 0 234.9 234.9 60.2 55.4 **53.6** 38.6 37.0 16.9 55.5 49.3 49.7 33.7 30.7 26.7 30.8 27.2 27.6 31.9 23.0 15.4
_w. Gate (FoX)_ 2092 0 239.5 239.5 56.6 47.7 25.2 27.3 46.3 23.5 29.2 3.1 0.0 32.3 35.4 25.8 30.6 32.4 28.4 34.2 27.1 20.6


_**Hybrid**_
GLA 1:4 2344 3.8 41.9 45.7 19.5 3.0 4.6 **40.1** 34.5 8.7 46.9 44.5 41.0 31.9 29.5 21.0 28.8 25.2 22.4 25.8 13.1 3.7

GDN 1:4 2335 3.8 41.9 45.7 47.3 36.2 17.1 30.2 53.9 28.6 32.1 20.5 19.3 38.0 36.6 29.1 33.0 31.6 28.2 34.8 28.0 19.1

GLA 1:6 2344 3.9 33.6 37.5 3.5 1.2 0.0 32.1 27.9 3.4 36.3 16.0 6.9 34.7 34.8 23.5 28.4 28.0 25.4 22.4 14.5 4.0
GDN 1:6 2345 3.9 33.6 37.5 18.6 22.9 24.8 38.9 **60.0** **35.9** 51.3 41.3 44.7 30.8 31.9 26.6 28.6 27.8 **31.6** 34.4 25.7 18.0
Ark 2275 **1.8** **23.5** **25.3** 59.2 **62.4** 45.4 29.1 50.7 27.9 **59.3** **59.4** **60.3** **42.6** **38.6** **30.3** **35.4** **34.8** 30.4 **35.7** **30.9** **23.8**


Table 2: **RULER tracking, aggregation, and QA, and BABILong, for** ∼ **2B models.** VT: variable tracking; CWE/FWE:

common/frequent-word extraction; QA-Sq/QA-Hp: SQuAD/HotpotQA-based QA. Task details are in Appendix A.2.


**Model** **# Params** **State** **KV Cache** **Total** **NIAH-MK1** **NIAH-MK2** **NIAH-MK3** **NIAH-MV** **NIAH-MQ**
(M) **numel (M)** 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k 2k 4k 8k


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 91.2 88.6 66.0 65.4 35.6 14.6 21.2 17.0 7.2 86.0 56.2 31.6 84.9 68.2 43.3
_w. NoPE_ 2091 0 234.9 234.9 **99.8** **95.4** **95.4** 86.6 68.6 46.2 52.8 45.0 34.4 77.0 63.2 47.8 73.9 63.3 57.9
_w. Gate (FoX)_ 2092 0 239.5 239.5 87.0 80.4 66.6 80.8 59.0 26.4 44.2 46.6 30.8 72.3 76.3 60.5 62.2 75.2 68.3


_**Hybrid**_

GLA 1:4 2344 3.8 41.9 45.7 66.6 73.0 50.8 44.4 34.4 12.6 32.0 29.2 11.0 78.4 38.8 26.8 84.5 57.2 32.5
GDN 1:4 2335 3.8 41.9 45.7 93.0 92.8 81.0 **97.8** **93.8** **84.4** 49.2 50.4 **36.6** **96.0** 86.4 **75.8** **96.4** **92.0** **83.9**

GLA 1:6 2344 3.9 33.6 37.5 87.6 80.2 60.4 51.8 28.4 10.2 14.4 10.8 0.8 36.6 23.1 20.7 59.5 34.8 23.2

GDN 1:6 2345 3.9 33.6 37.5 95.6 92.4 74.0 72.0 48.2 22.8 57.4 55.4 33.8 91.4 85.0 54.8 89.2 80.7 56.7
Ark 2275 **1.8** **23.5** **25.3** 98.0 94.2 87.6 50.2 33.0 15.6 **58.0** **55.5** 27.8 92.9 **88.2** 41.5 87.1 81.2 75.0


Table 3: **RULER NIAH accuracy for** ∼ **2B models.** MK, MV, and MQ denote multi-key, multi-value, and multi-query

needles. Ark uses the simplest decay among these models, a single scalar gate, whereas GLA uses a per-channel decay and

GDN a delta-rule update. We hypothesize that GDN’s lead on the harder needles stems from this richer decay rather than

from Ark’s memory budget. Task details are in Appendix A.2.


**Document** **QA** **(Table** **4).** We test QA over real documents: TriviaQA, DROP and Natural Questions truncated to

512–2048 tokens. The answer is in the provided document, so these tasks test reading comprehension rather than search

through distractors. Ark averages within 1.4 points of the best model (39.5 vs. 40.9 for GDN 1:6) and ahead of both GLA

hybrids and the NoPE and FoX Transformers, with the smallest footprint.


**Model** **# Params** **State** **KV Cache** **Total** **Open-book QA**
(M) **numel (M)** **TriviaQA** **DROP** **NQ@512** **NQ@1024** **NQ@2048** **Avg.**


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 64.5 25.3 33.2 31.9 29.5 40.4
_w. NoPE_ 2091 0 234.9 234.9 59.2 21.5 29.1 27.3 27.9 36.3
_w. Gate (FoX)_ 2092 0 239.5 239.5 63.8 20.9 31.7 32.3 31.7 38.9


_**Hybrid**_

GLA 1:4 2344 3.8 41.9 45.7 60.1 21.1 28.8 28.2 25.8 36.3
GDN 1:4 2335 3.8 41.9 45.7 **64.9** **25.4** 32.0 31.2 31.6 40.6

GLA 1:6 2344 3.9 33.6 37.5 60.8 22.9 29.6 28.0 25.4 37.1
GDN 1:6 2345 3.9 33.6 37.5 63.4 24.8 **35.6** **33.5** **34.1** **40.9**
Ark 2275 **1.8** **23.5** **25.3** 63.4 23.5 32.2 31.7 31.3 39.5


Table 4: **Open-book QA accuracy for** ∼ **2B models.** NQ@ _𝑛_ truncates the Natural Questions document to _𝑛_ tokens. Avg.

is the mean over TriviaQA, DROP, and NQ, with NQ first averaged over the three lengths. Task details are in Appendix A.2.


13

**Language modeling (Table 5).** Ark preserves language-modeling quality with about a tenth of a Transformer’s KV

cache: its zero-shot average is within one point of the best model at every scale (Table 17), and at 2B it exceeds the RoPE

Transformer. Against hybrids at 2B, it outperforms both GLA hybrids and stays within one point of GDN 1:4 while storing

45% fewer elements. These commonsense tasks depend little on retrieval and can be solved by a small recurrent state [Bick

et al., 2026], whose quality then depends mainly on its decay [Yang et al., 2024a]. Consistent with this, forcing every entry

into Ark’s recurrent state retains 94–101% of its accuracy on them (§7.1).


**Model** **# Params** **State** **KV Cache** **Total** **LMB.** **PIQA** **Hella.** **Wino.** **ARC-e** **ARC-c** **Avg.**
(M) **numel (M)** ppl↓ acc↑ acc↑ acc↑ acc↑ acc↑ acc↑ acc↑


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 **9.4** **54.5** 73.3 45.1 59.0 60.8 25.4 52.7
_w. NoPE_ 2091 0 234.9 234.9 16.6 45.1 70.1 42.2 54.1 55.8 26.2 49.7
_w. Gate (FoX)_ 2092 0 239.5 239.5 10.2 53.0 **74.0** 45.6 59.6 62.2 28.0 53.9


Table 5: **Zero-shot language modeling at 2B after 200B training tokens.** Avg. is the mean of the five commonsense

tasks. Ark stays within one point of GDN 1:4 while storing 45% fewer elements. Table 17 covers 400M and 800M. Task

details are in Appendix A.2.


**Learned routing vs. inference-time eviction (Table 6).** Another way to shrink the cache is to train a full Trans
former and evict entries at inference time. We test four training-free policies applied to full-cache Transformers:

StreamingLLM [Xiao et al., 2023] keeps attention sinks plus a recent window, H2O [Zhang et al., 2023] keeps the tokens

with the most accumulated attention, SnapKV [Li et al., 2024] scores tokens by the attention they receive from a recent

observation window, and AdaKV [Feng et al., 2024] adapts the budget per head (Appendix A.5). At equal memory, Ark

outperforms even the _per-task best policy_ on nearly every task, often by a wide margin: at 800M, it nearly doubles FDA

accuracy (81.3 vs. 41.9). Eviction discards entries chosen by a model trained with a full cache; Ark instead learns during

training which entries to retain and compresses the rest into the recurrent state.



![](../images/source-p14-1.png)

**Memory**
**Scale** **Method**
**(M elems.)**



**Contains** **NIAH-1** **NIAH-2** **NIAH-3**


SWDE FDA 2K 4K 2K 4K 2K 4K



Best eviction 10.5 50.4 31.6 97 23 90 24 46 8
400M
Ark 10.5 **53.8** **71.9** **100** **100** **100** **89.9** **70.1** **81.8**


800M Best eviction 15.7 59.5 41.9 **100** 98 94 46 50 25
Ark 15.7 **65.1** **81.3** **100** **100** **100** **100** **99.8** **99.6**


2B Best eviction 25.3 **78.8** 71.1 **100** **100** **100** 96 **100** 37
Ark 25.3 78.0 **79.5** **100** **100** **100** **100** 92.2 **88.4**


Table 6: **Learned routing vs. training-free KV eviction at equal memory.** Best eviction reports the _per-task best_
_policy_ : the highest score per column among StreamingLLM, H2O, SnapKV, and AdaKV applied to RoPE, NoPE, and FoX

Transformers, an upper bound no single policy attains. Baselines receive at least Ark’s memory. Per-policy results appear

in Table 15.


**5.2** **Throughput Comparison**


A smaller memory footprint matters only if it translates into speed. We therefore measure prefill and decode throughput of

2B models on one H100, comparing Ark with full attention using FlashAttention-4 [Zadouri et al., 2026] and the GLA 1:4

hybrid, the faster of our two hybrid families and thus the stronger speed baseline (Figure 7).


Decoding benefits from reducing memory traffic. Each decode step is bound by memory traffic, and Ark reads only its

retained entries plus a fixed-size recurrent state (Section 4.5). As a result, it decodes faster than both baselines at every

measured prompt length, reaching 3 _._ 8× over full attention and 1 _._ 8× over the GLA hybrid at 64K (batch size 8, 256 generated

tokens, BF16; full protocol in Appendix A.7).


14

Prefill also benefits as prompts lengthen. On short prompts, attention is a small share of the cost, and full attention benefits

from FlashAttention-4’s highly optimized kernels, so it is fastest, and the GLA hybrid also trails it. As prompts grow, the

quadratic attention cost dominates and Ark’s reduced pairwise work takes over. In the batch-8 sweep, Ark first outpaces

full attention at 8K and reaches 1 _._ 98× its throughput at 64K. Ark also outpaces the GLA hybrid at every measured prompt
length, reaching 1 _._ 20× its throughput at 64K.


Ark 2B: measured decode throughput



3,000

2,500

2,000

1,500

1,000

500


150,000


100,000


50,000


0



![](../images/source-p15-1.png)

Varying batch size (prompt=16K)


1 2 4 8 16
Batch size



10 [2] 10 [3] 10 [4]

Input context length (tokens)



150,000


100,000


50,000


0



3,000

2,500

2,000

1,500

1,000

500



10 [0] 10 [1] 10 [2] 10 [3] 10 [4] 10 [5]

Decode length (generated tokens)



![](../images/source-p15-2.png)

Ark 2B: measured prefill throughput



Varying prompt length (batch=8)


64 256 1K 2K 4K 8K 16K 32K 64K
Prompt length (tokens)



![](../images/source-p15-3.png)

![](../images/source-p15-4.png)

Figure 7: **2B** **decode** **and** **prefill** **throughput.** Top: decode throughput as prompt length varies (left; batch 8, 256

generated tokens) and as generation length varies (right; batch 8, 4K prompt). Bottom: prefill throughput as batch size

varies (left; 16K prompt) and as prompt length varies (right; batch 8). Rates are generated tokens/s above and prompt

tokens/s below, measured over the whole batch. We compare Ark-2B at 10% target retention with full attention using

FlashAttention-4 and Hybrid GLA 1:4 (width-4 short convolutions in its recurrent layers) on one H100. The two prefill

panels use separate sweeps, both with FlashAttention-4 in the hybrid’s attention layers.


15
