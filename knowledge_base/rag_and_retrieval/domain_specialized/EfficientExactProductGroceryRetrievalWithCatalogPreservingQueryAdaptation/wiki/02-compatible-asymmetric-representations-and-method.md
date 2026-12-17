> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Compatible and Asymmetric Representations and Method

**In one sentence:** The paper positions its design against backward-compatible and asymmetric representation literature, then specifies a frozen-catalog method in which only the query tower is adapted — with catalog-space hard negatives, a persistent FAISS index, and an inexpensive image-to-image serving path.

## Key points

- Backward-compatible embeddings align new representations with existing ones [20, 30, 38], while boundary-aware compatibility, stationary representations, and online backfilling reduce model-replacement or gallery-migration cost [3, 24, 28]; asymmetric metric learning and cross-model compatibility connect representations from different models [4, 31], and QuARI learns query-conditioned retrieval-time transformations [39].
- Unlike LiT, which locks the image tower while learning a paired text representation [41], this work locks the catalog image tower and adapts the query image tower for exact-PID retrieval; fixing the catalog space from the outset removes model-upgrade dependence on gallery migration, whose delay or failure can otherwise interrupt deployment.
- Faiss and ScaNN [13, 16] enable large-scale similarity search once embeddings are available, while multimodal models can refine an initial candidate set with richer reasoning [19]; the system therefore searches a frozen Faiss index by default and uses Gemini 2.5 Flash only to rerank the top ten when the deployment latency budget permits.
- Exact-product retrieval requires that model updates not invalidate the indexed catalog and that the primary path remain inexpensive for interactive serving; the two-stage design selects a pretrained retrieval foundation, then treats its catalog space as persistent while concentrating lightweight adaptation on the domain-shifted query pathway.
- Both towers are initialized from the SigLIP2-L visual encoder [36]: the catalog tower $f_{\bar\theta}$ is completely frozen, while the query tower augments its final four encoder blocks with trainable LoRA parameters $\phi$ ($r=16$, $\alpha=32$, inserted into query, key, value, and output projections) and adds a three-layer Transformer query head $h_\psi$ [37], producing normalized 1024-dimensional embeddings.
- Training uses a unidirectional query-to-catalog InfoNCE objective ($\tau = 0.07$) with distributed all-gather giving 192 in-batch catalog candidates per query, detached catalog embeddings, and hard negatives mined as the nearest different-PID products in the same frozen catalog space used at deployment.
- At inference, catalog embeddings are computed once with the frozen encoder and stored in a normalized FAISS [16] inner-product index, so a query-model update changes neither the catalog embeddings **C** nor the index; new products need only a frozen forward pass and an index append.
- The production-derived corpus contains 358,220 curated wild-to-catalog pairs across 183,165 product identifiers (PIDs), 2,832 categories, and 28,507 brands, with approximately 225,000 training pairs and PID-disjoint validation and test partitions; reported serving latency is 29.94 ms on an NVIDIA A10G, including the query transform, encoding, and exact search but excluding VLM reranking.

---
## Compatible and asymmetric representations

> "A separate literature studies model evolution without invalidating stored features. Backward-compatible embeddings align new representations with existing ones [20, 30, 38], while boundary-aware compatibility, stationary representations, and online backfilling reduce model-replacement or gallery migration cost [3, 24, 28]."

Asymmetric metric learning and cross-model compatibility connect representations produced by different models [4, 31], while QuARI learns query-conditioned retrieval-time transformations [39]. LiT locks the image tower while learning a paired text representation [41]; we instead lock the catalog image tower and adapt the query image tower for exact-PID retrieval. Fixing the catalog space from the outset also removes model-upgrade dependence on gallery migration, whose delay or failure can otherwise interrupt deployment. This retail-specific design is evaluated through pretrained foundation comparisons, query-side adaptation, and measured catalog re-embedding cost.

## Efficient retrieval and VLM reranking

Faiss and ScaNN enable large-scale similarity search once embeddings are available [13, 16], while multimodal models can refine an initial candidate set with richer reasoning [19]. Their added inference cost motivates separating a fast image-to-image path from optional semantic refinement. Our system therefore searches a frozen Faiss index by default and uses Gemini 2.5 Flash only to rerank the top ten when the deployment latency budget permits.

## 3. Method

Exact-product retrieval in an evolving retail catalog imposes two requirements beyond matching accuracy: model updates should not invalidate the indexed catalog, and the primary retrieval path should remain inexpensive enough for interactive serving. Both are addressed in two stages: selecting a pretrained retrieval foundation, then treating its catalog space as persistent while concentrating lightweight adaptation on the domain-shifted query pathway. The resulting framework couples frozen-catalog asymmetric learning with catalog-space hard negatives and a direct image-to-image serving path, while richer vision-language model (VLM) reasoning remains optional.

### 3.1. Overview and Problem Formulation

Formally, the training set consists of matched shopper-query and catalog-image pairs

