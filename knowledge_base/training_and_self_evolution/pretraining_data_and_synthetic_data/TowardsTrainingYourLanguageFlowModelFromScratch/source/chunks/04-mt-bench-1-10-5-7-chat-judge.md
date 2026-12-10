# MT-Bench (1-10) ↑ 5.7 Chat judge

MT-Bench
(1-10) ↑

5.7

Chat judge
(1-10) ↑

6.5

False premise
corrected (%) ↑

99.2

_Figure 7._ **Effect of the RL stages** on the performance of FLUNG 8B. The code/math mean averages seven benchmarks over four sampling

seeds. All scores come from our internal few-shot evaluation at 32 steps per block and can differ from Table 2.

_Table 2._ **Post-trained** models on zero-shot open-ended generative benchmarks. Early stopping (ES) stops denoising a block once its

readout argmax has not changed for _n_ = 4 consecutive steps. FLUNG scores are means over three sampling seeds. _[†]_ MATH-500.

denotes our own evaluation; MT-Bench uses GPT-4.1.

OLMo 3 7B (Team Olmo et al., 2025) 6.1T SFT+RL 1 92.6 87.3 83.5 80.5 68.6 60.2 85.6 8.14

LLaDA 8B (Nie et al., 2025) 2.3T SFT 1 79.1 31.9 40.9 36.0 41.0 50.5 62.2 5.81
LLaDA 1.5 8B (Zhu et al., 2026) 2.3T SFT+RL 1 79.9 42.6 41.5 37.8 40.8 49.5 66.2 6.01
iLLaDA 8B-thinking (Nie et al., 2026) 12T SFT 1 89.0 56.7 65.9 54.3 58.0 41.0 55.3 **6.69**
Dream 7B (Ye et al., 2025) 18.6T SFT 1 81.0 39.2 58.5 53.0 57.2 60.3 62.5 5.84
d1-LLaDA 8B (Zhao et al., 2025) 2.3T SFT+RL 2 82.1 40.2 _[†]_ 37.8   - 44.7   -   -   STP 8B (Liu et al., 2026b) 2.3T SFT+RL 2 81.0 36.2 _[†]_   -   -   -   -   -   
ReFusion 7B (Li et al., 2026) 18T SFT   - 80.2 46.4 68.9   - **61.6**   -   -   

Sigma 8B (8 / 4 steps) (Yang et al., 2026a) _≫_ 2 _._ 3T SFT 2/3.6 **89.2** /68.1 **68.8** /32.3 **75.0** /63.4 **72.4** /61.0 58.9/49.9 **63.3** /56.3 45.2/33.1 4.69/2.30
FLUNG 8B (64 steps) / +ES 1T SFT+RL 2 /4.8 88.9 /87.9 51.0 / **50.5** 71.7 / **70.7** 67.1 / **65.7** 57.7 / **56.5** 62.7 /60.8 **76.3** / **76.0** 5.78 /5.68

FLUNG 8B (32 steps) / +ES 1T SFT+RL 4 /6.5 89.1 / **88.5** 50.3 /49.7 70.5 /70.3 65.9 / **65.7** 56.8 /56.1 62.5 / **61.9** 76.1 /75.6 5.64 / **5.71**

**5.5. Results**

As seen in Figure 7, online RL further improves on every
metric. It raises the code and math mean from 50.8 to 56.8
and IFEval from 68.6 to 77.1 while improving both chat
scores. The largest gain is in factuality, where the model
learns calibrated abstention rather than guessing. This cuts
wrong SimpleQA answers from 97% to 34% and fabrications about fictitious entities from 100% to 10%, while
correcting nearly all false premises. On PopQA, the same
abstention training cuts wrong answers from 85.1% to 18.1%
while preserving most correct answers.

As seen in Table 2, among open-source discrete diffusion
models, FLUNG 8B matches or exceeds prior baselines
across math, code, and instruction following. In particular, compared to iLLaDA 8B (Nie et al., 2026), our model
trails on MATH but matches or leads on GSM8K and coding
benchmarks. On the open-ended chat benchmark MT-Bench
under the same judge, FLUNG 8B performs on par with
LLaDA and Dream and lags behind LLaDA 1.5 and iLLaDA 8B. Notably, most baselines generate one token per
forward pass, whereas FLUNG 8B generates about two at
64 steps per block and about four at 32 steps while preserving most of the quality. Stopping a block early once its
readout has stabilized raises this to 4 _._ 8 and 6 _._ 5 tokens per
forward pass. Compared to the concurrent Sigma 8B (Yang

et al., 2026a), our model tolerates more aggressive parallel
decoding. Sigma’s performance degrades sharply from two
to 3 _._ 6 tokens per forward pass. At two tokens per forward
pass, Sigma outperforms FLUNG 8B on math and code,
largely because it is warm-started from a strong autoregressive model and keeps an auxiliary autoregressive loss. In
contrast, FLUNG 8B is pre-trained without autoregressive
initialization or an auxiliary autoregressive loss. Finally,
compared to autoregressive baselines trained on much larger
budgets such as OLMo 3 7B (Team Olmo et al., 2025), our
model still trails behind on most benchmarks by a clear gap.

