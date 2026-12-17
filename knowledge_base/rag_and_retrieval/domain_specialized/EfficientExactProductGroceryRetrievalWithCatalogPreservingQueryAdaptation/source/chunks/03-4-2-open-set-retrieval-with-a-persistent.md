# **4.2. Open-Set Retrieval with a Persistent

**4.2. Open-Set Retrieval with a Persistent Catalog**

**Foundation** **selection** **and** **query** **adaptation.** The pretrained comparisons establish the retrieval foundation before query-side learning. The selected SigLIP2-L representation reaches 82 _._ 91% R@1 without adaptation. With its
catalog embeddings fixed, LoRA and the query head increase R@1 to 85 _._ 64% and MRR from 0 _._ 8782 to 0 _._ 9028
(Table 1). R@5 and R@10 also improve over the
preprocessing-matched unadapted backbone. Query adaptation therefore improves the first-result ordering central to
exact-product matching.

**External** **comparison.** Table 1 establishes the imageonly operating point before external reasoning. Ours
reaches 85 _._ 64% R@1 and 0 _._ 9028 MRR, exceeding MarqoEcommerce-L by 13 _._ 78 R@1 points under the reported configurations. The preprocessing-matched backbone comparison above isolates the additional gain from query adaptation. The margin is largest where the exact-product
workflow acts, at the first returned SKU, while R@5 and
R@10 remain above 95%. The fuller protocol, backbone
reference, and baseline configurations in Supplementary

5

Table 1. Image-only retrieval on 6,172 unseen-PID shopper queries against 138,188 products. External methods are evaluated as released
and do not share a matched in-domain training recipe. The SigLIP2-L reference shares our query foreground standardization; the native
1024-d control is reported separately. R@ _k_ means recall at rank _k_, MRR means mean reciprocal rank, and ViT means Vision Transformer.

Method R@1 _↑_ R@5 _↑_ R@10 _↑_ MRR _↑_

OpenAI CLIP-L/14 55.44 80.61 85.64 0.6633
DINOv3-L 53.84 78.40 84.09 0.6431
UniCom ViT-L/14 62.38 84.61 89.05 0.7192
Marqo-Ecommerce-L 71.86 90.39 93.29 0.8004
LoRA-adapted CLIP-B/16 61.41 80.70 84.67 0.6980
SigLIP2-L (unadapted, query cutout) 82.91 94.04 94.85 0.8782

Ours **85.64** 95.88 96.82 **0.9028**

**Wild Query** **Exact GT** **Ours** **Marqo-Ecommerce-L**

#1 #2 #3 #1 #2 #3

GT rank 1 GT rank 1

GT rank 1 GT rank 1

GT rank 1 GT rank 5

Figure 3. Exact-product retrieval depends on local PID ordering after the product family is recognized. Under the wild-to-catalog shift,
methods resolve hot-honey and guava queries, while the mushroom case separates their behavior: Ours ranks the exact PID first and
Marqo-Ecommerce-L ranks it fifth among package variants. Ground-truth (GT) rank denotes the exact PID’s position in each method’s
unchanged full-gallery output.

![](../images/source-p6-1.png)

![](../images/source-p6-2.png)

![](../images/source-p6-3.png)

![](../images/source-p6-4.png)

![](../images/source-p6-5.png)

![](../images/source-p6-6.png)

![](../images/source-p6-7.png)

![](../images/source-p6-8.png)

![](../images/source-p6-9.png)

![](../images/source-p6-10.png)

Secs. S1–S2 and Sec. 4.4 retain the context for this comparison without widening the main table.

**Exact-product** **qualitative.** Figure 3 places the methods
under the shopper-to-catalog appearance shift that defines
the task. Once semantic recognition has localized the right
product family, exact-PID retrieval depends on ordering
nearly interchangeable packages correctly. The mushroom
example makes that distinction visible: Ours ranks the target first, while Marqo places it fifth within a plausible local neighborhood. The evidence motivates the catalogspace analysis in Sec. 4.4, rather than treating success as
coarse product recognition. Supplementary Sec. S4 broadens the view to independent full-gallery neighborhoods, and

