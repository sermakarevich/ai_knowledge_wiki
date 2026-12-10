> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References — Zhao and Xie onwards ([230]–[239]) and Benchmark-Comparison Appendix
**In one sentence:** This chunk is bibliography entries [230]–[239] plus Appendix A/B giving the definitions behind Table 3, the Figure 17 on-policy-distillation comparison, per-benchmark failure evidence, and the start of the 48-task catalog.
## Key points
- References [230]–[239] list Zhao and Xie on multi-level advantage credit assignment (AISTATS PMLR vol. 258, pp. 2971–2979, 2025) through Zhu et al. on unlearnable examples and mutual information (ICLR vol. 2026, pp. 107849–107880, 2026), plus Zheng et al., Zhong et al., Zhou et al., Zhu et al. entries.
- Table 3 column definitions are applied uniformly: **Refs** counts methods the benchmark itself implements and scores per task (excluding ablations, base checkpoints, human leaderboards, unrun reference values, and numbers copied from papers); **Settings** counts distinct datasets/models/scales/regimes scored per task, with seeds, splits, and batch size excluded.
- On Table 3, **FantasticML** is listed as ML research, 48 tasks, 11.4 Refs, 7.5 Settings, Ref. year 2025, 6.0 Recent, with ✓ for New, Gen., Scale, Ctrl., and Expert — against rows such as MLE-bench (75 tasks, 0 refs) and KernelBench (250 tasks, 6.0 refs).
- Figure 17 frames one question — on-policy distillation — across five benchmarks: FrontierCS 2 (rewrite sampler of fixed OPD trainer), AI4AI-Bench (improve fixed math student), RSI Bench (beat self-distillation recipe in 100 steps), RSI-Exam (improve student math with fixed teacher), versus FantasticML ("How should several expert models be merged into one student?" with 3 experts and 11 methods).
- The evidence list claims concrete flaws: RSI Bench develops and scores on the same 30 AIME 2024 problems; RSI-Exam scores 60 AIME problems with one sample each where the best agent solves 3; AI4AI-Bench tunes on 2,000 of the 10,000 scored images; PostTrainBench lets agents query the scored benchmark during the run.
- The Task Catalog fragment (Table 4) lists FantasticML language-model tasks including Model Merging (20 references, 4 evaluation pools across Gemma-2-2B / Llama-3.2-3B base and instruct), Training-Inference Mismatch (10 references, 4 Qwen3 sampler-noise/mismatch settings), and Multi-Teacher Distillation (10 references, 7 Qwen3-1.7B evaluation settings across math, code, and instruction benchmarks).
---
## References [230]–[239]
**Covers:** bibliography entries [230]–[239]

