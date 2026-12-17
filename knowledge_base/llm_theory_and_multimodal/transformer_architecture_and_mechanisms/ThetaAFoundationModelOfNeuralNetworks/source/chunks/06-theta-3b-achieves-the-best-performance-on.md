# Theta-3B achieves the best performance on

Theta-3B achieves the best performance on most tasks. Reconstruction and refinement improve monotonically
with the size of Theta (Figure 1b; 55.0% and 65.3% average top-1 with Theta-3B), nearest-neighbor agreement
on the domain improves slightly (Table 3), and plain latent optimization is fastest with Theta-3B on average
(geometric mean of 1.33×, 1.23×, and 1.46× for Theta-200M, 1B, and 3B; Table 5), although Theta-200M
remains the best model on the small CNN.

**7** **Limitations**

Theta is a first model of its kind, and the results above should be read with the following limitations in mind.

**Reconstruction is lossy.** A decoded network is not yet a drop-in replacement for the original. Averaged
over six vision networks, Theta-3B recovers 55.0% top-1 accuracy from the encoder latents and 65.3% after
10 refinement steps, against 77.7% for the originals, and a gap remains after 200 steps (Figure 10). Some
networks are much harder than others: ImageNet ViT-S is not recovered from the encoder latents by any model
size and reaches only 30.6% after 10 refinement steps with Theta-3B. Networks with BatchNorm need their
statistics recomputed on a few unlabeled batches, and 682 of the 50,000 training models are reconstructed with
a negative _𝑅_ [2] . The compression is also modest (2×).

**Small evaluation networks.** We evaluate functionally on small networks: CNNs with about 15k weights,
ResNets and a ViT-S with 11–26M weights, and a 7.75M-parameter language model, while most of the training
collection is larger (median 282M parameters). For the large models that dominate the collection we report
weight-space agreement ( _𝑅_ [2] ) only, not task performance. Whether refinement and latent optimization carry
over to networks with billions of parameters is an open question; processing such a network as a single sequence
is also beyond current memory budgets (Figure 4), so Theta works on windows of 2,048 tokens and has no
context across windows.

**Latent optimization is measured in steps, not time.** A latent step is slower than an Adam step, because it
runs a forward and a backward pass through Theta’s decoder: in our current implementation it takes 5–35×
the wall-clock time of an Adam step on one H100, depending on the task and the size of Theta, so the step
reductions in Table 5 are not wall-clock speedups today. Neither our implementation nor Theta itself is
optimized for efficiency yet, and standard techniques such as quantization could reduce this cost significantly.
NiNo is applied only once every 1,000 steps, but it also incurs an overhead, which grows with the size of the
optimized model (Knyazev et al., 2025).

**Latent** **optimization** **gains** **are** **uneven.** The gains do not grow uniformly with the size of Theta, some
Theta–task pairs are slower than tuned Adam (Theta-200M on the Higgs MLP and Theta-1B on the tiny ViT,
both 0.97× without the shell constraint), and the method is sensitive to the learning rate on the latents. The
shell constraint and its 1,500-step schedule were chosen on the CIFAR-10 CNN, and keeping the latents on the
shell for a whole run can hurt on other tasks (Section D.3). All three tasks are small, the results are medians
over 10 seeds, and a repeated run of the same CNN configuration can shift the median by about 200 steps
because of non-deterministic GPU kernels.

**Baselines** **and** **statistical** **power.** The reconstruction and refinement results are single runs. The NiNo
baseline uses its one published checkpoint, with its default hyperparameters on the CNN, and it runs outside its
published scope on the tiny ViT. We do not compare with other weight-space models on shared benchmarks,
because such benchmarks are only now being established (Ettling et al., 2026). The comparison with weights
written by an LLM is a single session of a single agent, and its compute is an order-of-magnitude estimate that
rests on an assumed model size.