![](../images/source-p6-11.png)

![](../images/source-p6-12.png)

![](../images/source-p6-13.png)

![](../images/source-p6-14.png)

![](../images/source-p6-15.png)

![](../images/source-p6-16.png)

Sec. S5 examines the appearance-only boundary exposed by
the remaining misses.

**4.3. Serving Efficiency and Catalog Evolution**

**Accuracy-latency** **operating** **points.** Figure 4 places
image-only retrieval and optional top-10 Gemini 2.5
Flash [11] reranking on an accuracy-latency view. Ours
reaches 85 _._ 64% R@1 at 29 _._ 94 ms without a VLM and
90 _._ 5% when seconds-scale refinement is permitted. The
image-only point already exceeds the VLM-assisted UniCom, CLIP-L/14, and DINOv3-L endpoints, leaving semantic refinement optional for the strongest visual operating point. Supplementary Sec. S8 provides the base-torefined breakdown.

6

**2nd nearest**
**different-PID**

cos 0.929

same type

cos 0.851

diff. brand,
same type

90

80

70

60

50

**Anchor** **Nearest**
**different-PID**

cos 0.999

same type

cos 0.998
same brand,

diff. variant

|Col1|imag|e-only|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|||||||87|
|||**Ours 85**|** .6**|||~~79~~<br>84|
||Marq|o 71.9||||78<br>|
||UniC|om 62.4|||||
||DINOv3<br>CLIP-|-L 53.8<br>L/14 55.4|||||
||||||||

10 30 100 300 1000 3000
Retrieval latency (ms, log scale)

Figure 4. Accuracy–latency operating points for image-only retrieval and optional top-10 VLM refinement. Ours achieves
85 _._ 64% R@1 on the measured 29 _._ 94 ms image-only path;
network-served Gemini 2.5 Flash increases R@1 to 90 _._ 5% at approximately 2 _._ 68 s. Dashed segments connect evaluated endpoints and are not intermediate operating-point measurements.
The VLM-side timing uses the measured network-served refinement budget, not independently profiled per-baseline VLM latencies.

Table 2. Measured online retrieval and catalog maintenance. The
29 _._ 94 ms path comprises the recorded remaining query transform,
encoding, and exact search, and excludes VLM reranking; foreground removal is not independently timed.

Operation Measured time

Image-only retrieval **29.94 ms / query**
Network-served VLM reranking _∼_ 2.68 s / query
New-product encode + append 15.55 ms / product
Catalog re-embedding 35.7 min

**Catalog** **maintenance** **and** **growth.** A query-model update changes no stored catalog vector. Re-encoding
the evaluated 138,188-product catalog after a catalog-side
change takes approximately 35 _._ 7 minutes. New products
remain local updates with one frozen catalog forward pass
followed by an index append. For the public Products10K check [2], we train on its training split, freeze both
towers, withhold 500 evaluation identities from the initial
gallery, and then append them without retraining or recomputing existing embeddings. R@1 changes from 67 _._ 25%
to 66 _._ 75% with existing catalog vectors unchanged. The
gallery-growth result is descriptive rather than a controlled
estimate of gallery-size effects. Supplementary Secs. S7
and S10 detail the timing and protocol.

Figure 5. Catalog-space hard negatives concentrate learning where
exact-PID decisions are made. Different products can have cosine
similarity near one despite package-level distinctions, so placing
these neighbors in the same query-side batches supplies discrimination that random sampling rarely exposes.

**Additional-retailer** **evaluations.** The unchanged queryadapted checkpoint transfers to 26,082 PID-disjoint Retailer B queries against 156,351 successfully indexed products and 3,255 PID-disjoint Retailer C queries against
35,096 successfully indexed products. It reaches 82 _._ 17%
and 88 _._ 02% R@1, respectively, without retailer-specific
adaptation or a changed catalog representation. Supplementary Sec. S6 records the complete metrics for both retailers.

