# **Compatible** **and** **asymmetric** **representations.** A separate

**Compatible** **and** **asymmetric** **representations.** A separate literature studies model evolution without invalidating
stored features. Backward-compatible embeddings align
new representations with existing ones [20, 30, 38], while
boundary-aware compatibility, stationary representations,
and online backfilling reduce model-replacement or gallerymigration cost [3, 24, 28]. Asymmetric metric learning
and cross-model compatibility connect representations produced by different models [4, 31], while QuARI learns
query-conditioned retrieval-time transformations [39]. LiT
locks the image tower while learning a paired text representation [41]; we instead lock the catalog image tower and
adapt the query image tower for exact-PID retrieval. Fixing the catalog space from the outset also removes modelupgrade dependence on gallery migration, whose delay
or failure can otherwise interrupt deployment. We evaluate this retail-specific design through pretrained foundation
comparisons, query-side adaptation, and measured catalog
re-embedding cost.

**Efficient** **retrieval** **and** **VLM** **reranking.** Faiss and
ScaNN enable large-scale similarity search once embeddings are available [13, 16], while multimodal models can
refine an initial candidate set with richer reasoning [19].
Their added inference cost motivates separating a fast
image-to-image path from optional semantic refinement.
Our system therefore searches a frozen Faiss index by default and uses Gemini 2.5 Flash only to rerank the top ten
when the deployment latency budget permits.

**3. Method**

Exact-product retrieval in an evolving retail catalog imposes
two requirements beyond matching accuracy: model updates should not invalidate the indexed catalog, and the primary retrieval path should remain inexpensive enough for

where ( _xi_ _[, x]_ _i_ [)][ is a matched query-to-catalog pair and] _[ y][i]_ [is]

its product identifier (PID). Each PID identifies one product;
correctness requires retrieving the catalog item labeled _yi_ .
Similar size, flavor, and formulation variants remain distinct
products, making package-level discrimination central.

Figure 2 summarizes the resulting architecture. The
serving path in panel (a) keeps the catalog representation
and index persistent while applying learned specialization
to the incoming shopper image; optional VLM refinement
acts only on the retrieved shortlist. Panel (b) shows how
training realizes the same separation: gradients update only
the query pathway, while positives and mined hard negatives remain anchored in the fixed catalog space.

The query transform _Tq_ applies a fixed foreground standardization before resizing to 512 _×_ 512, while _Tc_ only resizes and normalizes the standardized catalog hero image.
The former uses an off-the-shelf background-removal utility [8]; it is fixed rather than learned, and the catalog representation remains the direct output of the frozen encoder.
Supplementary Sec. S2 records this input convention together with the model and evaluation configuration.

**3.2.** **Pretrained Representation Selection**

The catalog-preserving constraint makes the choice of pretrained representation consequential: it defines the target
space retained during subsequent adaptation. We compare
released retrieval encoders on the shopper-to-catalog task
and select SigLIP2-L as the foundation. The pretrained
comparisons characterize available representations, while
Table 1 separately reports the selected backbone before and
after query adaptation. Foundation selection requires no
catalog-side training.

**3.3.** **Lightweight** **Query** **Adaptation** **with** **a** **Fixed**
**Catalog**

Both towers are initialized from the SigLIP2-L visual encoder [36]. The catalog tower _fθ_ ¯ is completely frozen,
where _θ_ [¯] denotes fixed pretrained weights. The query tower

interactive serving. We address both in two stages: selecting a pretrained retrieval foundation, then treating its
catalog space as persistent while concentrating lightweight
adaptation on the domain-shifted query pathway. The
resulting framework couples frozen-catalog asymmetric
learning with catalog-space hard negatives and a direct
image-to-image serving path, while richer vision-language
model (VLM) reasoning remains optional.

**3.1. Overview and Problem Formulation**

Formally, let the training set consist of matched shopperquery and catalog-image pairs,

