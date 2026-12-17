> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Dataset: Hub Growth and Curation

**In one sentence:** Although the number of new Hugging Face models per year is leveling off, the weights uploaded are more than doubling yearly, so Theta's training collection is curated from 3,230,084 Hub repositories down to 50,000 top-scored, screened models totaling about 170B weight tokens.

## Key points

- New models per year level off at 1.10M in 2025 and about 1.13M projected for 2026, while uploaded weight tokens (in tokens of 256 weights) rise from 0.4T in 2023 to 3.3T in 2024, 7.5T in 2025, and about 20T projected for 2026.
- The median model with safetensors weights grew from 125M parameters in 2022 to 1.5B in 2026 (1.54B in Figure 5), and half of these models have at least 1B parameters.
- 29% of all Hub models declare a parent model — 11.5% finetunes, 10.4% adapters, 6.3% quantized copies, and 0.5% merges — forming a family tree that makes it possible to chart the world's models as one connected atlas (Horwitz et al., 2025b).
- The filtering funnel goes from 3,230,084 repositories to 933,618 with a safetensors parameter count (29%), to 599,897 under 3B parameters (64% of the previous step), to a curated training set of 50,000 models (8.3%).
- The curated collection totals about 170B weight tokens across four sub-collections — text (20,000 models), vision (15,000), vision-language/VLM (5,000), and "other" (10,000) — limited to models up to about 3B parameters, with every model appearing generally once.
- Each candidate receives a quality score averaging four equally weighted categories built from eleven signals (popularity, originality, influence, documentation), and "the quality score barely depends on model size" (Figure 7).
- Beyond quality scoring, candidates are safety-screened by Qwen3-235B-A22B-Instruct-2507 reading each model card, and only commercially friendly licenses are kept: Apache-2.0 accounts for 35.8% of the 50,000 models and MIT for 13.0%.
- Curation cuts storage roughly 8× versus all ~600k under-3B safetensors models, and in preliminary benchmarks pretraining on the curated collection gave better or comparable performance to pretraining on the uncurated collection.

---

## The Hub keeps growing, and its models keep getting bigger

> "The Hub keeps growing, and its models keep getting bigger."

The number of new models per year is leveling off: 1.10M in 2025, and about 1.13M projected for 2026 (Figure 13 in the appendix). The weights they contain are growing significantly faster. In tokens of 256 weights, uploads went from 0.4 trillion (T) in 2023 to 3.3T in 2024, 7.5T in 2025, and about 20T projected for 2026: more than doubling every year (Figure 5).

The median model with safetensors weights grew from 125M parameters in 2022 to 1.5B in 2026, and half of these models have at least 1B parameters. The Hub is also a rich family tree: 29% of all models declare a parent model (11.5% finetunes, 10.4% adapters, 6.3% quantized copies, 0.5% merges), a structure that makes it possible to chart the world's models as one connected atlas (Horwitz et al., 2025b).

![Figure 5: Weight tokens uploaded to the Hugging Face Hub per year, with median model size below each year](images/source-p6-1.png)

**Figure 5.** Weight tokens uploaded to the Hugging Face Hub per year (256 weights each), for the models whose safetensors weights declare a parameter count; below each year, the median model size. ∗2026 covers January to November 11; the dashed outline projects it to the end of the year.

Median model sizes shown below each year in Figure 5: 125M (2022), 184M (2023), 568M (2024), 878M (2025), 1.54B (2026*).

**Table 1.** From 3.2 million uploads to 50,000 curated training models. Models remaining after each step.

| Step | Criterion | Models | Share of previous step |
|---|---|---:|---:|
| On Hugging Face | all model repositories | 3,230,084 | — |
| Safetensors weights | parameter count in the file metadata | 933,618 | 29% |
| Under 3B parameters | up to the size of Qwen2.5-3B | 599,897 | 64% |
| Curated training set | top-scored, screened, four balanced sub-collections | 50,000 | 8.3% |

