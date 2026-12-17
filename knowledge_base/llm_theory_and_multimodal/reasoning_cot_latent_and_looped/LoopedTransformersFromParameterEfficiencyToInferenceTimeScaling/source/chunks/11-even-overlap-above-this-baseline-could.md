# Even overlap above this baseline could

Even overlap above this baseline could arise because both
routers respond to the same feature of a token. To test
whether reusing an expert actually improves prediction,
one could exchange second-pass assignments between tokens with similar router scores. Some exchanges would
preserve the overlap between passes, while others would
reduce it. Both would keep the load on each expert fixed.

48

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

Matching the change in router scores across the two groups
would help distinguish the effect of reuse from the cost of
choosing a less preferred expert.

**9.4. When should the model seek more evidence?**

Changing the number of passes or the choice of experts affects how a model interprets the evidence it has. In an interactive setting, the model may also be able to gather more evidence. A model examining a partly occluded scene could
run another pass over the image or request a view from
another angle. If the relevant detail is visible but hard to
recognize, more computation may suffice. If it is hidden, a
new view could reveal it. The model has to choose before
it sees the second view.

**Additional views or additional depth.** To separate these
cases, an experiment could pair each initial image with
three alternative views. One would repeat the visible information, another would reveal the answer directly, and
a third would supply a clue that requires both views to interpret. Varying encoder depth for each pair would show
when a model needs additional computation to use the new
evidence.

A policy trained to choose among answering, running another pass, and requesting a new image may rely on how
much of the scene is occluded. Changing the relation between occlusion and the usefulness of a second view at test
time would reveal that reliance. Varying whether the visual encoder sees the question, as in Section 7.1, could test
whether the model can identify the particular information it
lacks (Hu & Zhang, 2026; Ye et al., 2026b).

**The** **cost** **of** **delayed** **action.** For a robot, a more accurate action may arrive too late. Suppose two controllers
see the same frame at time _t_ . The shallow controller takes
_dr_ seconds to choose an action and the deeper one takes
_ds_ seconds, with _dr_ _<_ _ds_ for depths _r_ _<_ _s_ . A third condition would delay the shallow controller’s action until _t_ + _ds_ .
Comparing both controllers at this common execution time
measures the benefit of greater depth at a fixed delay. Comparing the shallow controller with and without the delay
measures the cost of waiting.

Such a test would extend existing comparisons of recurrent
action heads (Tur et al., 2026). In a simulator, the policies could start from identical states, face the same external
disturbances, and execute action sequences of equal length.
Once their actions diverge, they receive different observations. Success over the full episode then captures the consequences of that divergence. Repeating the experiment at
different scene speeds would reveal when the cost of acting
on stale evidence outweighs the gain in prediction quality.

**Feedback** **through** **a** **generative** **trajectory.** In a robot,
an action changes the scene the model will see next. A
similar dependence arises in image generation, where each
denoising step produces the input to the next. To track its
effect, two runs could start with the same noisy image and
differ only in the number of passes at one step. Comparing the immediate predictions and then the final images
would show how much of the change survives sampling.
In a stochastic sampler, using the same later noise draws reduces the variance of paired differences when the outcomes
are positively correlated. Moving a pass from a later step
to an earlier one would test the allocation of a fixed budget.

The effect may also depend on what the evaluation rewards.
In Figure 7, lower Fréchet Inception Distance sometimes
coincides with lower recall (Wang et al., 2026g). Improving the quality of individual images may favor typical examples at the expense of rare combinations of attributes.
With the distribution of requested classes held fixed, comparing the effects of depth on common and rare combinations could reveal which images become less frequent.

**9.5. Reliability across exits**

**How safety varies with depth.** An average improvement
in quality may hide failures on particular inputs or at particular exits. In language generation, one concern is whether
safeguards learned at the final exit also apply at earlier exits. On 330 HEx-PHI prompts, an automated judge rates
Ouro’s responses as less harmful at greater depths (Zhu
et al., 2025, Sec. 7.1 and Fig. 8). The base and Thinking
variants use different decoding settings and output limits,
so the trend is clearest within each variant. On adversarially modified prompts, Wang et al. (2026d, Fig. 3) report
higher attack success at an intermediate exit than at the final
exit for some policies on Ouro-2.6B. Evaluating all exits on
the same requests with the same scoring rule would show
which inputs account for the differences.

