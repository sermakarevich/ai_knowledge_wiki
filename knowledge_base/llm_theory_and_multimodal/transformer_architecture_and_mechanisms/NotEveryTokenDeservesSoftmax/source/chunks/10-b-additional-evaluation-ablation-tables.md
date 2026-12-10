# **B Additional Evaluation & Ablation Tables**

### **B Additional Evaluation & Ablation Tables**

**B.1** **Additional Evaluation Tables**


Tables follow the conventions of §5. Table 17 reports zero-shot language-modeling results at every scale. Table 18 compares

Ark with fully recurrent baselines on the recall tasks of Table 1.


**Model** **# Params** **State** **KV Cache** **Total** **LMB.** **PIQA** **Hella.** **Wino.** **ARC-e** **ARC-c** **Avg.**
(M) **numel (M)** ppl↓ acc↑ acc↑ acc↑ acc↑ acc↑ acc↑ acc↑


∼ _**400M / 15B tokens**_
_**Transformer**_
_w. RoPE_ 340 0 100.7 100.7 42.0 31.0 64.4 30.2 51.0 44.3 18.7 41.7
_w. Gate (FoX)_ 376 0 103.8 103.8 48.1 30.6 64.9 30.7 51.1 44.7 18.9 42.1


_**SSM**_
GLA 475 12.9 0 12.9 42.1 30.7 64.4 30.1 **52.7** 43.8 19.6 42.1
Mamba-2 382 12.9 0 12.9 43.0 29.9 65.0 31.5 51.2 **47.5** 20.5 43.1
GDN 475 12.9 0 12.9 40.1 31.6 **65.6** 31.4 50.2 45.7 19.3 42.4


∼ _**800M / 32B tokens**_
_**Transformer**_
_w. RoPE_ 693 0 151.0 151.0 **18.6** 41.4 66.3 34.3 52.2 49.9 21.9 44.9
_w. Gate (FoX)_ 694 0 155.7 155.7 25.3 **42.1** **68.4** **35.6** **53.1** 51.2 **22.6** **46.2**


_**SSM**_

GLA 892 16.9 0 16.9 23.6 38.3 67.0 33.4 52.4 48.5 21.3 44.5

Mamba-2 711 17.1 0 17.1 24.6 36.0 68.1 35.4 52.6 52.3 22.3 46.1
GDN 892 16.9 0 16.9 21.3 39.4 68.1 35.2 53.0 **52.5** 22.1 **46.2**


∼ _**2B / 200B tokens**_
_**Transformer**_
_w. RoPE_ 2091 0 234.9 234.9 **9.4** **54.5** 73.3 45.1 59.0 60.8 25.4 52.7
_w. NoPE_ 2091 0 234.9 234.9 16.6 45.1 70.1 42.2 54.1 55.8 26.2 49.7
_w. Gate (FoX)_ 2092 0 239.5 239.5 10.2 53.0 **74.0** 45.6 59.6 62.2 28.0 53.9


Table 17: **Zero-shot results for** ∼ **400M (15B tokens),** ∼ **800M (32B tokens), and** ∼ **2B (200B tokens) models.** Avg. is

the mean over the five commonsense tasks. For fully recurrent baselines, State includes recurrent and convolution caches.

Task details are in Appendix A.2.


**Model** **# Params** **State** **KV Cache** **Total** **Recall tasks** **NIAH-1** **NIAH-2** **NIAH-3**
(M) **numel (M)** SWDE FDA SQuAD 2k 4k 8k 2k 4k 8k 2k 4k 8k


∼ _**400M / 15B tokens**_


∼ _**800M / 32B tokens**_


Table 18: **Retrieval accuracy of fully recurrent baselines.** Same tasks and memory accounting as Table 1, whose Ark

rows are repeated for reference. The GLA and GDN baselines use the expanded configurations of Raven (Appendix A);

State includes their convolution caches.


30



![](../images/source-p30-1.png)

**B.2** **Additional Ablation Details**


**Number of sampled query positions.** Table 10 varies |Q|, the number of query positions drawn with replacement
per sequence for the approximation loss. For |Q| ≥ 1, realized compression (89.25–89.66%) and PPL (12.63–12.65) barely
change, while recall varies without a monotone trend (e.g., FDA 63.2–71.9). With |Q| = 0, the router compresses 99 _._ 76% of
entries and retrieval collapses. We therefore use |Q| = 10, which keeps the approximation loss cheap.


**Block** **architecture.** Table 8 compares which projections receive LoRA, where convolution is applied, and LoRA’s

placement and branch scope, as discussed in Section 6.


31
