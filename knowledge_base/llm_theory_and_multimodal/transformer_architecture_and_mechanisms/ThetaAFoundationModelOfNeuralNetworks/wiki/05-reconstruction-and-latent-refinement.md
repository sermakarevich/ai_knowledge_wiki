> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Refinement steps, latent optimization, and latent smoothness

**In one sentence:** At equal compute a larger Theta beats a longer-trained smaller Theta, and training a network by Adam in frozen Theta's latent space — especially Theta-200M with a shell constraint — reaches test-accuracy targets in far fewer steps than Adam, NiNo, or LLM-written weights, because the pretrained decoder and the KL-smoothed latent space, not the reparametrization alone, carry the gain.

## Key points

- More refinement steps move Theta closer to the original network: on the unseen small GPT-2 at 10 steps the longer-trained (320k-step) Theta-200M has loss 6.58 against 6.28 for the 80k-step Theta-200M, and at about the same compute the text reports "(55.1%)" for the longer run — so "At equal compute, the budget is better spent on a larger Theta than on more tokens."
- All runs are far past the language-model compute-optimal ratio: tokens per parameter *D*/*N* is 53 for Theta-3B, 184 for Theta-1B, 839 for Theta-200M, and 3,355 for the longer run, against roughly 20 found compute-optimal by Hoffmann et al. (2022), which further suggests scaling Theta in model size rather than token count.
- Latent optimization trains by running Adam on Theta's latents instead of on weights, with Theta frozen and never trained to optimize models: from a random initialization **w**0 with latents **z**0 = enc(**w**0), weights are parametrized as **w**(**z**) = **w**0 + dec(**z**) − dec(**z**0), so training starts exactly at the usual initialization.
- Plain latent optimization drifts off the prior shell (token norm roughly doubles within 5,000 steps on the CNN below, against an expected norm of √128 ≈ 11.3); the shell constraint holds every latent token at the prior norm for the first 1,500 steps, then frees the latents and only rescales the decoder's input to that norm.
- On the small CIFAR-10 CNN, Theta-200M with the shell constraint reaches the 66% target in a median 2,822 steps — 2.81× fewer than Adam at the published rate (7,934), 2.1× fewer than tuned Adam (5,804 at learning rate 0.006), and ahead of NiNo (3,542 on tuned Adam) on 9 of 10 seeds by a median of 932 steps per seed.
- Across the three tasks plain Theta-3B is the best latent variant by geometric mean speedup (1.46×), and the shell constraint improves all three models (geometric means 1.58×, 1.32×, and 1.51× for Theta-200M, Theta-1B, and Theta-3B) against 1.37× for NiNo; the largest Theta is fastest on the tiny ViT and the Higgs MLP, but gains do not yet grow uniformly with Theta's size.
- Replacing Theta's decoder with a fixed random 128 × 256 linear map removes the gain (5,656 steps on the CNN, 3,230 on the ViT, 2,070 on Higgs — level with or slower than tuned Adam), so "The speedup therefore comes from what the decoder has learned about neural network weights, not from the reparametrization alone."
- The KL term widens the region around a network's embedding that still decodes to a working network and helps latent optimization too: Theta-3B recovers a noised ResNet-18 earlier at every noise level (e.g. 46.8% vs 29.2% at *a* = 0.2) and reaches the CNN target in 3,766 steps against 4,456 without the KL term (2.1× vs 1.8× fewer steps than Adam).

---
## More refinement steps and the size-versus-tokens trade-off (Figure 10, end of the preceding section)

> **Figure 10.** **More refinement steps, closer to the original.** Left: top-1 accuracy averaged over the six vision networks of Table 4 against the number of refinement steps (0 = encoder latents; square-root scale). Right: next-token loss of the small GPT-2 (unseen), where lower is better. Dashed red curves: Theta-200M trained four times as long (320k steps), with about the compute of Theta-1B. Dashed horizontal lines: the original networks.

The extracted figure table gives the small-GPT-2 next-token losses (lower is better), with Theta-200M trained four times as long (320k steps) at about the compute of Theta-1B:

| Model | 0 steps | 10 steps | 50 steps | 200 steps |
|---|---|---|---|---|
| Theta-3B | 6.49 | 5.75 | 5.25 | 5.19 |
| Theta-1B | 7.55 | 6.21 | 5.65 | 5.60 |
| Theta-200M | 7.69 | 6.28 | 5.94 | 5.68 |
| Theta-200M, 4× longer | 8.52 | 6.58 | 6.11 | 5.73 |

The original GPT-2's loss is 4.75 (the dashed horizontal line). On the vision side the text fragment reports "(55.1%) at about the same compute" for the longer run, and on GPT-2 the longer run "is slightly worse than the 80k-step Theta-200M (loss 6.58 against 6.28 after 10 steps)".

> "At equal compute, the budget is better spent on a larger Theta than on more tokens, in line with the scaling laws of language models (Kaplan et al., 2020; Hoffmann et al., 2022)."

All runs see many more tokens per parameter (*D*/*N* of 53 for Theta-3B, 184 for Theta-1B, 839 for Theta-200M, and 3,355 for the longer run) than the roughly 20 that Hoffmann et al. (2022) found compute-optimal for language models. "This further suggests that Theta should be scaled up more in model size than in token count."