The information needed to recognize a harmful request may
become available before the model gives a reliable refusal.
On a tuned Ouro-2.6B-Thinking checkpoint, a linear score
distinguishes harmful from benign prompts at the first readout with a cross-validated area under the ROC curve of
0.781 (Wang, 2026). The output head’s preference for refusal tokens continues to change across readouts. The implementation computes all four passes even when evaluating the first readout, leaving any potential time savings unmeasured.

Changing where a model receives supervision can also
affect its responses to benign requests. Two low-rank
adapters for Ouro-1.4B use the same refusal data and training schedule (Azizi et al., 2026a, Sec. 7 and Table 15).
At the first exit, the model refuses 89.9% of benign requests with supervision at the final pass and 54.9% when

49

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

the supervised depth is sampled uniformly for each example. Both rates average three runs after filtering for text
quality. The filter retains different subsets of requests for
the two adapters.

Scoring every response on the same set of requests would
distinguish inappropriate compliance, unnecessary refusal,
and unintelligible text. The choice of exit can introduce
another source of error. A policy may select an exit disproportionately often on requests it handles poorly, and it can
change depths within a response.

**Replaying** **exit** **decisions.** Small numerical changes due
to precision, batching, or cache layout can push a gate score
across its threshold. To locate the first discrepancy between
runs, one can compare states and gate scores with the tokens and exits fixed. Letting the gate choose the exit while
keeping the tokens fixed reveals the first change in depth.
Free generation with paired random draws can then reveal
the effect on the response.

The cache discrepancies in Table 12 and the deployment
failures studied by Kolawole et al. (2026) motivate releasing reference inputs, predictions, exit decisions, and numerical tolerances alongside model weights. Reference cases
would help detect a change in an implementation. Estimating how often users would encounter the resulting errors
requires a separate sample from the intended workload.

**9.6. Limits of the available evidence**

Many of these questions require knowing how the same input fares at different depths. Published results often permit only part of that comparison. In visual question answering, the scores in Section 7.5 support comparisons at
a common budget but do not reveal which individual questions benefit from depth. The records in Section 8.2 include paired predictions, but the answer choices are fixed
and the records contain no timings. Extending the comparison to free generation would require complete responses to
the same prompts and the time each policy took to produce
them.

Even a complete record of one run leaves open how reliably training produces the observed behavior. Evaluating
a single checkpoint at several depths isolates the effect of
changing its inference budget, as in Figures 6, 7, and 9. Repeating this procedure across tasks reveals how the value of
depth varies with the input. To establish whether a training
objective reliably improves the use of depth, the comparison must also span independently trained models.

**10. Conclusion**

Early work on looped Transformers asked whether a small
set of shared layers could match a deeper network with independent weights. As the emphasis shifted from parameter efficiency to inference-time scaling, the comparison
changed. Once the weights are fixed, what can a model
accomplish by running the same layers again?

Varying the length of a problem independently of the number of passes helps separate two possible gains. In camera pose estimation, a model learned to combine rotations
along paths longer than those seen in training. Extra passes
also helped when a single view already overlapped every
other view. Likewise, a question answering model benefited from more passes even when the question named the
entity that the first lookup would have identified. In both
tasks, extra passes may help refine an estimate even when
the model has no further relations to compose.

The distinction between composing operations and refining an estimate matters for training. In image reconstruction, supervising successive estimates helped preserve image quality over a wider range of depths. In a graph task
where evidence could move only one edge per pass, requiring a prediction before the evidence could arrive impaired
generalization to longer paths. The usefulness of an intermediate state depends as much on what the next pass can
do with it as on the answer it gives immediately.

When several depths give useful predictions, how much
does a model gain by choosing a depth for each input? Our
two reanalyses show why the answer is sensitive to how
we measure accuracy and cost. In visual question answering, a schedule fitted retrospectively by benchmark came
close to the adaptive policy when each benchmark counted
equally toward accuracy. The gap widened when each question counted equally. On two-hop text questions, allocating
extra passes by confidence lost much of its advantage over
prioritizing short questions when the model had to repeat
its first pass.

