[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# General Capabilities Retention
**In one sentence:** After RL for robot use the model keeps its general reasoning, coding and vision skills (mean −0.15 points over nine benchmarks, all 95% intervals including zero), while reasoning length controls LIBERO success and optimized decoding reaches 221–747 tokens/s on single GPUs.
## Key points
- Paired comparison on the same questions over nine benchmarks gives a mean change of −0.15 points, with the 95% interval including zero on every benchmark.
- Exact general-benchmark moves: IFBench 73.0→72.7 (−0.3), LiveCode 88.0→88.4 (+0.4), RealWorldQA 84.1→83.7 (−0.4), ERQA 68.5→66.5 (−2.0), MMMU 80.7→81.0 (+0.3), MMMU-Pro S 77.3→77.6 (+0.3), MMMU-Pro V 75.4→75.4 (+0.1).
- Final model still scores 98.5 on AIME 2026, 89.7 on GPQA Diamond and 88.4 on LiveCodeBench while reaching 75.0% on RoboDojo's general pickup and align blocks, and stays within two points of the base model on every vision benchmark.
- Finding is stated as consistent with RL on a new task eroding other skills less than supervised fine-tuning does (Shenfeld et al., 2026).
- Although trained only at xhigh effort with no RL rollout at a lower setting, the chat-template effort setting still controls length: 0.86k thinking tokens per round at low vs 3.23k at xhigh on LIBERO (low value is mean of two runs).
- LIBERO success falls with that length: 21.9% at low effort (mean of two runs) vs 74.4% at xhigh, so with less than a third of the thinking it keeps less than a third of its success.
- Decoding with NVFP4 weights (NVIDIA ModelOpt) plus Inco's DFlash2 drafter throughout, megakernel on GPUs / Splash engine on M5 Max, and KDA optimization gives 52 tokens/s on M5 Max, 221 tokens/s on a single RTX 5090 and 747 tokens/s on a single GB300; at 747 tokens/s a round takes ~4.3 s at xhigh and ~1.1 s at low.
- NVFP4 quantization reduces accuracy and lengthens the chain of thought, so all evaluations use BF16 weights; drafter is Inco's original DFlash2 checkpoint with 3.2-token average acceptance length, and a model-tuned drafter could be faster.
---
## 4.5. Retaining general capabilities
**Covers:** Section 4.5 and Figure 8

Comparison method: final model vs base model on the same questions using paired comparisons.

| Benchmark | Before → After | Change |
|---|---|---|
| IFBench | 73.0 → 72.7 | −0.3 |
| LiveCodeBench v6 (LiveCode) | 88.0 → 88.4 | +0.4 |
| RealWorldQA | 84.1 → 83.7 | −0.4 |
| ERQA | 68.5 → 66.5 | −2.0 |
| MMMU validation set | 80.7 → 81.0 | +0.3 |
| MMMU-Pro standard (S) | 77.3 → 77.6 | +0.3 |
| MMMU-Pro vision (V) | 75.4 → 75.4 | +0.1 |
| AIME 2026 (final only) | 98.5 | — |
| GPQA Diamond (final only) | 89.7 | — |

Other exact claims:
- Benchmarks are "AIME 2026, GPQA Diamond, IFBench, LiveCodeBench v6 (LiveCode), RealWorldQA, ERQA, the MMMU validation set and MMMU-Pro in its standard (S) and vision (V) settings".
- "the mean change over the nine is −0.15 points. Table 6 gives the full numbers and the evaluation settings."
- "On all nine benchmarks ... the 95% interval includes zero (Figure 8)."
- "This is consistent with the finding that RL on a new task erodes a model's other skills less than supervised fine-tuning does (Shenfeld et al., 2026)."
- "While reaching 75.0% on RoboDojo's general pickup and align blocks, the final model scores 98.5 on AIME 2026 (MAA, 2026), 89.7 on GPQA Diamond (Rein et al., 2024) and 88.4 on LiveCodeBench (Jain et al., 2025)".
- "remains within two points of the base model on every vision benchmark."
- "The same model now reasons, writes code, answers questions about images and uses a robot."

## 4.6. Reasoning effort and inference speed
**Covers:** Section 4.6 and Figure 9

Effort control:
- "Although the model is trained only at xhigh effort, the effort setting in the chat template controls how long it reasons."
- "No RL rollout runs at a lower setting, yet at low effort the model uses 0.86k thinking tokens per round instead of 3.23k (Figure 9a), so RL at a single effort has not fixed the length of its reasoning."
- "the low-effort values are the mean of two evaluation runs."
- "Its success rate falls with that length: on LIBERO, it is 21.9% at low effort (the mean of two evaluation runs) and 74.4% at xhigh."
- "With less than a third of the thinking, it keeps less than a third of its success (Figure 9b). Most of what it can do on LIBERO therefore comes from reasoning at length before each move."

Decoding speed:
- Setup is "NVFP4 weights quantized with NVIDIA ModelOpt (NVIDIA, 2024) and Inco's DFlash2 drafter throughout; our megakernel on the GPUs and Inco's Splash engine on the M5 Max."
- "We optimize our megakernel with KDA (NVIDIA, 2026b)."
- "With the megakernel, it decodes 221 tokens/s on a single RTX 5090 and 747 tokens/s on a single GB300 (Figure 9c)."
- "it decodes 52 tokens/s on an M5 Max in Inco's Splash engine (Inco AI, 2026b)."
- "At 747 tokens/s, a round of xhigh reasoning takes about 4.3 s and a round at low effort about 1.1 s, so the effort setting also trades success for speed."
- "We use Inco's original DFlash2 checkpoint, with an average acceptance length of 3.2 tokens. A drafter tuned specifically for our model may have a longer acceptance length, which would make decoding faster."
- "The model can therefore run locally on a single consumer GPU or a laptop."
- "However, NVFP4 quantization reduces our model's accuracy and lengthens its chain of thought, so all evaluations use BF16 weights."

## 5. Limitations (fragment in chunk)
**Covers:** Section 5 opening bullets (partial)

- "We have not been able to scale up our training. Mainly because of limited GPU resources, we stopped after training on two RoboDojo tasks, and the training was stable."
- "Training so far also covers only two simulators and a small set of tasks, and it starts from a 27B base model."
- "We believe that scaling up, by training in more diverse simulations and on more diverse tasks and by starting from a stronger foundation model, could lead to stronger robot-use performance."
- "We did not use supervised fine-tuning (SFT), for two reasons. First, we lacked high-quality in-distribution data and were concerned that SFT would harm the model's general capabilities (Shenfeld et al., 2026). Second, we think that robotics data, even when available, should be added at the pretraining and mid-training stages rather than used for SFT on a model that has already been post-trained. We therefore train with RL alone."
