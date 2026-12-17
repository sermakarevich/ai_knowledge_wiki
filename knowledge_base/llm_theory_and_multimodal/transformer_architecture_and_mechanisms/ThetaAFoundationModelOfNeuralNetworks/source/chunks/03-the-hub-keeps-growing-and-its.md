# **The Hub keeps growing, and its

**The Hub keeps growing, and its models keep getting bigger.**
The number of new models per year is leveling off: 1.10M in
2025, and about 1.13M projected for 2026 (Figure 13 in the
appendix). The weights they contain are growing significantly
faster. In tokens of 256 weights, uploads went from 0.4 trillion
(T) in 2023 to 3.3T in 2024, 7.5T in 2025, and about 20T
projected for 2026: more than doubling every year (Figure 5).
The median model with safetensors weights grew from 125M
parameters in 2022 to 1.5B in 2026, and half of these models
have at least 1B parameters. The Hub is also a rich family
tree: 29% of all models declare a parent model (11.5% finetunes, 10.4% adapters, 6.3% quantized copies, 0.5% merges),
a structure that makes it possible to chart the world’s models
as one connected atlas (Horwitz et al., 2025b).

![](../images/source-p6-1.png)

2022 2023 2024 2025 2026*
125M 184M 568M 878M 1.54B

**Figure** **5.** **Weight** **tokens** **uploaded** **to** **the** **Hug-**
**ging Face Hub per year** (256 weights each), for the
models whose safetensors weights declare a parameter count; below each year, the median model size.
∗2026 covers January to November 11; the dashed
outline projects it to the end of the year.

**Table 1.** **From 3.2 million uploads to 50,000 curated training models.** Models remaining after each step.

Step Criterion Models Share of previous step

On Hugging Face all model repositories 3,230,084 Safetensors weights parameter count in the file metadata 933,618 29%
Under 3B parameters up to the size of Qwen2.5-3B 599,897 64%
Curated training set top-scored, screened, four balanced sub-collections 50,000 8.3%

6

text-generation
image-classification

text-to-image
image-text-to-text
automatic-speech-recognition

text-classification
sentence-similarity
token-classification

fill-mask
feature-extraction
audio-classification

translation
object-detection
reinforcement-learning
image-feature-extraction

![](../images/source-p7-1.png)

text-to-speech
time-series-forecasting

text-to-audio
image-to-text
question-answering

0 2,000 4,000 6,000 8,000 10,000 12,000
models in the training collection

**Figure 6.** **What the training models do.** Models per pipeline task, top 20 of 58 tags, by sub-collection. Another 38 tasks,
from depth estimation to graph machine learning, are not shown, and 4,316 models in “other” have no pipeline tag (mostly
T5, Llama, and OLMo checkpoints whose tag is missing from the model card).

**Composition.** The curated collection totals about 170B weight tokens [2] and spans four sub-collections: text
(20,000 models), vision (15,000), vision-language (VLM; 5,000), and “other” (10,000), which covers speech,
audio, reinforcement learning policies, time series, and more. Every model appears generally once, and every
sub-collection is limited to models of up to about 3B parameters (a few larger models still make it into the
collection because of wrong metadata). The collection covers 55 of the 57 official Hugging Face pipeline tasks.
Text generation and image classification dominate, as they do on the Hub, but the long tail is broad (Figure 6).

**4.1** **Model sizes**

The models range from 3.6 thousand to tens of billions of parameters, with a median of 282M. Compared with
the Hub, our collection leaves out the 7B–70B LLM checkpoints, which are well represented on the Hub but
beyond the sizes we target for the first model, and covers the range up to a few billion parameters more evenly
(Figure 14a). Within the collection, vision is the most bimodally distributed domain (Figure 14b): its median
of 86M parameters sits at the bottom of an interquartile range that reaches 2.6B, because most image classifiers
are small, while the diffusion models (about a third of the vision set) sit in the billions. Figure 14 and the
statistics per sub-collection (Table 7) are in Section B.

**4.2** **Curation and scoring**

Not every uploaded model is equally valuable for learning, so we curate the collection. Each candidate model
gets a quality score that averages four equally weighted categories, built from eleven signals:

 - **Popularity:** all-time downloads, likes, and trending score.

 - **Originality:** how distinctive the model card is (template cards score lower) and whether it links to an arXiv
paper.

 - **Influence:** how many models derive from it, and whether it is a base model.

 - **Documentation:** reported evaluation results and core metadata (library, task, datasets, architecture).

We also leave out duplicate re-uploads, quantized checkpoints, models from libraries we cannot read yet,

2Token count = total weights / 256. Using the mean number of parameters per model in each sub-collection: (20k text × 701M +
15k vision × 1 _._ 21B + 5k VLM × 837M + 10k other × 640M)/256 ≈ 42 _._ 8T/256 ≈ 167B tokens.

7

1.0

0.9

0.8

0.7

0.6

0.5

0.4

0.3

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|Col32|Col33|Col34|Col35|Col36|Col37|Col38|Col39|Col40|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||<br>|5<br>|h<br>|7<br>|t<br>|<br>|e<br>|c<br>|n<br>|il<br>|<br>|||||||||||||||||||||||||||
|||||e|di|an|s|o|re|p|r|si|e|bi|n|||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||
|||||||||||||||||||||||||||||||||||||||||

10K 100K 1M 10M 100M 1B 10B
parameters per model (log scale)

1,000

100

10

1

