# **6 Design Ablations**

### **6 Design Ablations**

We isolate the design choices behind Ark by varying one component at a time while keeping the rest of the model and

training fixed. Unless noted, ablations use the ∼400M setting of §5 and report perplexity and SWDE, FDA, and SQuAD

recall.


**Linear feature map (Table 7).** The feature map _𝜙_ determines what the recurrent state captures, and hence which

entries the router must keep in the KV cache (§3.2). With the exponential kernel fixed, we compare three non-negative

maps, _𝜙_ exp( _𝑥_ ) = exp( _𝑥_ ), _𝜙_ elu ( _𝑥_ ) = 1 + elu( _𝑥_ ) [Katharopoulos et al., 2020], and _𝜙_ relu( _𝑥_ ) = ReLU( _𝑥_ ) + _𝜖_ with a small _𝜖_ _>_ 0,

across query-group sizes (GQA, the number of query heads per KV group; smaller groups mean more KV groups, each

with its own recurrent state and KV cache). exp is the weakest map: it gives the lowest FDA accuracy at every group size
and is usually lowest on SWDE and SQuAD. 1+elu is the strongest map: it beats relu on SWDE at every group size and

on FDA at three of four, so we use it by default.


**Projections, normalization, and convolution (Table 8).** The two branches share base query and key projections

but use different similarity functions. QK-RMSNorm improves all three recall scores (panel a), so we normalize each

branch’s queries and keys separately. Linear-branch adapters before normalization give the best SWDE and FDA accuracy

in panel b, at a small SQuAD cost; adapting both branches after normalization gives the best SQuAD accuracy. We use

linear-only adapters before normalization for extraction (Section 3.3). Neither convolution placement improves recall over

the convolution-free default (panel c), so we omit it.



Table 7: **GQA and feature-map ablations.** GQA

is the number of query heads per KV group; smaller

values mean more KV groups.



**Variant** **Placement** **SWDE** **FDA** **SQuAD**


**(a) LoRA target projection**

(no Conv, Linear only LoRA Before norm)


**(b) LoRA placement & scope**

(no Conv, with QK-RMSNorm)


**(c) Convolution placement & scope**

(Linear only LoRA Before, with QK-RMSNorm)


Table 8: **Architecture ablation results.** All variants use 1+elu and target 10%

KV retention. Bold marks the best results within the normalization and adapter

panels. The default uses linear-branch adapters before QK-RMSNorm.



![](../images/source-p16-1.png)

**Positional information (Table 9).** Ark applies decay in every layer, so an entry’s position is weighted identically

whichever memory holds it (§3.1); RoPE is not an option for the linear kernel (§2.1). This is a design choice, not a

requirement of routing. Hybrids instead pair decayed recurrent layers with NoPE attention layers, which aids length

generalization [Lieber et al., 2024]. We test the same idea by disabling decay in both kernels in a subset of layers; models

train at length 2048, so the 4K and 8K columns measure length generalization. Sparse NoPE trades gains for losses: NoPE

in every sixth layer gives the best loss and FDA accuracy and improves 4K NIAH-1 and NIAH-3, but cuts 4K NIAH-2 from

78.4 to 33.0, and NoPE in half the layers degrades quality throughout. Since no configuration improves every task, we keep

decay in every layer.


16

![](../images/source-p17-1.png)

Table 9: **Ark positional-encoding sweep.** The first column lists the layers (of 24) that use NoPE, meaning no decay in

either branch; all other layers keep decay. Models train at length 2048, so the 4K and 8K columns test length generalization.

Loss is averaged over the last steps of training.



**Sampled-query supervision (Table 10).** Router supervision costs _𝑂_ (|Q| _𝑇_ ) per head (§3.2), so we sweep
|Q| from 0 to 200. With |Q| = 0, the budget is the only

training signal, and the router collapses to compressing

nearly every entry, which hurts both perplexity and

recall. A single sampled query per sequence prevents

this collapse. Larger samples help only mildly, mainly

on SQuAD (from 29.8 to 32–34), so we use |Q| = 10,

which keeps supervision cheap.



| Q| 0 1 5 10 20 60 200


Realized comp. 99.76 89.42 89.57 89.66 89.34 89.25 89.55

Val PPL↓ 13.86 12.64 12.63 12.65 12.65 12.63 12.65


SWDE 11.2 51.6 50.9 53.8 49.0 53.9 50.9

FDA 2.0 68.8 66.6 71.9 69.9 63.2 63.5

SQuAD 19.3 29.8 32.1 30.5 33.6 34.0 31.9


Table 10: **Router query sampling.** |Q|: teacher queries per sequence

(0 = no approximation loss). Realized comp.: % of entries routed to the

linear kernel. |Q| = 1 beats 0; more adds only mild gains.



**Learned vs. content-agnostic routing (Table 11).** Does the router’s choice of which entries to keep matter, or only
the size of the KV cache? We compare the learned router with two allocations that ignore content: _random_, which retains
each entry independently with the target probability, and _periodic_, which retains an evenly spaced fraction of entries. At a
matched ≈ 10% budget (top), the learned router improves extraction accuracy 1 _._ 8–4 _._ 7× and is the only policy that does

well on the UUID needle (NIAH-3), reaching 70–75% where random and periodic placement stay below 7%. Larger budgets

