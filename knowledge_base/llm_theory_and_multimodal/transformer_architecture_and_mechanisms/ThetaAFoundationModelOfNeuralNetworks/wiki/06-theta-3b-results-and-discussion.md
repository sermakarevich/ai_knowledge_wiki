> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Theta-3B Results, Limitations, and Conclusion
**In one sentence:** Theta-3B is best on most tasks — reconstruction and refinement improve monotonically with Theta size and plain latent optimization is fastest on average with Theta-3B — but reconstruction remains lossy, functional evaluation covers only small networks, and latent steps cost 5–35× the wall-clock time of Adam steps today, so the authors conclude that the next gains should come from larger models rather than more tokens.
## Key points
- Reconstruction and refinement improve monotonically with the size of Theta, reaching 55.0% and 65.3% average top-1 accuracy with Theta-3B (Figure 1b).
- Nearest-neighbor agreement on the domain improves slightly with Theta size (Table 3).
- Plain latent optimization is fastest on average with Theta-3B, with a geometric mean of 1.46×, compared with 1.33× for Theta-200M and 1.23× for Theta-1B (Table 5), although Theta-200M remains the best model on the small CNN.
- Reconstruction is lossy: averaged over six vision networks, Theta-3B recovers 55.0% top-1 accuracy from encoder latents and 65.3% after 10 refinement steps, against 77.7% for the originals, and a gap remains after 200 steps (Figure 10).
- A latent step takes 5–35× the wall-clock time of an Adam step on one H100, depending on the task and the size of Theta, because it runs a forward and a backward pass through Theta's decoder, so the step reductions in Table 5 are not wall-clock speedups today.
- Functional evaluation is on small networks — CNNs with about 15k weights, ResNets and a ViT-S with 11–26M weights, and a 7.75M-parameter language model — while most of the training collection is larger (median 282M parameters) and is reported only by weight-space agreement (_R_²).
- Theta is a family of models each pretrained on 50,000 networks without labels, whose latent space already supports embedding networks, refining them, and training new ones in fewer steps, none of which it was trained for, and the scaling results suggest the next gains will come from larger models rather than from more tokens.
---
## Theta-3B Achieves the Best Performance on Most Tasks

> Theta-3B achieves the best performance on most tasks. Reconstruction and refinement improve monotonically with the size of Theta (Figure 1b; 55.0% and 65.3% average top-1 with Theta-3B), nearest-neighbor agreement on the domain improves slightly (Table 3), and plain latent optimization is fastest with Theta-3B on average (geometric mean of 1.33×, 1.23×, and 1.46× for Theta-200M, 1B, and 3B; Table 5), although Theta-200M remains the best model on the small CNN.

| Model | Geometric mean reported in Table 5 |
|---|---|
| Theta-200M | 1.33× |
| Theta-1B | 1.23× |
| Theta-3B | 1.46× |

## 7 Limitations

> Theta is a first model of its kind, and the results above should be read with the following limitations in mind.

### Reconstruction is lossy

A decoded network is not yet a drop-in replacement for the original. Averaged over six vision networks, Theta-3B recovers 55.0% top-1 accuracy from the encoder latents and 65.3% after 10 refinement steps, against 77.7% for the originals, and a gap remains after 200 steps (Figure 10).

| Metric (six vision networks) | Average top-1 accuracy |
|---|---|
| Theta-3B, encoder latents | 55.0% |
| Theta-3B, after 10 refinement steps | 65.3% |
| Original networks | 77.7% |

Some networks are much harder than others: ImageNet ViT-S is not recovered from the encoder latents by any model size and reaches only 30.6% after 10 refinement steps with Theta-3B. Networks with BatchNorm need their statistics recomputed on a few unlabeled batches, and 682 of the 50,000 training models are reconstructed with a negative _R_². The compression is also modest (2×).

### Small evaluation networks

We evaluate functionally on small networks: CNNs with about 15k weights, ResNets and a ViT-S with 11–26M weights, and a 7.75M-parameter language model, while most of the training collection is larger (median 282M parameters). For the large models that dominate the collection we report weight-space agreement (_R_²) only, not task performance. Whether refinement and latent optimization carry over to networks with billions of parameters is an open question; processing such a network as a single sequence is also beyond current memory budgets (Figure 4), so Theta works on windows of 2,048 tokens and has no context across windows.

### Latent optimization is measured in steps, not time