**Figure 7.** **The quality score barely depends on model size.** Overall quality score against the number of parameters for all
50,000 models. Shade: number of models per cell; line: median score per size bin; band: 25th–75th percentile.

and checkpoints above 200 GB. Among the selected models, the quality score barely depends on model size
(Figure 7).

**Why not mostly small models?** The networks we currently evaluate on are small: CNNs with about 15k
weights, and ResNets and ViT-S with 11–26M. More training models of that size would bring the collection
closer to this target distribution. On the Hub, though, most models and most of the activity are at larger sizes
(Figure 14a), where the community builds and shares its strongest models. To reach 50,000 high-quality
models across all domains, we therefore also include larger ones, up to about 3B parameters. More models
also mean more diversity: more architectures, tasks, and domains for Theta to learn from.

**4.3** **Safety and license screening**

A model pretrained on public weights may inherit the properties of those weights, so in addition to the quality
score we screen the collection on two further axes.

**Safety.** We use an LLM, Qwen3-235B-A22B-Instruct-2507 (Yang et al., 2025), to read the model card
(README) of each candidate and to flag repositories whose stated purpose or content is unsafe, and we
remove the flagged repositories from the pool. The screen is based on what a repository declares about itself,
so it complements, rather than replaces, the provenance signals of the quality score.

**Licenses.** We keep only repositories with commercially friendly licenses and exclude those under noncommercial or otherwise restrictive terms, for example all Creative Commons NonCommercial (CC BY-NC)
variants. Permissive licenses dominate the resulting collection: Apache-2.0 (35.8% of the 50,000 models)
and MIT (13.0%) are the two most common license tags. Restricting the collection in this way costs some
coverage, but it aligns the released Theta models with the intentions of the model providers.

**4.4** **Effect of curation**

Curation also saves storage. The 50,000 curated models make up about 170B tokens of 256 weights, roughly
90 TB in float16 or 175 TB in float32, the two formats most checkpoints are stored in. All ∼600k models under
3B parameters with safetensors weights add up to about 1.3T tokens, 0.7–1.4 PB: roughly 8× more to store
and stream. In our preliminary benchmarks, pretraining on the curated collection gave better or comparable
performance to pretraining on our uncurated collection.

8

**Table 2.** **Architecture, optimization, and cost of the three released models.** Compute is estimated analytically and
throughput is a lower bound (Section C.1). For reference, GPT-2 with 1.5B parameters (Radford et al., 2019) is estimated
to have used 1 _._ 9 × 10 [21] FLOPs for training, assuming about 210B training tokens (Epoch AI, 2026).

Theta-200M Theta-1B Theta-3B

Parameters ( _𝑁_ ) 0.20B 0.91B 3.17B
Hidden size 1,024 1,536 3,072
Layers (encoder + decoder) 8 + 8 16 + 16 14 + 14
Attention heads (dimension 128) 8 12 24
Token size / latent size per token 256 / 128 256 / 128 256 / 128
Window × global batch 2,048 × 1,024 2,048 × 1,024 2,048 × 1,024

Muon learning rate (matrix parameters) 2 × 10 [−][3] 2 × 10 [−][3] 2 × 10 [−][3]

AdamW learning rate (other parameters) 3 × 10 [−][4] 2 × 10 [−][4] 1 × 10 [−][4]

KL weight _𝛽_ 2 × 10 [−][4] 3 × 10 [−][4] 6 × 10 [−][4]

Precision bf16 bf16 fp8

Pretraining tokens ( _𝐷_ ) 170B 170B 170B
Tokens per parameter ( _𝐷_ / _𝑁_ ) 839 184 53
Wall-clock time (8× H100) 31 h 107 h 227 h
GPU-hours 248 856 1,819
Compute (FLOPs) 2 _._ 7 × 10 [20] 1 _._ 1 × 10 [21] 3 _._ 5 × 10 [21]

Throughput per GPU (TFLOP/s) 303 362 542
Final loss 0.328 0.236 0.165

**5** **Scaling and Pretraining**

Along with Theta-3B, we release two smaller models, Theta-200M and Theta-1B [3], each pretrained on the full
collection (Table 2). Section 6 compares all three backbones.

**Pretraining details.** Every run consists of 80,000 steps of 1,024 windows × 2,048 tokens, which is 168B
tokens: about one pass over the full collection (≈170B tokens).

 - **Optimizer:** Muon (Jordan et al., 2024) (learning rate 2×10 [−][3] ) for weight matrices and AdamW (Loshchilov
and Hutter, 2019) for everything else, with weight decay 0.1, cosine decay, and 2,000 warm-up steps.

 - **Batch:** a global batch of 1,024 windows (2.1M tokens), with a window of 2,048 tokens.

 - **Objective:** Equation (1) with _𝛽_ = 2 × 10 [−][4] / 3 × 10 [−][4] / 6 × 10 [−][4] for Theta-200M / 1B / 3B, ramped linearly
over the first 20k steps.

 - **Hardware:** each run uses a single node of 8× H100 (80 GB); the 3B backbone trains in fp8.

**Why we plot the training loss.** Theta trains in the _infinite-data regime_ : 170B tokens is about one pass over
the collection, so almost every window is new when the model sees it. Its training loss therefore behaves like a
held-out loss. It is also logged every 50 steps and is much less noisy than our periodic validation runs. At
the end, the loss decreases with model size, from 0.328 for Theta-200M to 0.236 for Theta-1B and 0.165 for
Theta-3B (Figure 8).
