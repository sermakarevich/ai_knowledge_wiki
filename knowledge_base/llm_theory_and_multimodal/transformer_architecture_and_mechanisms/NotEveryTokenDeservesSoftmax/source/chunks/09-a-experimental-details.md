# **A Experimental Details**

### **A Experimental Details**

**A.1** **Training Recipe**


Our controlled training and ablation runs follow the standard pipeline in the literature [Yang et al., 2023, 2024a, Dao and Gu,

2024], specifically that of Yang et al. [2024b], at ∼400M and ∼800M parameters. The main comparison tables additionally
report ∼2B checkpoints trained on 200B tokens; unless stated otherwise, the recipe details below describe the 400M and

800M runs. All models are trained on SlimPajama-627B [Soboleva et al., 2023] with a global batch size of 256 sequences.
We use the Adam optimizer [Kingma and Ba, 2015] with a learning rate of 4 × 10 [−][4] [Yang et al., 2024a]. The 400M models

use a sequence length of 2048 and a training budget of 15B tokens; the 800M models use a sequence length of 4096 and

a training budget of 32B tokens; and the 2B models use a sequence length of 8192 and a training budget of 200B tokens.

The learning rate follows a cosine scheduler with 1,024 warmup steps (≈0.5B tokens for the 400M runs). We utilize the
flash-linear-attention [1] repository for baselines as well as our codebase.


**A.2** **Evaluation Protocol**


We evaluate with a v0.4.3-based lm-evaluation-harness fork [Gao et al., 2024], using its RULER port. Recall tasks use

full validation splits of the Based suite [Arora et al., 2024] (SWDE and FDA [Arora et al., 2023b], SQuAD [Rajpurkar et al.,

2018]); NIAH uses 1K/2K/4K/8K contexts, and other RULER tasks and BABILong [Kuratov et al., 2024] use 2K/4K/8K.

Contexts use each checkpoint’s tokenizer and RULER seed 42. BABILong uses the 1k-sample release, two demonstrations,

and mean accuracy over QA1–QA5. Generation is greedy with no chat template. We allow 48 tokens with a newline

stop for SWDE/FDA; other tasks have no stop string, with limits of 32 for SQuAD-Completion and RULER QA, 128 for

NIAH/MK/MV/MQ, 30/120/50 for VT/CWE/FWE, and 16 for BABILong. Based and BABILong use case-insensitive string

matching; RULER scoring is defined below.


**RULER variants.** We use the RULER implementations and prompts of Hsieh et al. [2024]. NIAH-1 inserts a word-to
number needle into a repeated-sentence haystack; NIAH-2 uses the same word-to-number needle in a Paul Graham essay

haystack; and NIAH-3 replaces the number with a UUID.


In the extended RULER tables, MK1 places four word-to-number keys in an essay, MK2 retrieves a word-to-number record

among distractor records, and MK3 retrieves a UUID value using a UUID key. MV asks for four values associated with one

key, whereas MQ queries four keys. VT is variable tracking, CWE is common-word extraction, FWE is frequent-word

extraction, QA-Sq uses answerable SQuAD-v2 questions, and QA-Hp uses HotpotQA [Yang et al., 2018]. Synthetic-task

scores are the mean fraction of required answer strings found case-insensitively in the continuation; QA reports the fraction

of accepted reference-answer strings found.


**Language-modeling** **and** **open-book** **QA** **tasks.** Language-modeling tasks are LAMBADA [Paperno et al., 2016],

PIQA [Bisk et al., 2020], HellaSwag [Zellers et al., 2019], WinoGrande [Sakaguchi et al., 2021], and ARC [Clark et al., 2018];

open-book QA tasks are TriviaQA [Joshi et al., 2017], DROP [Dua et al., 2019], and Natural Questions (NQ) [Kwiatkowski

et al., 2019]. LAMBADA, PIQA, WinoGrande, and ARC-e report zero-shot acc; HellaSwag and ARC-c report acc_norm,

following the GLA/GDN evaluation convention. NQ@ _𝑛_ denotes Natural Questions with the document truncated to _𝑛_

tokens and scored by case-insensitive substring match ( _contains_ ), following the Based evaluation suite.


**A.3** **Model Configurations**


Our baselines include the recurrent models GLA, Mamba-2, and GDN; GLA/GDN hybrids; and the attention variant

MLA. We follow their original configurations at all three scales. Since single-state SSMs such as GLA and GDN employ

only a single recurrence in their original configurations [Yang et al., 2024a], we expand their value dimension to make

recurrent-state footprints comparable within each scale. Table 1 reports the resulting state, KV-cache, and total memory

rather than assuming equal total memory across model classes.