Even a carefully matched budget for a single prediction
may give a misleading picture of the cost of a complete
task. A software agent can spend more computation per token yet finish in fewer interactions. A robot can lose the
benefit of a better prediction if the scene changes while it
waits. Measuring both the outcome and the time to achieve
it makes it possible to compare another pass with gathering
new evidence or acting on the current estimate.

50

**References**

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

Banino, A., Balaguer, J., and Blundell, C. PonderNet:

Adith, A. VeloLoop: Mixture-of-Loops Observation

Encoders for Flow-Matching Manipulation Policies.
[arXiv:2611.39287v1, 2026.](https://arxiv.org/abs/2611.39287v1)

Ai, J., Han, P., Song, Y., and Yue, Z. Depth through

recurrence: Looped transformers for flow-matching
TTS. [arXiv:2609.29768v2, 2026.](https://arxiv.org/abs/2609.29768v2)

An, J., Luo, M., and Grauman, K. Thinking Deeper, Not

Longer: Adaptive Looped Latent Reasoning for Video.
[arXiv:2611.40542v1, 2026a.](https://arxiv.org/abs/2611.40542v1)

An, X., Jiao, Z., and Chen, A. loopxDINO: Dense Visual

Prediction via Iterative Latent Reasoning.
[arXiv:2611.29180v2, 2026b.](https://arxiv.org/abs/2611.29180v2)

Azizi, S., Baghaei Potraghloo, E., Fayyazi, A., Shokoufa,

S., and Pedram, M. Running Fewer Loops Removes
Refusal Behaviour in Recurrent-Depth Language
Models. [arXiv:2610.15218v1, 2026a.](https://arxiv.org/abs/2610.15218v1)

Azizi, S., Baghaei Potraghloo, E., and Pedram, M. Looped

Language Models: A Survey and Meta-Analysis of
Recurrent-Depth Transformers. [Preprints.org,](https://www.preprints.org/manuscript/202610.1404/v1)
[202610.1404v1, 2026b.](https://www.preprints.org/manuscript/202610.1404/v1)

Back de Luca, A. and Fountoulakis, K. Simulation of

Graph Algorithms with Looped Transformers. In
_[Proceedings of the 41st International Conference on](https://proceedings.mlr.press/v235/back-de-luca24a.html)_
_[Machine Learning](https://proceedings.mlr.press/v235/back-de-luca24a.html)_, volume 235 of _Proceedings of_
_Machine Learning Research_, pp. 2319–2363, 2024.
[arXiv:2402.01107v3.](https://arxiv.org/abs/2402.01107v3)

Bae, S., Fisch, A., Harutyunyan, H., Ji, Z., Kim, S., and

Schuster, T. Relaxed Recursive Transformers: Effective
Parameter Sharing with Layer-wise LoRA. In
_[International Conference on Learning Representations](https://proceedings.iclr.cc/paper_files/paper/2025/hash/54d6a55225cebbdc16fbb0e45c5bdf2b-Abstract-Conference.html)_,
pp. 34282–34327, 2025a. [arXiv:2410.20672v3.](https://arxiv.org/abs/2410.20672v3)

Bae, S., Kim, Y., Bayat, R., Kim, S., Ha, J., Schuster, T.,

Fisch, A., Harutyunyan, H., Ji, Z., Courville, A., and
Yun, S.-Y. Mixture-of-Recursions: Learning Dynamic

Recursive Depths for Adaptive Token-Level
Computation. In _[Advances in Neural Information](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html)_
_[Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html)_, volume 38, pp. 96572–96617,
2025b. [arXiv:2507.10524v3.](https://arxiv.org/abs/2507.10524v3)

Bai, S., Kolter, J. Z., and Koltun, V. Deep Equilibrium

Models. In _[Advances in Neural Information Processing](https://proceedings.neurips.cc/paper_files/paper/2019/hash/01386bd6d8e091c2ab4c7c7de644d37b-Abstract.html)_
_[Systems](https://proceedings.neurips.cc/paper_files/paper/2019/hash/01386bd6d8e091c2ab4c7c7de644d37b-Abstract.html)_, volume 32, pp. 690–701, 2019.
[arXiv:1909.01377v2.](https://arxiv.org/abs/1909.01377v2)

Bai, S., Qin, J., Liu, H., Wang, X., Tan, J., Li, J., Zhang,

H., Lu, Y., Zhang, J., Zhang, K., Xie, Y., and Cai, X.
Scaling Looped MoE Language Models under Matched
Budgets: Information Flow and Parameter Allocation.
[arXiv:2611.34276v2, 2026.](https://arxiv.org/abs/2611.34276v2)

Learning to Ponder. [arXiv:2107.05407v2, 2021.](https://arxiv.org/abs/2107.05407v2)

Blayney, H., Arroyo, Á., Obando-Ceron, J., Castro, P. S.,

Courville, A., Bronstein, M., and Dong, X. A
Mechanistic Analysis of Looped Reasoning Language
Models. In _[Conference on Neural Information](https://neurips.cc/virtual/2026/loc/sydney/poster/153805)_
_[Processing Systems](https://neurips.cc/virtual/2026/loc/sydney/poster/153805)_, 2026. [arXiv:2604.11791v2.](https://arxiv.org/abs/2604.11791v2)

Bulat, A., Ouali, Y., and Tzimiropoulos, G. One Block,

Multiple Depths: Recurrent Vision Transformers with
Depth-Programmed Experts.
[arXiv:2610.12448v1, 2026.](https://arxiv.org/abs/2610.12448v1)

Burzio, A., Fischer, T., Elflein, S., Zhou, Q., de Lutio, R.,

Ren, J., Huang, J., Huang, S., Pollefeys, M., Leal-Taixé,
L., Gojcic, Z., and Turki, H. Déjà View: Looping
Transformers for Multi-View 3D Reconstruction. In
_[Conference on Neural Information Processing Systems](https://neurips.cc/virtual/2026/loc/sydney/poster/154303)_,
2026. [arXiv:2605.30215v3.](https://arxiv.org/abs/2605.30215v3)

Byra, M., Olszowiec, P., Stefanski, G., Gruszczynski, G.,

and Presta, A. Investigating Single-Block Recurrence in
Vision Transformers for Image Recognition.
[arXiv:2605.10661v2, 2026.](https://arxiv.org/abs/2605.10661v2)

Chen, B., Li, X., Liang, Y., Shi, Z., and Song, Z.

Bypassing the Exponential Dependency: Looped
Transformers Efficiently Learn In-context by Multi-step
Gradient Descent. In _[Proceedings of the 28th](https://proceedings.mlr.press/v258/chen25i.html)_
_[International Conference on Artificial Intelligence and](https://proceedings.mlr.press/v258/chen25i.html)_
_[Statistics](https://proceedings.mlr.press/v258/chen25i.html)_, volume 258 of _Proceedings of Machine_
_Learning Research_, pp. 4447–4455, 2025.

Chen, H.-H. Thinking Deeper, Not Longer:

Memory-Efficient Latent Chain-of-Thought with
Depth-Recurrent Transformers for Compositional
Generalization. [arXiv:2603.21676v3, 2026.](https://arxiv.org/abs/2603.21676v3)

Chen, L., Li, J., Liang, C., Lao, N., and Liu, Q.

Training-Free Looped Transformers.
[arXiv:2605.23872v1, 2026a.](https://arxiv.org/abs/2605.23872v1)

Chen, P., Hong, L., Liu, X., Huang, H., Lin, Z., Chen, J.,

Fan, Y., Jiang, J., and Li, Y. Scaling RNA Foundation
Models through Iterative Refinement.
[arXiv:2610.13106v1, 2026b.](https://arxiv.org/abs/2610.13106v1)

Chen, X., Zhao, A., Xia, H., Lu, X., Wang, H., Chen, Y.,

Zhang, W., Wang, J., Li, W., and Shen, X. Reasoning
Beyond Language: A Comprehensive Survey on Latent
Chain-of-Thought Reasoning. In _[Findings of the](https://aclanthology.org/2026.findings-emnlp.55/)_
_[Association for Computational Linguistics:](https://aclanthology.org/2026.findings-emnlp.55/)_ _EMNLP_
_[2026](https://aclanthology.org/2026.findings-emnlp.55/)_, pp. 1125–1143, 2026c. [arXiv:2505.16782v3.](https://arxiv.org/abs/2505.16782v3)

Chen, Z., Zou, Z., Sun, X., Liu, L., Zhang, D., and Su, Z.

Looped Foundation Transformer for Video Geometry.
[arXiv:2612.12494v1, 2026d.](https://arxiv.org/abs/2612.12494v1)

51

**Looped Transformers:** **From Parameter Effciency to Inference-Time Scaling**

Chng, Y. X., Chen, T., Tong, W., Diao, H., Cai, Z., Yang,

L., Liu, Z., Lu, L., Lin, D., and Huang, G. Looped
Diffusion Transformer. [arXiv:2609.40305v1, 2026.](https://arxiv.org/abs/2609.40305v1)

Conchello Vendrell, V., Padrés Masdemont, A., Grillo, N.,

Ros-Giralt, J., Behboodi, A., and Massoli, F. V.
Memory-Efficient Looped Transformer: Decoupling
Compute from Memory in Looped Language Models.
[arXiv:2605.07721v3, 2026.](https://arxiv.org/abs/2605.07721v3)

Csordás, R., Irie, K., Schmidhuber, J., Potts, C., and

Manning, C. D. MoEUT: Mixture-of-Experts Universal
Transformers. In _[Advances in Neural Information](https://proceedings.neurips.cc/paper_files/paper/2024/hash/321387ba926b8e58d3591c0aeb52ffc2-Abstract-Conference.html)_
_[Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2024/hash/321387ba926b8e58d3591c0aeb52ffc2-Abstract-Conference.html)_, volume 37, pp. 28589–28614,
2024. [arXiv:2405.16039v2.](https://arxiv.org/abs/2405.16039v2)

Dabre, R. and Fujita, A. Recurrent Stacking of Layers for

Compact Neural Machine Translation Models. In
_[Proceedings of the AAAI Conference on Artificial](https://ojs.aaai.org/index.php/AAAI/article/view/4590)_
_[Intelligence](https://ojs.aaai.org/index.php/AAAI/article/view/4590)_, volume 33, pp. 6292–6299, 2019.

Dao, A., Liu, X., Yu, H., Chan Santiago, J. A., and Shang,

Y. LoopedWAM: Looped World Action Models for

Elastic Inference. [arXiv:2611.25595v3, 2026.](https://arxiv.org/abs/2611.25595v3)

Dehghani, M., Gouws, S., Vinyals, O., Uszkoreit, J., and

Kaiser, Ł. Universal Transformers. In _[International](https://iclr.cc/virtual/2019/poster/1068)_
_[Conference on Learning Representations](https://iclr.cc/virtual/2019/poster/1068)_, pp.
4274–4296, 2019. [arXiv:1807.03819v3.](https://arxiv.org/abs/1807.03819v3)

Fan, Y., Du, Y., Ramchandran, K., and Lee, K. Looped

Transformers for Length Generalization. In
_[International Conference on Learning Representations](https://proceedings.iclr.cc/paper_files/paper/2025/hash/25cc3adf8c85f7c70989cb8a97a691a7-Abstract-Conference.html)_,
pp. 14502–14520, 2025. [arXiv:2409.15647v5.](https://arxiv.org/abs/2409.15647v5)

Fan, Y., Svete, A., and Lee, K. Bridging the Gap Between

Latent and Explicit Reasoning with Looped
Transformers. [arXiv:2606.31779v2, 2026.](https://arxiv.org/abs/2606.31779v2)

Fu, T., You, Y., Chen, Z., Dai, G., Yang, H., and Wang, Y.

Think-at-Hard: Dynamic Looped Transformers for
Improved Reasoning. In _[Proceedings of the 43rd](https://proceedings.mlr.press/v306/fu26t.html)_
_[International Conference on Machine Learning](https://proceedings.mlr.press/v306/fu26t.html)_, volume
306 of _Proceedings of Machine Learning Research_, pp.
32129–32154, 2026.

Gatmiry, K., Saunshi, N., Reddi, S. J., Jegelka, S., and

Kumar, S. Can Looped Transformers Learn to
Implement Multi-step Gradient Descent for In-context
Learning? In _[Proceedings of the 41st International](https://proceedings.mlr.press/v235/gatmiry24b.html)_
_[Conference on Machine Learning](https://proceedings.mlr.press/v235/gatmiry24b.html)_, volume 235 of
_Proceedings of Machine Learning Research_, pp.
15130–15152, 2024. [arXiv:2410.08292v1.](https://arxiv.org/abs/2410.08292v1)

Geiping, J., McLeish, S., Jain, N., Kirchenbauer, J., Singh,

S., Bartoldson, B. R., Kailkhura, B., Bhatele, A., and
Goldstein, T. Scaling up Test-Time Compute with
Latent Reasoning: A Recurrent Depth Approach. In

_[Advances in Neural Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Abstract-Conference.html)_,
volume 38, pp. 41340–41391, 2025.
[arXiv:2502.05171v2.](https://arxiv.org/abs/2502.05171v2)

Giannou, A., Rajput, S., Sohn, J.-y., Lee, K., Lee, J. D.,

and Papailiopoulos, D. Looped Transformers as
Programmable Computers. In _[Proceedings of the 40th](https://proceedings.mlr.press/v202/giannou23a.html)_
_[International Conference on Machine Learning](https://proceedings.mlr.press/v202/giannou23a.html)_, volume
202 of _Proceedings of Machine Learning Research_, pp.
11398–11442, 2023. [arXiv:2301.13196v1.](https://arxiv.org/abs/2301.13196v1)

Goyal, S., Agrawal, S., Anil, G. G., Jain, P., Paul, S., and

Kusupati, A. ELT: Elastic Looped Transformers for
Visual Generation. In _[Computer Vision – ECCV 2026](https://link.springer.com/chapter/10.1007/978-3-032-37324-3_17)_,
volume 17056 of _Lecture Notes in Computer Science_,
pp. 308–326, 2026. [arXiv:2604.09168v3.](https://arxiv.org/abs/2604.09168v3)

Grau García, G., Padrés Masdemont, A., Grillo, N.,

Ros-Giralt, J., Behboodi, A., and Conchello Vendrell, V.
From Chain-of-Thought to Loops: Non-Autoregressive
Latent Reasoning via Looped Transformers.
[arXiv:2610.11472v1, 2026.](https://arxiv.org/abs/2610.11472v1)

Graves, A. Adaptive Computation Time for Recurrent

Neural Networks. [arXiv:1603.08983v6, 2016.](https://arxiv.org/abs/1603.08983v6)

Gu, J., Wang, C., and Zhao, J. Levenshtein Transformer.

In _[Advances in Neural Information Processing Systems](https://proceedings.neurips.cc/paper_files/paper/2019/hash/675f9820626f5bc0afb47b57890b466e-Abstract.html)_,
volume 32, pp. 11149–11159, 2019.
[arXiv:1905.11006v2.](https://arxiv.org/abs/1905.11006v2)

Guilhot, Q., Blayney, H., and Dong, X. Depth Is Not

Enough: Compositional Generalization in Looped
Transformers. [arXiv:2612.12889v1, 2026.](https://arxiv.org/abs/2612.12889v1)

Gülbahar, S., Edman, L., and Fraser, A. Squeezing More

from Limited Data with Recursive Transformers.
[arXiv:2608.26973v1, 2026.](https://arxiv.org/abs/2608.26973v1)

Hao, C., Yue, W., Wu, Y., Gao, B., Lai, T., Wang, M., Ni,

Y., Du, H., and Li, Y. Depth as a Candidate Source:

Portfolio Allocation for Recurrent Test-Time Scaling in
Large Language Models. [arXiv:2611.12293v1, 2026.](https://arxiv.org/abs/2611.12293v1)

Hao, S., Sukhbaatar, S., Su, D., Li, X., Hu, Z., Weston, J.,
