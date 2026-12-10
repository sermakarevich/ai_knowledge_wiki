[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Design Ablations
**In one sentence:** Varying one Ark component at a time shows 1+elu with QK-RMSNorm and linear-only adapters before normalization, decay in every layer, |Q|=10 sampled-query supervision, and learned content-dependent routing are what preserve recall at ~10% KV retention.
## Key points
- Ablations vary one component at a time while keeping the rest of the model and training fixed, using the ~400M setting unless noted and reporting perplexity and SWDE, FDA, and SQuAD recall.
- With the exponential kernel fixed, 1+elu is the default feature map because it beats ReLU on SWDE at every GQA group size and on FDA at three of four, while exp is weakest with the lowest FDA accuracy at every group size.
- QK-RMSNorm improves all three recall scores, so each branch's queries and keys are normalized separately; linear-branch adapters before normalization give the best SWDE and FDA accuracy at a small SQuAD cost, while adapting both branches after normalization gives the best SQuAD accuracy.
- Neither convolution placement improves recall over the convolution-free default, so Ark omits convolution and uses linear-branch adapters before QK-RMSNorm for extraction with 1+elu and 10% KV retention target.
- Sparse NoPE trades gains for losses — NoPE in every sixth layer gives the best loss and FDA accuracy and improves 4K NIAH-1 and NIAH-3 but cuts 4K NIAH-2 from 78.4 to 33.0 — and NoPE in half the layers degrades quality throughout, so decay is kept in every layer.
- Router supervision costs O(|Q| T) per head: |Q|=0 collapses to compressing nearly every entry and hurts perplexity and recall, one sampled query prevents collapse, larger samples help only mildly mainly on SQuAD, so |Q|=10 is used.
- At matched ~10% budget the learned router improves extraction accuracy 1.8–4.7x and is the only policy that does well on the UUID needle (NIAH-3), reaching 70–75% where random and periodic stay below 7%; even with 4.6x as many KV entries, random trails on UUID and extraction.
---
## Setup
**Covers:** §6 intro

> "We isolate the design choices behind Ark by varying one component at a time while keeping the rest of the model and training fixed."

Unless noted, ablations use the ~400M setting of §5 and report perplexity and SWDE, FDA, and SQuAD recall.

## Linear feature map
**Covers:** §6, Linear feature map (Table 7)

The feature map *φ* determines what the recurrent state captures, and hence which entries the router must keep in the KV cache (§3.2). With the exponential kernel fixed, three non-negative maps are compared:

- *φ*_exp(*x*) = exp(*x*)
- *φ*_elu(*x*) = 1 + elu(*x*) [Katharopoulos et al., 2020]
- *φ*_relu(*x*) = ReLU(*x*) + *ϵ* with a small *ϵ* > 0

across query-group sizes (GQA, the number of query heads per KV group; smaller groups mean more KV groups, each with its own recurrent state and KV cache).

- exp is the weakest map: it gives the lowest FDA accuracy at every group size and is usually lowest on SWDE and SQuAD.
- 1+elu is the strongest map: it beats relu on SWDE at every group size and on FDA at three of four, so it is used by default.

Table 7: **GQA and feature-map ablations.** GQA is the number of query heads per KV group; smaller values mean more KV groups.

## Projections, normalization, and convolution
**Covers:** §6, Projections, normalization, and convolution (Table 8)

The two branches share base query and key projections but use different similarity functions.

- QK-RMSNorm improves all three recall scores (panel a), so each branch's queries and keys are normalized separately.
- Linear-branch adapters before normalization give the best SWDE and FDA accuracy in panel b, at a small SQuAD cost; adapting both branches after normalization gives the best SQuAD accuracy.
- Linear-only adapters before normalization are used for extraction (Section 3.3).
- Neither convolution placement improves recall over the convolution-free default (panel c), so it is omitted.

Table 8: **Architecture ablation results.** All variants use 1+elu and target 10% KV retention. Bold marks the best results within the normalization and adapter panels. The default uses linear-branch adapters before QK-RMSNorm.

| Variant | Placement | SWDE | FDA | SQuAD |
|---|---|---|---|---|
| (a) LoRA target projection | (no Conv, Linear only LoRA Before norm) | — | — | — |
| (b) LoRA placement & scope | (no Conv, with QK-RMSNorm) | — | — | — |
| (c) Convolution placement & scope | (Linear only LoRA Before, with QK-RMSNorm) | — | — | — |

> Chunk lists only the Table 8 row/column headers above; exact cell numbers are in the source figure, not in the chunk text.

![Architecture ablation results](images/source-p16-1.png)

## Positional information
**Covers:** §6, Positional information (Table 9)

Ark applies decay in every layer, so an entry's position is weighted identically whichever memory holds it (§3.1); RoPE is not an option for the linear kernel (§2.1). This is described as:

> "This is a design choice, not a requirement of routing."

Hybrids instead pair decayed recurrent layers with NoPE attention layers, which aids length generalization [Lieber et al., 2024]. The same idea is tested by disabling decay in both kernels in a subset of layers; models train at length 2048, so the 4K and 8K columns measure length generalization.

- Sparse NoPE trades gains for losses: NoPE in every sixth layer gives the best loss and FDA accuracy and improves 4K NIAH-1 and NIAH-3, but cuts 4K NIAH-2 from 78.4 to 33.0.
- NoPE in half the layers degrades quality throughout.
- Since no configuration improves every task, decay is kept in every layer.

![Ark positional-encoding sweep](images/source-p17-1.png)

Table 9: **Ark positional-encoding sweep.** The first column lists the layers (of 24) that use NoPE, meaning no decay in either branch; all other layers keep decay. Models train at length 2048, so the 4K and 8K columns test length generalization. Loss is averaged over the last steps of training.

## Sampled-query supervision
**Covers:** §6, Sampled-query supervision (Table 10)

Router supervision costs *O*(|Q| *T*) per head (§3.2), so |Q| is swept from 0 to 200.

- With |Q| = 0, the budget is the only training signal, and the router collapses to compressing nearly every entry, which hurts both perplexity and recall.
- A single sampled query per sequence prevents this collapse.
- Larger samples help only mildly, mainly on SQuAD (from 29.8 to 32–34), so |Q| = 10 is used, which keeps supervision cheap.

Table 10: **Router query sampling.** |Q|: teacher queries per sequence (0 = no approximation loss). Realized comp.: % of entries routed to the linear kernel. |Q| = 1 beats 0; more adds only mild gains.

| \|Q\| | 0 | 1 | 5 | 10 | 20 | 60 | 200 |
|---|---|---|---|---|---|---|---|
| Realized comp. | 99.76 | 89.42 | 89.57 | 89.66 | 89.34 | 89.25 | 89.55 |
| Val PPL↓ | 13.86 | 12.64 | 12.63 | 12.65 | 12.65 | 12.63 | 12.65 |
| SWDE | 11.2 | 51.6 | 50.9 | 53.8 | 49.0 | 53.9 | 50.9 |
| FDA | 2.0 | 68.8 | 66.6 | 71.9 | 69.9 | 63.2 | 63.5 |
| SQuAD | 19.3 | 29.8 | 32.1 | 30.5 | 33.6 | 34.0 | 31.9 |

## Learned vs. content-agnostic routing
**Covers:** §6, Learned vs. content-agnostic routing (Table 11)

> "Does the router's choice of which entries to keep matter, or only the size of the KV cache?"

The learned router is compared with two allocations that ignore content: *random*, which retains each entry independently with the target probability, and *periodic*, which retains an evenly spaced fraction of entries.

- At a matched ≈10% budget (top), the learned router improves extraction accuracy 1.8–4.7x and is the only policy that does well on the UUID needle (NIAH-3), reaching 70–75% where random and periodic placement stay below 7%.
- Larger budgets (bottom) narrow the gap but do not close it: even with 4.6x as many KV entries, random routing recovers the easier needles but trails the learned router on the UUID needle and extraction.
- Verbatim conclusion: "Which entries are kept matters more than how many."

Table 11: **Learned vs. content-agnostic routing.** All runs use ~400M models trained for 15B tokens at length 2048 with identical architecture and training; only the allocation differs. Bold marks the best value among the matched-budget runs.

| Routing | Budget | KV Extraction | NIAH-1 | NIAH-2 | NIAH-3 |
|---|---|---|---|---|---|
| — | — | SWDE / FDA / SQuAD | 1K / 2K | 1K / 2K | 1K / 2K |

> Chunk preserves only the Table 11 headers above; exact cell numbers are in the source figure, not in the chunk text.

![Learned vs content-agnostic routing](images/source-p17-2.png)

## How Ark Uses Its Two Memories — chunk tail
**Covers:** §7–§7.2 intro as present in chunk (Tables 12–13)

The chunk continues into §7: Ark is trained to keep retrieval-intensive entries in the KV cache and compress the rest. Two interventions override the routing decisions of a trained 400M model:

1. Force every entry into a single memory, either all into the KV cache or all into the recurrent state (§7.1).
2. Move only the *answer tokens* (every occurrence of the answer in the context) from the KV cache to the recurrent state while keeping all other decisions fixed (§7.2).

### 7.1 Retrieval Needs the Exponential Kernel
**Covers:** §7.1 (Table 12)

Each trained Ark model is evaluated under three routing policies without changing its weights: its learned router; *all-recurrent* (*r*=0 everywhere), which compresses every entry into the recurrent state; and *all-KV* (*r*=1 everywhere), which keeps every entry in the KV cache. The default decay-based configuration retains about 10% of entries under learned routing.

- The few entries in the KV cache, about 10% under learned routing, carry nearly all of the model's retrieval ability.
- All-recurrent routing retains 94–101% of learned-routing accuracy on commonsense tasks, but nearly eliminates retrieval and long-range prediction, down to 0% on FDA.
- Keeping every entry in the KV cache (all-KV routing) does not restore retrieval: it roughly halves FDA and SWDE accuracy.

Table 12: **Forcing all entries into one memory.** Learned uses the 400M model's router; All-KV and All-recurrent force every entry into the KV cache (*r* ≡ 1) or the recurrent state (*r* ≡ 0), respectively. All-KV/Learned and All-rec./Learned report accuracy relative to Learned.

| Task | Learned | All-KV | All-recurrent | All-KV/Learned | All-rec./Learned |
|---|---|---|---|---|---|
| *Retrieval and long-range prediction* | | | | | |
| SWDE | 53.8 | 27.8 | 5.9 | 52% | 11% |
| FDA | 71.9 | 35.7 | 0.0 | 50% | 0% |
| SQuAD | 30.5 | 30.2 | 4.5 | 99% | 15% |
| LAMBADA | 31.5 | 26.6 | 0.6 | 84% | 2% |
| *Commonsense tasks* | | | | | |
| PIQA | 63.5 | 63.0 | 61.9 | 99% | 97% |
| WinoGrande | 52.5 | 51.0 | 53.0 | 97% | 101% |
| ARC-e | 44.1 | 41.9 | 41.5 | 95% | 94% |

### 7.2 Retrieval Needs the Answer Tokens in the KV Cache
**Covers:** §7.2 (Table 13)

Every occurrence of the answer in the context is located by string matching (for SWDE and FDA, together with its field name). Generation is done twice: once with the learned router, and once with the answer tokens forced to the linear kernel in every layer and KV group; other routing is unchanged.

Table 13: **Rerouting answer tokens to the recurrent state.** Accuracy (%) of the 400M model before and after rerouting answer tokens in every layer and KV group; other routing is unchanged. Drop is in points.

| Task | Learned | Answer → linear | Drop |
|---|---|---|---|
| SWDE | 53.8 | 16.2 | 37.6 |
| FDA | 71.9 | 4.8 | 67.1 |
| SQuAD | 30.5 | 4.2 | 26.3 |
| Mean | 52.1 | 8.4 | 43.7 |

> "Together, these interventions show that the trained models rely on both memories and need the answer tokens in the KV cache for retrieval."