## 6.4 Latent optimization

Refinement optimizes latents to match known weights; latent optimization instead optimizes them for a task — train a network by running Adam on Theta's latents of that network instead of on its weights, with the task's own loss ℓ. Starting from a standard random initialization **w**0 with latents **z**0 = enc(**w**0), the weights are parametrized as

**w**(**z**) = **w**0 + dec(**z**) − dec(**z**0),  min_**z** ℓ(**w**(**z**))  (3)

so training starts exactly at the usual initialization **w**0. Theta stays frozen, and it was never trained to optimize models.

### Shell constraint

Theta's prior is a unit Gaussian in 128 dimensions, so the expected norm of a latent token is √128 ≈ 11.3, and the encoded tokens of both randomly initialized and trained networks lie close to this shell. Plain latent optimization drifts away from it: on the CNN below, the token norm roughly doubles within 5,000 steps. Inspired by WeightCLIP (Asefaw et al., 2026), which constrains refined latents to a hyperspherical shell, the authors add a *shell constraint*: every latent token is held at the prior norm for the first 1,500 steps, after which the latents are free and only the decoder's input is rescaled to that norm. Results are reported both without it ("plain") and with it.

### Tasks and baselines

Three small tasks (details in Section D.3): the CIFAR-10 CNN of NiNo (Knyazev et al., 2025) (C10-16; 14,666 weights; target 66% test accuracy), a tiny ViT on CIFAR-10 (108,554 weights), and a small MLP on the Higgs tabular task (Baldi et al., 2014) (6,146 weights). The metric is the first training step at which the test accuracy reaches the target, as a median over 10 random initializations; the speedup is the ratio of the reference Adam's steps to the method's steps. Baselines: (i) *Adam on the weights*, at the learning rate published for the task where one exists (0.003 on the CNN, NiNo's setup) and at a rate and schedule tuned on separate seeds; (ii) *NiNo* (Knyazev et al., 2025), a learned model that periodically nowcasts the weights from their recent trajectory, run from its published checkpoint with its own code on top of tuned Adam; (iii) a *random decoder*, where Theta's decoder is replaced by one fixed random 128 × 256 matrix **R** shared by every token, **w** = **w**0 + **zR**, with everything else as for plain latent optimization.

### Results

**Theta trains the CNN in fewer steps than Adam and NiNo.** Plain latent optimization with Theta-200M reaches 66% test accuracy in 3,534 steps, 2.2× fewer than Adam at the published rate (7,934), and the shell constraint brings it to 2,822 steps, **2.8× fewer** (Figure 11 and Table 5). Theta-3B is close behind (2.1× plain, 2.2× with the shell). The gain is not an artifact of an untuned baseline: Adam at its tuned rate of 0.006 still needs 5,804 steps, so Theta-200M with the shell constraint is 2.1× faster than tuned Adam, and a cosine decay does not help Adam on this task (Section D.3). NiNo reaches the target in 3,542 steps on top of tuned Adam (3,854 at the published rate). Plain latent optimization with Theta-200M is thus level with NiNo (3,534 steps), and with the shell constraint it is faster than NiNo on 9 of the 10 seeds (by a median of 932 steps per seed).

> **Figure 11.** **Training in Theta's latent space, compared with Adam on the weights and with weights written by an LLM.** The same small CNN on CIFAR-10, from the same random initialization (one seed). Left: test accuracy during training for Adam on the weights, for Adam on Theta's latents decoded by the frozen Theta-200M (with the shell constraint), and for weight space programming (Takehi et al., 2026a), where an LLM agent writes every weight itself (six recorded versions, drawn one per 2,000 steps). Right: the 16 filters of the first convolutional layer at the end of the run (3 × 3 pixels, RGB; mid-gray is zero), with the test accuracy at that point (best so far for the two trained networks; the LLM's last version scores 29.1%, its best one 31.8%). Over 10 seeds, the latent run reaches 66% test accuracy in 2.8× fewer steps than Adam (median 2,822 against 7,934).

![Figure 11 panels](images/source-p14-1.png)
![Figure 11 panels](images/source-p14-2.png)
![Figure 11 panels](images/source-p14-3.png)

**Table 5.** **Latent optimization:** **steps to reach the target test accuracy** (median of 10 seeds; lower is better) and, in parentheses, the speedup over the reference Adam of each task, marked with [★]: Adam at the published rate on the CNN (NiNo's setup) and tuned Adam on the other two tasks. The last column is the geometric mean of the three speedups. NiNo runs outside its published scope on the ViT (Section D.3). We compare steps, not time (Section 7). Best result per column in bold.

| Method | CIFAR-10 CNN | Tiny ViT | Higgs MLP | Geo. mean |
|---|---|---|---|---|
| **Optimization in weight space** | | | | |
| Adam, published rate (0.003) | 7,934 [★] (1.00×) | — | — | — |
| Adam, tuned | 5,804 (1.37×) | 3,060 [★] (1.00×) | 1,730 [★] (1.00×) | 1.11× |
| NiNo (Knyazev et al., 2025) on tuned Adam | 3,542 (2.24×) | 3,200 (0.96×) | 1,450 (1.19×) | 1.37× |
| **Latent optimization, plain** | | | | |
| Random decoder | 5,656 (1.40×) | 3,230 (0.95×) | 2,070 (0.84×) | 1.04× |
| Theta-200M | 3,534 (2.25×) | 2,860 (1.07×) | 1,780 (0.97×) | 1.33× |
| Theta-1B | 5,037 (1.58×) | 3,150 (0.97×) | 1,430 (1.21×) | 1.23× |
| Theta-3B | 3,766 (2.11×) | **2,540** (**1.20×**) | 1,400 (1.24×) | 1.46× |
| **Latent optimization with the shell constraint** | | | | |
| Theta-200M | **2,822** (**2.81×**) | 2,650 (1.15×) | 1,420 (1.22×) | **1.58×** |
| Theta-1B | 4,614 (1.72×) | 2,970 (1.03×) | 1,320 (1.31×) | 1.32× |
| Theta-3B | 3,534 (2.25×) | 2,690 (1.14×) | **1,280** (**1.35×**) | 1.51× |

**The largest Theta is the fastest on the other two tasks.** The gains do not yet grow uniformly with Theta's size, but on the tiny ViT and on the Higgs MLP, plain latent optimization with Theta-3B needs 1.2× fewer steps than tuned Adam. NiNo gives no gain on the ViT (0.96×), where it runs outside the scope it was published for, and 1.19× on the Higgs MLP. The shell constraint helps on the Higgs MLP for every Theta (up to 1.35× with Theta-3B) and helps the two smaller models on the ViT. Averaged over the three tasks (geometric mean), Theta-3B is the best plain variant (1.46×), and the shell constraint improves all three models (1.58×, 1.32×, and 1.51× for Theta-200M, Theta-1B, and Theta-3B), against 1.37× for NiNo.

**The pretrained decoder is what helps.** Latent optimization with Theta's decoder replaced by a fixed random linear map, with everything else the same, is level with tuned Adam on the CNN (5,656 steps) and slower than it on the ViT (3,230) and Higgs (2,070). "The speedup therefore comes from what the decoder has learned about neural network weights, not from the reparametrization alone."

**Comparison with weights written by an LLM.** An LLM agent (Claude Opus 5.5) was let to write every weight of the same CNN itself, in the style of weight space programming (Takehi et al., 2026a), with no optimizer and no gradients. The agent took 23 model calls and about 38,500 generated tokens, and plateaued at 31.8% test accuracy, far from the 66% target (Figure 11). Assuming a frontier model with about 10^12 active parameters, those calls cost on the order of 10^17–10^18 FLOPs. Adam on Theta's latents reaches 66% in under 10^15 FLOPs including the frozen decoder: hundreds of times less compute, and a better network (Section A).

## 6.5 A smoother latent space with the KL term

Theta is pretrained as a variational autoencoder, as is D2NWG (Soro et al., 2025b): besides reconstructing the weights, a KL term pulls its latent embeddings toward a Gaussian prior. Does that make the latent space better behaved? The authors perturb the embeddings **z** of a trained ImageNet ResNet-18 and observe how quickly the decoded network breaks, for Theta-3B pretrained with and without the KL term (everything else equal). They mix the embeddings with Gaussian noise,

**z**_a_ = (1 − *a*)**z** + *a*σ**ε**,  **ε** ∼ N(**0**, **I**)  (4)

where σ is the root mean square of each model's own latents (0.95 with the KL term, 1.68 without), so that every noise level *a* means the same noise-to-signal ratio for both.

They decode the first window of the network, its first 41 tensors (from `conv1` to `layer2.1.conv1`), keep the rest as it is, and measure ImageNet top-1 accuracy. At *a* = 0.4 both decoded networks are at chance (Figure 12). As the noise falls, the network decoded by the variational Theta-3B recovers much earlier: at *a* = 0.3 it is at 9.3% against 2.2% without the KL term, at *a* = 0.2 at 46.8% against 29.2%, and at *a* = 0.1 at 62.8% against 57.5%. Without noise the two are close (66.2% against 64.2%; original 69.7%). "The KL term costs little in reconstruction here, and it widens the region around a network's embedding that still decodes to a working network. That smoothness is what latent refinement and latent optimization rely on, since both move a network through the latent space."

> **Figure 12.** **The KL term makes the latent space more robust.** ImageNet top-1 accuracy of a ResNet18 whose first window is decoded by Theta-3B from latents mixed with Gaussian noise (Equation (4)).

**The KL term helps latent optimization too.** On the CIFAR-10 CNN of Table 5, with plain latent optimization and the learning rate tuned for each model, Theta-3B reaches the target in 3,766 steps, against 4,456 without the KL term (2.1× against 1.8× fewer steps than Adam).

## 6.6 Summary: the effect of scale

This chunk ends at the heading of Section 6.6; no body text for the summary follows in the chunk.

**Covers:** End of the preceding section (Figure 10 and the size-versus-tokens trade-off), §6.4 Latent optimization (Figure 11, Table 5), §6.5 A smoother latent space with the KL term (Figure 12), and the §6.6 heading.