**Query-shift** **stress** **test.** The shelf experiment examines
whether the same retriever, trained only on single-product
wild-to-catalog pairs, can be composed into a multi-object
system without retraining. After checkpoint selection, the
retrieval weights and catalog index remain fixed. You Only
Look Once version 3 (YOLOv3) [27] first localizes products in each cluttered shelf image. Each detected box is
cropped, passed through the same query preprocessing and
encoder used for single-product retrieval, and searched independently against the unchanged 4,580-product catalog.
The detector recovers 430 of 500 targets. Conditional R@1
evaluates retrieval among detected targets, while end-to-end
R@1 also counts detector misses. Ours reaches 84 _._ 7% conditional R@1 and 72 _._ 8% end to end without shelf-specific
adaptation or catalog re-embedding. Specialized Marqo remains stronger at 94 _._ 4% conditional R@1 and 81 _._ 2% endto-end R@1 under the same detections, leaving query-side
shelf specialization as the remaining extension while the
catalog stays fixed. Supplementary Fig. S3 visualizes the
detection, crop, and retrieval stages.

**4.4.** **Design** **Analysis** **of** **Catalog** **Persistence** **and**
**Rank-One Discrimination**

**Dimension-matched** **catalog** **adaptation.** To examine
catalog-side adaptation while holding the embedding di

7

Table 3. Catalog adaptation at fixed 1024-d output. Both models
use the same training recipe and recovered 137,948-image gallery.
Primary shopper R@1 differences are not statistically significant
( _p_ = 0 _._ 75); results are from one seed.

Catalog Shopper R@1 Shopper R@5 Product R@1

Frozen replica 85.50 **95.90** **89.54**
Trainable 1024-d LoRA **85.64** 95.41 88.64

mension fixed, we compare a frozen-catalog replica
with a native 1024-dimensional trainable catalog encoder.
The trainable control adds zero-initialized rank-16 LoRA
adapters to the final four catalog blocks without introducing
a new catalog projection head. Both configurations share
the seed, query pathway, hard-negative bank, optimization
schedule, fixed 8,000-step checkpoint, and a separately recovered 137,948-image gallery (Table 3). On 6,172 shopper queries, the trainable catalog reaches 85 _._ 64% R@1 versus 85 _._ 50% for the frozen replica, a difference of +0 _._ 15
percentage points (paired bootstrap 95% confidence interval (CI) [ _−_ 0 _._ 65 _,_ +0 _._ 94]; exact McNemar _p_ = 0 _._ 75). The
comparison does not demonstrate equivalence, nor does it
measure variation across training seeds. On the secondary
45,954-product benchmark, the frozen replica is higher by
0 _._ 90 points. Catalog-side adaptation thus provides no statistically significant primary R@1 improvement in the evaluated run, while a frozen query-model release can reuse
the existing catalog vectors. Supplementary Sec. S3 gives
the detailed protocol and the earlier, dimension-confounded
256-d comparisons separately.

**Catalog-space** **confusions** **and** **hard-negative** **sampling.**
The qualitative results expose a finer source of error
once the correct product family has been identified. Figure 5 shows packaging-discriminable different-PID neighbors with cosine similarity approaching one in the frozen
mining space, suggesting that exact matching often depends
on distinctions within an already tight local catalog neighborhood. The sampler in Sec. 3.4 deliberately places such
competitors in the same contrastive batches rather than relying on their accidental occurrence under random sampling.
In the separate held-out recipe study, catalog-mined hard
negatives improve R@1 by 1 _._ 66 points for the frozen configuration and 1 _._ 61 points for the 256-dimensional trainable
alternative, each relative to random negatives in its own
setting (Supplementary Sec. S3). Supplementary Sec. S3
shows further mined neighborhoods.

**5. Discussion**

The central result is an accuracy-maintenance operating
point in which strong image-only R@1 is obtained while
the catalog remains reusable across query-model upgrades.

The native 1024-dimensional trainable-catalog control does
not significantly improve primary shopper-query R@1, although the confidence interval does not establish equivalence. The 35 _._ 7-minute rebuild measurement and retailer,
growth, and shelf evaluations further characterize reuse
without catalog migration.