(bottom) narrow the gap but do not close it: even with 4 _._ 6× as many KV entries, random routing recovers the easier needles

but trails the learned router on the UUID needle and extraction. Which entries are kept matters more than how many.


KV Extraction NIAH-1 NIAH-2 NIAH-3


Routing budget SWDE FDA SQuAD 1K 2K 1K 2K 1K 2K


Table 11: **Learned vs. content-agnostic routing.** All runs use ∼400M models trained for 15B tokens at length 2048 with identical

architecture and training; only the allocation differs. Bold marks the best value among the matched-budget runs.


17



![](../images/source-p17-2.png)





### **7 How Ark Uses Its Two Memories**

Ark is trained to keep retrieval-intensive entries in the KV cache and compress the rest, but does the trained model actually

rely on them? We test this with two interventions that override the routing decisions of a trained 400M model. First, we

force every entry into a single memory, either all into the KV cache or all into the recurrent state, to see which memory

retrieval relies on (§7.1). Second, we move only the _answer tokens_ (every occurrence of the answer in the context) from the

KV cache to the recurrent state while keeping all other decisions fixed, to test whether retrieval depends on those specific

entries (§7.2).


**7.1** **Retrieval Needs the Exponential Kernel**


We evaluate each trained Ark model under three routing policies without changing its weights: its learned router; _all-_
_recurrent_ ( _𝑟ℓ𝑔𝑡_ = 0 everywhere), which compresses every entry into the recurrent state; and _all-KV_ ( _𝑟ℓ𝑔𝑡_ = 1 everywhere),

which keeps every entry in the KV cache.


We use the default decay-based configuration, which retains about 10% of entries under learned routing. Because each model

was trained with mixed routing, these interventions test its dependence on both memories, rather than the performance of

a model trained with either forced policy. Section 5.1 compares Ark with separately trained Transformers. Table 12 reports

accuracy under the three policies and the fraction of learned-routing accuracy retained by each forced policy.


**Retrieval needs the exponential kernel, but only for a few entries.** The few entries in the KV cache, about 10%

under learned routing, carry nearly all of the model’s retrieval ability. All-recurrent routing leaves the model with fixed-size

memory: it retains 94–101% of learned-routing accuracy on commonsense tasks, which therefore need no KV cache, but

nearly eliminates retrieval and long-range prediction, down to 0% on FDA (Table 12). This matches Bick et al. [2025c], who

find that retrieval runs through exact attention on only a few positions: exponential interactions are needed for retrieval,

but not for every entry.


**Ark relies on both memories.** The trained model depends on the KV cache for retained entries and on the recurrent

state for the rest; the recurrent state is not merely a lossy fallback. Keeping every entry in the KV cache (all-KV routing)

does not restore retrieval: it roughly halves FDA and SWDE accuracy.


**7.2** **Retrieval Needs the Answer Tokens in the KV Cache**


Rerouting every entry to one memory shows that retrieval needs the exponential kernel, but does not identify which

cached entries matter. We therefore reroute only the answer tokens. We locate every occurrence of the answer in the

context by string matching (for SWDE and FDA, together with its field name; Appendix A.6). We generate twice: once

with the learned router, and once with the answer tokens forced to the linear kernel in every layer and KV group. All other



Accuracy (%) Accuracy retained (%)


Task Learned All-KV All-recurrent All-KV/Learned All-rec./Learned


_Retrieval and long-range prediction_

SWDE 53.8 27.8 5.9 52% 11%

FDA 71.9 35.7 0.0 50% 0%

SQuAD 30.5 30.2 4.5 99% 15%

LAMBADA 31.5 26.6 0.6 84% 2%


_Commonsense tasks_

PIQA 63.5 63.0 61.9 99% 97%

WinoGrande 52.5 51.0 53.0 97% 101%

ARC-e 44.1 41.9 41.5 95% 94%


Table 12: **Forcing all entries into one memory.** Learned uses the 400M

model’s router; All-KV and All-recurrent force every entry into the KV

cache ( _𝑟_ ≡ 1) or the recurrent state ( _𝑟_ ≡ 0), respectively. All-KV/Learned and

All-rec./Learned report accuracy relative to Learned.


18



Accuracy (%)


Task Learned Answer → linear Drop


SWDE 53.8 16.2 37.6

FDA 71.9 4.8 67.1

SQuAD 30.5 4.2 26.3


Mean 52.1 8.4 43.7


Table 13: **Rerouting answer tokens to the recurrent**
**state.** Accuracy (%) of the 400M model before and after

rerouting answer tokens in every layer and KV group;

other routing is unchanged. Drop is in points.

tokens keep the routing decisions from the normal run, so the answer tokens are the only entries whose memory changes.

The recurrent update and decay rules, decoding, and task-level stopping rules are unchanged.


Table 13 shows that retrieval depends on the answer tokens being in the KV cache. Rerouting them to the recurrent state

removes most of the model’s retrieval accuracy on all three tasks (on average across tasks, from 52.1% to 8.4%).


Together, these interventions show that the trained models rely on both memories and need the answer tokens in the KV

cache for retrieval. This mirrors the training-time result of Table 11: allocations that ignore content perform worse at a

similar KV budget.