### Composition

The curated collection totals about 170B weight tokens and spans four sub-collections: text (20,000 models), vision (15,000), vision-language (VLM; 5,000), and "other" (10,000), which covers speech, audio, reinforcement learning policies, time series, and more. Every model appears generally once, and every sub-collection is limited to models of up to about 3B parameters (a few larger models still make it into the collection because of wrong metadata). The collection covers 55 of the 57 official Hugging Face pipeline tasks. Text generation and image classification dominate, as they do on the Hub, but the long tail is broad (Figure 6).

![Figure 6: Models per pipeline task in the training collection, top 20 of 58 tags by sub-collection](images/source-p7-1.png)

**Figure 6.** What the training models do. Models per pipeline task, top 20 of 58 tags, by sub-collection. Another 38 tasks, from depth estimation to graph machine learning, are not shown, and 4,316 models in "other" have no pipeline tag (mostly T5, Llama, and OLMo checkpoints whose tag is missing from the model card).

## 4.1 Model sizes

The models range from 3.6 thousand to tens of billions of parameters, with a median of 282M. Compared with the Hub, our collection leaves out the 7B–70B LLM checkpoints, which are well represented on the Hub but beyond the sizes we target for the first model, and covers the range up to a few billion parameters more evenly (Figure 14a). Within the collection, vision is the most bimodally distributed domain (Figure 14b): its median of 86M parameters sits at the bottom of an interquartile range that reaches 2.6B, because most image classifiers are small, while the diffusion models (about a third of the vision set) sit in the billions. Figure 14 and the statistics per sub-collection (Table 7) are in Section B.

## 4.2 Curation and scoring

Not every uploaded model is equally valuable for learning, so we curate the collection. Each candidate model gets a quality score that averages four equally weighted categories, built from eleven signals:

- **Popularity:** all-time downloads, likes, and trending score.
- **Originality:** how distinctive the model card is (template cards score lower) and whether it links to an arXiv paper.
- **Influence:** how many models derive from it, and whether it is a base model.
- **Documentation:** reported evaluation results and core metadata (library, task, datasets, architecture).

We also leave out duplicate re-uploads, quantized checkpoints, models from libraries we cannot read yet, and checkpoints above 200 GB. Among the selected models, the quality score barely depends on model size (Figure 7).

**Why not mostly small models?** The networks we currently evaluate on are small: CNNs with about 15k weights, and ResNets and ViT-S with 11–26M. More training models of that size would bring the collection closer to this target distribution. On the Hub, though, most models and most of the activity are at larger sizes (Figure 14a), where the community builds and shares its strongest models. To reach 50,000 high-quality models across all domains, we therefore also include larger ones, up to about 3B parameters. More models also mean more diversity: more architectures, tasks, and domains for Theta to learn from.

## 4.3 Safety and license screening

A model pretrained on public weights may inherit the properties of those weights, so in addition to the quality score we screen the collection on two further axes.

**Safety.** We use an LLM, Qwen3-235B-A22B-Instruct-2507 (Yang et al., 2025), to read the model card (README) of each candidate and to flag repositories whose stated purpose or content is unsafe, and we remove the flagged repositories from the pool. The screen is based on what a repository declares about itself, so it complements, rather than replaces, the provenance signals of the quality score.

**Licenses.** We keep only repositories with commercially friendly licenses and exclude those under noncommercial or otherwise restrictive terms, for example all Creative Commons NonCommercial (CC BY-NC) variants. Permissive licenses dominate the resulting collection: Apache-2.0 (35.8% of the 50,000 models) and MIT (13.0%) are the two most common license tags. Restricting the collection in this way costs some coverage, but it aligns the released Theta models with the intentions of the model providers.

## 4.4 Effect of curation