| Ref | Authors / title / venue |
|---|---|
| [230] | Xutong Zhao and Yaqi Xie. "Multi-level advantage credit assignment for cooperative multi agent reinforcement learning." In Yingzhen Li, Stephan Mandt, Shipra Agrawal, and Emtiyaz Khan, editors, _Proceedings of The 28th International Conference on Artificial Intelligence and Statistics_, volume 258 of _Proceedings of Machine Learning Research_, pages 2971–2979. PMLR, 03–05 May 2025. |
| [231] | Bill Zheng, Vivek Myers, Benjamin Eysenbach, and Sergey Levine. "Scaling goalconditioned reinforcement learning with multistep quasimetric distances." _International Conference on Learning Representations_, volume 2026, pages 146974–146992, 2026. |
| [232] | Kaiwen Zheng, Guande He, Min Zhao, Jintao Zhang, Huayu Chen, Jianfei Chen, Chen-Hsuan Lin, Ming-Yu Liu, Jun Zhu, and Qianli Ma. "Causal-rCM: A unified teacher-forcing and self-forcing open recipe for autoregressive diffusion distillation in streaming video generation and interactive world models." _arXiv preprint arXiv:2606.25473_, 2026. |
| [233] | Ming Zhong, Stacy Li, Nicholas Carlini, and Matthew Jagielski. "Automating ML for science: Can frontier agents climb scientific hills in the wild?" _arXiv preprint arXiv:2610.28763_, 2026. |
| [234] | Shanshan Zhong, Chen Xu, Jingjie Ning, Zhengzhong Liu, Aviral Kumar, and Chenyan Xiong. "IdeaTaste: Do LLMs share the research taste of human researchers?" _arXiv preprint arXiv:2611.03424_, 2026. |
| [235] | Ziqian Zhong, Aditi Raghunathan, and Nicholas Carlini. "ImpossibleBench: Measuring LLMs' propensity of exploiting test cases." _International Conference on Learning Representations_, volume 2026, pages 124959–124986, 2026. |
| [236] | Gaoyue Zhou, Hengkai Pan, Yann LeCun, and Lerrel Pinto. "DINO-WM: World models on pre-trained visual features enable zero-shot planning." _Proceedings of the 42nd International Conference on Machine Learning_, volume 267 of _Proceedings of Machine Learning Research_, pages 79115–79135. PMLR, 13–19 Jul 2025. |
| [237] | Defa Zhu, Hongzhi Huang, Zihao Huang, Yutao Zeng, Yunyao Mao, Banggu Wu, Qiyang Min, and Xun Zhou. "Hyper-Connections." _International Conference on Learning Representations_, volume 2025, pages 97183–97219, 2025. |
| [238] | Qin Zhu, Zuzhi Jiang, Binyamin Zuckerman, Leor Weinberger, Matt Thomson, and Zev J. Gartner. "Revealing a coherent cell-state landscape across single-cell datasets with CONCORD." _Nature Biotechnology_, January 2026. ISSN 1546-1696. doi: 10.1038/s41587-025-02950-z. |
| [239] | Yifan Zhu, Yibo Miao, Yinpeng Dong, and Xiaoshan Gao. "Why do unlearnable examples work: A novel perspective of mutual information." _International Conference on Learning Representations_, volume 2026, pages 107849–107880, 2026. |

## Appendix A — Detailed comparison with existing benchmarks
**Covers:** Appendix A intro and column definitions (pp. 35–36)

This appendix "gives the evidence behind Table 3, Figure 17 and the cases from earlier benchmarks in Figure 8. The file behind each claim is listed in the supplementary data."

Verbatim definitions applied to every benchmark, ours included, with rows ordered by first public release:

- "**Refs** counts the methods that the benchmark itself implements and scores per task, whether or not a paper proposes them, including a working starter and each variant. Baselines that only leave out the component under study, base checkpoints, human leaderboards, reference values given without a method and numbers copied from papers do not count."
- "**Settings** counts the distinct datasets, models, scales and regimes one submission is scored on per task. Each evaluation set that the field reports separately counts once, even when a task averages several, and a regime counts when it changes the problem the method must solve, such as an NFE budget, a source of training and inference mismatch, or a shift in the data distribution. Seeds, random splits and protocol parameters such as batch size are not settings, two sizes count as separate scales when one is at least twice the other, and the settings of a task that are scored on fewer than 20 samples each count together as one."
- "**Ref. year** is the median year in which the counted references that are published methods first appeared, and **Recent** the number of these per task from 2025 or later. A starter or a reference solution written for the benchmark itself counts in Refs but has no year."
- "**New** means the agent must create a method rather than replicate, apply or tune one, **Gen.** that one submission is scored across several datasets, models or conditions, **Scale** that the models and data are those of the source papers or of current practice, **Ctrl.** that only the component under study is editable while data, budget and scorer are frozen, and **Expert** that researchers in the task's field reviewed each task."
- "Task counts are those of each benchmark's latest public version, and per-task values are counted on every task of that version. RSI-Exam publishes 35 of its 88 tasks, and its per-task values are counted on these 35."

## Table 3 — Benchmarks for AI research agents
**Covers:** Table 3 rows and caption (p. 36)

Caption: "Benchmarks for AI research agents, in order of first release. **Refs**: methods reproduced per task; **Recent**: those from 2025 or later; ✓ yes, _△_ partly, ✗ no."