$$D = \{(x_i^{(q)}, x_i^{(c)}, y_i)\}_{i=1}^{N}, \tag{1}$$

where $(x_i^{(q)}, x_i^{(c)})$ is a matched query-to-catalog pair and $y_i$ is its product identifier (PID). Each PID identifies one product; correctness requires retrieving the catalog item labeled $y_i$. Similar size, flavor, and formulation variants remain distinct products, making package-level discrimination central.

Figure 2 summarizes the resulting architecture. The serving path in panel (a) keeps the catalog representation and index persistent while applying learned specialization to the incoming shopper image; optional VLM refinement acts only on the retrieved shortlist. Panel (b) shows how training realizes the same separation: gradients update only the query pathway, while positives and mined hard negatives remain anchored in the fixed catalog space.

![Figure 2, panel a](images/source-p4-1.png)
![Figure 2, panel b](images/source-p4-2.png)

> "Figure 2. Frozen-catalog asymmetry decouples query specialization from catalog migration. (a) The default image-only path searches a persistent catalog index, with VLM reranking reserved for latency-tolerant requests. (b) Query-to-catalog information noise-contrastive estimation (InfoNCE) updates only query-side Low-Rank Adaptation (LoRA) modules and the query head, while fixed catalog embeddings also define the hard-negative neighborhoods. Model improvement therefore leaves the deployed reference space intact."

The query transform $T_q$ applies a fixed foreground standardization before resizing to $512 \times 512$, while $T_c$ only resizes and normalizes the standardized catalog hero image. The former uses an off-the-shelf background-removal utility [8]; it is fixed rather than learned, and the catalog representation remains the direct output of the frozen encoder. Supplementary Sec. S2 records this input convention together with the model and evaluation configuration.

### 3.2. Pretrained Representation Selection

The catalog-preserving constraint makes the choice of pretrained representation consequential: it defines the target space retained during subsequent adaptation. Released retrieval encoders are compared on the shopper-to-catalog task and SigLIP2-L is selected as the foundation. The pretrained comparisons characterize available representations, while Table 1 separately reports the selected backbone before and after query adaptation. Foundation selection requires no catalog-side training.

### 3.3. Lightweight Query Adaptation with a Fixed Catalog

Both towers are initialized from the SigLIP2-L visual encoder [36]. The catalog tower $f_{\bar\theta}$ is completely frozen, where $\bar\theta$ denotes fixed pretrained weights. The query tower uses the same initialization but augments its final four encoder blocks with trainable LoRA parameters $\phi$ and adds a three-layer Transformer query head $h_\psi$ [37]. For a matched pair, the normalized embeddings are

$$\mathbf{q}_i = \mathrm{norm}\big(h_\psi(f_{\bar\theta,\phi}(T_q(x_i^{(q)})))\big), \tag{2}$$

$$\mathbf{c}_i = \mathrm{norm}\big(f_{\bar\theta}(T_c(x_i^{(c)}))\big),$$

where $\mathbf{q}_i, \mathbf{c}_i \in \mathbb{R}^{1024}$ and $\mathrm{norm}(\mathbf{z}) = \mathbf{z} / \|\mathbf{z}\|_2$. Stacking the batch embeddings gives **Q** and **C**, with similarity matrix $\mathbf{S} = \mathbf{Q}\mathbf{C}^{\top}$ as depicted in Fig. 2.

LoRA modules are inserted into the query, key, value, and output projections of the final four query-encoder blocks. For a pretrained projection $\mathbf{W}_0$,

$$\tilde{\mathbf{W}} = \mathbf{W}_0 + \frac{\alpha}{r}\mathbf{BA}, \quad r = 16,\ \alpha = 32, \tag{3}$$

where only the low-rank factors **A** and **B** are optimized. The three-layer query head is also trainable; its parameters are separate from the LoRA adapter count. The catalog tower receives no gradient and has no catalog-side projection head in the final model.

Training uses distributed all-gather over catalog embeddings, giving 192 in-batch catalog candidates per query under the final configuration. Catalog embeddings are detached from the graph, so optimization modifies only the query-side LoRA parameters and query head.

### 3.4. Catalog-Space Hard Negatives

Random batches rarely contain different-PID products from the same visual neighborhood by chance during contrastive training. Exact-PID errors, however, typically involve products already nearby in the fixed catalog representation. For every catalog anchor $i$, the nearest products with a different PID are mined:

$$i^{[\mathrm{hard}]} = \mathrm{TopK}_{j:\, y_j \neq y_i}\, \mathbf{c}_i^{\top} \mathbf{c}_j. \tag{5}$$

Training groups are constructed that deliberately place these near-duplicate products in the same contrastive batch. Mining is performed in the same frozen space used at deployment, so the identity of a hard negative remains stable throughout query-side training. Figure 5 shows different-PID products with cosine similarity near one, exposing the tight visual neighborhoods that make exact-product retrieval difficult. Supplementary Sec. S3 provides additional mined examples.

