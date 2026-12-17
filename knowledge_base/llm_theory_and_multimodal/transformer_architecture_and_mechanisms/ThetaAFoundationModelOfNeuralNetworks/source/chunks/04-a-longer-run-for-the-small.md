# **A longer run for the small

**A longer run for the small model.** To separate the effect of model size ( _𝑁_ ) from that of pretraining tokens
( _𝐷_ ), we also train Theta-200M on a 4× longer schedule (320k steps, about 670B tokens). This run uses
1 _._ 08 × 10 [21] FLOPs, about as much as Theta-1B (1 _._ 11 × 10 [21] ). Its final loss (0.236) is level with that of
Theta-1B, but it has seen the collection about four times, so its training loss no longer stands in for a held-out
loss. We compare it with the released models on downstream tasks in Section 6.3.

[3https://huggingface.co/collections/weightspacelabs/theta](https://huggingface.co/collections/weightspacelabs/theta)

9

1

0.7

0.5

0.3

0.2

0.15

|(a) Pretraining loss vs. steps|Col2|Theta-200M|
|---|---|---|
|||Theta-200M, 4× longer<br>Theta-1B<br>|
|||~~Theta-3B~~|
||||
||||
||||

|(b) Pretraining loss vs. comput|e|Col3|
|---|---|---|
||||
||||
||||
||||
||||

1k 10k 80k 320k
steps (log scale)

10 [19] 10 [20] 10 [21] 10 [22]

compute, FLOPs (log scale)

1

0.7

0.5

0.3

0.2

0.15

**Figure 8.** **Pretraining Theta-200M, 1B, and 3B.** Reconstruction loss (running median) against steps (left) and against
compute (right), on log scales; the final loss of each run is printed at its end. Dashed red: Theta-200M trained four times as
long (320k steps), with about the compute of Theta-1B.

**6** **Experiments**

Evaluation in weight space learning is still fragmented, with almost every paper using its own models, tasks,
and metrics (Ettling et al., 2026). We therefore evaluate Theta on standard, publicly available networks, such as
ImageNet classifiers (Deng et al., 2009), but also on unseen networks from the zoo of Schürholt et al. (2022b)
and our own vision and language model zoos that we release for reproducibility [4] . Unless stated otherwise, we
compare Theta-200M, Theta-1B, and Theta-3B at the end of pretraining (80k steps); all three are cVAEs and
are used without a text description, i.e., unconditionally. Detailed setups are in Section D.

**6.1** **Embedding models**

Theta’s encoder turns any network into latent embeddings, one per weight token. Their mean is a single
128-dimensional vector per model: a compact fingerprint that can be compared, searched, and clustered,
regardless of the architecture. We embed the models of the training collection and project the vectors to 2D
with t-SNE (van der Maaten and Hinton, 2008) (Figure 9). No labels are used for either the embedding or the
projection. Inspired by the Model Atlas (Horwitz et al., 2025b), this provides a latent space visualization of all
models used for training.

**Without labels, the latent space sorts the collection by what the models do.** We use every model as a
query and check whether its nearest other model (exact search with cosine distance on the pooled vectors, not
on the 2D t-SNE map) has the same label (Table 3). In Theta-3B’s latent space, the nearest neighbor shares the
query’s domain 94.3% of the time and its model family 90.9% of the time, against 89.5% and 86.0% for the
mean of the model’s raw weight tokens. Chance is about 40% for the domain and below 1% for the model
family, one of about 1,800. The raw tokens already score high because fine-tunes of the same base model sit
next to each other in any space; Theta’s latent space adds a few points on top without being trained for that,
while also compressing the model further, which suggests that the learned space is useful.

**6.2** **Reconstruction**

Can a model survive a round trip through Theta? We slice a trained neural network into _𝑛_ = 2 _,_ 048-token
windows, encode every window, decode it back with no text description, and evaluate the decoded network as it
is, on the test set of the original network. The latents are a 2× compression of the weights. For networks with
BatchNorm (Ioffe and Szegedy, 2015) we recompute the BatchNorm statistics on a few unlabeled batches of

[4https://huggingface.co/collections/weightspacelabs/eval-model-zoos](https://huggingface.co/collections/weightspacelabs/eval-model-zoos)

10

text 24,653
vision 19,308
audio 4,043

![](../images/source-p11-1.png)

multimodal 245
tabular 13
untyped 1,738

![](../images/source-p11-2.png)

whisper 1,903
vision enc.-dec. 1,594
qwen3 1,588
other / none 32,116

vit 3,947
llama 3,233
bert 2,843
qwen2 2,502

20M 100M 1B 3.1B

parameters per model (log scale)

![](../images/source-p11-3.png)

**Figure 9.** **The training models in Theta’s latent space.** One dot per model: the mean of its Theta-1B latents, projected to
2D with t-SNE (cosine distance). The same map is colored by domain, by model family (the seven most common ones),
and by the number of parameters (log scale); the legends give the number of models per group. The domain comes from
each model’s Hugging Face metadata (e.g., model’s architecture class), which is slightly different from the four curation
sub-collections of Section 4.

**Table 3.** **Nearest-neighbor agreement (%)** over the training collection: how often the nearest other model has the same
domain (six values) or model family (the Hugging Face config `model_type`, about 1,800 values) as the query. One vector
per model: the mean of its raw 256-weight tokens, or the mean of its 128-dimensional Theta latents.

Representation Dimensions Same domain Same model family

Chance        - ≈40 _<_ 1
Raw weight tokens (mean) 256 89.5 86.0
Theta-200M latents (mean) 128 93.7 90.8
Theta-1B latents (mean) 128 94.0 90.7
Theta-3B latents (mean) 128 **94.3** **90.9**

images. Without this step, small weight errors shift the activation statistics and accuracy collapses to chance,
even when the weights themselves are reconstructed closely.

**Networks.** We evaluate Theta on six vision networks with three architectures (He et al., 2016; Dosovitskiy
et al., 2021). Two come from the model zoos of Schürholt et al. (2022b) (ResNet-18 on CIFAR-10 and
CIFAR-100); one we trained and collected ourselves (ViT-S on CIFAR-10). These zoos are not part of Theta’s
training collection, so Theta has never seen these networks; we mark them “unseen”. The other three are public
ImageNet classifiers: a ResNet-18, a ResNet-50, and a ViT-S (torchvision and timm weights), which may well
be in the training collection. Theta should reconstruct seen and unseen networks about equally well: it trains in
the infinite-data regime and sees each model about once (Section 5), so it cannot memorize individual models.
We also evaluate a small GPT-2-style language model (6 layers, width 128, 7.75M parameters) that we trained on
LM1B (Chelba et al., 2014), following the language model setup of NiNo (Knyazev et al., 2025) but with Muon
(Jordan et al., 2024); it is released as our language model zoo, which is also not part of Theta’s training collection.

**A larger Theta reconstructs better.** From the encoder latents alone, the decoded networks reach 37.9% →
47.7% → 55.0% top-1 accuracy on average with Theta-200M, 1B, and 3B, against 77.7% for the originals
(Table 4). Accuracy rises with size on 5 of the 6 networks. The gain is largest on ImageNet ResNet-50: 16.2%
→ 35.8% → 60.4% top-1 (original 76.3%). ImageNet ViT-S is not recovered from the encoder latents by any
size, but refinement, discussed next, changes that.

11

**Table 4.** **Reconstruction and latent refinement.** Top-1 accuracy (%) of the network decoded from the encoder latents
(“enc.”) and after 10 refinement steps on the latents (“+10”); last row: next-token loss, where lower is better (a uniform
guess over the vocabulary scores 10.8). “Unseen” networks come from the model zoos of Schürholt et al. (2022b) and from
our own vision and language model zoos, and are not in Theta’s training collection. Single runs. Best result per row and
setting in bold.

Theta-200M Theta-1B Theta-3B

Network Dataset Original enc. +10 enc. +10 enc. +10

ResNet-18 CIFAR-10 (unseen) 86.3 79.0 80.6 82.0 82.7 **83.0** **84.4**
ResNet-18 CIFAR-100 (unseen) 69.6 59.1 63.2 58.2 **65.9** **60.3** 65.4
ViT-S CIFAR-10 (unseen) 85.1 39.2 60.9 64.1 74.7 **73.3** **81.8**
ResNet-18 ImageNet 69.7 34.0 42.6 45.8 54.1 **52.3** **62.4**
ResNet-50 ImageNet 76.3 16.2 19.9 35.8 52.7 **60.4** **67.4**
ViT-S ImageNet 79.4 0.1 0.1 0.3 0.6 **0.8** **30.6**

Average over the six networks 77.7 37.9 44.6 47.7 55.1 **55.0** **65.3**

GPT-2 (6 layers × 128) LM1B (unseen; ↓) 4.75 7.69 6.28 7.55 6.21 **6.49** **5.75**

**Reconstructing** **all** **50,000** **training** **models.** We also encode and decode every model of the training
collection and measure how close the decoded weights are to the originals ( _𝑅_ [2] per model). With Theta-3B, the
median model is reconstructed with _𝑅_ [2] = 0 _._ 87, and 80% of the models lie between 0.68 and 0.95. Vision
reconstructs best (0.91), followed by text and audio (0.86). The smaller models are somewhat worse (median
_𝑅_ [2] of 0.80 with Theta-1B and 0.70 with Theta-200M), and text gains the most from size. With Theta-3B, 682
models fall below zero, mostly time-series models (TimesFM) and Florence-2 models. We leave a functional
analysis of other domains to future studies.

**6.3** **Latent refinement**

The encoder’s latents are a starting point, not the final result. Theta’s decoder is differentiable, so we can
optimize the latents of a single network until the decoded weights match the original weights more closely.
Given the tokens **w** of a network and its encoder latents **z** 0 = enc( **w** ), we run Adam (Kingma and Ba, 2015) on
the latents through the _frozen_ decoder,

**z** _[★]_ = arg min

**z**

2
�� **w** - dec( **z** )��2 _[,]_ **z** initialized at **z** 0 _,_ (2)

with the squared weight error normalized per window. This _latent refinement_ uses only the original weights:
no data from the original model’s training, and Theta’s parameters stay frozen. The refined latents are still a
2× compression of the network. Ten optimization steps already give a large part of the gain, so 10 steps is our
default; Figure 10 also shows how far 50 and 200 steps go. As before, ResNets get their BatchNorm statistics
re-estimated on unlabeled images.

**Ten** **steps** **recover** **much** **of** **the** **accuracy,** **and** **a** **larger** **Theta** **model** **recovers** **more.** With Theta-3B,
ImageNet ResNet-50 goes from 60.4% to 67.4% top-1 after 10 steps (original 76.3%). Averaged over the six
networks, 10 steps reach 44.6% → 55.1% → 65.3% top-1 for Theta-200M, 1B, and 3B (originals 77.7%).
ImageNet ViT-S shows the biggest effect of size: it stays out of reach for Theta-200M (0.1%) and Theta-1B
(0.6%), while Theta-3B brings it to 30.6% in 10 steps. A larger Theta also needs fewer steps (Figure 10).

**Theta generalizes to other domains, too.** The same refinement works on the small GPT-2-style language
model from our own language model zoo, which Theta has also never seen (last row of Table 4). Ten refinement
steps bring its next-token loss from 6.5–7.7 with the encoder latents to 5.8–6.3, toward the original 4.75; a
uniform guess over the vocabulary scores 10.8. Here too the larger Theta is better, most clearly Theta-3B.

**Model size (** _𝑁_ **) or pretraining tokens (** _𝐷_ **)?** The dashed red curves in Figure 10 are the Theta-200M trained
four times as long (Section 5), which used about as much compute as Theta-1B. This longer run is better than
the 80k-step Theta-200M at every step count (52.3% against 44.6% after 10 steps), but stays below Theta-1B

12

**(b) Small GPT-2 on LM1B (lower is better)**

80

70

60

50

40

30

20

9

8

7

6

5

|(a) Six vision|n networks, ave|originals 77.7% erage top-1 (higher is bette|er)|
|---|---|---|---|
|||~~originals 77.7%~~||
|||||
|||||
|||||
|||||
||refnement ste<br>Theta-3B|ps:<br>0<br>10<br>50<br>200<br>**55.0 65.3 68.5 69.8**||
||Theta-1B<br>Theta-200M,<br>|<br>47.7 55.1 59.9 62.8<br> 4× longer 40.2 52.3 58.3 60.8<br>||
||~~Theta-200M~~|~~37.9 44.6 51.2 56.~~||