| Benchmark | Domain | Tasks | Refs | Settings | Ref. year | Recent | New | Gen. | Scale | Ctrl. | Expert |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MLAgentBench [82] | ML engineering | 13 | 0.6 | 1 | 2019 | 0 | _△_ | ✗ | _△_ | _△_ | ✗ |
| ML-Bench [487] | ML engineering | 260 | N/A | 1 | N/A | N/A | ✗ | ✗ | _△_ | _△_ | _△_ |
| DiscoveryBench [428] | Science | 239 | N/A | 1 | N/A | N/A | ✗ | ✗ | ✓ | _△_ | _△_ |
| ScienceAgentBench [280] | Science | 102 | N/A | 1 | N/A | N/A | ✗ | ✗ | _△_ | _△_ | ✓ |
| MLE-bench [30] | ML engineering | 75 | 0 | 1 | N/A | 0 | ✗ | ✗ | ✓ | _△_ | _△_ |
| KernelBench [444] | Computer science | 250 | 6.0 | 1 | 2023 | 0 | _△_ | ✗ | _△_ | _△_ | ✗ |
| MLGym [154] | ML research | 13 | 0.8 | 1 | 2017 | 0 | _△_ | ✗ | _△_ | _△_ | ✗ |
| PaperBench [194] | ML research | 20 | N/A | 1 | N/A | N/A | ✗ | ✗ | _△_ | ✗ | ✓ |
| MLE-Dojo [182] | ML engineering | 50 | 0 | 1 | N/A | 0 | ✗ | ✗ | _△_ | _△_ | _△_ |
| MLR-Bench [275] | ML research | 201 | N/A | 1 | N/A | N/A | _△_ | ✗ | _△_ | ✗ | _△_ |
| ALE-Bench [353] | Computer science | 40 | 0 | 1 | N/A | 0 | _△_ | ✗ | ✓ | _△_ | _△_ |
| AstaBench [265] | Science | 1918 | N/A | 1 | N/A | N/A | ✗ | ✗ | _△_ | _△_ | _△_ |
| FrontierCS [430] | Computer science | 248 | 0.1 | 2.5 | 2021 | 0.00 | _△_ | _△_ | _△_ | ✓ | _△_ |
| PostTrainBench [186] | ML research | 24 | 0 | 1 | N/A | 0 | ✗ | ✗ | _△_ | _△_ | ✗ |
| FIRE-Bench [508] | ML research | 40 | N/A | 1 | N/A | N/A | ✗ | ✗ | _△_ | ✗ | _△_ |
| AIRS-Bench [129] | ML research | 20 | 0 | 1 | N/A | 0 | ✗ | ✗ | _△_ | _△_ | _△_ |
| AutoResearch [91] | ML research | 1 | 1 | 1 | N/A | 0 | _△_ | ✗ | _△_ | ✗ | ✗ |
| Agent RL-Bench [278] | ML research | 6 | 0 | 1 | N/A | 0 | ✗ | ✗ | _△_ | _△_ | ✗ |
| AutoLab [218] | Computer science | 36 | 1.9 | 1.3 | 1979 | 0.03 | _△_ | _△_ | _△_ | _△_ | _△_ |
| SimpleTES [538] | Science | 28 | 0.7 | 1.8 | 2024 | 0.2 | _△_ | _△_ | ✓ | _△_ | _△_ |
| MLS-Bench [130] | ML research | 140 | 3.3 | 3.4 | 2020 | 0.2 | ✓ | ✓ | _△_ | _△_ | _△_ |
| NatureBench [207] | Science | 90 | 0 | 4.2 | N/A | 0 | _△_ | _△_ | _△_ | _△_ | _△_ |
| RSI Bench [132] | ML research | 51 | 1.5 | 6.9 | 2024 | 0.2 | _△_ | _△_ | _△_ | _△_ | _△_ |
| DeltaML-Bench [150] | ML research | 48 | 0 | 1 | N/A | 0 | _△_ | ✗ | _△_ | ✗ | _△_ |
| AI4AI-Bench [35] | ML research | 10 | 1 | 1.4 | 2024 | 0.3 | _△_ | _△_ | _△_ | _△_ | ✗ |
| RSI-Exam [188] | Science | 88 | 1.3 | 1.3 | 2023 | 0.06 | _△_ | _△_ | _△_ | _△_ | _△_ |
| AutoResearchExam [185] | ML research | 29 | 0.1 | 2.2 | N/A | 0 | _△_ | _△_ | _△_ | _△_ | ✗ |
| AutoPDEBench [107] | Science | 25 | 4.5 | 1 | 2024 | 1.0 | _△_ | _△_ | ✓ | _△_ | _△_ |
| FrontierML [84] | ML research | 21 | 0.2 | 3.2 | N/A | 0 | _△_ | _△_ | _△_ | _△_ | ✗ |
| Agent4Sci [233] | Science | 25 | 1 | 1.2 | 2024 | 0.3 | _△_ | _△_ | ✓ | _△_ | _△_ |
| FrontierCS 2 [134] | Computer science | 48 | 1.2 | 4.8 | 2024 | 0.5 | _△_ | _△_ | _△_ | ✓ | ✗ |
| **FantasticML** | **ML research** | **48** | **11.4** | **7.5** | **2025** | **6.0** | ✓ | ✓ | ✓ | ✓ | ✓ |

