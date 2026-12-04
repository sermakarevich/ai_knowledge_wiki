# OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights
Source: https://arxiv.org/abs/2612.02432
Kind: pdf
Fetched: 2026-12-04T05:47:53.079488+00:00
Tool: pdftotext

                                                        OpenEmbed: A Family of Frontier Multimodal Embedding Models
                                                                   with Open Data, Code, and Weights

                                                  Yanqing Liu1               Letian Zhang1             Huaxiu Yao2             Zeyu Zheng3        Yuyin Zhou1             Cihang Xie1
                                            1                                                     2                                                        3
                                                University of California, Santa Cruz                  University of North Carolina at Chapel Hill              University of California, Berkeley

                                                                                    Project page                § Code              Models         Data




arXiv:2612.02432v1 [cs.CV] 1 Dec 2026
                                          (a) Post-training materials               (b) MMEB-V2 image score by model size                     (c) Image and document retrieval
                                                                                                 WeMM-Emb.∗                  Ovis-VL-Emb.                                    DOCCI ViDoRe V3
                                                             Data Code Weights              Qwen3-VL-Emb.∗                   DME                                            T→I R@1 nDCG@10
                                                                                                                                                                                      r          p
                                          API only                                                                                                  Gemini Embedding 2         93.4       55.0
                                           Gemini, Nova       ✗     ✗        ✗                                               OpenEmbed
                                           Voyage, Seed                            80           79.1                         81.1
                                                                                                               80.5                                 Nova Multimodal                   r          r
                                                                                                                                                    Embeddings                 84.0       51.4
                                          Open weights
                                           WeMM, Qwen                              75                                                                                                 r          p
                                           Ovis               ✗     ✗        ✓                74.9                                                  Voyage Multimodal 3.5      83.8       56.7
                                                                                   65                      64.9 VLM2Vec-V2 (fully open)
                                           NVIDIA
                                           Nemotron 3.5       ✗              ✓           0.8B          2B       4B     8–9B                         Nemotron 3.5 Embed 8B 83.1            61.6
                                                                                   MMEB-V2                                Image VisDoc
                                          OpenEmbed                                     Seed1.6-Embedding                     78.0   82.4           OpenEmbed-2B               94.7       56.9
                                          Fully open         ✓     ✓         ✓          size undisclosed
                                                                                        OpenEmbed-2B                          79.1   80.5           OpenEmbed-9B               96.4       59.7
                                           partly released     ✗ not found              OpenEmbed-9B                          81.1   82.4

                                        Figure 1. OpenEmbed combines frontier-competitive multimodal embedding performance with fully open post-training. (a) Open-
                                        Embed: fully released (Sec. L); : training and fine-tuning examples available (Tab. S27). (b) On MMEB-V2 images, OpenEmbed is
                                        within 0.8 points of the same-size WeMM-Embedding; ∗ reproduced by us (Tab. 1). (c) DOCCI [84], ViDoRe V3 [68] (8 public sets,
                                        English queries; Nova: query language unspecified); r reported, p recomputed from public results (Sec. C); others measured by us.

                                                                        Abstract                                               sion adaptation, explicit page negatives, and decoupled dis-
                                                                                                                               tillation drive these gains. We release our data, code, and
                                        Industry labs offer leading multimodal embedding mod-                                  weights to support fully reproducible multimodal embed-
                                        els only via proprietary APIs (e.g., Google, Amazon,                                   ding research.
                                        ByteDance) or open weights (e.g., Alibaba, Tencent,
                                        NVIDIA), without releasing their full post-training data,
                                        recipes, and code. We present OpenEmbed, a family                                      1. Introduction
                                        of 0.8B–9B multimodal embedding models with frontier-                                  Multimodal embedding models have evolved from CLIP-
                                        competitive performance and fully open post-training. Built                            style dual encoders [92] to encoders built on multimodal
                                        on Qwen3.5 backbones over 122 datasets (51M curated                                    large language models (MLLMs) [37, 38, 65, 125]. These
                                        query–target pairs), our two-stage recipe pairs contrastive                            models offer a unified retrieval interface across images, text,
                                        learning with decoupled distillation. Across 2B–9B, Open-                              composed queries, and visual documents. However, lead-
                                        Embed matches or approaches leading industry models on                                 ing industry models are available only through proprietary
                                        MMEB-V2, scoring 81.1 on its 36 image tasks (including a                               APIs [7] or open-weight checkpoints [56, 100, 130], with
                                        state-of-the-art 97.6 on grounding) and 82.4 on 24 visual-                             closed post-training data, recipes, and code (Fig. 1a). Fully
                                        document tasks at 9B. OpenEmbed-2B exceeds the strongest                               open alternatives lag far behind: on MMEB-V2 [75] im-
                                        prior fully open 2B model (VLM2Vec-V2) by 14 points on                                 ages, VLM2Vec-V2 (2B) and even the larger UniME-V2
                                        images and 11 on visual documents. OpenEmbed-9B also                                   (7B) trail WeMM-Embedding-2B [130] by 15 and 8 points
                                        surpasses public benchmark results for Google, Amazon,                                 (Tab. 1). Closing this gap would let the community repro-
                                        and Voyage APIs on DOCCI and ViDoRe V3. Controlled                                     duce frontier models and systematically study how data and
                                        ablations show that broader task coverage, lightweight vi-                             training choices shape their performance.


                                                                                                                         1
                                                                                    Pairs presented by the final 2B stage 1 (26.1M)     Rows ( ) vs. pairs ( )
 MagicBrush                                              Image-edit retrieval
                                                                                                          GeoDE, . . .                    MMEB + same-source (30)
 Query instruction “let the asparagus be replaced with sausages”                                             5%           VisualNews     3%               27%
 Query · reference image             Target · edited image                           MMEB retrieval                           8%          Added sources (15)
                                                                                        14%                                                 8%           25%
                 detail                                     detail                                       VQAv2, . . .
                                                                                                           8%            MapQA, . . .     Documents (21)
                                                                                                                                          5%         15%
                                                                                          MMEB           NQ, . . .                        Text retrieval (10)
                                                                                     MMEB CLS                              DocBank          8% 10%
                                                                                                          4%                 6%
                                                                                      VQA  5%                                             ImageNet-21k, Places (2)
                                                                                       7%                                                  10%            29%
 − Also used as a negative                  + Paired positive                                                            DocVQA
                                                                                                                                          Grounding, knowledge (6)
                                                                                                                                         3%       9%
 MSCOCO                             caption → photo                                  ImageNet-               RefCOCO
                                                                                                                4%                        Image editing (25)
 “A curved sectional couch in a living room.”                                           21k                                              3%                    45%
                                                                                        7%                                editing 3%
                                                                                                              InfoSeek
                                                                                                                                           0%      25%     50%

 InfographicsVQA          page target · answer omitted
 “What is the percentage growth in population
 in South Africa since 2000?”                                                       Figure 3. Sampling weights, not dataset sizes, govern the final 2B
                                                                                    stage 1 mixture. Right: each family’s share of the 51M records vs.
Unified pairs     Stage 1              Stage 2            OpenEmbed
109 datasets      contrastive         + distillation      0.8 / 2 / 4 / 9B          presented pairs (dataset counts in parentheses; all 109 in Tab. S23).
                  +13 web sets for 9B                                               Excludes the 9B-only web pool (Tab. S22).
Figure 2. Heterogeneous annotations are converted into unified
                                                                                       Our contributions are:
retrieval pairs for both training stages (examples: Sec. H).
                                                                                    • Fully open post-training: 51M curated query–target
                                                                                      pairs and a complete two-stage recipe. We release pro-
    We introduce OpenEmbed, a family of 0.8B–9B mul-
                                                                                      cessed training records, per-record provenance, training
timodal embedding models with fully open post-training.
                                                                                      and evaluation code, model weights, and cached teacher
Starting from open-weight Qwen3.5 base models [91], we
                                                                                      embeddings (Sec. L).
combine 51M curated query–target pairs with a two-stage
                                                                                    • Frontier-competitive models:        a 0.8B–9B family
training recipe. The first stage learns a shared embed-
                                                                                      matching or approaching leading industry models on
ding space across diverse tasks through contrastive learning
                                                                                      MMEB-V2, surpassing public results for three commer-
with lightweight vision-tower adaptation; the second refines
                                                                                      cial APIs on DOCCI and ViDoRe V3, and scoring 75.2
this space through decoupled knowledge distillation from
                                                                                      on MMEB-V2 images at 2B with only 64 dimensions.
cached embeddings of two open-weight teachers (Sec. 3).
                                                                                    • Empirical findings: controlled ablations isolating the
    We convert heterogeneous public annotations into a uni-
                                                                                      gains from broader task coverage, reduced-scale vision-
fied query–target format with explicit negatives. For exam-
                                                                                      tower LoRA over freezing or full fine-tuning, explicit
ple, reference images and edit instructions are paired with
                                                                                      document negatives, and decoupled distillation over stan-
edited images, while document questions are paired with
                                                                                      dard KL (Tab. 3).
relevant pages. Spanning 122 public datasets, our collection
adds training coverage for task types lacking MMEB-V2
                                                                                    2. Training Data
training splits and balances sources via sampling weights
and repetition caps. Under matched training conditions, this                        Our training mixture is shaped by three design choices:
curated mixture substantially outperforms standard bench-                           unifying heterogeneous public annotations into a com-
mark training data across both image and document re-                               mon query–target format (Fig. 2), extending coverage to
trieval (Tab. 3a).                                                                  tasks and document domains missing from standard bench-
    Even after stage 1 alone, OpenEmbed-2B reaches 77.3                             mark splits, and balancing source contributions via dataset-
on MMEB-V2 images and 78.2 on visual documents—                                     specific sampling weights and repetition caps.
already surpassing VLM2Vec-V2 and UniME-V2 (7B) on
both, and open-weight Qwen3-VL-Embedding-2B on im-                                  2.1. From public datasets to training pairs
ages (75.0). With stage 2 distillation, OpenEmbed stays                             Each training example is formatted from its source anno-
within 0.8 points of WeMM-Embedding at 2B, 4B, and                                  tations as a query–target pair. Captions pair with photos,
9B on MMEB-V2 images (Fig. 1b, Tab. 1). Specifically,                               classification maps an image to its class label, and image-
OpenEmbed-2B exceeds VLM2Vec-V2 by 14 points on im-                                 editing instructions pair a reference image with the edited
ages and 11 on visual documents, while OpenEmbed-9B                                 target (using the reference image as an explicit negative).
reaches 81.1 on images (including a state-of-the-art 97.6                           Document questions pair with relevant pages, whereas stan-
on grounding) and 82.4 on documents. Beyond MMEB-                                   dard VQA pairs an image and question with a text answer.
V2, OpenEmbed outperforms public scores for Gemini Em-                              All records follow a unified schema consisting of a query
bedding 2, Amazon Nova, and Voyage Multimodal 3.5 on                                and target (each an image, text, or both), optional explicit
DOCCI (2B/9B; Fig. 6b) and ViDoRe V3 (9B; Fig. 1c).                                 negatives, a task instruction, and per-record provenance.


                                                                                2
   We train on 109 curated public datasets totaling 51M                  Image / page              Instruction + text

query–target records (Fig. 3 and Tab. S23). This collec-                                            “Two dogs of the same breed
                                                                                                    on the floor.”
tion spans official MMEB-V2 splits and newly built splits
                                                                                           LoRA
for uncovered tasks, additional image–text datasets, text                 Vision encoder          Token merger             Tokenizer
retrieval, classification, grounding, knowledge retrieval,
image editing for composed retrieval, and 21 document                                       ...                          <embedding>
sets, including 17 visual-document sets from ColPali [21],
VisRAG [122], Docmatix-IR, and vdr-multilingual [66]                      Qwen3.5 language model                                  LoRA

(Sec. F).                                                                                                  L2 normalize
                                                                                                                           hemb

                                                                          Embedding
Extending task coverage. Sixteen of the 36 MMEB-V2                                                         Matryoshka prefix
image tasks lack official training splits and are designated              First d dims                     Re-normalize after truncation

out-of-distribution (OOD). We build same-source training
                                                                       Figure 4. Queries and candidates share a Qwen3.5 encoder. The
sets for 13 of them from the public training splits of their un-
                                                                       ℓ2 -normalized final hidden state of <embedding> forms the em-
derlying datasets (following MMEB-V2’s pair-construction               bedding; Matryoshka prefixes are re-normalized after truncation.
rules for VizWiz and Visual7W-Pointing). Only the test-
only ImageNet-A, ImageNet-R, and ObjectNet benchmarks                  2.3. Data filtering
lack same-source training data, meaning the other 13 OOD
tasks are not strictly zero-shot for our models (marked in             We detect train–test overlap by matching source identifiers,
Tab. S2). We further broaden domain coverage with related              exact image hashes, near-duplicate images, and normalized
public sources, including GeoDE [93], OpenStreetView-                  text. When scanning against the 36 MMEB-V2 image tasks,
5M [1], and MapQA [8] (Tab. S21).                                      we exclude exact test items from curated task datasets while
                                                                       retaining records that share an image or text with a test item
                                                                       under a different question or task. Conversely, for the web-
The web pool. Beyond the 109 curated datasets, we con-                 caption pools, ImageNet-21k, Places365, and image-editing
struct a 13-dataset web pool (122 datasets in total) contain-          corpora, we enforce a stricter policy that removes any
ing 1.47B records: roughly 1.06B retrieval captions and                record flagged by our overlap scan regardless of question
questions generated with Gemma 4 [99] over approximately               or task. In addition, the 17 added visual-document datasets
200M DataComp-1B [22] images, alongside raw alt-texts                  are filtered to exclude all VisDoc test pages and queries.
and recaptions [57]. We keep this pool separate from the               Detailed filtering rules, overlap counts, and rescored evalu-
curated mixture: the 0.8B, 2B, and 4B models do not sam-               ation results are reported in Secs. K.1 and K.2.
ple it, as it yielded no gain in a matched 2B comparison
(Sec. D), whereas the 9B model draws 7.0M of its 33.1M                 3. Training Recipe
stage-1 training pairs from it and none in stage 2.
                                                                       We train OpenEmbed in two stages. Stage 1 trains LoRA
                                                                       adapters [32] (r=64, with a reduced scale α/r=1/32 in the
2.2. Sampling the mixture
                                                                       vision tower) across both the language model and vision
At each training step, we sample one dataset according to its          tower via contrastive learning, presenting 26.1M pairs from
configured weight and draw a mini-batch from it. To pre-               the 109 curated datasets at 2B. Stage 2 widens the language-
vent overfitting on small datasets, each dataset is capped at          model adapters to r=256 and introduces knowledge distil-
six passes over its records, with excess weight redistributed          lation from cached teacher embeddings over another 9.7M
to uncapped datasets within the same family. Accounting                pairs. The 0.8B, 4B, and 9B models follow the same two-
for repetitions, the final 2B stage 1 presents 26.1M pairs             stage recipe, adjusting only embedding dimensions, param-
(ranging from 0.03 passes over large image-editing corpora             eter sharding, and step counts for scale, with 9B stage 1
to six passes over small MMEB-V2 splits), while stage 2                also sampling from the web pool. Full hyperparameters and
presents another 9.7M pairs from the same curated mix-                 per-scale configurations are given in Tab. S18 and Sec. I.2.
ture (Tab. S22). Per-dataset configurations specify each
source’s sampling weight, negative-sampling policy, and                Architecture. OpenEmbed builds on Qwen3.5 base mod-
visual-token budget. To support full reproduction, we re-              els [91], whose language backbone interleaves Gated
lease the exact processed training records alongside these             DeltaNet linear attention [116] with full attention. To en-
sampling configurations, overlap exclusion lists, and a li-            code heterogeneous query and candidate modalities through
cense manifest detailing each source’s terms and distribu-             a unified interface, each input is formatted as a single user
tion mode (Sec. L).                                                    turn ending with a dedicated <embedding> token. The
                                                                       ℓ2 -normalized final hidden state at this token yields the full-


                                                                   3
Table 1. MMEB-V2 performance across model sizes: images (36 tasks, hit@1; CLS, VQA, RET, GRD: task groups) and VisDoc (24 tasks,
nDCG@5). Bold: best per column within a size group, excluding stage-1 rows; ties at the shown precision are all bold.

Model                                Size                Open (D/C/W)           CLS        VQA         RET         GRD         Image         VisDoc
 Under 1B parameters
EmbeddingGemma 2 [25, 107] 0.4B                               ✗/✗/✓             54.4        41.9        65.8        77.4          57.3           67.8
                       †
OpenEmbed (ours)                     0.8B                    ✓/✓/✓              67.9        74.2        74.2        96.5          74.9           78.5
 About 2B parameters
Qwen3-VL-Embedding [56]∗             2B                       ✗/✗/✓             70.3        74.4        74.8        88.8          75.0           79.2
DME [11]                             2B                       ✗/✗/✗             68.6        76.2        75.6        94.3          75.9           79.9
WeMM-Embedding [130]∗                2B                       ✗/✗/✓             74.7        79.3        79.4        94.3          79.7           80.4
Ovis-VL-Embedding [100]              2B                       ✗/✗/✓             76.9        82.1        77.7        95.2          80.6           80.5
VLM2Vec-V2 [75]§                     2B                      ✓/✓/✓              62.9        56.4        69.6        77.1          64.9           69.2
OpenEmbed (stage 1, no KD)           2B                      ✓/✓/✓              71.1        76.7        76.5        96.9          77.3           78.2
OpenEmbed (ours)†                    2B                      ✓/✓/✓              74.1        77.8        78.1        97.5          79.1           80.5
 About 4B parameters
WeMM-Embedding [130]∗                4B                       ✗/✗/✓             75.2        81.0        80.7        95.2          80.8           82.0
                       †
OpenEmbed (ours)                     4B                      ✓/✓/✓              74.5        80.5        79.8        97.3          80.5           81.6
 7B to 9B parameters
DME [11]                             9B                       ✗/✗/✗             74.5        80.9        78.2        94.6          79.8           82.0
Qwen3-VL-Embedding [56]∗             8B                       ✗/✗/✓             74.2        81.3        80.1        92.2          80.1           82.5
WeMM-Embedding [130]∗                9B                       ✗/✗/✓             76.3        82.1        81.6        95.5          81.8           83.2
Ovis-VL-Embedding [100]              9B                       ✗/✗/✓             80.1        86.7        81.0        95.5          84.0           83.1
UniME-V2 [29]                        7B                      ✓/✓/✓              65.6        68.7        73.1        90.9          71.8           56.7
                       †
OpenEmbed (ours)                     9B                      ✓/✓/✓              75.7        81.0        80.1        97.6          81.1           82.4
 Size not disclosed (API)
Seed1.6-Embedding [7]                Undisclosed              ✗/✗/✗             75.1        74.9        79.3        89.1          78.0           82.4
Open (D/C/W): post-training data, code, and weights (Sec. L). † Distilled in stage 2 from open-weight teachers (stage 1 uses 8B-mined negatives on four
VQA sets only; Sec. 3). ∗ Evaluated with our pipeline (Sec. 4.1); unmarked rows are author-reported (Seed1.6 VisDoc uses its corrected leaderboard
submission; § VisDoc from [56]). Expanded models, our Ovis-2B re-evaluation, and SQA-dedup: Tab. S1.

width embedding, while Matryoshka prefixes [48] truncate                        didates other than cti identical to cti , positive targets of
to the first d dimensions and re-normalize (Fig. 4). Dur-                       other batch items sharing query qi , and near-duplicates
ing training, visual inputs are capped at 1,024 visual tokens                   of cti under stop-gradient model embeddings. Explicit
for general images and 1,280 tokens for document pages                          negatives bypass the near-duplicate filter because many
(Sec. A).                                                                       are hard negatives by construction (e.g., source images in
                                                                                image-editing pairs). Four VQA sets (DocVQA, Infograph-
Contrastive objective. Each step samples one dataset and                        icsVQA, ChartQA, and TextVQA) include hard negatives
a batch of N query–target pairs. For query qi , let ti index                    mined with Qwen3-VL-Embedding-8B [56] after exclud-
its paired positive target cti within the candidate pool Ci ,                   ing answers equivalent to the ground truth; other datasets
comprising all N in-batch targets plus any explicit negatives                   include source-provided explicit negatives where available.
for qi . We minimize the InfoNCE loss:                                          Per-dataset batch sizes span 512 to 8,192 pairs (assigning
                                                                                smaller batches to small splits so they receive sufficient gra-
                      N
                 1 X          exp(s(qi , cti )/τ )                              dient steps), combining dataset-specific sequence binning
     Lnce = −          log P                           ,              (1)       with two-pass GradCache [23] to fit large batches in mem-
                 N i=1      c∈Ci \Di exp(s(qi , c)/τ )
                                                                                ory and custom Pallas FlashAttention-2 backward kernels
where s(·, ·) denotes cosine similarity and τ is a learnable                    to speed up vision-tower LoRA blocks by 2.3× over dense
temperature; Lnce is averaged across Matryoshka widths d                        attention (Sec. I).
(from 64 to full width) in stage 1 and computed at full width
in stage 2. To avoid penalizing valid in-batch matches, Di                      Distillation. In stage 2, knowledge distillation aligns the
masks likely false negatives from the denominator: can-                         student with a teacher’s candidate similarity distribution,


                                                                            4
 Single-modality queries and targets                                                                                                            Query → Top-1 result
(a) Text → Text                                      (b) Text → Image                           (c) Image → Text                    (d) Image → Image
HotpotQA · text retrieval                            ViDoRe V3 · document retrieval             MSCOCO · caption retrieval          NIGHTS · visual similarity
Are the Laleli              . . . The Esma           estimated skilled            Excerpt
Mosque and Esma             Sultan Mansion           labor needs                  130 000                     A wooden ball on
Sultan Mansion              [. . .] in Ortaköy      for EU green                 to 145 000                  top of a wooden
located in the same         neighborhood of          transition by       additional skilled                   stick.
neighborhood?               Istanbul . . .           2030                workers . . .
 Image + text queries or targets                                                                                                                Query → Top-1 result

(e) Text → Image + Text                                       (g) Image + Text → Image                        (h) Image + Text → Image + Text
WebQA · multimodal retrieval                                  CIRR · composed image retrieval                 OVEN · entity retrieval
Does a Minnetonka
Rhododendron                              . . . Minnetonka
                                                                                                                                                        Piña colada.
flower have petals
                                        + Rhododendron                                                                                                  The piña
in a cup shape?                           flower . . .
                                                                                                                                                        colada [. . .]
(f) Image + Text → Text
                                                                                                                                                      + is a cocktail
                                                                                                                                                        made with