**Seen and unseen networks.** Three of the six vision networks are public ImageNet checkpoints that may be
part of the training collection. We argue that this matters little, since Theta sees each model about once, and
the three vision networks and the language model from zoos outside the training collection are guaranteed to
be unseen, but we do not report a direct measurement of the effect of training-set membership.

16

**Capabilities we did not evaluate.** Theta is pretrained with text conditioning and a variational latent space,
but in this paper we only use it unconditionally and never sample from the prior. All results come from the
pretrained models as they are: we do not post-train or fine-tune Theta for any task. Generating networks from
a prompt, editing, merging, and distillation are therefore untested. Theta also learns weight-space symmetries
only implicitly; we do not report how equivalent networks (e.g., permuted copies) are embedded.

**Data.** The quality score relies on Hub metadata (downloads, likes, model cards, lineage), which favors popular
and well-documented models and can be noisy; a few models above the intended size limit enter the collection
because of wrong metadata. The safety and license screens depend on what a repository declares about itself
and, for safety, on the judgment of an LLM, so they reduce but cannot eliminate unsafe or mislabeled models.
The collection is limited to safetensors checkpoints from one hub at one point in time and to models of up to
about 3B parameters, and the benefit of curation over an uncurated collection is so far supported by preliminary
benchmarks only.

**Compute estimates.** All FLOP counts are analytic estimates (Section C.1), and the comparison of model size
against pretraining tokens rests on a single longer run of Theta-200M.

**8** **Conclusion**

Language models went from GPT-1 (Radford et al., 2018), a pretrained model that hinted at what transfer
could do, to GPT-4 (OpenAI, 2023) in a few years, by scaling pretraining and then learning to post-train it.
Theta is a first step of that kind for weight space: a family of models, each pretrained on 50,000 networks
without labels, whose latent space already supports embedding networks, refining them, and training new ones
in fewer steps, none of which it was trained for.

We see large potential in further scaling and post-training Theta for specific prompts: generating a model for a
given dataset, optimizing and nowcasting training runs, distilling a large model into a small or specialized
one on the fly, and other downstream tasks. Our scaling results suggest that the next gains will come from
larger models rather than from more tokens, and the limitations in Section 7 outline what has to improve on the
way: reconstruction fidelity, the cost of a latent step, and evaluation on larger networks. The models and code
examples are publicly available, and we look forward to what the community builds with them.

**Acknowledgments**

We are very thankful to our compute partners Lyceum, DCAI, and Nebius, to NVIDIA for the support in the
Inception Program, to Google for the support in the Startups Cloud Program, and to Hugging Face for hosting
the models this work learns from. We thank our team members David Bucher, Martin Eigenmann, and Iman
Zeraatcar for their work behind the scenes and helpful feedback. We are also very thankful to SPRIND [5] for
funding Weight Space Labs through their Next Frontier AI Challenge.

**References**

Rameen Abdal, Yipeng Qin, and Peter Wonka. Image2StyleGAN: How to embed images into the StyleGAN