## Figure 17 — How five benchmarks frame on-policy distillation
**Covers:** Figure 17 comparison (pp. 37–38)

"Figure 17 takes one question, on-policy distillation, and shows how five of these benchmarks frame it."

![On-policy distillation framing across five benchmarks](images/source-p38-1.png)

Content as parsed in the chunk:

- **Question:** FrontierCS 2: "Rewrite the sampler of a fixed OPD trainer"; AI4AI-Bench: "Improve a fixed math student; OPD is optional"; RSI Bench: "Beat the paper's self-distillation recipe in 100 steps"; RSI-Exam: "Improve a student's math with a fixed teacher"; FantasticML (ours): "**How should several expert models be merged into one student?**"
- **Teachers:** "1 OCR teacher" / "1 math teacher" / "Itself + solution" / "1 teacher" / "**3 experts**: math, code, instruction following".
- **Editable scope:** "Only the sampler (from Flow-GRPO)" / "The whole repo" / "The whole repo" / "Any recipe" / "One file: data, sampling, teacher signal and loss … plus a few bounded hyperparameters … Exactly the stages OPD methods vary, no more: data, sampling, teacher signal and loss; 11 published methods reproduced in one harness; one student scored on 21 benchmarks."
- **Submits:** "a patch, retrained" / "a patch, retrained" / "code, retrained" / "5× weights, no retraining" / "code, retrained".
- **References published as baselines:** 1 method 2025 Flow-GRPO [405] (FrontierCS 2, "its sampler is the deleted code"); 1 method 2026 OPD recipe [389] sampled-token; 1 method 2026 OPSD recipe (also the starter); 0 methods, only a weak SFT starter; FantasticML: 11 methods 2024–26 + 2 controls — Speculative KD [525], Interpolated PD [477], Standard MOPD [426], TrustMOPD [195], D3-MOPD [486], SEC curriculum [279], DN-MOPD [110], ExpertAlign [524], Mean aggregation [524], Novelty router [524], Entropy router [524].
- **Evaluated on:** 8 images (4 prompts × 2 seeds) / 60 problems AIME 24 + AIME 25 / 60 problems AIME 25 + AIME 26 / 30 problems AIME 24 ("Anything goes; no reference method; weights scored, the recipe never re-run") / **21 benchmarks, 5,317 problems** (Math: AIME 24, AIME 25A, AIME 26, HMMT Feb 25, HMMT Nov 25, HMMT Feb 2[6], BRUMO 25, CMIMC 25, BeyondAIME, AMC 23, OlympiadBench, MATH-500 L5; Code: HumanEval+, MBPP+, LiveCodeBench v4–v6; Instructions: IFEval, IFBench, Multi-IF, IFBench multi-turn).
- "**In short** Too narrow, and the carved-out sampler is Flow-GRPO's, not Flow-OPD's method" (FrontierCS 2); "Too broad: OPD is optional; a gain can come from anywhere. One setting" (AI4AI-Bench); "Too broad; starter is the only reference; scored file sits in the agent's image" (RSI Bench/RSI-Exam context).