For a batch of $B$ matched pairs, a unidirectional query-to-catalog information noise-contrastive estimation (InfoNCE) objective is minimized:

$$L_{q \to c} = -\frac{1}{B} \sum_{i=1}^{B} \log \frac{\exp(\mathbf{q}_i^{\top} \mathbf{c}_i / \tau)}{\sum_{j=1}^{B} \exp(\mathbf{q}_i^{\top} \mathbf{c}_j / \tau)}, \quad \tau = 0.07. \tag{4}$$

### 3.5. Optimization and Persistent-Index Inference

The selected model is trained for 8,000 optimizer steps with AdamW, 500-step warmup followed by cosine decay, and gradient clipping. Training updates only the query-side LoRA modules and Transformer head. Catalog embeddings are computed once with $f_{\bar\theta}$ and stored in a normalized FAISS [16] inner-product index.

At inference, a shopper image is encoded once to obtain **q** and exact nearest-neighbor search returns

$$\mathrm{TopK}_j\, \mathbf{q}^{\top} \mathbf{c}_j. \tag{6}$$

A query-model update changes neither **C** nor the existing FAISS index. New products require a frozen catalog forward pass and an index append; modified catalog images likewise require updating their affected vectors. Existing, unchanged products do not require re-embedding after a query-model update. An optional VLM stage may rerank the retrieved top-$K$ candidates when the application can afford additional latency; the default path remains pure image-to-image retrieval.

## 4. Experiments

The two-stage design is evaluated first by comparing pretrained retrieval foundations and then by measuring query adaptation within the selected catalog space. Retrieval accuracy is paired with serving and catalog re-embedding measurements, and additional retailers, public catalog growth, and shelf queries are examined. The native 1024-dimensional catalog-adaptation control is reported in Sec. 4.4.

### 4.1. Experimental Setup

**Datasets and protocol.** The production-derived grocery corpus contains 358,220 curated wild-to-catalog pairs across multiple retailer sources, spanning 183,165 product identifiers (PIDs), 2,832 categories, and 28,507 brands. Training uses approximately 225,000 pairs with PID-disjoint validation and test partitions. The primary retailer is anonymized as Retailer A and the additional retailers as Retailers B and C.

| Setting | Queries / photographs | Catalog |
|---|---|---|
| Retailer A | 6,999 shopper photographs, reduced to 6,172 unique-PID queries | 138,188-PID union catalog; none of its evaluation PIDs overlaps the 137,211 training PIDs |
| Retailer B | 26,082 PID-disjoint queries | 156,351 successfully indexed products |
| Retailer C | 3,255 PID-disjoint queries | 35,096 successfully indexed products |
| Products-10K | Public catalog-growth check | — |

Together, these settings test open-set retrieval at practical industry scale, cross-retailer transfer, and index maintenance. Supplementary Sec. S1 details the splits, gallery policy, and identity checks.

**Comparisons and implementation.** OpenAI CLIP L/14 [26], DINOv3-L [32], UniCom ViT-L/14 [1], and Marqo-Ecommerce-L [43] use released checkpoints and are not adapted; the LoRA-adapted CLIP-B/16 comparison system is also evaluated as fixed. Every method uses the same query and gallery identities with its prescribed image transform, and normalized embeddings are ranked by exact FAISS inner product. The native 1024-dimensional catalog-adaptation control is detailed in Supplementary Sec. S3. Training runs on NVIDIA A100 GPUs, with distributed all-gather yielding 192 catalog candidates per query. Optional reranking uses Gemini 2.5 Flash over the top ten. Serving latency is measured on NVIDIA A10G; the reported 29.94 ms retrieval latency includes the recorded query transform, encoding, and exact search, and excludes VLM reranking. Supplementary Sec. S2 records the model, input, and baseline configurations.

**Evaluation controls.** All primary queries have one exact target PID in the candidate gallery, with no PID shared with training. Every method searches the same candidate identities using exact normalized inner products. External checkpoints retain their prescribed transforms and are not trained under a common in-domain recipe. Table 1 reports image-only retrieval; optional VLM refinement is shown in Fig. 4.

**Metrics.** Recall at rank $k$ (R@$k$) is the fraction of queries retrieving the exact PID among the top $k \in \{1, 5, 10\}$ entries; mean reciprocal rank (MRR) averages the reciprocal of the ground-truth rank. R@1 is primary for the exact-product workflow using the first returned SKU. Serving latency and catalog-update cost are reported separately.

**Covers:** Related-work paragraphs on compatible and asymmetric representations and on efficient retrieval/VLM reranking, continuing through Sec. 3 Method (3.1 Overview and Problem Formulation, 3.2 Pretrained Representation Selection, 3.3 Lightweight Query Adaptation with a Fixed Catalog, 3.4 Catalog-Space Hard Negatives, 3.5 Optimization and Persistent-Index Inference) and into Sec. 4 Experiments, Sec. 4.1 Experimental Setup (datasets and protocol, comparisons and implementation, evaluation controls, and metrics).