A latent step is slower than an Adam step, because it runs a forward and a backward pass through Theta's decoder: in our current implementation it takes 5–35× the wall-clock time of an Adam step on one H100, depending on the task and the size of Theta, so the step reductions in Table 5 are not wall-clock speedups today. Neither our implementation nor Theta itself is optimized for efficiency yet, and standard techniques such as quantization could reduce this cost significantly. NiNo is applied only once every 1,000 steps, but it also incurs an overhead, which grows with the size of the optimized model (Knyazev et al., 2025).

### Latent optimization gains are uneven

The gains do not grow uniformly with the size of Theta, some Theta–task pairs are slower than tuned Adam (Theta-200M on the Higgs MLP and Theta-1B on the tiny ViT, both 0.97× without the shell constraint), and the method is sensitive to the learning rate on the latents. The shell constraint and its 1,500-step schedule were chosen on the CIFAR-10 CNN, and keeping the latents on the shell for a whole run can hurt on other tasks (Section D.3). All three tasks are small, the results are medians over 10 seeds, and a repeated run of the same CNN configuration can shift the median by about 200 steps because of non-deterministic GPU kernels.

### Baselines and statistical power

The reconstruction and refinement results are single runs. The NiNo baseline uses its one published checkpoint, with its default hyperparameters on the CNN, and it runs outside its published scope on the tiny ViT. We do not compare with other weight-space models on shared benchmarks, because such benchmarks are only now being established (Ettling et al., 2026). The comparison with weights written by an LLM is a single session of a single agent, and its compute is an order-of-magnitude estimate that rests on an assumed model size.

### Seen and unseen networks

Three of the six vision networks are public ImageNet checkpoints that may be part of the training collection. We argue that this matters little, since Theta sees each model about once, and the three vision networks and the language model from zoos outside the training collection are guaranteed to be unseen, but we do not report a direct measurement of the effect of training-set membership.

### Capabilities we did not evaluate

Theta is pretrained with text conditioning and a variational latent space, but in this paper we only use it unconditionally and never sample from the prior. All results come from the pretrained models as they are: we do not post-train or fine-tune Theta for any task. Generating networks from a prompt, editing, merging, and distillation are therefore untested. Theta also learns weight-space symmetries only implicitly; we do not report how equivalent networks (e.g., permuted copies) are embedded.

### Data

The quality score relies on Hub metadata (downloads, likes, model cards, lineage), which favors popular and well-documented models and can be noisy; a few models above the intended size limit enter the collection because of wrong metadata. The safety and license screens depend on what a repository declares about itself and, for safety, on the judgment of an LLM, so they reduce but cannot eliminate unsafe or mislabeled models. The collection is limited to safetensors checkpoints from one hub at one point in time and to models of up to about 3B parameters, and the benefit of curation over an uncurated collection is so far supported by preliminary benchmarks only.

### Compute estimates

All FLOP counts are analytic estimates (Section C.1), and the comparison of model size against pretraining tokens rests on a single longer run of Theta-200M.

## 8 Conclusion

Language models went from GPT-1 (Radford et al., 2018), a pretrained model that hinted at what transfer could do, to GPT-4 (OpenAI, 2023) in a few years, by scaling pretraining and then learning to post-train it. Theta is a first step of that kind for weight space: a family of models, each pretrained on 50,000 networks without labels, whose latent space already supports embedding networks, refining them, and training new ones in fewer steps, none of which it was trained for.

We see large potential in further scaling and post-training Theta for specific prompts: generating a model for a given dataset, optimizing and nowcasting training runs, distilling a large model into a small or specialized one on the fly, and other downstream tasks. Our scaling results suggest that the next gains will come from larger models rather than from more tokens, and the limitations in Section 7 outline what has to improve on the way: reconstruction fidelity, the cost of a latent step, and evaluation on larger networks. The models and code examples are publicly available, and we look forward to what the community builds with them.

## Acknowledgments

The authors thank compute partners Lyceum, DCAI, and Nebius, NVIDIA for support in the Inception Program, Google for support in the Startups Cloud Program, and Hugging Face for hosting the models this work learns from. They thank team members David Bucher, Martin Eigenmann, and Iman Zeraatcar, and SPRIND for funding Weight Space Labs through their Next Frontier AI Challenge.

**Covers:** Opening results paragraph on Theta-3B performance; Section 7 Limitations; Section 8 Conclusion; Acknowledgments; and the start of References.