Curation also saves storage. The 50,000 curated models make up about 170B tokens of 256 weights, roughly 90 TB in float16 or 175 TB in float32, the two formats most checkpoints are stored in. All ∼600k models under 3B parameters with safetensors weights add up to about 1.3T tokens, 0.7–1.4 PB: roughly 8× more to store and stream. In our preliminary benchmarks, pretraining on the curated collection gave better or comparable performance to pretraining on our uncurated collection.

## 5 Scaling and Pretraining

Along with Theta-3B, we release two smaller models, Theta-200M and Theta-1B, each pretrained on the full collection (Table 2). Section 6 compares all three backbones.

**Table 2.** Architecture, optimization, and cost of the three released models. Compute is estimated analytically and throughput is a lower bound (Section C.1). For reference, GPT-2 with 1.5B parameters (Radford et al., 2019) is estimated to have used 1.9 × 10²¹ FLOPs for training, assuming about 210B training tokens (Epoch AI, 2026).

| | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|
| Parameters (*N*) | 0.20B | 0.91B | 3.17B |
| Hidden size | 1,024 | 1,536 | 3,072 |
| Layers (encoder + decoder) | 8 + 8 | 16 + 16 | 14 + 14 |
| Attention heads (dimension 128) | 8 | 12 | 24 |
| Token size / latent size per token | 256 / 128 | 256 / 128 | 256 / 128 |
| Window × global batch | 2,048 × 1,024 | 2,048 × 1,024 | 2,048 × 1,024 |
| Muon learning rate (matrix parameters) | 2 × 10⁻³ | 2 × 10⁻³ | 2 × 10⁻³ |
| AdamW learning rate (other parameters) | 3 × 10⁻⁴ | 2 × 10⁻⁴ | 1 × 10⁻⁴ |
| KL weight *β* | 2 × 10⁻⁴ | 3 × 10⁻⁴ | 6 × 10⁻⁴ |
| Precision | bf16 | bf16 | fp8 |
| Pretraining tokens (*D*) | 170B | 170B | 170B |
| Tokens per parameter (*D* / *N*) | 839 | 184 | 53 |
| Wall-clock time (8× H100) | 31 h | 107 h | 227 h |
| GPU-hours | 248 | 856 | 1,819 |
| Compute (FLOPs) | 2.7 × 10²⁰ | 1.1 × 10²¹ | 3.5 × 10²¹ |
| Throughput per GPU (TFLOP/s) | 303 | 362 | 542 |
| Final loss | 0.328 | 0.236 | 0.165 |

**Pretraining details.** Every run consists of 80,000 steps of 1,024 windows × 2,048 tokens, which is 168B tokens: about one pass over the full collection (≈170B tokens).

- **Optimizer:** Muon (Jordan et al., 2024) (learning rate 2 × 10⁻³) for weight matrices and AdamW (Loshchilov and Hutter, 2019) for everything else, with weight decay 0.1, cosine decay, and 2,000 warm-up steps.
- **Batch:** a global batch of 1,024 windows (2.1M tokens), with a window of 2,048 tokens.
- **Objective:** Equation (1) with *β* = 2 × 10⁻⁴ / 3 × 10⁻⁴ / 6 × 10⁻⁴ for Theta-200M / 1B / 3B, ramped linearly over the first 20k steps.
- **Hardware:** each run uses a single node of 8× H100 (80 GB); the 3B backbone trains in fp8.

**Why we plot the training loss.** Theta trains in the *infinite-data regime*: 170B tokens is about one pass over the collection, so almost every window is new when the model sees it. Its training loss therefore behaves like a held-out loss. It is also logged every 50 steps and is much less noisy than our periodic validation runs. At the end, the loss decreases with model size, from 0.328 for Theta-200M to 0.236 for Theta-1B and 0.165 for Theta-3B (Figure 8).

**Covers:** Hub-growth opening (Figure 5, Table 1, Figure 6 and Composition), Section 4.1 Model sizes, Section 4.2 Curation and scoring, Section 4.3 Safety and license screening, Section 4.4 Effect of curation, and the start of Section 5 Scaling and Pretraining (Table 2 and pretraining details).