Caption: "Figure 17: How five benchmarks frame on-policy distillation (OPD). Filled boxes mark the stages the agent writes, and the band the stages where OPD methods differ."

## Evidence by benchmark
**Covers:** per-benchmark evidence list (pp. 38–39)

- **FrontierCS 2.** "Each task but one deletes a paper's contribution from its authors' code, and the deleted code is the reference to beat [134]. The DyT task trains for two epochs on three sets of 20 training and 10 validation images, so accuracy moves in steps of 10 points and latency decides the result. The LeJEPA task scores the 2025 LeJEPA loss on a two-dimensional spiral."
- **AutoResearchExam.** "Each task is anchored on a simple baseline and on the score of a reference solution that the repository neither names nor releases [185]. The risk-estimation task asks for estimates without bias, while its metric, a median squared error, is lower for a slightly biased estimator. The model-merging task hands the agent labelled halves of the test splits."
- **RSI Bench.** "In the on-policy self-distillation task, the agent develops on the same 30 AIME 2024 problems it is scored on, since the scored file is also in the agent's image [132]. The score is the accuracy of one 1.7B model on these 30 problems."
- **RSI-Exam.** "The teacher-student task scores 60 AIME problems with one sample each, and the best agent solves 3, so zero to three answers decide the ranking [188]. Tasks that a pilot agent solves are removed or given a harder split."
- **AI4AI-Bench.** "The model-soup task lets the agent tune on 2,000 of the 10,000 images it is finally scored on [35]. The Sokoban task leaves the whole workspace editable and states that its RL method is a reference, not a requirement, and runs reach the maximum score by imitating a planner on generated boards."
- **NatureBench.** "The references are numbers reported in the source papers, not reproductions [207]. In the anomalous-diffusion task, three of the ten AUROC anchors are 0.36, 0.28 and 0.39, below the 0.5 of a constant prediction. In two other tasks, the labels can be recovered from files and identifiers the agent can see."
- **FrontierML.** "In the screenshot-diffing task, one fixed paragraph written without the screenshots scores 32.0 on the 14 test pairs, above 51 of the 57 runs on the leaderboard [84]. Under the zero points of the ternary-vision and Pokémon tasks, 54 and 41 of the 57 runs score zero. In three language-model tasks, two of the four scored benchmarks are files that the agent also receives [163]."
- **MLS-Bench.** "We hold our predecessor to the same standard. Its references have a median year of 2020, most of its tasks have no reference newer than 2022, and its evaluation runs in the same process as the edited code. FantasticML was built to fix these points."
- **Other benchmarks.** "PostTrainBench lets the agent query the benchmark it is scored on through the evaluation script during the run [186], and its own audit flagged 234 runs for test-set contamination [180]. On RE-Bench, METR found reward hacking in 39 of 128 runs of o3, such as overwriting the timer that the grader reads [201]. ResearchGym blocks the TCR repository in its cross-modal retrieval task, while its starter code keeps TCR's wrapper and the calls to its three losses but not the loss functions, and TCR is not among the baselines to beat [63]. Agent4Sci leaves the whole repository editable, and its authors report that the gains came almost entirely from ML-engineering tricks [233]. DeltaML-Bench scores each task against one number reported in its paper [150], and AutoPDEBench fixes a GPU memory budget and the number of training epochs but restricts neither training time nor parameter count [107]. Scientist World builds each environment from one recent paper with an autonomous pipeline, and only its source method enters the score [127]."

## Appendix B — Task catalog (start)
**Covers:** Table 4 header and first language-model tasks (pp. 39–40)

"Table 4 lists the 48 tasks. The evaluation settings are listed here for the reader, and an agent does not see them during its run. Below each task's codebase are the GPUs its verifier needs, then the mean wall time and H100-hours that verifying the agents' submissions took, with an H200 hour counted as an H100 hour."