**6. Conclusion**

In this work, we propose a reproducible training recipe
for language flow models, guided by an analysis of the
decodability boundary, proper architectural design, and adequate noise schedules targeting the discrete nature of language. Furthermore, we share successful distillation and
post-training recipes to unlock the full potential of language
flow models. With this recipe, we train FLUNG, an 8Bparameter language flow model, from scratch on 1T opensource tokens. It matches open-source discrete diffusion
baselines while remaining robust under parallel decoding.
We hope this work will lead to more adoption of flow models
and inspire further research in this direction.

8

**7. Limitations**

**Towards Training Your Language Flow Model from Scratch**

Batzolis, G., Girolami, M., and Ambrogioni, L. CoBit: Lan

First, semi-autoregressive training packs every document
twice, as a clean copy that serves as context and a noisy
copy that is supervised. This doubles the number of tokens
processed per supervised token and thus roughly doubles
the training compute relative to autoregressive training on
the same data.

Second, the variable first block aligns the block grid of
training with that at inference, but sampling still denoises
blocks of a fixed size. Letting the model choose the block
size from the context could make generation more flexible
and efficient. We leave this to future work.

Third, our 8B model is trained from scratch on only 1T tokens, which is substantially less than modern autoregressive
models and AR-initialized diffusion models. Scaling the pretraining budget further to determine how closely language
flow models can match frontier open-source autoregressive
models at comparable compute remains an important direction for future work.

Finally, our embedding-scale ablation in Section 4.3 does
not isolate an intrinsic effect of the radius _c_ from all time
and SNR parameterization choices. While we shift the logitnormal body to match its log-SNR across scales and sample
on each run’s training-time quantiles, the two uniform tails
( _t_ lo _, t_ hi) remain fixed in _t_ . That said, the tailless learned
schedule at _c_ = _[√]_ _de_ also trails our small-radius variants.
Determining whether an independent ( _c, µ_ ) schedule search
recovers the same quality at _c_ = _[√]_ _de_ is left for future work.

**References**

Ahmad, W. U., Ficek, A., Samadi, M., Huang, J., Noroozi,

V., Majumdar, S., and Ginsburg, B. OpenCodeInstruct:
A large-scale instruction tuning dataset for code LLMs.
_arXiv preprint arXiv:2504.04030_, 2025a.

Ahmad, W. U., Narenthiran, S., Majumdar, S., Ficek, A.,

Jain, S., Huang, J., Noroozi, V., and Ginsburg, B. OpenCodeReasoning: Advancing data distillation for competitive coding. In _COLM_, 2025b.