GQA · answer retrieval                                        + Two dogs of the                               + Which category of                       rum, cream
                                                                same breed on the                               food is shown in
         + What is this bird          This is a parrot.         floor.                                          the image?
                                                                                                                                                        of coconut . . .
           called?


Figure 5. One encoder, eight retrieval formats. Representative OpenEmbed-2B queries and top-1 cosine-similarity matches (instructions
omitted; selection rules and candidate pools: Sec. H). Document pages are encoded as images; highlights and excerpts are for display only.

supervising both positive alignment and relative negative                                   MMEB-V2 images in our evaluation), both ported to JAX
ranking. Teacher embeddings t for queries and positive                                      and verified against their reference implementations. Each
targets are precomputed and cached offline (released with                                   distilled dataset uses a single teacher: the 9B teacher for 24
the records; Sec. L). For query qi , let Ki index the in-batch                              datasets and the 8B teacher for the remaining 51, assigned
paired targets that have cached teacher embeddings and are                                  based on teacher accuracy and empirical student gains per
not masked by Di , with ti ∈ Ki as the positive and Ki \{ti }                               domain (Sec. I.1). The remaining 34 datasets—including
as in-batch negatives (explicit negatives lack cached teacher                               image-editing corpora, grounding sets, and VizWiz (where
embeddings and enter only Eq. (1)). Over k ∈ Ki , the                                       the 8B teacher trails our stage-1 checkpoint; Tab. S2)—use
teacher and student distributions are                                                       Eq. (1) alone.
                                              
                pt (k) ∝ exp s(tqi , tck )/τt ,
                                                                                           Implementation. We train all models in JAX/Flax on
                ps (k) ∝ exp s(qi , ck )/τ ,                                                TPU v5p. Training OpenEmbed-2B takes roughly 40 hours
                                                                                            on 32 chips, while offline teacher caching eliminates live
using τt = 0.02 and full-width student embeddings. Be-                                      teacher forward passes during stage 2 (Sec. I.3).
cause standard KL scales negative-distribution gradients by
1 − pt (ti ), a high-confidence teacher suppresses supervi-                                 4. Model Capabilities
sion among negatives. Following decoupled knowledge
distillation [126], we separately match the binary positive-                                A single OpenEmbed encoder serves all eight query–target
versus-rest probabilities b(p) = (p(ti ), 1−p(ti )) and the re-                             formats (Fig. 5); below, we evaluate retrieval quality across
normalized negative distribution p̂(k) = p(k)/(1 − p(ti ))                                  both standard and held-out benchmarks.
over k ∈ Ki \ {ti } via the symmetric divergence
                                                                                            4.1. Setup and development protocol
                    1 X                            
                                                                                            We evaluate on MMEB-V2 [75], covering 36 image tasks
            Lkd =          D(pt , ps ) + D(ps , pt ) ,
                   |R|                                                         (2)          (10 classification, 10 VQA, 12 retrieval, and 4 grounding
                       i∈R

        D(p, p ) = KL b(p) ∥ b(p′ ) + KL p̂ ∥ p̂′ ,
              ′
                                                                                          tasks; hit@1 over 1,000 candidates each) and 24 visual-
                                                                                            document tasks (nDCG@5; Sec. B.1), using the evalua-
where R indexes batch pairs whose query and positive tar-                                   tion codebase released with Qwen3-VL-Embedding [56]
get both carry cached teacher embeddings (Lkd = 0 if                                        with each model in its native input template. This
R = ∅). Stage 2 minimizes Lnce + λ Lkd (λ = 0.5), learn-                                    pipeline reproduces reported MMEB-V2 image scores for
ing one student temperature τ per task group (classification,                               WeMM-Embedding [130] across three sizes and Qwen3-
document, text-only, and other).                                                            VL-Embedding across two within 0.07 points (Sec. A).
                                                                                            We retain these pipeline scores for MMEB-V2, while stan-