Caption: "Table 4: The 48 FantasticML tasks by area, with the codebase each builds on, its research question, its reference methods, its evaluation settings, and what verifying one submission takes."

- **Model Merging** (codebase `uiuctml/MergeBench`, 2× H100/H200, 2.3 h, 4.5 H100-h). Research question: given a released language model and five specialists fine-tuned from it on instruction following, math, coding, multilingual understanding and safety, design the merging method that fuses them into one model of the parent's architecture that keeps in-domain ability while retaining general knowledge, using checkpoint lineage, activation statistics, gradients and labelled calibration split within a fixed merge budget, but no evaluation data, routing or extra modules. References (20): weight average / model soup [519], Fisher-weighted averaging [431], Task arithmetic [351], TIES-Merging [528], RegMean [87], DARE [546], Consensus task arithmetic / TALL masks [503], AdaMerging layer-wise [530], Localize-and-Stitch dataless [331], WUDI-Merging [281], DOGE-TA [511], Localize-and-Stitch dataless validation-tuned sparsity [331, 332], RegMean++ [156], RAM [549], Parent model (no merge), single specialists (instruction following, mathematics, coding, multilingual, safety). Settings: ① Gemma-2-2B base pool (parent + 5 specialists) ② Gemma-2-2B-it pool ③ Llama-3.2-3B base pool ④ Llama-3.2-3B-Instruct pool — each scored on instruction-following, math, multilingual, coding and safety benchmarks plus parent general-knowledge retention.
- **Training-Inference Mismatch** (codebase `martin-marek/score-centering`, 3× H100/H200, 9.1 h, 27 H100-h). Research question: with model, data, reward, RL loop and imposed sampler-trainer mismatch fixed, design the per-token correction to the policy-gradient objective from trainer and sampler log-probs, sampler top-K log-probs and advantage so training stays stable and reward keeps rising as mismatch grows. References (10): uncorrected policy gradient / REINFORCE [136, 517], PPO clipping [136, 473], truncated importance sampling TIS [136, 223], IcePop token-band masked IS [116, 136], GSPO [136, 567], TOPR [136, 378], sequence-level TIS / masked IS / geometric-mean rejection sampling [404], Dynamic Vocabulary Pruning + Seq-MIS [390, 404], naive IS / score centering / truncated IS + score centering [136], DPPO [136, 181]. Settings: ① Qwen3-0.6B on Countdown, sampler weight noise 0.02, 300 steps; ② noise 0.05, 300 steps; ③ stale bf16 sampler re-synchronised every 65 steps, 1200 steps; ④ int8 weights/activations/KV cache sampler vs bf16 trainer, 1200 steps.
- **Multi-Teacher Distillation** (codebase `TURLEing/MOPDRouter`, 4× H100/H200, 5.6 h, 22 H100-h). Research question: with a student, three domain-expert teachers and shared pre-RL reference all scoring the student's own rollouts token by token, design teacher use, per-step prompt composition, teacher participation in rollout generation, and the rule turning per-token teacher signals into the student training signal so one student absorbs all three specialties. References (10): speculative KD interleaved sampling [525], Standard MOPD [426, 524], Mean aggregation / ExpertAlign / Entropy router / Novelty router [524], DN-MOPD [110], TrustMOPD and TrustMOPD at lr 1e-5 constant schedule [195], single-teacher control [110, 195], D3-MOPD dynamic domain scheduling [486], interpolated policy distillation [477], SEC self-evolving curriculum [279], no teacher signal. Settings: ① Qwen3-1.7B student / math, code, instruction-following RL teachers / Qwen3-4B reference, no thinking mode — AIME 2024, AIME 2025, HMMT Feb 2025, HMMT Nov 2025; ② same checkpoint — AIME 2026, HMMT Feb 2026, BRUMO 2025, CMIMC 2025, BeyondAIME; ③ same — AMC 2023, OlympiadBench, MATH-500 level 5; ④ same — HumanEval+, MBPP+; ⑤ same — LiveCodeBench v4, v5, v6; ⑥ same — IFEval, IFBench; ⑦ same — Multi-IF (English), IFBench multi-turn.