Allen Institute for AI. Dolma 3 Dolmino mix (100b).
[https://huggingface.co/datasets/](https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125)
[allenai/dolma3_dolmino_mix-100B-1125,](https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1125)
2025.

Arriola, M., Gokaslan, A., Chiu, J. T., Yang, Z., Qi, Z., Han,

J., Sahoo, S. S., and Kuleshov, V. Block diffusion: Interpolating between autoregressive and diffusion language
models. In _ICLR_, 2025.

Austin, J., Johnson, D. D., Ho, J., Tarlow, D., and van den

Berg, R. Structured denoising diffusion models in discrete
state-spaces. In _NeurIPS_, 2021.

guage modeling with bitstream diffusion. _arXiv preprint_
_arXiv:2605.07013_, 2026.

Ben Allal, L., Lozhkov, A., Bakouch, E., Mart´ın Blazquez,´

G., Penedo, G., Tunstall, L., Marafioti, A., Piqueres Lajar´ ´ın, A., Kydl´ıcek, H., Srivastav, V., Lochner,ˇ
J., Fahlgren, C., Nguyen, X.-S., Burtenshaw, B., Fourrier,
C., Zhao, H., Larcher, H., Morlon, M., Zakka, C., Raffel,
C., Von Werra, L., and Wolf, T. SmolLM2: When smol
goes big  - data-centric training of a fully open small
language model. In _COLM_, 2025.

Blattmann, A., Dockhorn, T., Kulal, S., et al. Stable video

diffusion: Scaling latent video diffusion models to large
datasets. _arXiv preprint arXiv:2311.15127_, 2023a.

Blattmann, A., Rombach, R., Ling, H., Dockhorn, T., Kim,

S. W., Fidler, S., and Kreis, K. Align your latents: Highresolution video synthesis with latent diffusion models.
In _CVPR_, 2023b.

Chefer, H., Esser, P., Lorenz, D., Podell, D., Raja, V., Tong,

V., Torralba, A., and Rombach, R. Self-Supervised Flow
Matching for Scalable Multi-Modal Synthesis. In _ICML_,
2026.

Chemseddine, J., Kornhardt, G., and Steidl, G. Spherical

flows for sampling categorical data. In _NeurIPS_, 2026.

Chen, T., Zhang, R., and Hinton, G. Analog bits: Gen
erating discrete data using diffusion models with selfconditioning. In _ICLR_, 2023.

Chen, Y., Liang, C., Sui, H., Guo, R., Cheng, C., You, J., and

Liu, G. LangFlow: Continuous diffusion rivals discrete
in language modeling. In _NeurIPS_, 2026.

Davis, O., Filippova, A., Ablin, P., Turrisi, V., Shidani, A.,

Cuturi, M., and Bethune,´ L. Scaling categorical flow
maps. _arXiv preprint arXiv:2605.07820_, 2026.

Deschenaux, J. and Gulcehre, C. Language modeling with

hyperspherical flows. _TMLR_, 2026.

Deschenaux, J., Galashov, A., Campbell, A., Wenliang,

L. K., Thornton, J., Doucet, A., and De Bortoli, V. Simplex diffusion models. _arXiv preprint arXiv:2609.35553_,
2026.

Devlin, J., Chang, M.-W., Lee, K., and Toutanova, K. Bert:

Pre-training of deep bidirectional transformers for language understanding. In _NAACL_, 2019.

Dieleman, S., Sartran, L., Roshannai, A., Savinov, N.,

Ganin, Y., Richemond, P. H., Doucet, A., Strudel, R.,
Dyer, C., Durkan, C., et al. Continuous diffusion for
categorical data. _arXiv preprint arXiv:2211.15089_, 2022.

9

**Towards Training Your Language Flow Model from Scratch**

Eijkelboom, F., Bartosh, G., Naesseth, C. A., Welling, M.,

and van de Meent, J.-W. Variational flow matching for
graph generation. In _NeurIPS_, 2024.

Esser, P., Kulal, S., Blattmann, A., Entezari, R., Muller, J.,¨

Saini, H., Levi, Y., Lorenz, D., Sauer, A., Boesel, F., et al.
Scaling rectified flow transformers for high-resolution
image synthesis. In _ICML_, 2024.

Evans, Z., Carr, C., Taylor, J., Hawley, S. H., and Pons, J.

Fast timing-conditioned latent audio diffusion. In _ICML_,
2024.

Grattafiori, A., Dubey, A., Jauhri, A., et al. The llama 3

herd of models. _arXiv preprint arXiv:2407.21783_, 2024.

Gulrajani, I. and Hashimoto, T. B. Likelihood-based diffu
sion language models. In _NeurIPS_, 2023.

Ho, J., Jain, A., and Abbeel, P. Denoising diffusion proba
bilistic models. In _NeurIPS_, 2020.

Hu, K., Qiu, L., Lu, Y., Zhao, H., Li, T., Kim, Y., Andreas, J.,

and He, K. ELF: Embedded language flows. In _NeurIPS_,
2026.

Hugging Face. FinePDFs-Edu. [https:](https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu)
[//huggingface.co/datasets/](https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu)

[HuggingFaceFW/finepdfs-edu, 2025.](https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu)

Kong, W., Tian, Q., Zhang, Z., Min, R., Dai, Z., Zhou, J.,

Xiong, J., Li, X., Wu, B., Zhang, J., et al. HunyuanVideo:
A systematic framework for large video generative models. _arXiv preprint arXiv:2412.03603_, 2024.

Kong, Z., Ping, W., Huang, J., Zhao, K., and Catanzaro, B.

DiffWave: A versatile diffusion model for audio synthesis.
In _ICLR_, 2021.

Labs, B. F. FLUX.2: Frontier Visual Intelligence. [https:](https://bfl.ai/blog/flux-2)

[//bfl.ai/blog/flux-2, 2025.](https://bfl.ai/blog/flux-2)

Lambert, N., Morrison, J., Pyatkin, V., et al. Tulu 3: Pushing¨

frontiers in open language model post-training. In _COLM_,
2025.

Lee, C., Yoo, J., Agarwal, M., Shah, S., Huang, J., Raghu
nathan, A., Hong, S., Boffi, N. M., and Kim, J. Flow
map language models: One-step language modeling via
continuous denoising. In _NeurIPS_, 2026.

Li, J.-N., Guan, J., Wu, W., and Li, C. Refusion: A diffu
sion large language model with parallel autoregressive
decoding. In _ICLR_, 2026.

Li, X. L., Thickstun, J., Gulrajani, I., Liang, P., and

Hashimoto, T. B. Diffusion-LM improves controllable
text generation. In _NeurIPS_, 2022.