latent space? In _IEEE/CVF_ _International_ _Conference_ _on_ _Computer_ _Vision_ _(ICCV)_, 2019. URL [https:](https://arxiv.org/abs/1904.03189)
[//arxiv.org/abs/1904.03189.](https://arxiv.org/abs/1904.03189) 3

Josh Abramson, Jonas Adler, Jack Dunger, Richard Evans, Tim Green, Alexander Pritzel, et al. Accurate

structure prediction of biomolecular interactions with AlphaFold 3. _Nature_, 630:493–500, 2024. URL
[https://doi.org/10.1038/s41586-024-07487-w.](https://doi.org/10.1038/s41586-024-07487-w) 2, 5

Samuel K. Ainsworth, Jonathan Hayase, and Siddhartha Srinivasa. Git re-basin: Merging models modulo

permutation symmetries. In _International Conference on Learning Representations (ICLR)_, 2023. URL
[https://arxiv.org/abs/2209.04836.](https://arxiv.org/abs/2209.04836) 5

Anthropic. System card: Claude Fable 5.2 & Claude Mythos 5.2. System card, 2026. URL [https:](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf)
[//assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf.](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf) 2

[5https://www.sprind.org/](https://www.sprind.org/)

17

Aron Asefaw, Konstantinos Tzevelekakis, Damian Falk, Léo Meynent, and Damian Borth. WeightCLIP:

Aligning datasets and models for weight space learning. In _International Conference on Machine Learning_
_(ICML)_, 2026. [URL https://proceedings.mlr.press/v306/asefaw26a.html.](https://proceedings.mlr.press/v306/asefaw26a.html) 3, 13, 29

Xingjian Bai, Jia-Hao Liang, Jayden Teoh, and Vincent Sitzmann. Reactive optimizers. _arXiv_ _preprint_

_arXiv:2610.33826_, 2026. [URL https://arxiv.org/abs/2610.33826.](https://arxiv.org/abs/2610.33826) 3

Pierre Baldi, Peter Sadowski, and Daniel Whiteson. Searching for exotic particles in high-energy physics with

deep learning. _Nature Communications_, 5:4308, 2014. 13, 28

Kevin Black, Noah Brown, Danny Driess, Adnan Esmail, Michael Equi, Chelsea Finn, Niccolo Fusai, Lachy

Groom, Karol Hausman, Brian Ichter, et al. _𝜋_ 0: A vision-language-action flow model for general robot
control. In _Robotics:_ _Science and Systems (RSS)_, 2025. [URL https://arxiv.org/abs/2410.24164.](https://arxiv.org/abs/2410.24164) 2

Black Forest Labs. FLUX. GitHub repository, 2024. [URL https://github.com/black-forest-labs/flux.](https://github.com/black-forest-labs/flux) 2

Piotr Bojanowski, Armand Joulin, David Lopez-Paz, and Arthur Szlam. Optimizing the latent space of

generative networks. In _International_ _Conference_ _on_ _Machine_ _Learning_ _(ICML)_, 2018. URL [https:](https://arxiv.org/abs/1707.05776)
[//arxiv.org/abs/1707.05776.](https://arxiv.org/abs/1707.05776) 3

Johann Brehmer, Sönke Behrends, Pim de Haan, and Taco Cohen. Does equivariance matter at scale?

_Transactions on Machine Learning Research (TMLR)_, 2025. [URL https://arxiv.org/abs/2410.23179.](https://arxiv.org/abs/2410.23179) 5

Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind

Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Language models are few-shot learners. In
_Advances in Neural Information Processing Systems (NeurIPS)_ [, 2020. URL https://arxiv.org/abs/2005.14165.](https://arxiv.org/abs/2005.14165)

3

Ciprian Chelba, Tomas Mikolov, Mike Schuster, Qi Ge, Thorsten Brants, Phillipp Koehn, and Tony Robinson.

One billion word benchmark for measuring progress in statistical language modeling. In _Interspeech_, 2014.
[URL https://arxiv.org/abs/1312.3005.](https://arxiv.org/abs/1312.3005) 11

H. Cheng, B. Zhang, S. Shankar Sastry, and Koushil Sreenath. Modeling and understanding neural weights of humanoid policies with diffusion. _arXiv_ _preprint_ _arXiv:2610.20606_, 2026. URL
[https://humanoid-weight-diffusion.github.io/.](https://humanoid-weight-diffusion.github.io/) 3

Taco S. Cohen and Max Welling. Group equivariant convolutional networks. In _International Conference on_

_Machine Learning (ICML)_, 2016. [URL https://arxiv.org/abs/1602.07576.](https://arxiv.org/abs/1602.07576) 5

Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, and Christopher Ré. FlashAttention: Fast and memory
efficient exact attention with IO-awareness. In _Advances in Neural Information Processing Systems (NeurIPS)_,
2022. [URL https://arxiv.org/abs/2205.14135.](https://arxiv.org/abs/2205.14135) 3, 26