[1https://github.com/fla-org/flash-linear-attention](https://github.com/fla-org/flash-linear-attention)


26

All 400M and 800M models use 24 layers and all 2B models use 28 layers, except for Mamba-2, which uses 48 layers as it

does not rely on a channel mixer. For GLA, we include the short-range convolution, as it has been shown to significantly

improve performance [Yang et al., 2024b]; therefore, all our GLA baselines use short-range convolution. We also use the

specialized Triton kernels provided by the flash-linear-attention repository for each model.


Transformer baselines use 16 query / 4 KV heads at 400M, 24 query / 6 KV heads at 800M, and 20 query / 4 KV heads

at 2B, following the LLaMA architecture [Dubey et al., 2024]. We include three different positional encoding schemes,

RoPE [Su et al., 2021], NoPE [Kazemnejad et al., 2023], and the Forgetting Transformer (FoX) [Lin et al., 2025], to ensure

comprehensive evaluation.


**A.4** **Memory-Size Calculation Details**


All memory columns report the number of stored scalars (numel) at context length _𝑇_ = 8192. An attention layer with _ℎ_ kv
KV heads of dimension _𝑑ℎ_ stores 2 _𝑇ℎ_ kv _𝑑ℎ_ scalars (keys and values), and a linear-recurrent head stores a _𝑑ℎ_ × _𝑑ℎ_ state. The
400M models use hidden size _𝑑_ = 1024, _ℎ_ = 16 heads, _𝑑ℎ_ = _𝑑_ / _ℎ_ = 64, _ℎ_ kv = 4, and 24 layers, so one attention layer stores
2 · 8192 · 4 · 64 = 4 _,_ 194 _,_ 304 scalars and one recurrent layer with 16 heads stores 16 · 64 [2] = 65 _,_ 536. The 800M models (24
layers, _ℎ_ kv = 6, _𝑑ℎ_ = 64) and 2B models (28 layers, _ℎ_ kv = 4, _𝑑ℎ_ = 128) store 18 _,_ 432 and 28 _,_ 672 KV scalars per token, versus

12 _,_ 288 at 400M. Table 14 applies these quantities to each model.


Model Recurrent state KV cache Total


Transformer      - 24 · 4 _,_ 194 _,_ 304 = 100 _._ 7M 100.7M


FoX     - 24 · (4 _,_ 194 _,_ 304 + _𝑇ℎ_ ) = 24 · 4 _,_ 325 _,_ 376 = 103 _._ 8M 103.8M


Hybrid 1:6 (4 attn. + 20 rec.) 20 · 65 _,_ 536 = 1 _._ 3M 4 · 4 _,_ 194 _,_ 304 = 16 _._ 8M 18.1M

Ark ( _𝑐_ KV [∗] [=][ 10%)] 24 · 4 · 64 [2] = 0 _._ 4M 0 _._ 1 · 100 _._ 7M = 10 _._ 1M 10.5M


Ark, 2B 1.8M 0 _._ 1 · 234 _._ 9M = 23 _._ 5M 25.3M


Table 14: **Carried memory at** _𝑇_ = 8192 **.** Rows above the rule are 400M models. FoX additionally stores one decay term
per head and token ( _𝑇ℎ_ = 8192 · 16 = 131 _,_ 072 per layer). Ark keeps one recurrent state per KV group; its KV column uses

the nominal target retention, while measured retention is slightly higher (e.g., 10 _._ 6% in Table 11). For clarity, the hybrid’s

recurrent state omits its short-convolution caches, which understates the hybrid’s memory.


**Hybrid models.** The label 1: _𝑥_ names the nominal attention-to-recurrent ratio; the realized attention-layer counts are 4

of 24 at 400M (1:6), 3 of 24 at 800M (1:6), 5 of 28 at 2B (1:4), and 4 of 28 at 2B (1:6). Attention layers use the same KV heads

as the Transformer at each scale. All hybrids use short convolutions in their recurrent layers.


**Fully recurrent baselines.** We use the expanded configurations from Raven [Afzal et al., 2026], which match recurrent
memory budgets across model families by expanding the value dimensions of GLA and GDN; these differ from the smaller

recurrent states in our hybrids. Following Raven’s Table 2, the State column counts both recurrent and convolution caches:

12.5M + 0.4M = 12.9M for GLA, GDN, and Mamba-2 at 400M; 16.5M + 0.4M = 16.9M for GLA and GDN at 800M; and 16.5M

+ 0.6M = 17.1M for Mamba-2 at 800M. At 400M this is about 12 _._ 5/24 ≈ 0 _._ 52M recurrent elements per layer for GLA and


GDN; Mamba-2 spreads the same total over 48 layers.


**A.5** **Training-Free KV Eviction Baselines**


A simpler alternative to learning the routing is to keep the full Transformer and _evict_ tokens from the KV cache at decode
time. We evaluate four training-free policies—StreamingLLM (attention sinks + recent window; Xiao et al., 2023), H2O

(accumulated attention mass; Zhang et al., 2023), SnapKV (observation-window scoring; Li et al., 2024), and AdaKV (per
head adaptive budgets; Feng et al., 2024)—applied post-hoc to our Transformer (RoPE, NoPE) and Forgetting-Transformer

baselines at 400M (16 query / 4 KV heads), 800M (24 query / 6 KV heads), and 2B (20 query / 4 KV heads). At each scale, we

bound the baseline cache near Ark’s total carried-memory footprint (Section 5): a budget of _𝐵_ retained tokens gives 10 _._ 5M


27

**Memory**
**Model** **Policy**
**(M elems.)**



**Contains** **NIAH-1** **NIAH-2** **NIAH-3**


SWDE FDA 2K 4K 2K 4K 2K 4K



_**400M / 15B tokens (16 query / 4 KV heads)**_ Baselines at 10.5M elements ( _𝐵_ =855)







Ark 10.5 **53.8** **71.9** **100** **100** **100** **89.9** **70.1** **81.8**


_**800M / 32B tokens (24 query / 6 KV heads)**_ Baselines at 15.7M elements ( _𝐵_ =852)







Ark 15.7 **65.1** **81.3** **100** **100** **100** **100** **99.8** **99.6**


_**2B (20 query / 4 KV heads)**_ Baselines at 25.3M elements ( _𝐵_ =883)







Ark 25.3 78.0 **79.5** **100** **100** **100** **100** 92.2 **88.4**


Table 15: **Bounded-memory comparison with training-free KV eviction.** Memory is millions of carried elements:

KV-cache elements for the baselines, and recurrent state plus KV-cache elements for Ark. At each scale, bounded baselines

receive at least Ark’s memory; _𝐵_ is the retained-token budget. At 2B, all models are 200B-token checkpoints. FoX omits

AdaKV because per-head retained sets are incompatible with its GPU decoding kernel.


elements with _𝐵_ =855 at 400M, 15 _._ 7M with _𝐵_ =852 at 800M, and 25 _._ 3M with _𝐵_ =883 at 2B. SWDE and FDA report _contains_

accuracy, and NIAH reports the fraction of reference strings found, at 2K and 4K context (Appendix A.2).


Table 15 shows that training-free eviction is a poor substitute for learned allocation at matched memory. SnapKV most

consistently recovers the word-to-number needles (NIAH-1/2), especially on FoX, but loses most UUID (NIAH-3) recall.

NoPE is particularly brittle: at 800M, StreamingLLM falls to zero on every NIAH setting; at 2B, AdaKV’s 96–100% NIAH

accuracy at 2K falls to 0% on NIAH-1 and 31% on NIAH-3 at 4K, while Ark retains 88.4–100% at 4K. Ark gives the best

bounded-memory recall in every column at 400M and 800M; at 2B, NoPE with AdaKV is higher on SWDE (78 _._ 8 vs. 78 _._ 0)

and on NIAH-3 at 2K (100 vs. 92 _._ 2).


**A.6** **Details for Answer-Token Rerouting**


We evaluate the 400M model on SWDE, FDA, and SQuAD. We locate answer tokens by string matching: for SWDE and

FDA, we match the requested field name followed by its value; for SQuAD, we match the answer span in the context;


28

otherwise, we match the exact answer value. We override the router’s decision with _𝑟𝑡_ = 0 for the answer tokens in every

layer and KV group; all other tokens keep their normal routing. Generation, stopping, and scoring follow Appendix A.2.


**A.7** **Throughput Benchmark**


We measure prefill and decode throughput of 2B models on one H100 (Table 16), comparing Ark at 10% target retention

with full attention using FlashAttention-4 and the GLA 1:4 hybrid. The prefill panels in Figure 7 vary batch size at a

16K-token prompt and vary prompt length at batch size 8. Retention is the fraction of entries (one token in one KV group

of one layer) stored in the KV cache; the remaining entries are folded into the recurrent state.


Field Setting


Models 400M: 24 layers, width 1024, 16 query heads, 4 KV groups, head dim. 64. 2B: 28 layers, width 2560, 20 query

heads, 4 KV groups, head dim. 128

Parameter counts 400M: Ark 374M, FA 340M, Hybrid GLA 396M. 2B: Ark 2275M, FA 2091M, Hybrid GLA 2344M

Baselines FlashAttention-4 (full attention, NoPE); Hybrid GLA 1:4 (NoPE attention layers, GLA recurrent layers)

Ark target retention 10%

Hardware One NVIDIA H100 80GB HBM3

Software PyTorch 2.11 (CUDA 12.6), Triton 3.8, FlashAttention-4 (CuTeDSL), Python 3.13

Precision BF16 weights, activations, and KV cache; FP32 Ark recurrent state

CUDA graphs Decode: enabled. Prefill: graph replay

Warm-up One prefill and two decode steps, then graph capture; the prompt cache is restored afterwards

Timed region Prefill: cache construction, forward pass, last-token selection. Decode: _𝐺_ single-token forward passes with

LM head and greedy sampling; prefill excluded

Timing statistic Prefill: median of three fresh-cache runs. Decode: median of six full-generation timings over three input

seeds


Table 16: **Systems benchmark configuration.** Hybrid GLA places attention at layers 4, 9, 14, _. . ._ : 4 attention and 20

recurrent layers at 400M, and 5 attention and 23 recurrent layers at 2B.


29