_D_ = _{_ ( _x_ _[q]_

_[c]_ _i_ _[, y][i]_ [)] _[}][N]_ _i_

_i_ =1 _[,]_ (1)

_[q]_ _i_ _[, x]_ _i_ _[c]_

where ( _x_ _[q]_

_[q]_ _i_ _[, x]_ _i_ _[c]_

3

![](../images/source-p4-1.png)

![](../images/source-p4-2.png)

Figure 2. Frozen-catalog asymmetry decouples query specialization from catalog migration. (a) The default image-only path searches a
persistent catalog index, with VLM reranking reserved for latency-tolerant requests. (b) Query-to-catalog information noise-contrastive
estimation (InfoNCE) updates only query-side Low-Rank Adaptation (LoRA) modules and the query head, while fixed catalog embeddings
also define the hard-negative neighborhoods. Model improvement therefore leaves the deployed reference space intact.

uses the same initialization but augments its final four encoder blocks with trainable LoRA parameters _ϕ_ and adds a
three-layer Transformer query head _hψ_ [37]. For a matched
pair, the normalized embeddings are

**q** _i_ = norm(︁

_hψ_ ( _fθ,ϕ_ ¯ ( _Tq_ ( _x_ _[q]_ _i_

_i_ [)))]

)︁

_,_

(2)

Training uses distributed all-gather over catalog embeddings, giving 192 in-batch catalog candidates per query under the final configuration. Catalog embeddings are detached from the graph, so optimization modifies only the
query-side LoRA parameters and query head.

**3.4. Catalog-Space Hard Negatives**

Random batches rarely contain different-PID products from
the same visual neighborhood by chance during contrastive
training. Exact-PID errors, however, typically involve products already nearby in the fixed catalog representation. We
therefore mine, for every catalog anchor _i_, its nearest products with a different PID,

**c** _i_ = norm( _fθ_ ¯( _Tc_ ( _x_ _[c]_ _i_ [)))] _[,]_

where **q** _i,_ **c** _i_ _∈_ R [1024] and norm( **z** ) = **z** _/∥_ **z** _∥_ 2. Stacking the
batch embeddings gives **Q** and **C**, with similarity matrix
**S** = **QC** _[⊤]_ as depicted in Fig. 2.

LoRA modules are inserted into the query, key, value,
and output projections of the final four query-encoder
blocks. For a pretrained projection **W** 0,

**W** ˜︂ = **W** 0 + _[α]_ _r_ **[BA]** _[,]_ _r_ = 16 _,_ _α_ = 32 _,_ (3)

where only the low-rank factors **A** and **B** are optimized.
The three-layer query head is also trainable; its parameters are separate from the LoRA adapter count. The catalog
tower receives no gradient and has no catalog-side projection head in the final model.

For a batch of _B_ matched pairs, we minimize a unidirectional query-to-catalog information noise-contrastive estimation (InfoNCE) objective,

_i_ [hard] = TopK _j_ : _yj_ = _yi_ **c** _i_ _[⊤]_

_N_ [hard]

_i_ **[c]** _[j][,]_ (5)

_B_

_j_ =1 [exp(] **[q]** _i_ _[⊤]_

_i_ **[c]** _[j][/τ]_ [)]

_Lq→c_ = _−_ [1]

_B_

_B_
∑︂

_i_ =1

log exp( **q** _[⊤]_ _i_

exp( **q** _i_ **[c]** _[i][/τ]_ [)]

∑ _B_ _[⊤]_

and construct training groups that deliberately place these
near-duplicate products in the same contrastive batch. Mining is performed in the same frozen space used at deployment, so the identity of a hard negative remains stable
throughout query-side training. Figure 5 shows differentPID products with cosine similarity near one, exposing
the tight visual neighborhoods that make exact-product retrieval difficult. Supplementary Sec. S3 provides additional
mined examples.

**3.5. Optimization and Persistent-Index Inference**

The selected model is trained for 8,000 optimizer steps with
AdamW, 500-step warmup followed by cosine decay, and

_,_ _τ_ = 0 _._ 07 _._

(4)

4

gradient clipping. Training updates only the query-side
LoRA modules and Transformer head. Catalog embeddings are computed once with _fθ_ ¯ and stored in a normalized
FAISS [16] inner-product index.

At inference, a shopper image is encoded once to obtain
**q** and exact nearest-neighbor search returns

TopK _j_ **q** _[⊤]_ **c** _j._ (6)

A query-model update changes neither **C** nor the existing FAISS index. New products require a frozen catalog
forward pass and an index append; modified catalog images likewise require updating their affected vectors. Existing, unchanged products do not require re-embedding after a query-model update. An optional VLM stage may
rerank the retrieved top- _K_ candidates when the application
can afford additional latency; the default path remains pure
image-to-image retrieval.

**4. Experiments**

We evaluate the two-stage design in Sec. 3, first comparing pretrained retrieval foundations and then measuring query adaptation within the selected catalog space.
We pair retrieval accuracy with serving and catalog reembedding measurements, and examine additional retailers, public catalog growth, and shelf queries. The native
1024-dimensional catalog-adaptation control is reported in
Sec. 4.4.

**4.1. Experimental Setup**

**Datasets** **and** **protocol.** Our production-derived grocery
corpus contains 358,220 curated wild-to-catalog pairs
across multiple retailer sources, spanning 183,165 product identifiers (PIDs), 2,832 categories, and 28,507 brands.
Training uses approximately 225,000 pairs with PIDdisjoint validation and test partitions. We anonymize the
primary retailer as Retailer A and the additional retailers
as Retailers B and C. Retailer A begins with 6,999 shopper photographs, is reduced to 6,172 unique-PID queries,
and searches a 138,188-PID union catalog; none of its
evaluation PIDs overlaps the 137,211 training PIDs. Retailers B and C contribute 26,082 and 3,255 PID-disjoint
queries against 156,351 and 35,096 successfully indexed
products, respectively. Products-10K supplies a public
catalog-growth check. Together, these settings test open-set
retrieval at practical industry scale, cross-retailer transfer,
and index maintenance. Supplementary Sec. S1 details the
splits, gallery policy, and identity checks.

**Comparisons** **and** **implementation.** OpenAI CLIPL/14 [26], DINOv3-L [32], UniCom ViT-L/14 [1], and
Marqo-Ecommerce-L [43] use released checkpoints and
are not adapted by us; the LoRA-adapted CLIP-B/16

comparison system is also evaluated as fixed. Every
method uses the same query and gallery identities with its
prescribed image transform, and normalized embeddings
are ranked by exact FAISS inner product. The native
1024-dimensional catalog-adaptation control is detailed
in Supplementary Sec. S3. Training runs on NVIDIA
A100 graphics processing units (GPUs), with distributed
all-gather yielding 192 catalog candidates per query.
Optional reranking uses Gemini 2.5 Flash over the top
ten. Serving latency is measured on NVIDIA A10G; the
reported 29 _._ 94 ms retrieval latency includes the recorded
query transform, encoding, and exact search, and excludes
VLM reranking. Supplementary Sec. S2 records the model,
input, and baseline configurations.

**Evaluation controls.** All primary queries have one exact
target PID in the candidate gallery, with no PID shared with
training. Every method searches the same candidate identities using exact normalized inner products. External checkpoints retain their prescribed transforms and are not trained
under a common in-domain recipe. Table 1 reports imageonly retrieval; optional VLM refinement is shown in Fig. 4.

**Metrics.** Recall at rank _k_ (R@ _k_ ) is the fraction of queries
retrieving the exact PID among the top _k_ _∈{_ 1 _,_ 5 _,_ 10 _}_ entries; mean reciprocal rank (MRR) averages the reciprocal
of the ground-truth rank. R@1 is primary for the exactproduct workflow using the first returned SKU. Serving latency and catalog-update cost are reported separately.