Teachers. Stage 2 distills 75 of the 109 curated datasets                                   dalone ViDoRe V2 and V3 evaluations use standard graded
from two open-weight teachers, Qwen3-VL-Embedding-                                          nDCG@10 (Sec. C.4). Because MMEB-V2 provides no
8B [56] and WeMM-Embedding-9B [130] (81.8 on                                                validation split, we developed our recipe on MMEB-V2 and


                                                                                       5
  (a) Compact embeddings: the first k dimensions                                 (b) Document and image–text retrieval
                                 OpenEmbed-2B                                                     ViDoRe V2 ViDoRe V3              DOCCI
                                 WeMM-Embedding-2B
                                 Qwen3-VL-Embedding-2B          Model                            all      en                    T→I      I→T
                                                                OpenEmbed-2B                    63.9     65.5          56.9     94.7     91.8
                       75.2 at 64D
                                                                OpenEmbed-9B                    67.7     68.2          59.7     96.4     95.1
                 80                                             WeMM-Embedding-2B [130]         61.7     63.3          55.3     94.1     94.4



   image score
                                                                Qwen3-VL-Embedding-2B [56]      66.9     68.6          56.0     91.2     92.6
                 75                                             Nemotron 3.5 Embed 1B [82]      62.9     64.2          59.4     46.5     37.6u
                      74.3                                      WeMM-Embedding-9B [130]         65.2     66.0          59.1     96.9     95.7
                 70                                             Qwen3-VL-Embedding-8B [56]      71.1     71.7          60.4     94.3     95.6
                                                                Nemotron 3.5 Embed 8B [82]      67.6     68.4          61.6     83.1     80.4u
                 65   66.8                                      Gemini Embedding 2 [96]         64.7m 65.6m            55.0p    93.4r    91.3r
                                                                Amazon Nova Multimodal               60.6r             51.4r    84.0r    76.5r
                      64       128   256    512   1024   2048   Embeddings [88]
                             Embedding dimensions k             Voyage Multimodal 3.5 [108]            65.5r           56.7p    83.8r    77.4r
                              (first k, re-normalized)

Figure 6. (a) MMEB-V2 image score using the first k dimensions (dotted: full-width Qwen3-VL-Embedding-2B). (b) ViDoRe V2 [71] (4
public sets; all or English queries) and V3 [68] (8 public sets, English): nDCG@10; DOCCI [84]: Recall@1 (query language unspecified
for Nova V3 and V2 scores spanning both columns). m MTEB [78]; r reported; p recomputed from public outputs; u undocumented image-
query mode; unmarked: measured by us (Secs. C.1 and C.4).

held out ViDoRe V3 and MIEB entirely to evaluate out-of-                    directions, while trailing WeMM-Embedding-9B.
benchmark generalization. Paired standard errors are com-
                                                                            4.3. Compact embeddings
puted across tasks on MMEB-V2 and via paired bootstrap
resampling over queries on ViDoRe V3 and MIEB; we treat                     Using only the first 64 of its 2,048 dimensions
differences below roughly 0.3 points as within noise.                       (Fig. 6a), OpenEmbed-2B scores 75.2 on images—0.9
                                                                            above WeMM-Embedding-2B (74.3), 8.4 above Qwen3-
4.2. Performance across model sizes                                         VL-Embedding-2B (66.8) at 64D, and matching full-width
OpenEmbed-2B scores 79.1 on image tasks and 80.5 on vi-                     Qwen3-VL-Embedding-2B (75.0)—while trailing WeMM-
sual documents, exceeding the strongest prior fully open                    Embedding-2B by 0.5 to 0.7 points from 256D upward.
2B model, VLM2Vec-V2, by 14 and 11 points (Tab. 1).                         On MMEB-V2 VisDoc, both models score 76.5 at 256D,
Against open-weight industry models, OpenEmbed-2B                           whereas OpenEmbed-2B leads by 6.9 nDCG@5 points at
trails WeMM-Embedding-2B by 0.6 points and leads                            64D (68.1 vs. 61.2), cutting index storage by 32× at identi-
Qwen3-VL-Embedding-2B by 4.1 on images (with com-                           cal encoding cost.
parable gaps on the 20 shared in-distribution tasks alone;                  4.4. Beyond the development benchmark
Sec. B), while our 4B and 9B models stay within 0.8
points of WeMM-Embedding. On grounding, OpenEmbed-                          Evaluation on ViDoRe V3. Across the eight public Vi-
9B averages 97.6 and OpenEmbed-2B 97.5, outperform-                         DoRe V3 datasets [68], OpenEmbed-2B and -9B score 56.9
ing both WeMM-Embedding-9B and Ovis-VL-Embedding-                           and 59.7, outperforming WeMM-Embedding at both sizes
9B (95.5). Even after stage 1 alone, OpenEmbed-2B                           and Qwen3-VL-Embedding at 2B (vs. 60.4 for Qwen3-VL-
reaches 77.3 on images and 78.2 on VisDoc (comparable                       Embedding-8B; Fig. 6b). OpenEmbed-9B also surpasses
to WeMM-Embedding-2B’s reported 77.7 and 78.9 [130]),                       Gemini Embedding 2 (55.0) and Voyage Multimodal 3.5
while OpenEmbed-0.8B matches Qwen3-VL-Embedding-                            Table 2. MIEB across 18 tasks (Tabs. S6 and S7). Comp.: compo-
2B on images (74.9 vs. 75.0) and trails by 0.7 on VisDoc.                   sitionality; Vis. QA: vision-centric QA; Vis. STS: visual semantic
                                                                            similarity of rendered sentences. Scores: main metric × 100 (un-
Industry models. On ViDoRe V2 (part of MMEB-V2                              weighted mean; bold: best per size group).
VisDoc), OpenEmbed-9B leads MTEB’s re-evaluation of
Gemini Embedding 2 by 3.0 points across all queries and                                                        Comp. Vis. QA Vis. STS Mean
2.6 on English, whereas OpenEmbed-2B trails it by 0.8                          Model                            (7)    (6)      (5)   (18)
overall and 0.1 on English; Qwen3-VL-Embedding remains                         EmbeddingGemma 2 (0.4B)         45.83    49.83    78.94    56.36
ahead at both scales (Fig. 6b). For cross-modal retrieval on                   OpenEmbed-0.8B                  40.75    67.75    78.00    60.10
DOCCI, both OpenEmbed-2B and OpenEmbed-9B surpass                              WeMM-Embedding-2B               46.13    72.35    81.36    64.66
the scores reported by Google for Gemini Embedding 2,                          Qwen3-VL-Embedding-2B           47.40    71.69    79.30    64.36
Amazon Nova, and Voyage Multimodal 3.5 in both retrieval                       OpenEmbed-2B                    43.36    74.12    79.75    63.72



                                                                        6
Table 3. Controlled training studies (points; paired SE in parentheses, Sec. 4.1). (a) Curated vs. 30-dataset reference mixture (Sec. D)
under an identical OpenEmbed-2B stage-1 recipe and 26.1M-pair budget. (b) Vision-tower LoRA (α/r=1/32) vs. freezing across stages
and vs. full fine-tuning (FT) in stage 1. (c) Cumulative 2B recipe additions; row 2 retains row 1’s page negatives (Sec. F). (d) Stage-2
distillation vs. matched undistilled controls (Fig. S3).

                                     (a) Curated mixture vs. benchmark reference (2B stage 1, 26.1M pairs)
 Training data                     Chip-hours     Image      VisDoc        ViDoRe V3            Image tasks                    Tasks        Image gain
 30-dataset reference mixture          851        65.29         74.4              46.3          MMEB training set in both        20       +3.31 (0.70)
 OpenEmbed mixture                     780        77.34         78.2              52.8          Our same-source data added       13       +26.14 (4.35)
                                                                                                No same-source data               3          +9.27
 OpenEmbed − reference                           +12.05      +3.81            +6.52
                                                 (2.45)      (0.51)           (0.45)

         (b) Vision-tower adaptation (2B final)                                          (c) Page negatives & decoupled KL (2B ladder)
Comparison                         Image            VisDoc             Comparison                         Image              VisDoc         ViDoRe V3
LoRA − frozen, stage 1          +1.24 (0.31)     +0.37 (0.24)          Negatives: with vs. without     +0.01 (0.12)     +0.41 (0.31)       +0.49 (0.27)
LoRA − frozen, stage 2          +0.68 (0.28)     +0.34 (0.21)          Decoupled vs. standard KL       +0.11 (0.13)     +0.60 (0.26)       +1.52 (0.24)
Full FT − LoRA, stage 1         −0.58 (0.26)     −0.11 (0.29)

                                    (d) Effect of stage-2 distillation across model sizes (0.8B–9B final recipe)
                         Stage 1                Stage 2 without distillation                    Final model                   Final − no distillation
Size             Image          VisDoc             Image        VisDoc                       Image      VisDoc                 Image        VisDoc
0.8B             73.17            75.9              72.36              75.9                  74.93            78.5            +2.58          +2.63
2B               77.34            78.2              76.72              78.0                  79.07            80.5            +2.35          +2.49
4B               78.74            79.1              78.31              78.8                  80.46            81.6            +2.16          +2.82
9B               79.67            80.1              79.26              79.8                  81.05            82.4            +1.79          +2.58

(56.7), recomputed from public per-query outputs, as well                           5.1. What does the curated mixture contribute?
as Amazon Nova’s reported 51.4 (Tab. S5). At compara-
                                                                                    Removing the same-source training sets built for the 13 un-
ble scale, OpenEmbed-9B exceeds NVIDIA’s document-
                                                                                    covered OOD image tasks from both stages of the final 2B
focused Nemotron 3.5 Embed 8B [82] by 13.3 points on                                recipe lowers the image score by 7.36 points after stage 1
DOCCI text-to-image retrieval while trailing it by 1.9 on                           and 4.46 after stage 2 (Tabs. S11 and S14), concentrated
ViDoRe V3 (measured by us; Fig. 6b). OpenEmbed-2B’s                                 almost entirely on those 13 tasks.
lead over Qwen3-VL-Embedding-2B stems from cross-
                                                                                       Table 3a compares our curated mixture against a
lingual retrieval on the three French collections (+3.8
                                                                                    30-dataset benchmark reference (the 20 in-distribution
points), and its leads over both 2B baselines persist after
                                                                                    MMEB-V2 image sets plus ten VisRAG and ColPali doc-
excluding shared corpus pages (Tabs. S5 and S26).                                   ument sets; Sec. D) in OpenEmbed-2B stage 1 under an
                                                                                    identical backbone, recipe, and 26.1M-pair budget. The cu-
Evaluation on MIEB. Across 18 MIEB [115] tasks                                      rated mixture gains 12.1 points on images, 3.8 on VisDoc,
spanning three categories not covered by MMEB-V2,
                                                                                    and 6.5 on ViDoRe V3. Most of the image gain (78%) stems
OpenEmbed-2B averages 63.7, compared with 64.7
                                                                                    from the 13 tasks with added same-source data (+26.14; not
for WeMM-Embedding-2B and 64.4 for Qwen3-VL-                                        zero-shot), complemented by clear gains on the 20 shared
Embedding-2B (Tab. 2 and Sec. C.2). It leads both mod-                              in-distribution tasks (+3.31) and the three zero-shot tasks
els on vision-centric QA while trailing on compositionality,                        lacking same-source data in either mixture (+9.27).
notably ARO word order and attribute binding. Below 1B
parameters, OpenEmbed-0.8B averages 60.1 on MIEB and
                                                                                    Web pool, pair budget, and batching. At 2B, web-pool
54.2 on ViDoRe V3, outperforming the smaller 0.44B Em-
                                                                                    gains depend on the stage-1 budget and vanish after stage 2,
beddingGemma 2 (56.4 and 47.0; Sec. C.3).                                           and doubling stage-1 pairs in the final recipe adds no post-
                                                                                    stage-2 gain. Conversely, small datasets need enough gradi-
5. Understanding the Training Recipe                                                ent steps, not just pairs: halving batch size to double updates
Each panel of Tab. 3 isolates a single design choice; because                       at fixed pairs raises HatefulMemes and ScienceQA by 5.0
panels use different base recipes and pair budgets, deltas                          and 3.7 points (Sec. D).
across panels are neither additive nor directly comparable.



                                                                              7
5.2. How should the vision tower be adapted?                          tion can transfer class biases, motivating per-domain assign-
Lightweight vision-tower LoRA adapters outperform both                ment (Secs. E.1 and E.2).
freezing and full fine-tuning in the final 2B recipe (Tab. 3b).
Relative to a frozen tower, LoRA (α/r = 1/32) adds 1.24               6. Related Work
image points after stage 1 and 0.68 after stage 2, along-             Vision-language embeddings. Dual encoders trained
side 0.37 and 0.34 points on VisDoc. Against full fine-               contrastively on web-scale image–text pairs [92, 123] strug-
tuning at the same stage-1 budget, LoRA leads by 0.58                 gle with composed queries, long text, and document pages.
points on images and matches on VisDoc (+0.11, SE 0.29).              Recent MLLM-based embedders instead pool representa-
Adapter scaling is critical: in 8.2M-pair stage-1 sweeps,             tions from language-model hidden states: E5-V [37] adapts
α/r = 1/32 gains 0.79 points over a frozen tower, whereas             MLLMs via prompting, VLM2Vec [38] fine-tunes across
using the language model’s scale (α/r = 1) yields no                  the MMEB suite, and subsequent works expand task and
gain (Sec. D). Swapping vision towers post hoc between                modality coverage [58, 65, 125], incorporate hard nega-
OpenEmbed-2B and WeMM-Embedding-2B benefits nei-                      tives and distillation [28, 29, 51, 101], or add continual
ther model (Sec. G.2).                                                pre-training [12]. Concurrently, AntEmbed [35] aligns di-
                                                                      rect and reasoning-enhanced embeddings via multi-positive
5.3. What improves document retrieval?
                                                                      training and cross-mode self-distillation (Sec. C.4). Yet
Explicit negative pages and decoupled distillation substan-           both proprietary APIs [7, 96] and leading open-weight mod-
tially improve document retrieval without hurting image ac-           els [56, 82, 100, 130] keep their post-training data and full
curacy. Across eight document datasets, each training pair            recipes closed, though Nemotron 3.5 discloses data sources
is augmented with one hard-negative page where available              and adaptation examples [83].
(sampled from another page of the same document in three
datasets, or from source-provided hard negatives in the five          Openness, distillation, and contamination. Open-
vdr-multilingual sets), raising VisDoc by 0.41 points and             source releases—spanning training data, code, and
ViDoRe V3 by 0.49. Replacing standard KL with decou-                  weights—have accelerated progress in language mod-
pled distillation adds another 0.60 and 1.52 points, respec-          els [27], dual encoders [14, 22], VLMs [18], and text em-
tively; across these two steps, the image score shifts by only        bedders [81]. Among MLLM embedders, MegaPairs [129]
+0.01 and +0.11 (Tab. 3c).                                            and mmE5 [10] release synthetic data, while VLM2Vec-
                                                                      V2 [75] and UniME-V2 [29] provide full post-training
5.4. What does distillation add to the final recipe?                  pipelines but substantially trail frontier models (Tab. 1). To
Stage 2 adds 1.4 to 1.8 points on images and 2.2 to 2.6               close this gap, we combine curated public data with de-
on documents over undistilled stage 1 (Tab. 3d, Fig. S3).             coupled distillation [31, 126] over in-batch similarity rela-
To isolate distillation from extra training steps and widened         tions [86, 104]. Because stronger teachers do not always
adapters, a matched control runs stage 2 with only the distil-        produce stronger students [15, 76, 98], we assign teach-
lation loss disabled. Across all four model sizes, this undis-        ers per domain and cache their embeddings offline [106].
tilled control finishes 0.4 to 0.8 points below stage 1 on im-        Finally, following contamination audits in LLMs [95] and
ages and 0.0 to 0.3 below on documents, confirming that               CLIP [74], we audit and filter train–test overlap across
extra contrastive steps alone do not drive the improvement.           benchmarks (Sec. K).
Relative to this matched control, distillation adds 1.8 to 2.6
points on images and 2.5 to 2.8 on documents.                         7. Limitations and Conclusion
Gains on tasks without same-source data. Relative to                  Limitations. Stage 2 distills from open-weight teachers
the undistilled stage-2 controls, distillation adds 8.2 to            (Qwen3-VL-Embedding-8B and WeMM-Embedding-9B)
9.4 points across the four model sizes on ImageNet-A,                 whose post-training data remain closed. In addition, Open-
ImageNet-R, and ObjectNet, compared with 1.2 to 2.0                   Embed currently encodes text, images, and document pages
points across the remaining 33 tasks. Without distillation,           rather than video or audio, and trails on MIEB composi-
accuracy on these three tasks drops below stage 1 at ev-              tionality; our curated mixture includes no synthetic text-
ery scale (from 72.5 to 70.4 at 2B), with ImageNet-A alone            perturbed negatives.
jumping from 47.0 without distillation to 68.7 with distilla-
tion at 2B. This suggests that teacher similarity distributions       Conclusion. We present OpenEmbed, a family of 0.8B–
transfer fine-grained visual structure to out-of-distribution         9B multimodal embedding models with fully open post-
shifts lacking direct training supervision. However, despite          training. At 2B–9B, it matches or approaches leading
its higher accuracy, the 9B teacher yields a 0.5-point weaker         industry models on MMEB-V2 and substantially outper-
2B student than the 8B teacher in initial runs, and distilla-         forms prior fully open models. OpenEmbed-9B also sur-


                                                                  8
passes public benchmark results for three commercial APIs                   https : / / huggingface . co / spaces / TIGER -
(Gemini Embedding 2, Amazon Nova, and Voyage Multi-                         Lab/MMEB-Leaderboard, 2025. Accessed 2026-11-
modal 3.5) on DOCCI and ViDoRe V3. Controlled stud-                         06. 1, 4, 8, 17, 22, 24, 37
ies show that broader task coverage and lightweight vision-             [8] Shuaichen Chang, David Palzer, Jialin Li, Eric Fosler-
tower adaptation improve image retrieval, while explicit                    Lussier, and Ningchuan Xiao. Mapqa: A dataset for
negative pages and decoupled distillation strengthen docu-                  question answering on choropleth maps. arXiv preprint
ment retrieval. We release our training data, code, weights,                arXiv:2211.08545, 2022. 3, 32
and cached teacher embeddings to support reproducible re-               [9] Guanzhou Chen, Erfei Cui, Changyao Tian, Danni Yang,
                                                                            Ganlin Yang, Yu Qiao, Hongsheng Li, Gen Luo, and
search on multimodal embeddings.
                                                                            Hongjie Zhang. Scaleedit-12m: Scaling open-source image
                                                                            editing data generation via multi-agent framework. arXiv
Acknowledgments                                                             preprint arXiv:2603.20644, 2026. 32
We acknowledge computational support from the TPU Re-                  [10] Haonan Chen, Liang Wang, Nan Yang, Yutao Zhu, Ziliang
search Cloud (TRC) program and the Google TPU Builder                       Zhao, Furu Wei, and Zhicheng Dou. mme5: Improving
Award. We used Claude for coding assistance and Chat-                       multimodal multilingual embeddings via high-quality syn-
                                                                            thetic data. In Findings of the Association for Computa-
GPT for language polishing suggestions during manuscript
                                                                            tional Linguistics: ACL 2025, pages 8254–8275, 2025. 8
preparation. The authors take full responsibility for all
                                                                       [11] Haonan Chen, Chu Li, Zhicheng Wang, Yuanwei Liu,
code, experiments, analyses, and scientific claims in this pa-
                                                                            Yuanjiang Wang, Shaohua Jiang, and Zhicheng Dou.
per.                                                                        Douyin multimodal embedding model technical report.
                                                                            arXiv preprint arXiv:2608.02148, 2026. 4, 17, 22
References                                                             [12] Haonan Chen, Hong Liu, Yuping Luo, Liang Wang, Nan
  [1] Guillaume Astruc, Nicolas Dufour, Ioannis Siglidis, Con-              Yang, Furu Wei, and Zhicheng Dou. Moca: Modality-
      stantin Aronssohn, Nacim Bouia, Stephanie Fu, Romain                  aware continual pre-training makes better bidirectional
      Loiseau, Van Nguyen Nguyen, Charles Raude, Elliot Vin-                multimodal embeddings. In Proceedings of the 64th Annual
      cent, et al. Openstreetview-5m: The many roads to global              Meeting of the Association for Computational Linguistics
      visual geolocation. In 2024 IEEE/CVF Conference on                    (Volume 1: Long Papers), pages 810–823, 2026. 8
      Computer Vision and Pattern Recognition (CVPR), pages            [13] Yang Chen, Hexiang Hu, Yi Luan, Haitian Sun, Soravit
      21967–21977. IEEE, 2024. 3, 32                                        Changpinyo, Alan Ritter, and Ming-Wei Chang. Can
  [2] Jinbin Bai, Wei Chow, Ling Yang, Xiangtai Li, Juncheng                pre-trained vision and language models answer visual
      Li, Hanwang Zhang, and Shuicheng Yan. Humanedit: A                    information-seeking questions? In Proceedings of the 2023
      high-quality human-rewarded dataset for instruction-based             Conference on Empirical Methods in Natural Language
      image editing. arXiv preprint arXiv:2412.04280, 2024. 32              Processing, pages 14948–14968, 2023. 32
  [3] Ali Furkan Biten, Ruben Tito, Andres Mafla, Lluis Gomez,         [14] Mehdi Cherti, Romain Beaumont, Ross Wightman,
      Marçal Rusinol, Ernest Valveny, CV Jawahar, and Dimos-               Mitchell Wortsman, Gabriel Ilharco, Cade Gordon,
      thenis Karatzas. Scene text visual question answering. In             Christoph Schuhmann, Ludwig Schmidt, and Jenia Jitsev.
      Proceedings of the IEEE/CVF international conference on               Reproducible scaling laws for contrastive language-image
      computer vision, pages 4291–4301, 2019. 32                            learning. In 2023 IEEE/CVF Conference on Computer Vi-
                                                                            sion and Pattern Recognition (CVPR), pages 2818–2829.
  [4] Samuel R Bowman, Gabor Angeli, Christopher Potts, and
                                                                            IEEE, 2023. 8
      Christopher D Manning. A large annotated corpus for learn-
      ing natural language inference. In Proceedings of the 2015       [15] Jang Hyun Cho and Bharath Hariharan. On the efficacy of
      conference on empirical methods in natural language pro-              knowledge distillation. In 2019 IEEE/CVF International
      cessing, pages 632–642, 2015. 32                                      Conference on Computer Vision (ICCV), pages 4793–4801.
                                                                            IEEE, 2019. 8
  [5] Tim Brooks, Aleksander Holynski, and Alexei A Efros. In-
      structpix2pix: Learning to follow image editing instruc-         [16] Wei Chow, Linfeng Li, Lingdong Kong, Zefeng Li, Qi
      tions. In 2023 IEEE/CVF Conference on Computer Vi-                    Xu, Hang Song, Tian Ye, Xian Wang, Jinbin Bai, Shilin
      sion and Pattern Recognition (CVPR), pages 18392–18402.               Xu, et al. Editmgt: unleashing potentials of masked gen-
      IEEE, 2023. 32                                                        erative transformers in image editing. In Proceedings of
                                                                            the IEEE/CVF Conference on Computer Vision and Pattern
  [6] Nhat-Tan Bui, Dinh-Hieu Hoang, Quoc-Huy Trinh, Minh-
                                                                            Recognition, pages 38038–38048, 2026. 32
      Triet Tran, Truong Nguyen, and Susan Gauch. Nein:
      Telling what you don’t want. In 2025 IEEE/CVF Confer-            [17] Wei Chow, Jiachun Pan, Yongyuan Liang, Mingze Zhou,
      ence on Computer Vision and Pattern Recognition Work-                 Xue Song, Liyu Jia, Saining Zhang, Siliang Tang, Juncheng
      shops (CVPRW), pages 3098–3106. IEEE, 2025. 32                        Li, Fengda Zhang, et al. Weave: Unleashing and bench-
                                                                            marking the in-context interleaved comprehension and gen-
  [7] ByteDance Seed.            Seed1.6-Embedding (seed1.6-
                                                                            eration. In Proceedings of the IEEE/CVF Conference on
      embedding-1215). Volcengine Ark API, model doubao-
                                                                            Computer Vision and Pattern Recognition, pages 15343–
      embedding-vision; scores from the MMEB leaderboard,
                                                                            15353, 2026. 32


                                                                   9
[18] Matt Deitke, Christopher Clark, Sangho Lee, Rohun Tri-                  on Multimedia, pages 2860–2869, 2025. 8
     pathi, Yue Yang, Jae Sung Park, Mohammadreza Salehi,               [29] Tiancheng Gu, Kaicheng Yang, Kaichen Zhang, Xiang An,
     Niklas Muennighoff, Kyle Lo, Luca Soldaini, et al. Molmo                Ziyong Feng, Yueyi Zhang, Weidong Cai, Jiankang Deng,
     and pixmo: Open weights and open data for state-of-the-art              and Lidong Bing. Unime-v2: Mllm-as-a-judge for univer-
     vision-language models. In 2025 IEEE/CVF Conference on                  sal multimodal embedding learning. In Proceedings of the
     Computer Vision and Pattern Recognition (CVPR), pages                   AAAI Conference on Artificial Intelligence, pages 21378–
     91–104. IEEE, 2025. 8                                                   21386, 2026. 4, 8, 17
[19] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li,             [30] Danna Gurari, Qing Li, Abigale J Stangl, Anhong Guo, Chi
     and Li Fei-Fei. Imagenet: A large-scale hierarchical im-                Lin, Kristen Grauman, Jiebo Luo, and Jeffrey P Bigham.
     age database. In 2009 IEEE conference on computer vision                Vizwiz grand challenge: Answering visual questions from
     and pattern recognition, pages 248–255. Ieee, 2009. 32                  blind people. In 2018 IEEE/CVF Conference on Computer
[20] Amala Sanjay Deshmukh, Kateryna Chumachenko, Tuo-                       Vision and Pattern Recognition, pages 3608–3617. IEEE,
     mas Rintamaki, Matthieu Le, Tyler Poon, Danial Mohseni                  2018. 32
     Taheri, Ilia Karmanov, Guilin Liu, Jarno Seppanen, Guo             [31] Geoffrey Hinton, Oriol Vinyals, and Jeff Dean. Distill-
     Chen, et al. Nvidia nemotron nano v2 vl. arXiv preprint                 ing the knowledge in a neural network. arXiv preprint
     arXiv:2511.03929, 2025. 32                                              arXiv:1503.02531, 2015. 8
[21] Manuel Faysse, Hugues Sibille, Tony Wu, Bilel Omrani,              [32] Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-
     Gautier Viaud, Céline Hudelot, and Pierre Colombo. Col-                Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and Weizhu Chen.
     pali: Efficient document retrieval with vision language                 Lora: Low-rank adaptation of large language models. arXiv
     models. In International Conference on Learning Repre-                  preprint arXiv:2106.09685, 2021. 3
     sentations, pages 61424–61449, 2025. 3, 26, 32                     [33] Hexiang Hu, Yi Luan, Yang Chen, Urvashi Khandelwal,
[22] Samir Yitzhak Gadre, Gabriel Ilharco, Alex Fang, Jonathan               Mandar Joshi, Kenton Lee, Kristina Toutanova, and Ming-
     Hayase, Georgios Smyrnis, Thao Nguyen, Ryan Marten,                     Wei Chang. Open-domain visual entity recognition: To-
     Mitchell Wortsman, Dhruba Ghosh, Jieyu Zhang, et al. Dat-               wards recognizing millions of wikipedia entities. In 2023
     acomp: In search of the next generation of multimodal                   IEEE/CVF International Conference on Computer Vision
     datasets. Advances in Neural Information Processing Sys-                (ICCV), pages 12031–12041. IEEE, 2023. 32
     tems, 36:27092–27112, 2023. 3, 8, 32                               [34] Mude Hui, Siwei Yang, Bingchen Zhao, Yichun Shi, Heng
[23] Luyu Gao, Yunyi Zhang, Jiawei Han, and Jamie Callan.                    Wang, Peng Wang, Yuyin Zhou, and Cihang Xie. Hq-edit:
     Scaling deep contrastive learning batch size under mem-                 A high-quality dataset for instruction-based image editing.
     ory limited setup. In Proceedings of the 6th Workshop on                arXiv preprint arXiv:2404.09990, 2024. 32
     Representation Learning for NLP (RepL4NLP-2021), pages             [35] Kehang Jia, Teng Liu, Juntao Li, Hua Chen, Jinxiong
     316–321, 2021. 4                                                        Chang, Xiaobo Liang, and Min Zhang. Antembed: Dual-
[24] Yuying Ge, Sijie Zhao, Chen Li, Yixiao Ge, and                          mode multimodal embedding model for efficient and fine-
     Ying Shan. Seed-data-edit technical report: A hybrid                    grained retrieval, 2026. 8, 23, 24
     dataset for instructional image editing. arXiv preprint            [36] Weijian Jian, Yajun Zhang, Dawei Liang, Chunyu Xie, Yix-
     arXiv:2405.04007, 2024. 32                                              iao He, Dawei Leng, and Yuhui Yin. Rzenembed: To-
[25] Google DeepMind.            EmbeddingGemma 2 model                      wards comprehensive multimodal retrieval. arXiv preprint
     card.      https : / / huggingface . co / google /                      arXiv:2510.27350, 2025. 17
     embeddinggemma-2, 2026. 4, 17, 21                                  [37] Ting Jiang, Minghui Song, Zihan Zhang, Haizhen Huang,
[26] Yash Goyal, Tejas Khot, Douglas Summers-Stay, Dhruv                     Weiwei Deng, Feng Sun, Qi Zhang, Deqing Wang,
     Batra, and Devi Parikh. Making the v in vqa matter: El-                 and Fuzhen Zhuang.          E5-v: Universal embeddings
     evating the role of image understanding in visual ques-                 with multimodal large language models. arXiv preprint
     tion answering. In Proceedings of the IEEE conference on                arXiv:2407.12580, 2024. 1, 8
     computer vision and pattern recognition, pages 6904–6913,          [38] Ziyan Jiang, Rui Meng, Xinyi Yang, Semih Yavuz, Yingbo
     2017. 32                                                                Zhou, and Wenhu Chen. Vlm2vec: Training vision-
[27] Dirk Groeneveld, Iz Beltagy, Evan Walsh, Akshita Bhagia,                language models for massive multimodal embedding tasks.
     Rodney Kinney, Oyvind Tafjord, Ananya Jha, Hamish Ivi-                  arXiv preprint arXiv:2410.05160, 2024. 1, 8, 26, 32
     son, Ian Magnusson, Yizhong Wang, et al. Olmo: Acceler-            [39] Mandar Joshi, Eunsol Choi, Daniel S Weld, and Luke
     ating the science of language models. In Proceedings of the             Zettlemoyer. Triviaqa: A large scale distantly supervised
     62nd annual meeting of the association for computational                challenge dataset for reading comprehension. In Proceed-
     linguistics (volume 1: long papers), pages 15789–15809,                 ings of the 55th Annual Meeting of the Association for
     2024. 8                                                                 Computational Linguistics (Volume 1: Long Papers), pages
[28] Tiancheng Gu, Kaicheng Yang, Ziyong Feng, Xingjun                       1601–1611, 2017. 32
     Wang, Yanzhao Zhang, Dingkun Long, Yingda Chen, Wei-               [40] Kushal Kafle, Brian Price, Scott Cohen, and Christopher
     dong Cai, and Jiankang Deng. Breaking the modality bar-                 Kanan. Dvqa: Understanding data visualizations via ques-
     rier: Universal embedding learning with multimodal llms.                tion answering. In 2018 IEEE/CVF Conference on Com-
     In Proceedings of the 33rd ACM International Conference


                                                                   10
     puter Vision and Pattern Recognition, pages 5648–5656.                   search. Transactions of the Association for Computational
     IEEE, 2018. 32                                                           Linguistics, 7:453–466, 2019. 32
[41] Sahar Kazemzadeh, Vicente Ordonez, Mark Matten, and                 [51] Zhibin Lan, Liqiang Niu, Fandong Meng, Jie Zhou, and
     Tamara Berg. Referitgame: Referring to objects in pho-                   Jinsong Su. Llave: Large language and vision embed-
     tographs of natural scenes. In Proceedings of the 2014 con-              ding models with hardness-weighted contrastive learning.
     ference on empirical methods in natural language process-                In EMNLP (Findings), pages 13721–13735, 2025. 8
     ing (EMNLP), pages 787–798, 2014. 32                                [52] Hugo Laurençon, Andrés Marafioti, Victor Sanh, and
[42] Aniruddha Kembhavi, Mike Salvato, Eric Kolve, Minjoon                    Léo Tronchon. Building and better understanding vision-
     Seo, Hannaneh Hajishirzi, and Ali Farhadi. A diagram is                  language models: insights and future directions. arXiv
     worth a dozen images. In European conference on com-                     preprint arXiv:2408.12637, 2024. 32
     puter vision, pages 235–251. Springer, 2016. 32                     [53] Hugo Laurençon, Léo Tronchon, Matthieu Cord, and Victor
[43] Aniruddha Kembhavi, Minjoon Seo, Dustin Schwenk,                         Sanh. What matters when building vision-language mod-
     Jonghyun Choi, Ali Farhadi, and Hannaneh Hajishirzi. Are                 els? Advances in Neural Information Processing Systems,
     you smarter than a sixth grader? textbook question an-                   37:87874–87907, 2024. 32
     swering for multimodal machine comprehension. In 2017               [54] Patrick Lewis, Yuxiang Wu, Linqing Liu, Pasquale Min-
     IEEE conference on computer vision and pattern recogni-                  ervini, Heinrich Küttler, Aleksandra Piktus, Pontus Stene-
     tion (CVPR), pages 5376–5384. IEEE, 2017. 32                             torp, and Sebastian Riedel. Paq: 65 million probably-asked
[44] Daniel Khashabi, Amos Ng, Tushar Khot, Ashish Sab-                       questions and what you can do with them. Transactions
     harwal, Hannaneh Hajishirzi, and Chris Callison-Burch.                   of the Association for Computational Linguistics, 9:1098–
     Gooaq: Open question answering with diverse answer                       1115, 2021. 32
     types. In Findings of the Association for Computational             [55] Minghao Li, Yiheng Xu, Lei Cui, Shaohan Huang, Furu
     Linguistics: EMNLP 2021, pages 421–433, 2021. 32                         Wei, Zhoujun Li, and Ming Zhou. Docbank: A benchmark
[45] Ranjay Krishna, Yuke Zhu, Oliver Groth, Justin Johnson,                  dataset for document layout analysis. In Proceedings of the
     Kenji Hata, Joshua Kravitz, Stephanie Chen, Yannis Kalan-                28th international conference on computational linguistics,
     tidis, Li-Jia Li, David A Shamma, et al. Visual genome:                  pages 949–960, 2020. 32
     Connecting language and vision using crowdsourced dense             [56] Mingxin Li, Yanzhao Zhang, Dingkun Long, Keqin Chen,
     image annotations. International journal of computer vi-                 Sibo Song, Shuai Bai, Zhibo Yang, Pengjun Xie, An
     sion, 123(1):32–73, 2017. 32                                             Yang, Dayiheng Liu, et al. Qwen3-vl-embedding and
[46] Benno Krojer, Dheeraj Vattikonda, Luis Lara, Varun Jam-                  qwen3-vl-reranker: A unified framework for state-of-the-
     pani, Eva Portelance, Christopher Pal, and Siva Reddy.                   art multimodal retrieval and ranking. arXiv preprint
     Learning action and reasoning-centric image editing from                 arXiv:2601.04720, 2026. 1, 4, 5, 6, 8, 16, 17, 21, 23
     videos and simulation. Advances in Neural Information               [57] Xianhang Li, Haoqin Tu, Mude Hui, Zeyu Wang, Bingchen
     Processing Systems, 37:38035–38078, 2024. 32                             Zhao, Junfei Xiao, Sucheng Ren, Jieru Mei, Qing Liu,
[47] Maksim Kuprashevich, Grigorii Alekseenko, Irina Tol-                     Huangjie Zheng, et al. What if we recaption billions of web
     stykh, Georgii Fedorov, Bulat Suleimanov, Vladimir                       images with llama-3? arXiv preprint arXiv:2406.08478,
     Dokholyan, and Aleksandr Gordeev. Nohumansrequired:                      2024. 3, 32
     Autonomous high-quality image editing triplet mining. In            [58] Sheng-Chieh Lin, Chankyu Lee, Mohammad Shoeybi,
     2026 IEEE/CVF Winter Conference on Applications of                       Jimmy Lin, Bryan Catanzaro, and Wei Ping. Mm-embed:
     Computer Vision (WACV), pages 6059–6068. IEEE, 2026.                     Universal multimodal retrieval with multimodal llms. In In-
     32                                                                       ternational Conference on Learning Representations, pages
[48] Aditya Kusupati, Gantavya Bhatt, Aniket Rege, Matthew                    44215–44234, 2025. 8
     Wallingford, Aditya Sinha, Vivek Ramanujan, William                 [59] Tsung-Yi Lin, Michael Maire, Serge Belongie, James
     Howard-Snyder, Kaifeng Chen, Sham Kakade, Prateek                        Hays, Pietro Perona, Deva Ramanan, Piotr Dollár, and
     Jain, et al. Matryoshka representation learning. Advances in             C Lawrence Zitnick. Microsoft coco: Common objects in
     Neural Information Processing Systems, 35:30233–30249,                   context. In European conference on computer vision, pages
     2022. 4                                                                  740–755. Springer, 2014. 32
[49] Alina Kuznetsova, Hassan Rom, Neil Alldrin, Jasper Ui-              [60] Fuxiao Liu, Yinghan Wang, Tianlu Wang, and Vicente Or-
     jlings, Ivan Krasin, Jordi Pont-Tuset, Shahab Kamali, Ste-               donez. Visual news: Benchmark and challenges in news im-
     fan Popov, Matteo Malloci, Alexander Kolesnikov, et al.                  age captioning. In Proceedings of the 2021 conference on
     The open images dataset v4: Unified image classifica-                    empirical methods in natural language processing, pages
     tion, object detection, and visual relationship detection at             6761–6771, 2021. 32
     scale. International journal of computer vision, 128(7):            [61] Haotian Liu, Chunyuan Li, Yuheng Li, and Yong Jae Lee.
     1956–1981, 2020. 32                                                      Improved baselines with visual instruction tuning. In 2024
[50] Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield,                   IEEE/CVF Conference on Computer Vision and Pattern
     Michael Collins, Ankur Parikh, Chris Alberti, Danielle Ep-               Recognition (CVPR), pages 26286–26296. IEEE, 2024. 32
     stein, Illia Polosukhin, Jacob Devlin, Kenton Lee, et al.           [62] Haotian Liu, Chunyuan Li, Yuheng Li, Bo Li, Yuanhan
     Natural questions: a benchmark for question answering re-


                                                                    11
     Zhang, Sheng Shen, and Yong Jae Lee. Llavanext: Im-                     IEEE Winter Conference on Applications of Computer Vi-
     proved reasoning, ocr, and world knowledge, 2024. 32                    sion (WACV), pages 2199–2208. IEEE, 2021. 32
[63] Siqi Liu, Weixi Feng, Tsu-Jui Fu, Wenhu Chen, and                  [74] Prasanna Mayilvahanan, Thaddäus Wiedemer, Evgenia
     William Wang. Edis: Entity-driven image search over mul-                Rusak, Matthias Bethge, and Wieland Brendel. Does clip’s
     timodal web content. In Proceedings of the 2023 Confer-                 generalization performance mainly stem from high train-
     ence on Empirical Methods in Natural Language Process-                  test similarity? In International Conference on Learning
     ing, pages 4877–4894, 2023. 32                                          Representations, pages 44153–44187, 2024. 8
[64] Xingchen Liu, Piyush Tayal, Jianyuan Wang, Jesus Zarzar,           [75] Rui Meng, Ziyan Jiang, Ye Liu, Mingyi Su, Xinyi Yang,
     Tom Monnier, Konstantinos Tertikas, Jiali Duan, Antoine                 Yuepeng Fu, Can Qin, Zeyuan Chen, Ran Xu, Caiming
     Toisoul, Jason Y Zhang, Natalia Neverova, et al. Uncom-                 Xiong, et al. Vlm2vec-v2: Advancing multimodal em-
     mon objects in 3d. In 2025 IEEE/CVF Conference on                       bedding for videos, images, and visual documents. arXiv
     Computer Vision and Pattern Recognition (CVPR), pages                   preprint arXiv:2507.04590, 2025. 1, 4, 5, 8, 17
     14102–14113. IEEE, 2025. 32                                        [76] Seyed Iman Mirzadeh, Mehrdad Farajtabar, Ang Li, Nir
[65] Yikun Liu, Yajie Zhang, Jiayin Cai, Xiaolong Jiang, Yao                 Levine, Akihiro Matsukawa, and Hassan Ghasemzadeh.
     Hu, Jiangchao Yao, Yanfeng Wang, and Weidi Xie. Lamra:                  Improved knowledge distillation via teacher assistant. In
     Large multimodal model as your advanced retrieval assis-                Proceedings of the AAAI conference on artificial intelli-
     tant. In 2025 IEEE/CVF Conference on Computer Vision                    gence, pages 5191–5198, 2020. 8
     and Pattern Recognition (CVPR), pages 4015–4025. IEEE,             [77] Mixedbread. Mixedbread quality evals: ViDoRe V3 (im-
     2025. 1, 8                                                              ages). https://www.mixedbread.com/evals/
[66] LlamaIndex. vdr-multilingual-train: a multilingual visual               vidore- v3- images; per-query results: https://
     document retrieval training set. Hugging Face dataset,                  github.com/mixedbread- ai/quality- evals,
     llamaindex/vdr-multilingual-train, 2025. 3, 32                          2026. Tested September 2026; repository commit 48fbff3,
[67] Davide Lobba, Fulvio Sanguigni, Bin Ren, Marcella Cor-                  accessed 2026-11-07. 20, 21
     nia, Rita Cucchiara, and Nicu Sebe. Dress-ed: Instruction-         [78] MTEB. MTEB results repository. https://github.
     guided editing for virtual try-on and try-off. In European              com/embeddings-benchmark/results, 2026. re-
     Conference on Computer Vision, pages 57–75. Springer,                   sults/google gemini-embedding-2/1, commit a6839140,
     2026. 32                                                                accessed 2026-11-06. 6, 21, 23
[68] António Loison, Quentin Macé, Antoine Edy, Victor Xing,          [79] MTEB.         MTEB results repository: Nemotron 3.5
     Tom Balough, Gabriel de Souza P Moreira, Bo Liu, Manuel                 Embed. https : / / github . com / embeddings -
     Faysse, Céline Hudelot, and Gautier Viaud. Vidore v3: A                benchmark/results, 2026. results/nvidia Nemotron-
     comprehensive evaluation of retrieval augmented genera-                 3.5-Embed-1B-BF16 (revision afdf14eb) and -8B-BF16
     tion in complex real-world scenarios. In Proceedings of the             (615e74a2), commit 922b3df4, accessed 2026-11-07. 20
     64th Annual Meeting of the Association for Computational           [80] Tri Nguyen, Mir Rosenberg, Xia Song, Jianfeng Gao,
     Linguistics (Volume 1: Long Papers), pages 16570–16600,                 Saurabh Tiwary, Rangan Majumder, and Li Deng. Ms
     2026. 1, 6, 20                                                          marco: A human-generated machine reading comprehen-
[69] Pan Lu, Swaroop Mishra, Tanglin Xia, Liang Qiu, Kai-Wei                 sion dataset. 2016. 32
     Chang, Song-Chun Zhu, Oyvind Tafjord, Peter Clark, and             [81] Zach Nussbaum, John X Morris, Brandon Duderstadt,
     Ashwin Kalyan. Learn to explain: Multimodal reasoning                   and Andriy Mulyar.       Nomic embed: Training a re-
     via thought chains for science question answering. Ad-                  producible long context text embedder. arXiv preprint
     vances in neural information processing systems, 35:2507–               arXiv:2402.01613, 2024. 8
     2521, 2022. 35                                                     [82] NVIDIA. Nemotron-3.5-Embed-1B-BF16 and Nemotron-
[70] Xueguang Ma, Sheng-Chieh Lin, Minghan Li, Wenhu                         3.5-Embed-8B-BF16.         Model cards, https : / /
     Chen, and Jimmy Lin. Unifying multimodal retrieval via                  huggingface . co / nvidia / Nemotron - 3 . 5 -
     document screenshot embedding. In Proceedings of the                    Embed-8B-BF16, 2026. Released 2026-10-20; revisions
     2024 Conference on Empirical Methods in Natural Lan-                    e24ca1e3 and 781e779e, accessed 2026-11-07. 6, 7, 8, 21,
     guage Processing, pages 6492–6505, 2024. 32                             23, 37
[71] Quentin Macé, António Loison, and Manuel Faysse. Vidore          [83] NVIDIA.        Nemotron embedding fine-tuning recipes
     benchmark v2: Raising the bar for visual retrieval. arXiv               and AutoModel training examples.             https : / /
     preprint arXiv:2505.17166, 2025. 6, 21                                  github . com / NVIDIA - NeMo / Nemotron / blob /
[72] Junhua Mao, Jonathan Huang, Alexander Toshev, Oana                      main / docs / nemotron / embed / multimodal .
     Camburu, Alan L Yuille, and Kevin Murphy. Generation                    md and https : / / github . com / NVIDIA - NeMo /
     and comprehension of unambiguous object descriptions. In                Automodel/tree/main/examples/retrieval/
     Proceedings of the IEEE conference on computer vision                   nemotron_3_5, 2026. Commits a121b64 and 2309acc,
     and pattern recognition, pages 11–20, 2016. 32                          accessed 2026-11-07. 8, 37
[73] Minesh Mathew, Dimosthenis Karatzas, and CV Jawahar.               [84] Yasumasa Onoe, Sunayana Rane, Zachary Berger, Yonatan
     Docvqa: A dataset for vqa on document images. In 2021                   Bitton, Jaemin Cho, Roopal Garg, Alexander Ku, Zarana



                                                                   12
     Parekh, Jordi Pont-Tuset, Garrett Tanzer, et al. Docci: De-               Daniel Salz, Sonam Goenka, Chaitra Hegde, Ji Ma, et al.
     scriptions of connected and contrasting images. In Eu-                    Gemini embedding 2: A native multimodal embedding
     ropean Conference on Computer Vision, pages 291–309.                      model from gemini. arXiv preprint arXiv:2605.27295,
     Springer, 2024. 1, 6, 21                                                  2026. 6, 8, 21, 23, 26, 37
[85] OpenSearch-AI.        Ops-MM-embedding-v1.         https :           [97] Iyer Shankar, Dandekar Nikhil, and Csernai Kornel.
     //huggingface.co/OpenSearch- AI/Ops- MM-                                  First quora dataset release: question pairs (2017).
     embedding-v1-7B, 2025. 17                                                 URL https://www. quora. com/q/quoradata/First-Quora-
[86] Wonpyo Park, Dongju Kim, Yan Lu, and Minsu Cho. Re-                       Dataset-Release-Question-Pairs, 2017. 32
     lational knowledge distillation. In 2019 IEEE/CVF Confer-            [98] Samuel Stanton, Pavel Izmailov, Polina Kirichenko,
     ence on Computer Vision and Pattern Recognition (CVPR),                   Alexander A Alemi, and Andrew G Wilson. Does knowl-
     pages 3962–3971. IEEE, 2019. 8                                            edge distillation really work? Advances in neural informa-
[87] Bimsara Pathiraja, Maitreya Patel, Shivam Singh, Yezhou                   tion processing systems, 34:6906–6919, 2021. 8
     Yang, and Chitta Baral. Refedit: A benchmark and method              [99] Gemma Team, Sherif El Abd, Vaibhav Aggarwal, Robin
     for improving instruction-based image editing model on re-                Algayres, Alek Andreev, Olivier Bachem, Ian Ballan-
     ferring expressions. In 2025 IEEE/CVF International Con-                  tyne, Cormac Brick, Victor Cărbune, Michelle Casbon,
     ference on Computer Vision (ICCV), pages 15646–15656.                     et al.    Gemma 4 technical report.        arXiv preprint
     IEEE, 2025. 32                                                            arXiv:2607.02770, 2026. 3, 32
[88] Danilo Poccia.        Amazon Nova Multimodal Embed-                 [100] Ovis-Embedding Team. Ovis-embedding: Pushing the
     dings: State-of-the-art embedding model for agentic                       frontiers of universal omni-modal embeddings. arXiv
     RAG and semantic search. AWS News Blog, https:                            preprint arXiv:2609.25165, 5, 2026. 1, 4, 8, 17
     //aws.amazon.com/blogs/aws/amazon-nova-                             [101] Raghuveer Thirukovalluru, Rui Meng, Ye Liu, Mingyi
     multimodal - embeddings - now - available -                               Su, Ping Nie, Semih Yavuz, Yingbo Zhou, Wenhu Chen,
     in-amazon-bedrock/, 2025. 6, 23, 37                                       Bhuwan Dhingra, et al. Breaking the batch barrier (b3) of
[89] Yuandong Pu, Le Zhuo, Songhao Han, Jinbo Xing, Kaiwen                     contrastive learning via smart batch mining. Advances in
     Zhu, Shuo Cao, Bin Fu, Si Liu, Hongsheng Li, Yu Qiao,                     Neural Information Processing Systems, 38:23218–23241,
     et al. Picabench: How far are we from physical realistic                  2026. 8
     image editing? In The Fourteenth International Conference           [102] James      Thorne,       Andreas    Vlachos,       Christos
     on Learning Representations, 2025. 32                                     Christodoulopoulos, and Arpit Mittal. Fever: a large-
[90] Yusu Qian, Eli Bocek-Rivele, Liangchen Song, Jialing                      scale dataset for fact extraction and verification.      In
     Tong, Yinfei Yang, Jiasen Lu, Wenze Hu, and Zhe Gan.                      Proceedings of the 2018 Conference of the North American
     Pico-banana-400k: A large-scale dataset for text-guided                   Chapter of the Association for Computational Linguistics:
     image editing. In Proceedings of the IEEE/CVF Confer-                     Human Language Technologies, Volume 1 (Long Papers),
     ence on Computer Vision and Pattern Recognition, pages                    pages 809–819, 2018. 32
     37226–37235, 2026. 32                                               [103] TIGER-Lab.         MMEB leaderboard.          https : / /
[91] Qwen Team. Qwen3.5: Towards native multimodal agents,                     huggingface . co / spaces / TIGER - Lab / MMEB -
     2026. 2, 3                                                                Leaderboard. Accessed October 4, 2026. 22
[92] A Radford. Learning transferable visual models from natu-           [104] Frederick Tung and Greg Mori. Similarity-preserving
     ral language supervision. arXiv preprint arXiv:2103.00020,                knowledge distillation. In Proceedings of the IEEE/CVF
     2021. 1, 8, 32                                                            international conference on computer vision, pages 1365–
[93] Vikram V Ramaswamy, Sing Yu Lin, Dora Zhao, Aaron                         1374, 2019. 8
     Adcock, Laurens Van Der Maaten, Deepti Ghadiyaram, and              [105] TwelveLabs. Marengo 3.5: Built for the structure of video.
     Olga Russakovsky. Geode: a geographically diverse evalu-                  https://www.twelvelabs.io/blog/marengo-
     ation dataset for object recognition. Advances in Neural In-              3 . 5 - built - for - the - structure - of - video,
     formation Processing Systems, 36:66127–66137, 2023. 3,                    2026. Chart “ViDoRe v1–v3”, task “ViDoRe v3 (public)”;
     32                                                                        accessed 2026-11-07. 20, 21
[94] Tal Ridnik, Emanuel Ben-Baruch, Asaf Noy, and Lihi                  [106] Pavan Kumar Anasosalu Vasu, Hadi Pouransari, Fartash
     Zelnik-Manor. Imagenet-21k pretraining for the masses.                    Faghri, Raviteja Vemulapalli, and Oncel Tuzel. Mobileclip:
     arXiv preprint arXiv:2104.10972, 2021. 32                                 Fast image-text models through multi-modal reinforced
[95] Oscar Sainz, Jon Campos, Iker Garcı́a-Ferrero, Julen Etx-                 training. In 2024 IEEE/CVF Conference on Computer Vi-
     aniz, Oier Lopez de Lacalle, and Eneko Agirre. Nlp evalua-                sion and Pattern Recognition (CVPR), pages 15963–15974.
     tion in trouble: On the need to measure llm data contamina-               IEEE, 2024. 8
     tion for each benchmark. In Findings of the Association for         [107] Henrique Schechter Vera, Sahil Dua, Jovan Andonov,
     Computational Linguistics: EMNLP 2023, pages 10776–                       Sara Smoot, Sebastian Russo, Ivan Llanos, Max Matveev,
     10787, 2023. 8                                                            Jae Hyeon Yoo, Kat Black, Shih-Cheng Huang, et al. Em-
[96] Madhuri Shanbhogue, Zhe Li, Shanfeng Zhang, Gus-                          beddinggemma 2: Unified and efficient multimodal repre-
     tavo Hernández Ábrego, Shih-Cheng Huang, Aashi Jain,                    sentations. arXiv preprint arXiv:2610.37364, 2026. 4, 17,



                                                                    13
      21, 26                                                                       reasoning-enriched edits. In Proceedings of the IEEE/CVF
[108] Voyage AI.       voyage-multimodal-3.5: a new multi-                         Conference on Computer Vision and Pattern Recognition,
      modal retrieval frontier with video support. https :                         pages 37279–37289, 2026. 32
      //blog.voyageai.com/2026/01/15/voyage-                                 [119] Yang Ye, Xianyi He, Zongjian Li, Shenghai Yuan, Zhiyuan
      multimodal-3-5/, 2026. 6, 23, 37                                             Yan, Bohan Hou, Li Yuan, et al. Imgedit: A unified image
[109] Yuhan Wang, Siwei Yang, Bingchen Zhao, Letian Zhang,                         editing dataset and benchmark. Advances in Neural Infor-
      Qing Liu, Yuyin Zhou, and Cihang Xie. Gpt-image-edit-                        mation Processing Systems, 38, 2026. 32
      1.5 m: A million-scale, gpt-generated image dataset. arXiv             [120] Licheng Yu, Patrick Poirson, Shan Yang, Alexander C Berg,
      preprint arXiv:2507.21033, 2025. 32                                          and Tamara L Berg. Modeling context in referring expres-
[110] Navve Wasserman, Noam Rotstein, Roy Ganz, and Ron                            sions. In European conference on computer vision, pages
      Kimmel. Paint by inpaint: Learning to add image objects                      69–85. Springer, 2016. 32
      by removing them first. In 2025 IEEE/CVF Conference on                 [121] Qifan Yu, Wei Chow, Zhongqi Yue, Kaihang Pan, Yang
      Computer Vision and Pattern Recognition (CVPR), pages                        Wu, Xiaoyang Wan, Juncheng Li, Siliang Tang, Hanwang
      18313–18324. IEEE, 2025. 32                                                  Zhang, and Yueting Zhuang. Anyedit: Mastering unified
[111] Cong Wei, Yang Chen, Haonan Chen, Hexiang Hu, Ge                             high-quality image editing for any idea. In 2025 IEEE/CVF
      Zhang, Jie Fu, Alan Ritter, and Wenhu Chen. Uniir: Train-                    Conference on Computer Vision and Pattern Recognition
      ing and benchmarking universal multimodal information                        (CVPR), pages 26125–26135. IEEE, 2025. 32
      retrievers. In European Conference on Computer Vision,                 [122] Shi Yu, Chaoyue Tang, Bokai Xu, Junbo Cui, Junhao Ran,
      pages 387–404. Springer, 2024. 32                                            Yukun Yan, Zhenghao Liu, Shuo Wang, Xu Han, Zhiyuan
[112] Cong Wei, Zheyang Xiong, Weiming Ren, Xeron Du, Ge                           Liu, et al. Visrag: Vision-based retrieval-augmented gener-
      Zhang, and Wenhu Chen. Omniedit: Building image edit-                        ation on multi-modality documents. In International Con-
      ing generalist models through specialist supervision. In In-                 ference on Learning Representations, pages 21074–21098,
      ternational Conference on Learning Representations, pages                    2025. 3, 26, 32
      259–271, 2025. 32                                                      [123] Xiaohua Zhai, Basil Mustafa, Alexander Kolesnikov, and
[113] Adina Williams, Nikita Nangia, and Samuel R Bowman. A                        Lucas Beyer. Sigmoid loss for language image pre-training.
      broad-coverage challenge corpus for sentence understand-                     In 2023 IEEE/CVF International Conference on Computer
      ing through inference. In Proceedings of the 2018 confer-                    Vision (ICCV), pages 11941–11952. IEEE, 2023. 8
      ence of the North American chapter of the association for              [124] Kai Zhang, Lingbo Mo, Wenhu Chen, Huan Sun, and
      computational linguistics: human language technologies,                      Yu Su. Magicbrush: A manually annotated dataset for
      volume 1 (long papers), pages 1112–1122, 2018. 32                            instruction-guided image editing. Advances in neural in-
[114] Hui Wu, Yupeng Gao, Xiaoxiao Guo, Ziad Al-Halah,                             formation processing systems, 36:31428–31449, 2023. 32
      Steven Rennie, Kristen Grauman, and Rogerio Feris. Fash-               [125] Xin Zhang, Yanzhao Zhang, Wen Xie, Mingxin Li, Ziqi
      ion iq: A new dataset towards retrieving images by natu-                     Dai, Dingkun Long, Pengjun Xie, Meishan Zhang, Wenjie
      ral language feedback. In 2021 IEEE/CVF Conference on                        Li, and Min Zhang. Bridging modalities: Improving uni-
      Computer Vision and Pattern Recognition (CVPR), pages                        versal multimodal retrieval by multimodal large language
      11302–11312. IEEE, 2021. 32                                                  models. In 2025 IEEE/CVF Conference on Computer Vi-
[115] Chenghao Xiao, Isaac Chung, Imene Kerboua, Jamie Stir-                       sion and Pattern Recognition (CVPR), pages 9274–9285.
      ling, Xin Zhang, Márton Kardos, Roman Solomatin, Noura                      IEEE, 2025. 1, 8, 17
      Al Moubayed, Kenneth Enevoldsen, and Niklas Muen-                      [126] Borui Zhao, Quan Cui, Renjie Song, Yiyu Qiu, and Jia-
      nighoff. Mieb: Massive image embedding benchmark. In                         jun Liang. Decoupled knowledge distillation. In 2022
      2025 IEEE/CVF International Conference on Computer Vi-                       IEEE/CVF Conference on Computer Vision and Pattern
      sion (ICCV), pages 22187–22198. IEEE, 2025. 7, 21                            Recognition (CVPR), pages 11943–11952. IEEE, 2022. 5,
[116] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated                          8, 28
      delta networks: Improving mamba2 with delta rule. In In-               [127] Haozhe Zhao, Xiaojian Ma, Liang Chen, Shuzheng Si, Ru-
      ternational Conference on Learning Representations, pages                    jie Wu, Kaikai An, Peiyu Yu, Minjia Zhang, Qing Li, and
      29687–29707, 2025. 3                                                         Baobao Chang. Ultraedit: Instruction-based fine-grained
[117] Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio,                         image editing at scale. Advances in Neural Information
      William Cohen, Ruslan Salakhutdinov, and Christopher D                       Processing Systems, 37:3058–3093, 2024. 32
      Manning. Hotpotqa: A dataset for diverse, explainable                  [128] Bolei Zhou, Agata Lapedriza, Aditya Khosla, Aude Oliva,
      multi-hop question answering. In Proceedings of the 2018                     and Antonio Torralba. Places: A 10 million image database
      conference on empirical methods in natural language pro-                     for scene recognition. IEEE transactions on pattern analy-
      cessing, pages 2369–2380, 2018. 32                                           sis and machine intelligence, 40(6):1452–1464, 2017. 32
[118] Keming Ye, Zhipeng Huang, Canmiao Fu, Qingyang Liu,                    [129] Junjie Zhou, Yongping Xiong, Zheng Liu, Ze Liu, Shitao
      Jiani Cai, Zheqi Lv, Chen Li, Jing Lyu, Zhou Zhao, and                       Xiao, Yueze Wang, Bo Zhao, Chen Jason Zhang, and Defu
      Shengyu Zhang. Unicedit-10m: A dataset and benchmark                         Lian. Megapairs: Massive data synthesis for universal mul-
      breaking the scale-quality barrier via unified verification for              timodal retrieval. In Proceedings of the 63rd Annual Meet-



                                                                        14
      ing of the Association for Computational Linguistics (Vol-
      ume 1: Long Papers), pages 19076–19095, 2025. 8
[130] Junjie Zhou, Ke Mei, Lei Li, Tianyi Wang, Fengyun Rao,
      and Jing Lyu. Wemm-embedding: Wechat multi-modal em-
      bedding technical report. arXiv preprint arXiv:2608.24053,
      2026. 1, 4, 5, 6, 8, 17, 21, 23
[131] Yuke Zhu, Oliver Groth, Michael Bernstein, and Li Fei-Fei.
      Visual7w: Grounded question answering in images. In Pro-
      ceedings of the IEEE conference on computer vision and
      pattern recognition, pages 4995–5004, 2016. 32




                                                                   15
                                                        Appendix
Overview. Sections A to C detail our evaluation protocol, complete MMEB-V2 results, and additional benchmarks. Sec-
tions D to H present training ablations, further analyses, and qualitative retrieval examples. Sections I to L document final
training configurations, dataset composition, train–test overlap checks, and release details. Figures and tables here are pre-
fixed with “S”; unprefixed numbers refer to the main paper.


A. Evaluation protocol
We build on the MMEB-V2 evaluation codebase released with Qwen3-VL-Embedding [56], retaining its native prompt path
for that model family. To match the training format shared by OpenEmbed and WeMM-Embedding, we modify the input
path in four respects: (i) placing the task instruction in the user turn after the image (without a trailing period) rather than
in a system turn; (ii) omitting the generation prompt so the pooled end token immediately follows the input; (iii) resizing
images within WeMM-Embedding’s pixel bounds (65,536 to 8,388,608 pixels, up to 8,192 visual tokens) rather than 4,096
to 1,843,200; and (iv) resetting cached rotary position offsets before each forward pass so text-only batches do not inherit
offsets from preceding image batches. We also retain candidate-side instructions for text-to-image retrieval and grounding
matching, which the unpatched codebase drops.
   With these adjustments, evaluation inputs match the training format token for token: WeMM-Embedding-2B, -4B, and
-9B score 79.70, 80.83, and 81.80 (vs. reported 79.63, 80.84, and 81.87), while Qwen3-VL-Embedding-2B and -8B score
74.98 and 80.13 on the native path (vs. reported 75.0 and 80.1). Evaluated under its documented format and pixel bounds,
Ovis-VL-Embedding-2B scores 78.45 versus its reported 80.62, trailing or matching self-reported values on 35 of 36 tasks
and indicating protocol differences. Embeddings are ℓ2 -normalized full-width vectors ranked by cosine similarity.

Image budget. Step (iii) allows up to 8,192 visual tokens per image at evaluation, whereas our models are trained with
budgets of 1,024 tokens for natural images and charts and 1,280 for document pages. Capping evaluation images at these
training budgets changes overall MMEB-V2 scores by < 0.1 points (−0.06 on a preliminary OpenEmbed-2B run and −0.09
on WeMM-Embedding-2B), shifting their relative gap by only 0.03 points.

Graded relevance. Iterating over relevant pages as an unordered set while reading grades in qrel order can permute grades
on multi-grade queries in three of the 24 visual-document tasks. Recomputing exact graded nDCG@5 from cached rank-
ings shifts the 24-task mean by at most +0.035 points across OpenEmbed-2B, WeMM-Embedding-2B, and Qwen3-VL-
Embedding-2B without altering model rankings. For direct comparability, our MMEB-V2 tables retain codebase scores,
whereas standalone ViDoRe V2 and V3 evaluations use exact graded nDCG@10 (Sec. C).

B. Complete results on MMEB-V2
Table S1 expands Tab. 1 with additional baselines, Tab. S2 reports per-task image scores at the end of stage 1 and for the final
models, and Fig. S1 plots per-task differences against WeMM-Embedding at 2B and 9B.
   Grouped by training-data coverage, OpenEmbed-2B scores 80.2 on the 20 tasks with an MMEB-V2 training split and 77.2
on the 13 out-of-distribution (OOD) tasks supplemented with same-source data (vs. 80.4 and 78.2 for WeMM-Embedding-
2B, and 75.3 and 73.0 for Qwen3-VL-Embedding-2B). OpenEmbed-2B leads Qwen3-VL-Embedding-2B on both groups
(4.9 and 4.3 points), while trailing WeMM-Embedding-2B more on the 13 OOD tasks (1.0 vs. 0.3). On the three OOD tasks
without same-source data, OpenEmbed-2B scores 79.8, behind Qwen3-VL-Embedding-2B (81.7) and WeMM-Embedding-
2B (81.3).
B.1. Visual-document tasks
We evaluate the 24 MMEB-V2 visual-document tasks (nDCG@5) under the protocol of Sec. A with a 9,216-token sequence
limit (accommodating up to 8,192 visual tokens per page) and the official corrected splits (ViDoSeek-page-fixed and
MMLongBench-page-fixed). WeMM-Embedding-2B scores 80.42 versus its reported 80.75 (within 2.1 points on every
task), and OpenEmbed-2B scores 80.48 (Tab. S3). Because visual-document evaluation encodes candidate pages without
instruction text, the 17 document datasets added for our final models likewise omit candidate-side prompts during training.




                                                              16
Table S1. Expanded MMEB-V2 results complementing Tab. 1, including SQA-dedup image means computed on the 695 uncontaminated
ScienceQA test items (Sec. K.1). † Reported scores (GME from leaderboard maintainers; others from model authors). ‡ Evaluated under
Ovis-VL-Embedding-2B’s documented format and image bounds (Sec. A). Only ByteDance’s DME and Seed1.6-Embedding (an API
model of undisclosed size; VisDoc mean uses its corrected public submission scores, Sec. C.4) lack public weights. Other notations follow
Tab. 1.

 Model                             Size           Open (D/C/W)      CLS     VQA      RET     GRD      Image       SQA-dedup       VisDoc
 Under 1B parameters
 EmbeddingGemma 2 [25, 107]        0.4B           ✗/✗/✓             54.4     41.9    65.8     77.4    57.28           –               67.8
 OpenEmbed (ours)                  0.8B           ✓/✓/✓             67.9     74.2    74.2     96.5    74.93         75.15             78.5
 About 2B parameters
 VLM2Vec-V2 [75]§                  2B             ✓/✓/✓             62.9     56.4    69.6     77.1    64.92           –               69.2
 Ovis-VL-Embedding [100]           2B             ✗/✗/✓             76.9     82.1    77.7     95.2    80.62           –               80.5
 DME [11]                          2B             ✗/✗/✗             68.6     76.2    75.6     94.3    75.91           –               79.9
 Qwen3-VL-Embedding [56]∗          2B             ✗/✗/✓             70.3     74.4    74.8     88.8    74.98         74.80             79.2
 Ovis-VL-Embedding‡ [100]∗         2B             ✗/✗/✓             75.2     79.9    75.2     92.8    78.45         78.25             79.5
 WeMM-Embedding [130]∗             2B             ✗/✗/✓             74.7     79.3    79.4     94.3    79.70         79.48             80.4
 OpenEmbed (ours)                  2B             ✓/✓/✓             74.1     77.8    78.1     97.5    79.07         79.23             80.5
 About 4B parameters
 WeMM-Embedding [130]∗             4B             ✗/✗/✓             75.2     81.0    80.7     95.2    80.83         80.64             82.0
 OpenEmbed (ours)                  4B             ✓/✓/✓             74.5     80.5    79.8     97.3    80.46         80.48             81.6
 7B to 9B parameters
 GME [125]                         7B             ✗/✗/✓             57.6     34.6    71.2     59.5    55.93           –                –
 UniME-V2 [29]                     7B             ✓/✓/✓             65.6     68.7    73.1     90.9    71.77           –               56.7
 Ops-MM-embedding-v1 [85]          7B             ✗/✗/✓             69.7     69.6    73.1     87.2    72.72           –               70.3
 RzenEmbed-v2 [36]                 7B             ✗/✗/✓             70.6     71.7    78.5     92.1    75.92           –               77.1
 Ovis-VL-Embedding† [100]          9B             ✗/✗/✓             80.1     86.7    81.0     95.5    83.96           –               83.1
 DME [11]                          9B             ✗/✗/✗             74.5     80.9    78.2     94.6    79.76           –               82.0
 Qwen3-VL-Embedding [56]∗          8B             ✗/✗/✓             74.2     81.3    80.1     92.2    80.13         79.94             82.5
 WeMM-Embedding [130]∗             9B             ✗/✗/✓             76.3     82.1    81.6     95.5    81.80         81.60             83.2
 OpenEmbed (ours)                  9B             ✓/✓/✓             75.7     81.0    80.1     97.6    81.05         81.04             82.4
 Size not disclosed (API)
 Seed1.6-Embedding [7]             Undisclosed    ✗/✗/✗             75.1     74.9    79.3     89.1    77.99           –               82.4

                                                                                                           −15            0            +15


  2B −14 −6 −4 −4 −3 −3 −3 −3                                                                                             3   4   4     7

  9B    −7 −8 −3    −4 −3         −3                       −6                                                 4               5   3     5

        Vi su alN
              alN    ce
                   jec
                   ew
                   ew  tN
                       stQAet
                           2i
          Im  Fa
              agChsh   si
                     ion
                    art
                 eN Aet- Q 2t
                          IQ
           WIm ag
              iki  eN
                  -S S-et-
                      GQ  1K
                         NQ R
             A-
             Co OK A
                un
               Te     VQ
                    try  21A1
  ien    Ha
        Ob  tef    xtV
                   OV
                  We
                ulM A
                NI
               OK TS
                       bQ
                      em
                     CI
                    GH
                         QA
                         EN
                         RRes
 Sc               Vi-V
               Do ial
               CO   cV
                   CO
               N2 t2i sD QA
                         QA
         Vi
          V7 4Ne
             W  -P ws
                   oin
               CO ng
                   CO
               VO i2t   ti
            su
                    C2
               Inf 07
                SU  oV
                     N3 0QA
                          97
      Re fCOC  V     ED
                Pla IS
                     ce
                 isu 5
                O-  Ma l36
                         7W
              Re  fC
                  V
            Im izWi
               ag  eN  atc
                      OC
                       e   Oh
                            z
              CO t-A
                   CO    grd


Figure S1. Per-task hit@1 difference between OpenEmbed and same-size WeMM-Embedding (2B and 9B) under our protocol, sorted by
the 2B gap. Blue: OpenEmbed ahead; red: behind (clipped at ±15; labels colored by category: classification, VQA, retrieval, grounding).
The 36-task mean gap is −0.63 at 2B and −0.75 at 9B (−14.0 and −6.7 on ScienceQA alone).




                                                                   17
Table S2. Per-task hit@1 on the 36 MMEB-V2 image tasks under our protocol (Sec. A). Split: ID, tasks with an MMEB-V2 training
split; OOD† , OOD tasks covered by same-source training data (Sec. 2); OOD∗ , OOD tasks with newly added training data from related
external sources but no same-source training data (Tab. S21); OOD, remaining tasks without same-source training data. The OOD (3)
group comprises ImageNet-A, ImageNet-R, and ObjectNet. Stage 1 denotes the final model’s stage-1 checkpoint.

Cat.    Task                   Split     Qwen3-VL-2B      WeMM-2B       Qwen3-VL-8B       WeMM-9B       Ours, stage 1   Ours, final
CLS     ImageNet-1K            ID             77.7            86.5           82.0            86.1           83.3           84.0
        N24News                ID             70.8            80.3           80.7            82.5           78.8           80.7
        HatefulMemes           ID             65.7            70.8           77.3            77.6           67.5           69.9
        VOC2007                ID             92.4            95.2           93.4            95.5           96.1           95.8
        SUN397                 ID             81.7            83.0           82.6            83.2           82.6           83.9
        Place365               OOD†           45.1            52.5           47.7            52.3           54.2           53.9
        ImageNet-A             OOD            71.7            64.3           77.3            67.3           51.6           68.7
        ImageNet-R             OOD            93.7            92.3           93.8            92.6           86.1           89.8
        ObjectNet              OOD∗           79.7            87.3           80.0            89.2           79.9           80.9
        Country211             OOD†           24.4            34.4           27.3            36.2           31.3           33.0
VQA     OK-VQA                 ID             66.2            72.0           78.2            76.6           67.8           71.8
        A-OKVQA                ID             61.6            63.0           73.1            66.3           60.7           61.5
        DocVQA                 ID             94.9            95.5           96.2            97.3           95.8           95.5
        InfographicsVQA        ID             76.7            83.6           88.6            90.7           82.6           84.4
        ChartQA                ID             65.6            75.5           74.7            80.9           73.2           72.9
        Visual7W               ID             64.2            68.4           70.7            69.6           65.4           70.2
        ScienceQA              OOD†           73.8            80.2           81.5            81.7           65.6           66.2
        VizWiz                 OOD†           61.9            67.4           64.3            68.7           71.5           71.0
        GQA                    OOD†           88.2            94.8           92.7            95.6           93.9           93.2
        TextVQA                OOD†           90.4            92.6           92.8            93.7           90.6           91.5
RET     VisDial                ID             81.5            88.5           87.6            91.3           87.5           88.3
        CIRR                   ID             65.3            71.1           74.7            74.8           67.5           70.4
        VisualNews t2i         ID             72.7            81.7           81.3            84.5           75.5           77.6
        VisualNews i2t         ID             75.5            84.1           85.3            86.3           79.5           80.6
        MSCOCO t2i             ID             77.9            80.7           81.2            82.3           78.3           81.0
        MSCOCO i2t             ID             74.7            76.5           78.8            78.9           74.2           77.0
        NIGHTS                 ID             69.3            71.2           72.7            72.3           70.6           70.6
        WebQA                  ID             89.8            91.7           91.6            92.1           90.2           90.7
        FashionIQ              OOD†           38.3            47.6           44.3            49.4           42.8           44.6
        Wiki-SS-NQ             OOD†           83.5            87.9           88.1            90.8           82.2           85.5
        OVEN                   OOD†           76.7            77.4           79.0            79.8           76.7           76.3
        EDIS                   OOD†           92.6            94.0           96.4            96.7           93.3           95.1
GRD     MSCOCO                 ID             81.7            89.1           86.4            91.3           95.1           96.3
        RefCOCO                OOD†           96.2            96.1           95.7            96.8           98.7           98.9
        RefCOCO-Matching       OOD†           83.4            93.1           91.1            94.5           94.8           95.6
        Visual7W-Pointing      OOD†           93.9            98.8           95.7            99.4           99.0           99.2
        ID (20)                              75.30           80.42           81.86           83.01          78.61         80.16
        OOD† (13)                            72.95           78.22           76.66           79.66          76.51         77.23
        OOD (3)                              81.70           81.30           83.70           83.03          72.53         79.80
        Overall                              74.98           79.70           80.13           81.80          77.34         79.07




                                                                18
Table S3. MMEB-V2 visual-document results (nDCG@5) evaluated under our protocol.

  Group          Task                           WeMM-2B     OpenEmbed-2B
  ViDoRe-V1      arxivqa                          92.5            89.6
                 docvqa                           59.7            61.0
                 infovqa                          91.5            90.8
                 tabfquad                         95.1            95.6
                 tatdqa                           73.3            75.0
                 shiftproject                     87.8            86.6
                 syn. artificial intelligence     97.0            97.5
                 syn. energy                      93.7            93.2
                 syn. government reports          94.2            94.5
                 syn. healthcare industry         98.8            95.9
                 mean                             88.4            88.0
  ViDoRe-V2      esg reports (human) v2           63.9            63.7
                 biomedical lectures v2           60.1            62.6
                 economics reports v2             60.2            62.8
                 esg reports v2                   54.1            55.7
                 mean                             59.6            61.2
  VisRAG         ArxivQA                          88.9            87.8
                 ChartQA                          87.7            88.3
                 MP-DocVQA                        88.7            89.8
                 SlideVQA                         96.5            96.1
                 InfoVQA                          93.9            93.9
                 PlotQA                           75.5            76.7
                 mean                             88.6            88.8
  OOD            ViDoSeek-page                    83.3            83.2
                 ViDoSeek-doc                     83.4            83.7
                 MMLongBench-page                 56.1            54.2
                 MMLongBench-doc                  54.1            53.2
                 mean                             69.2            68.6
                 VisDoc (24)                     80.42           80.48




                                        19
B.2. Embedding width
To evaluate shortened representations (Fig. 6a), we truncate cached test embeddings to their first k dimensions and ℓ2 -
renormalize before ranking (Tab. S4). At k = 64, OpenEmbed-2B retains 75.2/79.1 on images and 68.1/80.5 on documents,
outperforming WeMM-Embedding-2B on both; for k ≥ 256, WeMM-Embedding-2B leads by 0.5–0.7 points on images while
tying on documents, and stage 2 consistently adds 1.4–1.8 image points across widths.

Table S4. Performance of ℓ2 -renormalized k-dimensional prefixes on the 36 MMEB-V2 image tasks (hit@1) and 24 visual-document tasks
(nDCG@5).

                                                                Image tasks                    Visual documents
               Dimensions                        64     128    256     512    1,024   2,048     64    256    2,048
               OpenEmbed-2B                     75.2    76.9   77.9   78.4    78.8     79.1    68.1   76.5    80.5
               OpenEmbed-2B, end of stage 1     73.5    75.5   76.2   76.6    77.1     77.3     –      –       –
               WeMM-Embedding-2B                74.3    77.0   78.6   79.0    79.3     79.7    61.2   76.5    80.4
               Qwen3-VL-Embedding-2B            66.8    71.2   73.5   74.5    74.9     75.0     –      –       –



C. Additional evaluations
C.1. ViDoRe V3
ViDoRe V3 [68] was held out entirely during model development. Following the setup of Sec. B.1, we evaluate its 8
public datasets with English queries (five English and three French document collections; Tab. S5) and report exact graded
nDCG@10. Unlike the official 10-dataset leaderboard—which includes two private sets and native French queries—our
setup tests cross-lingual English-to-French retrieval on the three French collections. Standard errors are estimated via dataset-
stratified paired bootstrap over queries (10,000 resamples). No test query–page pair appears in training, although 25 of the
19,252 corpus pages occur paired with different questions in French training sets (31 records; Sec. K.2).

2B comparisons and stage-2 gains. At 2B, OpenEmbed-2B (56.9) leads WeMM-Embedding-2B (55.3) by +1.6 points
(SE 0.35) and Qwen3-VL-Embedding-2B (56.0) by +0.9 (SE 0.36), driven by cross-lingual retrieval on the three French
collections (+2.5, SE 0.60, and +3.8, SE 0.62). Relative to our stage-1 checkpoint (52.8), stage 2 adds +4.0 points overall
(SE 0.30; +3.3 on English and +5.2 on French documents, peaking at +8.2, SE 1.05, on finance (fr), vs. +2.24, SE 0.49, on
the 24 MMEB-V2 VisDoc tasks). Along the 2B recipe ladder (Tab. S15), explicit document negatives add +0.49 (SE 0.27)
and decoupled distillation adds +1.52 (SE 0.24) on ViDoRe V3, whereas switching the 14 English document sets to the 9B
teacher shifts the 8-dataset mean by −0.60 (SE 0.22; −0.05, SE 0.16, in the final step).

The 9B group. Under identical settings, OpenEmbed-9B, WeMM-Embedding-9B, and Qwen3-VL-Embedding-8B score
59.7, 59.1, and 60.4: OpenEmbed-9B leads WeMM-Embedding-9B by +0.66 points (SE 0.30) and trails Qwen3-VL-
Embedding-8B by 0.72 (SE 0.31). Scaling from 2B to 8B/9B improves 8-dataset means by +2.9, +3.8, and +4.5 points,
respectively.

NVIDIA’s Nemotron 3.5 Embed. We evaluate the 1B and 8B checkpoints under their official Transformers recipe
(query:/passage: prefixes, longest edge 1,120 pixels, mean pooling, and ℓ2 -normalized full-width embeddings).
OpenEmbed-2B and -9B trail Nemotron-1B and -8B by 2.55 (SE 0.37) and 1.86 points (SE 0.34). Our 8-dataset means
match NVIDIA’s public MTEB outputs [79] within 0.09 points (59.40 and 61.49); model-card averages (58.02 and 60.39)
additionally include two private sets and non-English queries.

API models. For commercial APIs, we compile public evaluations without new API calls. For Gemini Embedding 2 and
Voyage Multimodal 3.5, we average English-query nDCG@10 across the 8 public datasets from Mixedbread’s per-query
outputs [77] (2,419 queries under provider defaults; native-language queries on the same runs yield 56.0 and 57.5). For
Amazon Nova Multimodal Embeddings, TwelveLabs [105] reports an 8-dataset mean of 51.4.




                                                                20
Table S5. ViDoRe V3 graded nDCG@10 across the 8 public datasets (English queries), consolidating open-weight models (1B–9B, exact
parameter counts in parentheses where applicable), our 2B stage-1 checkpoint, and commercial APIs. p English-query scores recomputed
from Mixedbread’s per-query outputs [77]; Amazon Nova Multimodal Embeddings reports an 8-dataset mean of 51.4 [105] (per-dataset
breakdown unavailable).

                                                    1B–2B open-weight models                                       8B–9B open-weight models                Commercial APIs
                                  OpenEmbed-2B   OpenEmbed-2B   WeMM      Qwen3-VL         Nemotron     OpenEmbed-9B   WeMM     Qwen3-VL      Nemotron     Gemini    Voyage
Dataset                 Queries      (stage 1)      (2.21B)      2B          2B            1B (1.55B)      (8.39B)      9B         8B         8B (8.38B)   Emb. 2p   MM 3.5p
HR                         318        56.1           58.5         59.2         59.1           62.8          62.4        64.2       62.7          64.9       56.8      58.2
finance (en)               309        56.6           60.6         56.2         63.2           63.9          64.2        60.5       66.8          66.1       59.2      61.2
industrial                 283        44.2           47.0         48.0         47.9           51.7          49.4        50.6       52.2          54.4       48.5      47.3
pharmaceuticals            364        61.7           65.0         62.4         64.5           65.9          67.3        67.0       67.9          68.5       63.4      64.4
computer science           215        70.1           73.9         73.9         74.6           76.4          76.3        75.5       77.0          77.4       73.9      73.7
energy (fr)                308        58.1           62.6         59.3         56.9           64.9          64.5        62.3       63.9          66.1       54.4      61.8
physics (fr)               302        44.9           47.9         47.3         46.9           47.5          50.4        49.2       49.5          50.1       45.2      46.6
finance (fr)               320        31.1           39.3         35.8         34.7           42.1          43.3        43.2       43.6          45.0       38.6      40.5
mean of 8                2,419        52.8           56.9         55.3         56.0           59.4          59.7        59.1       60.4          61.6       55.0      56.7
English documents (5)    1,489        57.7           61.0         60.0         61.8           64.1          63.9        63.5       65.3          66.3       60.4      61.0
French documents (3)       930        44.7           49.9         47.5         46.1           51.5          52.7        51.6       52.3          53.8       46.1      49.6


C.2. MIEB
We evaluate 18 held-out tasks across three MIEB [115] categories absent from MMEB-V2 using mteb 2.26.31 and its pinned
dataset revisions (Tab. S6). Following mteb, we report each task’s primary metric—accuracy, or Spearman correlation of
cosine similarities for visual semantic similarity—with standard errors estimated via within-task paired bootstrap (10,000
resamples). On Winoground, all three 2B models score near or below the 16.7 random-chance group score.
C.3. EmbeddingGemma 2 on ViDoRe V3 and MIEB
EmbeddingGemma 2 [25, 107] is the sole external sub-1B baseline in Tab. 1 (0.44B excluding its audio encoder), where
its MMEB-V2 scores are self-reported. We evaluate it on the exact ViDoRe V3 and MIEB items of Tabs. S5 and S6 via
the EmbeddingGemma 2 wrapper in mteb 2.26.31 (bfloat16, 768 dimensions, per-task instructions with text preceding the
image), reproducing Google’s official mteb submissions within 0.44 points across ten overlapping ViDoRe V1 and MIEB
tasks. On ViDoRe V3, we allocate its maximum budget of 1,120 visual tokens per page (46.28 at its 280-token default),
while OpenEmbed-0.8B follows the exact pipeline of OpenEmbed-2B.
    OpenEmbed-0.8B outperforms the smaller 0.44B EmbeddingGemma 2 by 7.2 points on ViDoRe V3 across both En-
glish and French collections and by 3.7 points on MIEB (Tab. S7). Its MIEB gain stems from vision-centric QA (+17.9),
where EmbeddingGemma 2 scores 45.2–53.7 on CV-Bench depth, distance, and spatial-relation tasks, whereas Embed-
dingGemma 2 leads on compositionality (+5.1) and visual semantic similarity (+0.9).
C.4. Comparison with industry models
Table S8 expands Fig. 6b on ViDoRe V2 and DOCCI, Tab. S9 provides per-dataset ViDoRe V2 breakdowns, and
Tab. S10 compares against recent closed-weight and reasoning-augmented models on MMEB-V2. Measured entries cover
OpenEmbed-2B/-9B, WeMM-Embedding [130] (2B, 9B), and Qwen3-VL-Embedding [56] (2B, 8B) in their native tem-
plates (Sec. A), plus NVIDIA’s Nemotron 3.5 Embed [82] (1B, 8B) under its Transformers recipe (Sec. C.1); undocumented
image-query runs for Nemotron on DOCCI image-to-text are marked u . Re-tested denotes MTEB’s evaluation of Gemini
Embedding 2 (mteb 2.18.20 [78]), and Reported compiles published figures from Google [96] and Tencent [130]. ViDoRe
V3 API scores in Fig. 6b follow Tab. S5.

ViDoRe V2. We evaluate the four public ViDoRe V2 datasets [71] (July 2025 MTEB revisions) against full dataset corpora
(452–1,538 pages): three synthetic sets provide parallel queries in English, French, Spanish, and German, while ESG human-
labeled has 52 English queries graded 1–3. We compute exact graded nDCG@10 from cached MMEB-V2 VisDoc rankings
(Sec. B.1) after deduplicating the 52 ESG queries and fixing grade assignment (Sec. A), and evaluate NVIDIA’s checkpoints
directly on the same deduplicated splits. Note that ViDoRe V2 is part of MMEB-V2 VisDoc, which guided recipe selection.
Language-unspecified reported scores for Amazon Nova Multimodal and Voyage Multimodal 3.5 follow Google’s report [96].

DOCCI. On DOCCI [84], we evaluate Recall@1 across the full 5,000-image test split in both directions (5,000 images
vs. 5,000 human descriptions), using MMEB-V2’s MSCOCO t2i and MSCOCO i2t instructions within each model’s native
prompt layout, image budget, and full-width embeddings. No DOCCI data appear in our training corpus.


                                                                                      21
Table S6. Per-task MIEB results (main metric × 100) for OpenEmbed-2B and two 2B reference models; score differences in points with
paired bootstrap standard errors in parentheses.

Task                                Items    OpenEmbed-2B    WeMM-2B        Qwen3-VL-2B       vs. WeMM-2B      vs. Qwen3-VL-2B
Compositionality
ARO, COCO word order              25,010         34.12          38.96           42.41          −4.84 (0.38)       −8.29 (0.39)
ARO, Flickr30k word order          5,000         34.22          42.48           45.92          −8.26 (0.84)       −11.70 (0.88)
ARO, attribute binding            28,748         63.96          69.16           69.78          −5.19 (0.33)       −5.82 (0.35)
ARO, relations                    23,937         57.01          51.46           56.72          +5.56 (0.41)       +0.29 (0.41)
SugarCrepe                         7,511         91.99          91.88           91.44          +0.11 (0.33)       +0.55 (0.35)
Winoground                           400          9.00          15.50           11.00          −6.50 (1.81)       −2.00 (1.66)
ImageCoDe                          2,302         13.25          13.47           14.51          −0.22 (0.68)       −1.26 (0.75)
mean of 7                                        43.36          46.13           47.40          −2.76 (0.32)       −4.03 (0.31)
Vision-centric question answering
CV-Bench, count                       788        68.40          64.72           69.16          +3.68 (1.40)       −0.76 (1.43)
CV-Bench, relation                    650        90.46          90.31           80.31          +0.15 (1.10)       +10.15 (1.69)
CV-Bench, depth                       600        80.50          83.83           88.00          −3.33 (1.86)       −7.50 (1.93)
CV-Bench, distance                    600        77.33          67.83           69.17          +9.50 (2.05)       +8.17 (2.25)
BLINK, image + text to image          402        72.39          76.87           69.90          −4.48 (2.06)       +2.49 (2.28)
BLINK, image + text to text           793        55.61          50.57           53.59          +5.05 (1.85)       +2.02 (1.84)
mean of 6                                        74.12          72.35           71.69          +1.76 (0.72)       +2.43 (0.79)
Visual semantic similarity (rendered sentence pairs)
STS12                              3,108         72.45          73.67           73.41          −1.22 (0.53)       −0.96 (0.49)
STS13                              1,500         81.60          83.72           79.48          −2.11 (0.52)       +2.12 (0.54)
STS14                              3,750         76.31          79.27           76.12          −2.96 (0.48)       +0.20 (0.43)
STS15                              3,000         86.16          86.43           85.54          −0.27 (0.34)       +0.61 (0.30)
STS16                              1,186         82.23          83.69           81.94          −1.47 (0.72)       +0.29 (0.64)
mean of 5                                        79.75          81.36           79.30          −1.61 (0.24)       +0.45 (0.22)
mean of all 18                                   63.72          64.66           64.36          −0.93 (0.28)       −0.63 (0.30)

Table S7. EmbeddingGemma 2 (0.44B) versus OpenEmbed-0.8B on ViDoRe V3 (8 public datasets, English queries) and MIEB (18 tasks),
with OpenEmbed-2B shown for reference. Difference: OpenEmbed-0.8B minus EmbeddingGemma 2 in points, with paired bootstrap
standard errors in parentheses.

                                             EmbeddingGemma 2    OpenEmbed-0.8B       OpenEmbed-2B        Difference
            ViDoRe V3, graded nDCG@10
            mean of 8                             46.96                 54.15              56.85         +7.20 (0.51)
            English documents (5)                 51.57                 58.76              61.01         +7.18 (0.63)
            French documents (3)                  39.26                 46.49              49.93         +7.22 (0.83)
            MIEB, main metric × 100
            mean of all 18                        56.36                 60.10              63.72        +3.74 (0.38)
            compositionality (7)                  45.83                 40.75              43.36        −5.08 (0.33)
            vision-centric QA (6)                 49.83                 67.75              74.12        +17.92 (1.04)
            visual semantic similarity (5)        78.94                 78.00              79.75        −0.94 (0.23)

Closed-weight and reasoning-augmented models on MMEB-V2. ByteDance’s DME [11] (Tab. S1) and Seed1.6-
Embedding [7] report MMEB-V2 results without public weights. Recomputing Seed1.6-Embedding’s 24-task VisDoc mean
with its corrected ViDoSeek-page (86.97) and MMLongBench-page (60.42) leaderboard entries [103] yields 82.38:
OpenEmbed-2B leads on images (+1.1) and OpenEmbed-9B matches its 82.4 on VisDoc (Tab. S10). Against AntEm-



                                                                22
Table S8. Document and cross-modal retrieval grouped by evaluation source. ViDoRe V2: graded nDCG@10 averaged across the four
public datasets over all query languages (all) or English only (en); language-unspecified reported values span both columns. DOCCI test:
Recall@1 across 5,000 pairs. –: not reported. u Undocumented image-query mode for NVIDIA Nemotron.

                                                                                ViDoRe V2 (nDCG@10)           DOCCI test (R@1)
       Model                                          Source                    all             en            T→I         I→T
       OpenEmbed-2B (ours)                            measured                  63.9          65.5            94.7         91.8
       OpenEmbed-9B (ours)                            measured                  67.7          68.2            96.4         95.1
       WeMM-Embedding-2B [130]                        measured                  61.7          63.3            94.1         94.4
       Qwen3-VL-Embedding-2B [56]                     measured                  66.9          68.6            91.2         92.6
       Nemotron 3.5 Embed 1B [82]                     measured                  62.9          64.2            46.5        37.6u
       WeMM-Embedding-9B [130]                        measured                  65.2          66.0            96.9         95.7
       Qwen3-VL-Embedding-8B [56]                     measured                  71.1          71.7            94.3         95.6
       Nemotron 3.5 Embed 8B [82]                     measured                  67.6          68.4            83.1        80.4u
       Gemini Embedding 2                             MTEB re-test [78]         64.7          65.6             –            –
       Gemini Embedding 2                             Google, Tab. 1 [96]                64.9                 93.4        91.3
       Amazon Nova Multimodal Embeddings [88]         Google, Tab. 1 [96]                60.6                 84.0        76.5
       Voyage Multimodal 3.5 [108]                    Google, Tab. 1 [96]                65.5                 83.8        77.4
       WeMM-Embedding-2B                              Tencent, Tab. 3 [130]              61.4                 94.0        90.6
       WeMM-Embedding-4B                              Tencent, Tab. 3 [130]              62.1                 95.8        93.7
       WeMM-Embedding-9B                              Tencent, Tab. 3 [130]              66.3                 96.7        92.8
       Qwen3-VL-Embedding-8B                          Tencent, Tab. 3 [130]              62.8                 95.0        92.8

Table S9. Per-dataset ViDoRe V2 scores (graded nDCG@10) across all four query languages (all; ESG human-labeled is English-only)
and English queries alone (en).

                                                    ESG (human)          Biomedical    Economics              ESG           Mean
  Model                                              all       en        all     en     all      en     all          en    all     en
  OpenEmbed-2B (ours)                               69.4       69.4      66.3   67.7   58.5      61.5   61.6     63.4     63.9    65.5
  OpenEmbed-9B (ours)                               73.2       73.2      69.4   70.9   61.3      64.2   66.9     64.7     67.7    68.2
  WeMM-Embedding-2B [130]                           67.8       67.8      64.0   65.1   57.1      59.8   58.0     60.4     61.7    63.3
  Qwen3-VL-Embedding-2B [56]                        68.2       68.2      70.4   72.2   60.1      64.0   69.1     69.9     66.9    68.6
  WeMM-Embedding-9B [130]                           68.4       68.4      69.0   69.0   58.9      61.7   64.4     65.1     65.2    66.0
  Qwen3-VL-Embedding-8B [56]                        74.1       74.1      73.1   72.9   63.2      66.0   73.9     73.8     71.1    71.7
  Nemotron 3.5 Embed 1B [82]                        69.3       69.3      64.0   66.0   59.0      61.6   59.5     59.9     62.9    64.2
  Nemotron 3.5 Embed 8B [82]                        76.2       76.2      68.3   69.4   61.1      62.8   64.6     65.0     67.6    68.4
  Gemini Embedding 2 (MTEB re-test [78])            74.6       74.6      63.6   63.9   54.2      57.3   66.1     66.6     64.7    65.6

bed [35], which retrieves over a reasoning-augmented candidate index, OpenEmbed outperforms direct (non-CoT) inference
at both scales (79.1/80.5 vs. 73.3/78.0 at 2B; 81.1/82.4 vs. 76.4/79.9 at 9B vs. 8B), whereas query-time chain-of-thought
via a 30B reasoner lifts AntEmbed to 79.3/82.1 and 83.9/82.7.




                                                                    23
Table S10. Comparison with closed-weight API and reasoning-augmented models on MMEB-V2 (36-task Image hit@1 and 24-task
VisDoc nDCG@5). Seed1.6-Embedding uses corrected public leaderboard VisDoc scores; AntEmbed figures are reported from its Table 1
over a reasoning-augmented index.

                        Model                       Inference mode          Image (36)     VisDoc (24)
                        AntEmbed-2B [35]            direct (aug. index)         73.3           78.0
                        AntEmbed-2B [35]            + 30B query CoT             79.3           82.1
                        OpenEmbed-2B                standard single-pass        79.1           80.5
                        AntEmbed-8B [35]            direct (aug. index)         76.4           79.9
                        AntEmbed-8B [35]            + 30B query CoT             83.9           82.7
                        Seed1.6-Embedding [7]       closed API                  78.0           82.4
                        OpenEmbed-9B                standard single-pass        81.1           82.4

D. Stage-1 studies
Table S11 evaluates 2B stage-1 checkpoints (prior to stage 2) across four development recipes:
• first recipe: frozen vision tower trained for 99.3M pairs (13,909 steps) on the 97 unmarked datasets in Tab. S23;
• lean recipe: 105 datasets (adding Tab. S21), scaling editing data to 0.1×, and using exact-only deduplication (8.2M or
  24.6M pairs);
• clean recipe: the lean recipe without the web pool (92 datasets), adding vision-tower LoRA (α=2) at 24.6M pairs before
  stage 2 (Tab. S14);
• final recipe: the clean recipe’s stage-1 mixture plus 17 document datasets (109 datasets, 26.1M pairs).
The first three blocks of Tab. S11 use an earlier 87-dataset mixture (8.2M pairs); parenthetical values denote paired standard
errors across the 36 tasks.

Data coverage. Adding same-source training sets for five OOD tasks to an 8.2M-pair (2,000-step) run raises the 36-task
mean by +1.47 (+11.9 on those five tasks; −0.2 across the remaining 31).

Vision-tower adaptation. Vision-tower LoRA requires a small scaling factor. In the 8.2M-pair lean recipe, rank-64
adapters across all 24 vision blocks slightly hurt at the language-model scale (α=64: −0.16 (0.24) vs. frozen), whereas
lowering α to 16, 6.4, and 2 gains +0.59 (0.25), +0.77 (0.30), and +0.79 (0.24); we adopt α=2.

Training scale. Larger pair budgets help short runs of the lean recipe (+1.05 (0.40) from 8.2M to 24.6M pairs with α=2
adapters), but not the final recipe. Doubling stage 1 of the final 2B recipe to 52.2M pairs (keeping small datasets at their
pass cap) lowers stage-1 scores by 0.54 on images (SE 0.27) and 0.36 on documents; running stage 2 from this checkpoint
finishes 0.05 (SE 0.21) and 0.16 points below the final model.

The web pool. The 13 DataComp-1B sets hurt at 8.2M pairs (removing them gains +0.72 (0.22) in the α=2 lean recipe)
but help by +0.45 (0.17) at 24.6M pairs, where curated sets otherwise repeat more often. After stage 2, retaining the web
pool in both stages of the clean recipe has negligible effect (+0.04 (0.14); Tab. S14).

Batch size. Because each step samples a single dataset, small sets receive too few gradient updates at batch size 4,096 (4
updates for HatefulMemes and 6 for ScienceQA over 2,000 steps). Halving the batch size to 2,048 at matched pair counts
doubles updates and improves them by +5.0 and +3.7 points, motivating smaller per-dataset batches (1,024 and 512) in the
first recipe.

Ablations of the final model’s stage 1. Removing the 17 same-source subsets covering the 13 OOD tasks drops the image
mean by 7.36 (2.14)—by 19.0 on those 13 tasks and 0.8 on the other 23—while freezing the vision tower drops it by 1.24
(0.31). Both ablations are carried through stage 2 in Sec. E.3.

The 30-dataset reference mixture. Table 3a compares our stage-1 mixture against a 30-dataset reference baseline trained
under the identical 2B backbone, recipe, and 26.1M-pair budget. The baseline comprises only standard benchmark-provided


                                                               24
Table S11. Stage-1 studies at 2B: MMEB-V2 image scores of stage-1 checkpoints. Each block ablates the setting specified by its header
and row labels; all runs start from Qwen3.5-2B-Base.

 Setting                                                                                               CLS     VQA    RET    GRD    Overall
 Peak learning rate (2,000 steps × 4,096 pairs)
 3 × 10−5                                                                                              63.9    71.6   65.6   89.5   69.46
 1 × 10−4                                                                                              65.3    73.9   68.4   91.2   71.57
 3 × 10−4                                                                                              66.6    74.2   69.8   92.2   72.61
 6 × 10−4                                                                                              66.1    72.3   69.5   93.3   71.99
 Batch size at a fixed 8.2M pairs
 4,096 × 2,000 steps                                                                                   66.6    74.2   69.8   92.2   72.61
 2,048 × 4,000 steps                                                                                   67.7    75.2   70.5   92.5   73.46
 Data coverage (2,000 steps)
 baseline mixture                                                                                      66.6    74.2   69.8   92.2   72.61
 + 8 training sets for OOD tasks                                                                       67.5    73.8   73.8   91.9   74.08
 First recipe at 99.3M pairs (97 datasets, frozen vision tower)
 end of stage 1 (step 13,909), the start of the stage-2 runs                                           70.3    75.7   75.3   95.7   76.31
 Lean recipe at 8.2M pairs (105 datasets, 0.1× editing weight, exact-only exclusion)
 frozen vision tower                                                                                   68.9    76.8   74.7   94.1   75.82
 + rank-64 adapters in all 24 vision blocks, α=64 (α/r=1)                                              68.4    76.1   74.5   96.2   75.67
    α=16                                                                                               69.5    76.5   75.5   96.2   76.42
    α=6.4 (α/r=1/10)                                                                                   69.9    77.2   75.1   96.3   76.59
    α=2 (α/r=1/32)                                                                                     70.0    77.2   75.2   95.9   76.61
    α=2, without the 13 DataComp-1B sets                                                               71.0    77.6   76.1   96.3   77.33
 frozen tower, language-model adapters at rank 128                                                     69.6    76.3   75.1   94.0   75.99
 Lean recipe at 24.6M pairs, vision adapters at α=2 (6,932 / 6,988 steps)
 with the 13 DataComp-1B sets                                                                          71.9    77.1   76.5   97.0   77.66
 without them                                                                                          71.2    76.4   76.3   97.2   77.21
 Final recipe at 26.1M pairs (109 datasets: the clean recipe’s stage-1 data + the 17 document sets)
 without explicit negative pages (7,590 steps)                                                          71.1   76.4   76.4   97.1   77.23
 + explicit negative page, where available, in 8 document sets (7,862 steps; the final model’s stage 1) 71.1   76.7   76.5   96.9   77.34
 Ablations of the final model’s stage 1 (the final recipe, 26.1M pairs)
 as trained (the final model’s stage 1)                                                                71.1    76.7   76.5   96.9   77.34
 without the 17 same-source sets of the 13 OOD tasks (92 datasets, 7,730 steps)                        68.0    66.3   70.8   81.6   69.99
 frozen vision tower, no adapters in its 24 blocks (7,862 steps)                                       69.4    75.9   75.5   95.1   76.10
 30-dataset reference mixture (Tab. 3a): intermediate checkpoints (steps 7,000 and 8,500) and final checkpoint
 step 7,000 (17.7M pairs)                                                                              65.6    63.5   65.9   74.4   66.11
 step 8,500 (21.5M pairs)                                                                              65.0    63.2   65.3   74.6   65.64
 end, step 10,339 (26.1M pairs)                                                                        64.9    62.9   64.9   73.5   65.29


splits—the 20 in-distribution MMEB-V2 image sets plus 10 VisRAG and ColPali document sets (1,045,501 records total;
Tab. S12). Because 1.05M records cannot fill 26.1M pairs under our six-pass cap, each reference record is sampled ∼25
times on average (7–77 passes across datasets vs. ≤ 6 in our mixture); over the final third of training, this repetition lowers
its image score by 0.82 points (SE 0.17; Tab. S11).
    The reference run scores 65.29 on images—12.05 points below our curated mixture (SE 2.45; trailing on 34/36 tasks)—
and 74.43 on VisDoc (−3.81, SE 0.51; trailing on 23/24 tasks). On images, it trails by 3.31 (SE 0.70) across the 20
shared ID tasks and by 22.98 (SE 4.06) across the 16 OOD tasks: −26.14 (SE 4.35) on the 13 tasks with same-source
splits (78% of the total gap) and −9.27 on the three zero-shot tasks (ImageNet-A, ImageNet-R, ObjectNet). On VisDoc,
the deficit grows from −1.95 on in-domain VisRAG tasks to −4.19 on ViDoRe V1, −6.05 on ViDoRe V2, and −3.42 on
ViDoSeek/MMLongBench. On held-out ViDoRe V3, it scores 46.31, trailing our stage-1 checkpoint by 6.52 points (SE
0.45; unchanged after corpus-page deduplication, Tab. S26).



                                                                       25
Table S12.  The 30 datasets in the reference mixture (Tab. 3a): dataset ID, record count, and planned passes.
Sources: MMEB-train (TIGER-Lab/MMEB-train [38], original splits capped at 50K or 100K), VisRAG in-domain
(openbmb/VisRAG-Ret-Train-In-domain-data [122]), and ColPali (vidore/colpali train set [21]).

                 Dataset                        Records     Passes    Dataset                          Records    Passes
                 MMEB-train: 20 datasets, 857,694 records              VisRAG in-domain: 6 datasets, 118,476 records
                 mmeb/ImageNet-1K               100,000      21.5     visdoc/visrag arxivqa                22,454    10.6
                 mmeb/N24News                    48,544      31.0     visdoc/visrag chartqa                  4,216   10.6
                 mmeb/HatefulMemes                 8,500     31.6     visdoc/visrag infovqa                17,655    10.6
                 mmeb/VOC2007                      7,844     32.9     visdoc/visrag mpdocvqa               10,553    10.6
                 mmeb/SUN397                     19,666      32.8     visdoc/visrag plotqa                 55,440    10.6
                 mmeb/OK-VQA                       9,007     32.2     visdoc/visrag slidevqa                 8,158   10.6
                 mmeb/A-OKVQA                    17,052      31.5      ColPali train set: 4 datasets, 69,331 records
                 mmeb/DocVQA                     39,460      40.9     visdoc/colpali docvqa                39,276     7.0
                 mmeb/InfographicsVQA            23,944      44.9     visdoc/colpali tatdqa                12,409    10.6
                 mmeb/ChartQA                    28,127      34.4     visdoc/colpali infovqa               10,037    10.6
                 mmeb/Visual7W                   69,756      30.8     doc/colpali train                      7,609   41.1
                 mmeb/VisDial                    99,196      21.7      30 datasets, 1,045,501 records
                 mmeb/CIRR                       25,892      31.1
                 mmeb/VisualNews t2i             49,938      32.3
                 mmeb/VisualNews i2t             99,883      16.1
                 mmeb/MSCOCO t2i                 50,000      32.3
                 mmeb/MSCOCO i2t                 99,997      16.1
                 mmeb/NIGHTS                     15,941      30.4
                 mmeb/WebQA                      17,165      31.3
                 mmeb/MSCOCO grd                 27,782      77.4


E. Stage-2 studies
E.1. Effect of distillation
Table 3d and Fig. S3 compare stage-1 checkpoints, matched stage-2 continuations without distillation, and the final distilled
models across scales.

The opposite order. EmbeddingGemma 2 [107] reverses our stage order, distilling from Gemini Embedding 2 [96] during
pre-fine-tuning before contrastive fine-tuning. At roughly matched compute (Table 3 of [107]), continuing distillation slightly
lowers its MMEB-V2 image score (50.1 → 49.7), whereas switching to contrastive fine-tuning raises it to 54.7. This mirrors
our matched control: in both pipelines, continuing the first-stage objective saturates, whereas introducing the complementary
objective yields substantial gains.

Per-group distillation gains at 2B. Relative to the matched non-distilled control (79.07 vs. 76.72 on images; 80.5 vs. 78.0
on VisDoc), distillation adds +4.0 points on classification, +1.9 on VQA, +2.0 on retrieval, and < 0.5 on grounding, with
+9.4 across the three zero-shot tasks (ImageNet-A/R, ObjectNet) versus +1.7 across the remaining 33. On VisDoc, the
four largest task gains (+10.4, +9.2, +5.2, +5.0) contribute 50% of the total improvement, while 3 of the 24 tasks slightly
decline.

Task-level transfer. Across tasks in the first recipe, student gains track the teacher’s lead over the matched supervised
continuation (Fig. S2).

Distillation also transfers teacher errors. In the first recipe, the 8B teacher trails our stage-1 checkpoint on Country211
(27.3 vs. 28.7) and exhibits strong class bias, predicting Costa Rica 27 times for 2 ground-truth images. Distillation transfers
this bias to the student (22 predictions), doubling the share of student errors matching the teacher’s from 13% to 26% and
motivating domain-level teacher selection.
E.2. Teachers
Table S13 compares three stage-2 runs of the first recipe under matched initialization, steps, and training data using the 8B
teacher, the 9B teacher, or their averaged similarity matrices (the 9B and merged runs additionally cover five recognition sets


                                                                     26
                                                                                                                                                        ImageNet-A
                                                                       classification
                                                                       VQA
                                                           15          retrieval




                          Gain from distillation (hit@1)
                                                                       grounding
                                                                       fit: 0.60 + 0.28 x (r = 0.65)
                                                           10          gain = teacher’s lead

                                                                                                       FashionIQ

                                                           5                                             Visual7W
                                                                                                                                       ScienceQA

                                                                           VizWiz                                        A-OKVQA
                                                                      Place365
                                                           0
                                                                                                                   HatefulMemes




                                                                −10       −5           0         5           10            15        20        25       30
                                                                                    Teacher minus supervised continuation (hit@1)

Figure S2. Per-task effect of 8B-teacher distillation: distilled pilot versus the matched supervised continuation sharing initialization, steps,
and data (Tab. S14). Gains correlate with the teacher’s lead (r = 0.65; 0.37 excluding ImageNet-A, which contributes 27% of the total
gain; mean 1.8, median 1.1), closing 33% of the gap across the 28 tasks where the teacher leads. Across the 8 tasks where the teacher trails
(ImageNet-1K, VOC2007, Places365, VizWiz, MSCOCO, RefCOCO, RefCOCO-Matching, Visual7W-Pointing), the mean shift is +0.2
(0.0 across the 3 tasks with active distillation targets).

omitted by the 8B teacher, while grounding and VizWiz are excluded from distillation).

Table S13. Teacher comparison in stage 2 of the first recipe (matched initialization, steps, and data). Teacher score: MMEB-V2 image
score of cached teacher embeddings at the distillation width under our protocol (full-width score in parentheses). Student score: resulting
stage-2 model.

                        Teacher                                                             Width         Teacher score            (full width)     Student score
                        Qwen3-VL-Embedding-8B                                                1,024                 79.97             (80.13)           78.17
                        WeMM-Embedding-9B                                                    1,024                 81.44             (81.80)           77.64
                        8B + 9B, similarity average                                        512 + 512               82.45             (82.74)           78.18


   The 9B-teacher student trails the 8B-teacher student by 0.5 points, with roughly three quarters of the gap on ImageNet-A
(52.8 vs. 67.5), where the 8B teacher leads stage 1 by +28.4 (yielding +18.6) versus +18.4 for the 9B teacher (+3.9).
Across the other 35 tasks, the two students differ by −0.1 (SE 0.19), showing that a higher aggregate teacher score does not
guarantee a stronger student. Averaging both teachers matches the 8B-teacher run (SE 0.29).
E.3. Other stage-2 settings
Table S14 summarizes remaining stage-2 ablations. Its top two blocks vary stage 2 of the first recipe (4,000 steps of 2,048
pairs at peak learning rate 10−4 from the 13,909-step frozen-tower stage-1 checkpoint), where the pilot distills from the 8B
teacher with weight λ=0.5.

Objective, weight, and logit scale. Without distillation, the supervised continuation degrades from stage 1 (76.31 →
75.83), whereas the matched distilled pilot reaches 77.62 (Fig. S2). Raising λ to 1.0 or capping the logit scale at 100 changes
the score within roughly one standard error (+0.14 and −0.10).

Capacity and data. Jointly adding rank-256 adapters, VisualNews, and recognition sets lifts the pilot from 77.62 to 78.13,
whereas neither wider adapters nor data suffices alone. Further adding recognition sets, the merged teacher, decoupled
distillation, or the web pool shifts image scores by ≤ 0.2 points; we retain decoupled distillation for its document retrieval
gains (Sec. F).




                                                                                                          27
Table S14. Stage-2 ablations on the first recipe (top two blocks: 4,000 steps of 2,048 pairs from the frozen-tower stage-1 checkpoint), clean
recipe (third block: continuing vision-adapter training), and final recipe (bottom block: continuing from the stage-1 ablations in Tab. S11).
Each row modifies the stated setting relative to the pilot or referenced baseline; the first two rows differ only in distillation (Fig. S2). λ:
distillation weight; Share: sampling weight. ‡ Excludes all flagged records; other rows exclude only exact test items (Sec. K.1).

 Stage-2 setting                                                         CLS     VQA      RET       GRD                     Overall
 Objective
 supervised contrastive only‡                                            69.9     75.0    74.8       95.7                   75.83
 supervised + distillation, λ = 0.5 (pilot)‡                             72.2     77.1    76.6       95.8                   77.62
 pilot with λ = 1.0                                                      72.1     77.6    76.8       95.4                   77.76
 pilot with logit-scale cap 100                                          72.0     77.1    76.6       95.3                   77.52
 Capacity and data (on top of distillation)
 pilot with LoRA rank 256                                                72.2     77.4    76.9       95.7                   77.81
 pilot + VisualNews (share 1.5)                                          72.0     77.1    76.9       95.6                   77.68
 pilot + VisualNews + recognition sets                                   72.6     77.3    77.0       95.4                   77.89
 rank 256, VisualNews (share 3) and recognition sets combined            72.6     77.5    77.4       95.7                   78.13
 the combination + full uCO3D, Country211 val. and MapQA                 73.0     77.5    77.3       95.5                   78.17
 Clean recipe: stage 1 with vision adapters (α=2, 24.6M pairs); stage 2 with the data of the 105-dataset combination above, adapters trained
 with the web pool, 8B teacher                                         73.3     78.2     77.4    97.0                  78.63
 with the web pool, merged 8B + 9B teacher                             73.0     78.1     77.9    96.8                  78.67
 with the web pool, decoupled distillation                             73.5     78.2     77.7    97.0                  78.80
 without the web pool in either stage (the clean recipe)               73.1     77.9     77.5    97.2                  78.59
 Final recipe: the final model’s stage 2 (4,753 steps) from the matching stage 1 of Tab. S11
 as trained (the final model)                                             74.1    77.8     78.1      97.5                   79.07
 without the 17 same-source sets of the 13 OOD tasks, in both stages 71.5         73.5     74.3      86.2                   74.61
 frozen vision tower, in both stages                                      73.2    77.8     77.7      95.0                   78.39


Ablations of the final recipe. Running the final stage-2 recipe on the two stage-1 ablations of Tab. S11 (bottom block) only
partially recovers their deficits: the gap from omitting same-source OOD sets narrows from 7.36 to 4.46 points (SE 1.16;
19.0 → 11.5 on the 13 OOD tasks and 0.8 → 0.5 on the other 23), and the frozen-tower deficit narrows from 1.24 to 0.68
(SE 0.28), with VisDoc shifting by +0.02 (SE 0.16) and −0.34 (SE 0.21).

F. The recipe ladder at 2B
Table S15 traces the sequential progression from the clean recipe to OpenEmbed-2B.

Table S15. Sequential 2B recipe ladder: each row cumulatively adds the stated change to the row above. OOD† : mean over the 13 OOD
tasks with same-source data; ScienceQA: hit@1. a Also distills document rows and extends stage 2 from 4,000 to 4,753 steps. b Assigns
the 9B teacher to five newly distilled recognition sets and five image sets (previously 8B), with one learnable temperature per task group.

         Step (each row adds to the one above)                         Image          ∆     VisDoc             ∆    OOD†      ScienceQA
         clean recipe, before document expansion                        78.59                     74.8               77.0             65.4
         + 17 document datasets, both stagesa                           78.62    +0.03            78.7      +3.80    76.9             65.5
         + explicit document negatives, both stages                     78.63    +0.01            79.1      +0.41    76.8             65.4
         + decoupled instead of standard KL                             78.74    +0.11            79.7      +0.60    76.9             67.2
         + 9B teacher, 14 document sets                                 78.73    −0.02            80.3      +0.66    76.7             66.4
         + 9B teacher, 10 more sets, group τ b (OpenEmbed-2B)           79.07    +0.34            80.5      +0.16    77.2             66.2



Progression along the ladder. Expanding document coverage (+17 public document sets across both stages, coupled with
document distillation and 4,753 stage-2 steps) drives the largest VisDoc gain (+3.8 points) while leaving image scores
unchanged. The next three refinements—explicit document negatives in eight sets, decoupled distillation [126], and assigning
the 9B teacher to the 14 English question-to-page sets—each add +0.4–0.7 VisDoc points while shifting image scores by


                                                                       28
                                                                          image (36 tasks)     VisDoc (24 tasks)
                                         0.8B +2.6                       2B    +2.2                         4B    +2.5                          9B    +2.3




      points vs. stage 1
                           +3               +1.8 (78.5)                   +1.7 (80.5)                        +1.7 (81.6)                         +1.4 (82.4)
                           +2              (74.9)                         (79.1)                             (80.5)                              (81.1)
                           +1
                            0
                                       0.0                           −0.3
                           −1                                   −0.6 (78.0)                      −0.4 −0.3                           −0.4 −0.3
                                 −0.8 (75.9)                                                     (78.3) (78.8)                       (79.3) (79.8)
                                (72.4)                          (76.7)
                                  without  with KD                without  with KD                 without  with KD                    without  with KD
                                   KD        (final)               KD        (final)                KD        (final)                   KD        (final)
                                   KD: +2.6 / +2.6                 KD: +2.4 / +2.5                  KD: +2.2 / +2.8                     KD: +1.8 / +2.6

Figure S3. Without distillation, stage 2 finishes at or below stage 1, whereas adding distillation yields consistent gains across all four
model sizes. Bars show changes over stage 1 (0.8B: image 73.2, VisDoc 75.9; 2B: image 77.3, VisDoc 78.2; 4B: image 78.7, VisDoc 79.1;
9B: image 79.7, VisDoc 80.1), with final scores in parentheses; values beneath each pair report gains over the matched undistilled stage-2
control (sharing identical data, steps, adapter widths, and initialization).

≤ 0.11 (distilling all sets from the 9B teacher instead lowers image performance by 0.66; Tab. S16). On ViDoRe V3,
reassigning the 14 English document sets to the 9B teacher lowers the score by 0.60 (SE 0.22) despite its +0.66 gain on
MMEB-V2 VisDoc, whereas earlier steps improve both benchmarks (Sec. C.1).

Final configuration and early sweeps. The final step (b in Tab. S15) adds +0.34 points on images (SE 0.17) and +0.16
on VisDoc (SE 0.16); Sec. I.1 summarizes the resulting configuration. Earlier short stage-1 sweeps likewise isolated gains
from a 10× higher peak learning rate (+3.2) and halved batch sizes (+0.9; Sec. D).

G. Negative results and vision-tower swap
G.1. Changes that did not help
Table S16 summarizes stage-2 modifications evaluated on the recipe ladder (4,753 steps, relative to the decoupled-KL step
unless noted) and discarded: across five candidates, four lowered the image mean and none improved it by more than two
standard errors (hyperparameter sweeps appear in Tabs. S11 and S14).

Table S16. Discarded modifications and their score deltas (∆, with paired standard errors) on MMEB-V2 Image (36 tasks) and VisDoc (24
tasks, where evaluated) relative to the unmodified baseline or stated ladder step.

                           Change relative to stage-2 ladder reference                                                ∆ Image (SE)     ∆ VisDoc (SE)
                           Queue of 8,192 earlier positives as extra negatives                                        −0.42 (0.21)        −0.35 (0.13)
                           4,096 pairs per step instead of 2,048                                                      −0.26 (0.24)        −0.05 (0.13)
                           Mask in-batch candidates scored above the positive by the teacher                          +0.01 (0.13)        +0.01 (0.10)
                           The 9B teacher on every set (ref.: step prior to decoupled KL)                             −0.66 (0.49)        +0.30 (0.30)
                           Document pages up to 2,048 visual tokens (same ref.)                                       −0.08 (0.11)        +0.12 (0.11)


G.2. Swapping the vision tower
Because the first-recipe model and WeMM-Embedding-2B share the Qwen3.5 vision architecture, their vision weights (24
blocks plus the merger) can be exchanged without retraining (Tab. S17). Swapping WeMM-2B’s vision tower into our frozen-
tower first-recipe model adds +0.56 image points (SE 0.16), whereas placing the frozen base tower into WeMM-2B drops
its score by 0.67—motivating vision-tower adaptation in our final recipe.
    Once OpenEmbed-2B adapts its own vision tower, substituting WeMM-2B’s vision weights no longer helps (78.56 vs.
79.04; 0.48 lower, SE 0.24). This suggests co-adaptation between the language-model adapters and their paired visual
features. Conversely, substituting our final model’s vision weights into WeMM-2B yields 79.41 versus 79.70 natively (−0.29,
paired standard error 0.20). Cross-model swapping thus degrades accuracy in both directions, and each model performs best
with its co-adapted vision tower.




                                                                                       29
Table S17. Training-free exchange of vision-tower and merger weights between OpenEmbed-2B (the first-recipe average with a frozen
base tower and the final model) and WeMM-Embedding-2B under our protocol (Sec. A). Paired evaluations use the same two GPUs with
batch size 4 for every task. The same final OpenEmbed-2B checkpoint scores 79.04 here versus 79.07 in our main evaluation, which uses
different hardware and batch sizes.

           Model                                                                      CLS     VQA       RET    GRD    Overall
           first-recipe model (ours; frozen base vision tower)                        73.2    77.6      77.5   95.7    78.34
           first-recipe model with WeMM-2B’s vision tower and merger                  74.5    78.0      77.6   96.1    78.90
           WeMM-2B with the base vision tower and merger                              73.6    79.0      78.8   93.5    79.03
           final model (ours; trained vision tower)                                   74.0    77.8      78.2   97.3    79.04
           final model with WeMM-2B’s vision tower and merger                         74.1    77.5      77.6   95.2    78.56
           WeMM-2B with the final model’s vision tower and merger                     74.1    79.3      78.8   95.0    79.41
           WeMM-Embedding-2B                                                          74.7    79.3      79.4   94.3    79.70

H. Retrieval examples
For reproducibility, the eight qualitative examples in Fig. 5 use deterministic 0-indexed test queries: (a) HotpotQA validation
question 3 over 991 unique paragraphs pooled from the first 100 distractor-setting questions (disjoint from our HotpotQA
training split; included because MMEB-V2 has no pure text-to-text task); (b) ViDoRe V3 HR English query-id 4 (1,110
pages, retrieving relevant page 12); and MMEB-V2 test splits (1,000 candidates per query) at row 4 of MSCOCO image-to-
text (c), row 0 of NIGHTS (d), WebQA (e), and GQA (f), row 6 of CIRR (g), and row 3 of OVEN (h). Figure S4 additionally
shows a composed-retrieval failure, a fine-grained match, and a near miss from OpenEmbed-2B.

(a) CIRR, composed image retrieval (failure)                                (b) VisualNews, text→image




                                                                            “A plane on its way to
                          “Increase the                                     Reagan National Airport
                          number of bottles                                 flies in front of a
                          to 10.”                                           thunderhead in May 2015.”
query image = our top 1 ✗     query text    correct (our rank 2)                         query                  our top 1 ✓
The model ranks the query image itself first; WeMM-Embedding-2B does
the same.

 (c) VisualNews, text→image (near miss)
 “JILA’s strontium lattice
 atomic clock performs
 better than ever because
 scientists literally take the
 temperature of the atoms’
 environment [. . . ]”
          query (cut)            our top 1 ✗                 correct (our rank 2)

Figure S4. Qualitative MMEB-V2 predictions from OpenEmbed-2B: (a) composed-retrieval failure where the reference image outranks
the target; (b) fine-grained news retrieval; (c) near miss ranking a visually similar lab photo ahead of the ground truth at rank 2.



I. Training details of the final models
Table S18 summarizes the hyperparameters and training configuration of our final models.




                                                                       30
            Table S18. Final training recipe at 2B (OpenEmbed-2B). Adjustments for other model sizes are detailed in Sec. I.2.

                        Stage 1                                                   Stage 2
Initialization          Qwen3.5-2B-Base                                           end of stage 1
Trainable               LoRA r=64 in all LLM linear layers; LoRA r=64,            LLM adapters widened to r=256; vision adapters con-
                        α=2 in all 24 vision blocks (32× smaller scale)           tinue
Steps and pairs         7,862 steps (512–8,192 pairs by dataset; 26.1M pairs      4,753 steps of 2,048 pairs (9.7M pairs)
                        total)
Learning rate           3 × 10−4 peak, cosine, 10% warm-up                        1 × 10−4 peak, cosine, 10% warm-up
Optimizer               AdamW, weight decay 0.01, gradient clip 1.0               same as stage 1
Data                    109 curated datasets (13-dataset web pool excluded)       same datasets; 75 carry cached teacher embeddings
Loss                    InfoNCE      with     false-negative   masking     (ex-   adds decoupled KL to teacher in-batch similarities
                        act     and   cosine     0.96/0.97    near-duplicates),   (λ=0.5, τt =0.02), with one learnable temperature per
                        learnable temperature (τ0 =0.05,          logit scale     task group (4 groups)
                        ≤ 50), equally weighted Matryoshka prefixes
                        (64, 128, 256, 512, 1,024, 1,536, 2,048)
Negatives               1 negative page/row in 8 document sets, mined nega-       same as stage 1
                        tives in 4 VQA sets, source-provided explicit negatives
                        elsewhere
Teachers                –                                                         9B teacher (24 datasets) and 8B teacher (51 datasets),
                                                                                  precomputed offline (released)
Visual tokens           ≤ 1,024 per image, ≤ 1,280 per document page              same as stage 1
                        (Sec. A)
Precision               float32 trainable weights, bfloat16 frozen weights        same as stage 1
Contamination           5,624 exact test copies excluded                          same as stage 1
Cost (32 v5p chips)     24.3 h (∼780 chip-hours)                                  14.9 h (∼475 chip-hours)

I.1. The final recipe
Teachers and negatives per dataset. Of the 75 stage-2 distilled datasets (Tab. S23), 24 use the 9B teacher: 14 En-
glish question-to-page sets (visdoc/visrag *, visdoc/colpali *, Docmatix-IR, doc/docvqa q2page, and
doc/colpali train), five recognition sets (GeoDE objects/countries, OSV-5M, uCO3D, and Country211 validation),
and five image sets (mmeb/Country211, mmeb/VisualNews t2i, ext/visualnews t2i, mmeb/N24News, and
mmeb/VisDial). The remaining 51 datasets (including both VisualNews image-to-text sets and the five vdr-multilingual
sets) use the 8B teacher. Across eight document sets in both stages, we append one explicit negative page per row where
available (disjoint from evaluation corpora): another page or figure from the same source document in ColPali PDF, ColPali
arXiv, and Docmatix-IR, and the first dataset-supplied hard negative in the five vdr-multilingual sets.

Adapter widening and negative masking. At stage 2 initialization, each stage-1 language-model LoRA pair (U ∈ Rd×r ,
V ∈ Rr×m ) is widened to r=256 by appending columns to U and zero-initialized rows to V while scaling α proportion-
ally, preserving exact step-0 equivalence. Explicit negatives are exempted from near-duplicate masking (Sec. 3), since hard
negatives such as source images in editing pairs are near-duplicates by construction.

Batching. Each step samples a single dataset. Document inputs are packed into per-dataset fixed-shape bins with cached
XLA compilations, and large-batch steps use two-pass GradCache (a gradient-free forward pass caching embedding-level
loss gradients, followed by micro-batched backward passes).
I.2. Sizes other than 2B
The 0.8B, 4B, and 9B models follow the 2B recipe with scale-specific adjustments (Tab. S20):
• 0.8B (1,024D, 32 chips): 7,862 stage-1 steps with replicated weights and rank-64 adapters across all 12 vision blocks;
• 4B (2,560D, 64 chips): 7,590 stage-1 steps with frozen parameters sharded across the TPU slice;
• 9B (4,096D, 64 chips): 9,298 stage-1 steps incorporating the web pool, sharded frozen parameters, and dense attention
  across its 27 vision blocks (whose 72D heads do not match our 64D-head Pallas kernel).
Stage 2 runs 4,753 steps of 2,048 pairs across all model sizes.


                                                                   31
I.3. Implementation and compute
System optimizations and Pallas attention kernel. Parallel host data loading, per-dataset fixed-shape binning, stashed-
activation GradCache, and custom kernels reduced a 4,096-pair 2B step on 32 TPU v5p chips from 42.5 s to 5.8 s (Tab. S19).
In particular, backpropagating through vision LoRA projections with materialized dense attention incurred a 6–7× per-
block overhead; we therefore implemented custom Pallas FlashAttention-2 backward kernels (separate dK/dV and dQ passes
storing row-wise log-sum-exp statistics in float32). On a single v5p chip (4 × 4,096-patch images), forward-plus-backward
latency drops from 15.7 ms to 6.7 ms, cutting a full 24-block adapted step from 77.7 s to 58.9 s (2.3–3.7× above frozen-
tower steps) with bitwise-identical forward losses and matching gradient precision (relative L2 error 0.074 vs. 0.072 against
float64).

Table S19. System throughput on a TPU v5p-64 slice (32 chips, 4,096-pair 2B step) and single-chip vision self-attention forward+backward
latency (4 × 4,096-patch images).

                          Configuration                                                               Latency
                          Initial multi-host implementation (4,096 pairs, 32 chips)                     42.5 s
                          + parallel host loader and per-dataset fixed-shape bins                       10.4 s
                          + stashed-activation GradCache, custom Pallas kernels, device prefetch         5.8 s
                          Vision self-attention fwd+bwd, materialized dense (per chip)                15.7 ms
                          Vision self-attention fwd+bwd, custom Pallas FlashAttention-2 (per chip)     6.7 ms



Compute. Table S20 reports total TPU v5p compute across model sizes alongside one-time offline teacher embedding
extraction (∼1,420 chip-hours). Benchmark evaluations ran on eight RTX A5000 GPUs (30–50 minutes per model) or two
RTX A6000 GPUs.
Table S20. Approximate compute in TPU v5p chip-hours for final model training (left) and one-time offline teacher embedding extraction
(right).

                                                                            Teacher   Rows embedded                      Chip-hours
                               Stage 1               Stage 2
                                                                            8B        11.5M training rows                       480
   Model     Chips    Hours      Chip-hours      Hours   Chip-hours
                                                                            9B        10.35M training rows                      190
   0.8B         32      13.3               430     7.5           240        8B        1.63M document rows                       295
   2B           32      24.3               780    14.9           475        8B        1.33M rows (8 neg.-page sets)             245
   4B           64      24.5             1,570      15           960        9B        1.63M rows of 19 document sets            210
   9B           64        41             2,640      29         1,880
                                                                            All teacher embeddings                            1,420



J. Training datasets
Table S21 lists datasets added after the first recipe’s stage 1, Tab. S23 details all 122 datasets in our training collection, and
Tab. S22 aggregates record counts and 2B stage-1 pair presentations by task family.

Upstream sources. The 122 datasets in Tab. S23 draw from official MMEB-V2 splits [38, 45, 59], same-source OOD
benchmarks [13, 30, 33, 50, 63, 70, 92, 111, 114, 131], DataComp-1B web and recaptioned pools [22, 57, 99], image-
editing corpora [2, 5, 6, 9, 16, 17, 24, 34, 46, 47, 67, 87, 89, 90, 109, 110, 112, 118, 119, 121, 124, 127], text-retrieval
benchmarks [4, 39, 44, 50, 54, 80, 97, 102, 113, 117], document and chart collections [21, 52, 55, 66, 73, 122], VQA
mixtures [3, 26, 40, 42, 43, 53, 61, 62], region-grounding datasets [20, 41, 49, 72, 120], classification corpora [19, 94, 128],
and recognition, news, and map sources [1, 8, 60, 64, 93].




                                                                       32
       Table S21. Datasets added after stage 1 of the first recipe for recognition, geolocation, news, and map tasks (‡ in Tab. S23).

                             Source (license)                            Target task                    Rows
                             VisualNews (no license stated)              VisualNews t2i / i2t      1.24M × 2
                             GeoDE (CC BY 4.0)                           ObjectNet, Country211     61.9K × 2
                             OpenStreetView-5M (CC BY-SA 4.0)            Country211                    48.5K
                             uCO3D frames (CC BY 4.0)                    ObjectNet                    141.9K
                             Country211 val. split                       Country211                    10.6K
                             MapQA S + V (CC BY-SA 4.0)                  ScienceQA (maps)              78.1K

Table S22. Record counts and 2B stage-1 pair presentations by task family (Fig. 3 and Tab. S23). Passes: presentations divided by records
(≤ 6 per dataset; editing weights scaled by 0.1×). Only 9B samples the web pool (7.0M stage-1 pairs).

                    Group                                       Datasets      Records     Pairs presented      Passes
                    MMEB splits and same-source sets                   30        1.3M                7.2M        5.38
                    Added sources (VQA, news, maps)                    15        3.9M                6.5M        1.64
                    Text retrieval                                     10        3.9M                2.7M        0.70
                    ImageNet-21k, Places365                             2       14.6M                2.6M        0.18
                    Documents, visual documents                        21        2.5M                4.0M        1.60
                    Grounding, knowledge retrieval                      6        1.7M                2.4M        1.37
                    Image editing                                      25       23.0M                755K        0.03
                    Web pool (DataComp-1B)                             13        1.47B                    0      0.00
                    All                                              122         1.52B              26.1M        0.02




                                                                    33
Table S23. All 122 datasets in our training collection: 109 curated sets used across all model sizes and 13 web-pool sets (enrich/,
gen/; sampled only in 9B stage 1 for 7.0M pairs). Records: processed records; Pairs: 2B stage-1 presentations including repeats (Fig. 3
and Tab. S22). † 17 document sets added in the final recipe (Sec. F); ‡ 8 sets added after the first recipe’s stage 1 (Tab. S21; recipe subsets
defined in Sec. D). mmeb/: official ID training split or constructed same-source OOD split. Sig.: modality signature (i: image, t: text).
Upstream license class (not legal advice; release mode in Sec. L): NC, non-commercial/research-only/no-redistribution; NS, unstated; GR,
model-generated text under upstream terms; TP, open annotations on third-party images; P, permissive or our own annotations.

Dataset                               Sig.    Records      Pairs   Lic.    Dataset                           Sig.     Records      Pairs   Lic.
cls/imagenet21k                       i→t     12.75M      1.91M    NC      grd/refexp matching               it→it     72.4K    379.8K     TP
cls/places365                         i→t      1.80M     693.8K    NC      kb/infoseek                       it→it    124.5K    167.2K     P
doc/colpali train                     t→i        7.6K     45.7K    NS      kb/infoseek text                  it→t     141.3K    167.2K     P
doc/docbank pages                     t→i     248.7K     583.5K    P       kb/oven text                      it→t     150.7K    167.2K     P
doc/docbank spans                     t→i     612.9K      1.02M    P       mmeb/A-OKVQA                      it→t      17.1K    102.3K     TP
doc/docvqa q2page                     t→i     110.6K     663.5K    NS      mmeb/CIRR                         it→i      25.9K    155.4K     NC
edit/anyedit                          it→i     2.12M      55.3K    P       mmeb/ChartQA                      it→t      28.1K    168.8K     TP
edit/aurora                           it→i    161.3K      15.7K    P       mmeb/Country211                   i→t       31.6K    189.9K     TP
edit/crispedit                        it→i     2.18M      56.1K    P       mmeb/DocVQA                       it→t      39.5K    236.8K     NS
edit/dressed                          it→i    264.4K      19.6K    NC      mmeb/EDIS                         t→it      57.3K    334.3K     NC
edit/gptimageedit hqedit              it→i     90.1K      11.4K    P       mmeb/FashionIQ                    it→i      15.8K     94.7K     TP
edit/gptimageedit omniedit            it→i    967.4K      37.4K    P       mmeb/GQA                          it→t      48.0K    287.9K     NS
edit/gptimageedit ultraedit           it→i    100.4K      12.0K    P       mmeb/HatefulMemes                 i→t         8.5K    51.0K     NC
edit/hqedit                           it→i    197.3K      16.9K    NC      mmeb/ImageNet-1K                  i→t      100.0K    600.0K     NC
edit/humanedit                        it→i       6.1K       3.0K   P       mmeb/InfographicsVQA              it→t      23.9K    143.7K     NC
edit/imgedit                          it→i    640.2K      30.4K    P       mmeb/MSCOCO grd                   it→i      27.8K    166.7K     TP
edit/ip2p                             it→i    314.4K      21.3K    NS      mmeb/MSCOCO i2t                   i→t      100.0K    514.1K     TP
edit/magicbrush                       it→i       9.2K       3.7K   P       mmeb/MSCOCO t2i                   t→i       50.0K    300.0K     TP
edit/nein                             it→i    686.1K      31.5K    P       mmeb/N24News                      it→t      48.5K    291.3K     NS
edit/nhredit                          it→i    266.2K      19.6K    P       mmeb/NIGHTS                       i→i       15.9K     95.6K     P
edit/nhredit2                         it→i    321.0K      21.5K    P       mmeb/OK-VQA                       it→t        9.0K    54.0K     NS
edit/omniedit                         it→i     1.20M      41.6K    P       mmeb/OVEN                         it→it    132.6K    334.3K     P
edit/pica                             it→i    312.4K      21.3K    P       mmeb/SUN397                       i→t       19.7K    118.0K     NC
edit/picobanana                       it→i    490.8K      26.6K    NC      mmeb/ScienceQA                    it→t        4.6K    27.7K     NC
edit/pipe                             it→i    886.9K      35.8K    P       mmeb/TextVQA                      it→t      31.3K    187.8K     P
edit/refedit                          it→i     18.4K        5.2K   NS      mmeb/VOC2007                      i→t         7.8K    47.1K     TP
edit/scaleedit                        it→i     4.46M      80.3K    NC      mmeb/VisDial                      t→i       99.2K    595.2K     TP
edit/seededit                         it→i     1.49M      46.4K    NC      mmeb/Visual7W                     it→t      69.8K    418.5K     NS
edit/ultraedit v2                     it→i     4.00M      76.0K    P       mmeb/Visual7W-Pointing            it→i      93.8K    379.8K     NS
edit/unicedit                         it→i     1.68M      49.3K    P       mmeb/VisualNews i2t               i→t       99.9K    514.1K     NS
edit/weave                            it→i    199.7K      17.0K    P       mmeb/VisualNews t2i               t→i       49.9K    299.6K     NS
enrich/cap dense                      i→t    202.60M           –   GR      mmeb/VizWiz                       it→t      20.5K    123.1K     P
enrich/cap web                        t→i    202.46M           –   TP      mmeb/WebQA                        t→it      17.2K    103.0K     TP
enrich/qa attribute                   it→t   236.72M           –   TP      mmeb/Wiki-SS-NQ                   t→i       40.4K    242.2K     P
enrich/qa count                       it→t    86.54M           –   TP      text/allnli                       t→t       55.3K    305.7K     P
enrich/qa misc                        it→t    31.68M           –   TP      text/fever                        t→t      186.6K     91.7K     P
enrich/qa object                      it→t   133.54M           –   TP      text/gooaq                        t→t       1.21M    183.4K     NC
enrich/qa ocr                         it→t   113.20M           –   TP      text/hotpotqa                     t→t      169.0K    275.1K     P
enrich/qa spatial                     it→t   170.82M           –   TP      text/msmarco passage              t→t      300.0K    458.5K     NC
enrich/qa state                       it→t    58.17M           –   TP      text/msmarco v21                  t→t      499.9K    458.5K     NC
enrich/ret                            t→i    200.34M           –   TP      text/nq                           t→t       99.2K    275.1K     P
ext/cauldron dvqa                     it→t    255.0K     315.8K    NC      text/paq                          t→t       1.20M    305.7K     P
ext/cauldron st vqa                   it→t     23.1K     138.5K    NS      text/quora dup                    t→t      100.0K    152.8K     NC
ext/cauldron vqav2                    it→t    253.5K     947.4K    TP      text/trivia qa                    t→t       77.1K    214.0K     P
ext/country211 valid‡                 i→t      10.6K      63.3K    TP      visdoc/colpali arxivqa hn†        t→i         7.9K    26.0K     NS
ext/docmatix                          it→t     47.2K     283.4K    P       visdoc/colpali docvqa†            t→i       39.3K     85.9K     NS
ext/geode country‡                    i→t      61.9K     346.9K    P       visdoc/colpali infovqa†           t→i       10.0K     32.9K     NS
ext/geode obj‡                        i→t      61.9K     346.9K    P       visdoc/colpali pdf hn†            t→i       45.7K    149.9K     NS
ext/llavanext vqa                     it→t    450.9K     631.6K    NC      visdoc/colpali tatdqa†            t→i       12.4K     40.7K     NS
ext/lov ai2d                          it→t       7.4K     44.6K    P       visdoc/docmatix ir hn†            t→i       1.00M    656.2K     P
ext/lov tqa                           it→t     29.8K     179.0K    NC      visdoc/vdr de hn†                 t→i       58.2K     63.7K     P
ext/mapqa‡                            it→t     78.1K     468.3K    P       visdoc/vdr en hn†                 t→i       53.5K     58.5K     P
ext/osv5m country‡                    i→t      48.5K     290.9K    P       visdoc/vdr es hn†                 t→i       58.7K     64.2K     P
ext/uco3d full‡                       i→t     141.9K     346.9K    P       visdoc/vdr fr hn†                 t→i       55.3K     60.4K     P
ext/visualnews i2t‡                   i→t      1.24M      1.03M    NS      visdoc/vdr it hn†                 t→i       54.9K     60.1K     P
ext/visualnews t2i‡                   t→i      1.24M      1.03M    NS      visdoc/visrag arxivqa†            t→i       22.5K     73.7K     NS
gen/cls attr                          it→t     9.38M           –   TP      visdoc/visrag chartqa†            t→i         4.2K    13.8K     NS
gen/ocr count spatial                 it→t     7.26M           –   TP      visdoc/visrag infovqa†            t→i       17.7K     57.9K     NS
gen/vqa                               it→t    13.49M           –   TP      visdoc/visrag mpdocvqa†           t→i       10.6K     34.6K     NS
grd/oi crop                           it→i     1.00M     759.6K    P       visdoc/visrag plotqa†             t→i       55.4K    181.9K     NS
grd/refexp crop                       it→i    261.0K     759.6K    TP      visdoc/visrag slidevqa†           t→i         8.2K    26.8K     NS




                                                                      34
K. Train–test overlap analysis
K.1. Image overlap scan and ScienceQA
Overlap scan and matcher calibration. We scan all training records against the 36 MMEB-V2 image test splits using
source identifiers, exact hashes, perceptual near-duplicate matching, and normalized text. On synthetic transformations,
perceptual matcher recall exceeds 0.995 on re-encoded or 0.5–2× resized copies, 0.98 on 2% crops, and 0.65 on 5% crops,
with 100% precision on 167 matches manually audited across 33,089 sampled images. Across the curated corpus, the strict
scan flags 47,190 records sharing an image or text with a test item (Tab. S24): we exclude all 5,624 exact test items (identical
or reversed query–target pairs, standalone test images, or long captions) and retain the 41,566 same-source records carrying
distinct annotations, whereas web pools, ImageNet-21k, Places365, and editing sets enforce strict exclusion.

ScienceQA. In ScienceQA [69], 305 test items appear verbatim in the public training split and are excluded from our runs
(Fig. S5), leaving 695 clean test items. WeMM-Embedding-2B scores 98.0% versus our 52.8% on the duplicated items,
compared with 72.4% versus 72.1% on the clean subset—accounting for 13.8 of the 14.0-point task gap (specifically, 143
duplicated items ask for a US state capital, where WeMM-Embedding-2B leads 100.0% to 42.0%, contributing 8.3 points;
adding public MapQA data in Tab. S21 adds +1.0 point). Note that public-split overlap does not establish what external
models trained on, nor does subset rescoring equate to retraining.

Sensitivity without copied items. Restricting ScienceQA evaluation to the 695 clean items (Tab. S1, SQA-dedup) narrows
the 36-task mean gap to WeMM-Embedding from 0.63 to 0.25 points at 2B and from 0.75 to 0.56 at 9B; other tasks with
excluded exact copies show much smaller gaps at 2B (EDIS +1.1, MSCOCO i2t +0.5, Wiki-SS-NQ −2.4, VisualNews i2t
−3.5, SUN397 +0.9). All primary tables report full-split scores.
                 (a) Exact test item: excluded                                      (b) Same image, different question: kept




Figure S5. ScienceQA [69] overlap examples flagged by perceptual matching: (a) test item 650 duplicated verbatim in training (“What is
the capital of South Carolina?”); (b) test item 104 sharing an image with a distinct training question. Of 2,598 flagged rows, 1,596 are
exact duplicates like (a) (Tab. S24).


Table S24. Training records matching MMEB-V2 image test items. Flagged: shares an image or text with a test item. Exact: reproduces a
complete test item and is excluded from training. a ChartQA 18, N24News 14, CIRR 6, VizWiz 5, DocVQA 3, Visual7W 3, MSCOCO 2,
WebQA 1, Country211 1. b Largest: RefCOCO 7,708, RefCOCO-Matching 4,834, GQA 3,150, OVEN 2,151, OK-VQA 1,758.

                                      Test task(s)                    Flagged      Exact (excluded)
                                      ScienceQA                            2,598             1,596
                                      EDIS                                 7,004             1,464
                                      MSCOCO i2t                             872               824
                                      Wiki-SS-NQ                             799               779
                                      VisualNews i2t                       1,679               724
                                      SUN397                                 185               184
                                      9 more tasksa                       10,026                53
                                      14 tasks with no exact itemb        24,027                 0
                                      All listed tasks                    47,190             5,624


K.2. Document overlap
Scope and matching. We scan all 26 document training sets (2.67M records, 4.06M page images) against the 24 MMEB-
V2 VisDoc tasks (12,590 queries) and 8 public ViDoRe V3 datasets (2,419 English queries), achieving 99% page recall


                                                                     35
on re-encoded, resized, or grayscale copies (96% at 2% crop). Records matching any evaluation corpus page or normalized
query (≥ 30 characters, supplemented by an unthresholded text check) are flagged; records pairing both a matching test query
and one of its relevant pages are exact.

VisDoc. Across earlier benchmark training splits, 9 records reproduce 8 VisDoc test items (Tab. S25): 6/816 VisRAG
ArxivQA queries and 1/1,646 TAT-DQA queries in the 7,609-row ColPali subset, plus two DocVQA records reproducing
query 4. All 17 document sets added in our final recipe were proactively filtered against VisDoc test pages and queries
during construction (0 matches). Another 2,863 flagged records share a corpus page or generic question template without
reproducing a test item (including 12 VisDoc pages paired with distinct questions); DocBank and Docmatix have zero page
overlap.

ViDoRe V3 and score sensitivity. No exact ViDoRe V3 test items occur in training, though 31 French
vdr-multilingual records share 25/19,252 public-report pages in energy (fr) and finance (fr) paired with different
questions, touching 7 test queries (5 in energy, 2 in finance). Rescoring frozen models without the 8 exact VisDoc items
shifts OpenEmbed-2B from 80.482 to 80.478 and baselines by at most 0.02; on ViDoRe V3 (Tab. S26), excluding either the
7 queries or the 25 shared pages shifts 8-dataset means by at most 0.04 while preserving the +8.2 stage-2 gain on finance (fr)
(Sec. C.1).

Table S25. Training records matching document evaluation tasks (unlisted tasks have zero matches). Flagged: page or normalized text
(≥ 30 chars) match. Exact: verified test query–page pairs (records) and unique reproduced test items (items).

                  Task                                   Queries      Flagged records   Exact records      Exact items
                  MMEB-V2 VisDoc
                  VisRAG-Ret-Test-ArxivQA                    816                  130              6                6
                  VisRAG-Ret-Test-ChartQA                     63                   14              0                0
                  VisRAG-Ret-Test-InfoVQA                    718                    6              0                0
                  VisRAG-Ret-Test-MP-DocVQA                  591                   99              0                0
                  arxivqa                                    500                    5              0                0
                  docvqa                                     451                2,556              2                1
                  infovqa                                    494                   20              0                0
                  syntheticDocQA healthcare industry         100                    1              0                0
                  tatdqa                                   1,646                   41              1                1
                  all 24 tasks                            12,590                2,872              9                8
                  ViDoRe V3
                  energy (fr)                                308                  27               0                0
                  finance (fr)                               320                   4               0                0
                  all 8 datasets                           2,419                  31               0                0



Table S26. ViDoRe V3 (graded nDCG@10) rescored without retraining after excluding either the 7 queries referencing a shared page
(queries out) or the 25 shared pages from the corpus (pages out).

                                                                         Full    Queries out   Pages out
                              OpenEmbed-2B                              56.85      56.87        56.84
                              stage 1                                   52.83      52.87        52.83
                              WeMM-2B                                   55.28      55.29        55.27
                              Qwen3-VL-2B                               55.96      55.98        55.96
                              final − stage 1, 8 datasets               +4.02      +4.00        +4.02
                              final − WeMM-2B, 8 datasets               +1.58      +1.58        +1.57
                              final − Qwen3-VL-2B, 8 datasets           +0.89      +0.89        +0.88
                              final − stage 1, French documents (3)     +5.24      +5.19        +5.23
                              final − stage 1, energy (fr)              +4.52      +4.32        +4.46
                              final − stage 1, finance (fr)             +8.18      +8.24        +8.19




                                                                   36
L. Release and licensing
We release model weights from 0.8B to 9B under CC BY-NC 4.0 alongside training and evaluation code and configurations
under Apache-2.0 (Tab. S27). For all 109 curated datasets, we release unified processed records with per-record provenance,
cached teacher embeddings (for all 75 distilled sets), sampling weights, license metadata, and contamination exclusion lists.
The open-weight base models and both teachers are already public under Apache-2.0; their upstream pre-training assets are
outside our scope.

Table S27. Post-training materials released across multimodal embedding models. ✓: released; ◦: partial (KD: judge scores only); adapt.:
fine-tuning examples only; ✗: not found on official pages (as of November 2026); –: not applicable (closed API). Data: processed training
records, annotations, and pairs sufficient to reconstruct training inputs (a list of dataset names alone does not qualify); Train: training
code and recipe; Eval: evaluation code; KD: cached teacher embeddings. Nemotron 3.5 Embed releases an adaptation pipeline [83] with
representative configurations, without the post-training records or exact configurations of its released checkpoints.

                    Model                                                 Data     Train    Eval     KD     Weights
                    VLM2Vec-V2                                             ✓        ✓         ✓       ✗         ✓
                    UniME-V2                                               ✓        ✓         ✓       ◦         ✓
                    Qwen3-VL-Embedding                                     ✗        ✗         ✓       ✗         ✓
                    WeMM-Embedding                                         ✗        ✗         ✓       ✗         ✓
                    Nemotron 3.5 Embed [82]                                ✗      adapt.      ✓       ✗         ✓
                    Gemini Embedding 2 [96]                                ✗         ✗        –       –         ✗
                    Amazon Nova Multimodal Embeddings [88]                 ✗         ✗        –       –         ✗
                    Voyage Multimodal 3.5 [108]                            ✗         ✗        –       –         ✗
                    Seed1.6-Embedding [7]                                  ✗         ✗        –       –         ✗
                    OpenEmbed (ours)                                       ✓        ✓         ✓       ✓         ✓



Source terms and data distribution. A release manifest documents upstream terms and distribution modes for every
dataset (Tab. S23): among the 109 curated sets, 48 are permissive or our own annotations, 14 provide open annotations over
third-party images, 21 carry non-commercial, research-only, or redistribution restrictions, and 26 state no license. Released
records preserve exact training pairs, hard negatives, and filtering decisions so users need not re-clean or re-pair data (for
MS MARCO, Quora, and Pico-Banana, loaders hydrate texts from official releases via source IDs). Images are distributed
directly where terms permit and otherwise fetched from pinned upstream sources by automated loaders with bounding-box
cropping and SHA-256 verification. Records derived from NC or NS sources carry research-use restrictions, and we honor
takedown requests.

Web pool and reproduction. For the 13 web-pool datasets used in 9B stage 1, we release image IDs, source URLs, alt-
texts, recaptions, and Gemma 4 synthetic captions and questions without redistributing web images. End-to-end training
is reproducible from the released records, image assets and loaders, cached teacher embeddings, and TPU configurations
(Sec. I), subject to upstream URL availability for the 9B web pool and minor source re-encoding differences.




                                                                    37

