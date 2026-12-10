[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Hyperparameters and Training Setup
**In one sentence:** The model trains from Qwen3.8-27B with GRPO plus score centering on 128 groups of 8 rollouts per step, using xhigh reasoning effort, 256k/160k max sequence lengths, and fully asynchronous veRL rollouts, costing about 50,000 H100-equivalent GPU-hours.
## Key points
- Base model is Qwen3.8-27B (Qwen Team, 2026), trained with GRPO with DAPO's group filter and score centering, plus a REINFORCE policy loss in bypass mode without PPO clipping.
- Each step uses 128 groups of 8 rollouts counted after the group filter, optimized with AdamW at learning rate 10−6, one update per step, token-mean loss, and no KL penalty or entropy bonus.
- Sampling is temperature 1.0 over the full distribution with xhigh reasoning effort throughout training.
- Curriculum is LIBERO Goal, Spatial and Object for steps 1–148, all four suites from step 149 to 225 (LIBERO-only model), then RoboDojo general pickup and align blocks for 115 steps from the LIBERO-only model (steps 226–340).
- Max sequence length is 256k tokens on LIBERO and 160k on RoboDojo; episodes average about 94k tokens (1.8k prompt, 92k response), 19.7 rounds, 39 to 59 images, shrinking from 119k tokens over 19.9 rounds to 82k over 18.5 rounds.
- Rollouts run fully asynchronously in veRL with a one-to-two-version policy lag corrected by score centering alone, without truncated importance sampling; prefix-cache hit rate is kept at about 95% or above via LMCache on H100.
- Total training cost was about 50,000 H100-equivalent GPU-hours, with LIBERO rendered on CPU and RoboDojo in Isaac containers on separate GPU nodes.
---
## Training hyperparameters table
**Covers:** Appendix settings table (Setting / Value rows)

| Setting | Value |
|---|---|
| Base model | Qwen3.8-27B (Qwen Team, 2026) |
| RL algorithm | GRPO (Shao et al., 2024) with DAPO's group filter (Yu et al., 2025) and score centering (Marek & Ryabinin, 2026); a REINFORCE (Williams, 1992) policy loss in bypass mode, without PPO clipping (Schulman et al., 2017) |
| Batch | 128 groups of 8 rollouts per step, counted after the group filter |
| Optimization | AdamW (Loshchilov & Hutter, 2019) with a learning rate of 10−6 and one update per step; the loss is averaged over the generated tokens of a batch (token-mean), without a KL penalty or an entropy bonus |
| Sampling | Temperature 1.0 over the full distribution |
| Curriculum | LIBERO: Goal, Spatial and Object for steps 1–148; all four suites from step 149 to step 225 (the LIBERO-only model). RoboDojo: general pickup and align blocks for 115 steps from the LIBERO-only model (steps 226–340) |
| Max sequence length | 256k tokens on LIBERO, 160k on RoboDojo |
| Reasoning effort | xhigh throughout training |
| Framework | veRL (Sheng et al., 2025), fully asynchronous |
| Rollout | veRL + LMCache (Liu et al., 2025b). H100: tensor parallelism 4; 64 rollouts per engine at a 160k cap and 32 at a 256k cap; 95%+ prefix-cache hits. GB300: tensor parallelism 2, without LMCache |
| Training | H100: FSDP (Zhao et al., 2023) over 8 GPUs with 8-way sequence parallelism (Jacobs et al., 2024) (FSDP8 × SP8), 32,512 tokens per GPU, FlashAttention-3 (Shah et al., 2024), activation offloading. GB300: FSDP4 × SP4, 69,632 tokens per GPU, FlashAttention-4 (Zadouri et al., 2026). Gradient checkpointing (Chen et al., 2016) throughout; one FSDP group per node, InfiniBand between nodes |
| Simulators | LIBERO: rendered on CPU on the rollout nodes. RoboDojo: Isaac (Mittal et al., 2025) containers on separate GPU nodes |

## Infrastructure (PEAR)
**Covers:** Infrastructure paragraphs, pp. 15–16

- Infrastructure is PEAR (a Post-training Engine for Agentic Robotics), built on veRL (Sheng et al., 2025) and LMCache (Liu et al., 2025b); models train on H100, H200 and GB300 GPUs with PEAR optimized for each.
- On H100: rollout tensor parallelism 4; policy training FSDP over 8 GPUs with 8-way sequence parallelism (FSDP8 × SP8), 32,512 tokens per GPU. On GB300: rollout tensor parallelism 2; training FSDP4 × SP4 with 69,632 tokens per GPU.
- Each node forms one FSDP group, nodes communicate over InfiniBand; gradient checkpointing (Chen et al., 2016) throughout; activation offloading and FlashAttention-3 on H100, FlashAttention-4 (Zadouri et al., 2026) on GB300.
- Each RL step uses 128 groups of 8 rollouts; LIBERO rendered on CPUs of rollout nodes; RoboDojo in Isaac (Mittal et al., 2025) containers on separate GPU nodes; total about 50,000 H100-equivalent GPU-hours.
- Episode size: "an episode contains about 94k tokens on average (1.8k of prompt and 92k of response), 19.7 rounds and 39 to 59 images."
- Episodes shorten during training: "from 119k tokens over 19.9 rounds at the start to 82k tokens over 18.5 rounds at the end."
- Because each round extends the same context, most of each request is an already-processed prefix; on H100 LMCache offloads KV cache of prefixes to CPU memory, with concurrent rollouts set for "about 95% or above" hit rate (64 concurrent rollouts at 160k cap, 32 at 256k cap); GB300 serves without LMCache because "their host memory is too small to serve as an offload tier."
- Throughput: "An H100 node with 8 GPUs and a GB300 node with 4 GPUs each generate about 2,000 to 3,000 tokens/s during rollout."
- "Because of some bugs, we did not enable multi-token prediction (MTP) for rollouts, but we will support it later."
- Async correction: "RL runs fully asynchronously in veRL, so the policy that generates a rollout lags one or two versions behind the policy being trained. We correct for this mismatch with score centering (Marek & Ryabinin, 2026), which subtracts from each token's score function its expected value under the rollout policy's next-token distribution. We use score centering alone, without truncated importance sampling."

## LIBERO by suite and effort
**Covers:** Section B, Table 2, Figure 10a

- "Table 2 breaks down the LIBERO results of Figure 3b and Figure 9b by suite, and Figure 10a shows them at max effort."
- "Among the vision-language models, the LIBERO-only model has the highest Spatial and Object scores; on Goal and LIBERO-Long, its scores fall between those of the frontier models at medium and at max effort, and 19% and 33% of its episodes on these two suites end when the context reaches the 256k-token budget."

Table 2. LIBERO success rate (%) by suite. The low-effort row is the mean of two evaluation runs. Bold: best VLM in each column, among the max and xhigh rows and among the medium rows.

| Model | Effort | Spatial | Object | Goal | Long | Average |
|---|---|---|---|---|---|---|
| Vision-language models |||||||
| Qwen3.8-27B | xhigh | 1.2 | 1.8 | 2.8 | 0.4 | 1.6 |
| GPT-6.1 Sol (OpenAI, 2026a) | max | 78.8 | 83.4 | 76.8 | 65.8 | 76.2 |
| GPT-6 Astra (OpenAI, 2026b) | max | 82.6 | 82.2 | 80.2 | 77.4 | 80.6 |
| GPT-6.1 Sol | medium | 22.8 | 69.2 | 58.2 | 42.2 | 48.1 |
| GPT-6 Astra | medium | 26.0 | 67.0 | 59.4 | 44.6 | 49.3 |
| Vision-language-action model, supervised fine-tuned on LIBERO |||||||
| π0.5 | – | 98.8 | 98.2 | 98.0 | 92.4 | 96.9 |
| This work |||||||
| Ours (LIBERO only) | xhigh | 85.8 | 97.0 | 61.4 | 53.2 | 74.4 |
| Ours (LIBERO only) | low | 30.4 | 35.9 | 18.9 | 2.5 | 21.9 |

## Robustness by perturbation and by suite
**Covers:** Section C, Tables 3–4, Figure 10b–c

- "Table 3 reports LIBERO-Pro (Zhou et al., 2025) results by perturbation type, on which Figure 4b and c and Figure 10b are based. Table 4 reports the success rate of the LIBERO-only model by suite on LIBERO and the two perturbed sets. On LIBERO-Plus (Fei et al., 2026) (Figure 10c), the LIBERO-only model is most sensitive to the robot's initial state, which costs it 36.5 points."

Table 3. LIBERO-Pro success rate (%) by perturbation type, both policies trained on LIBERO; 2,000 episodes per type for our model. Task: same scene with a different task. Position: objects' positions swapped. Semantic: instruction reworded. Object: objects restyled. Mean: over the four types.

| Model | Task | Position | Semantic | Object | Mean |
|---|---|---|---|---|---|
| π0.5, supervised fine-tuned on LIBERO | 0.75 | 20.8 | 95.8 | 96.0 | 53.3 |
| Ours (LIBERO only), xhigh effort | 57.4 | 57.5 | 73.3 | 60.2 | 62.1 |

Table 4. The LIBERO-only model by suite, on LIBERO and on the two perturbed sets (success rate, %); perturbations reduce every suite's success rate by 7–15 points.

| Suite | LIBERO | LIBERO-Plus | LIBERO-Pro |
|---|---|---|---|
| Spatial | 85.8 | 75.7 | 78.9 |
| Object | 97.0 | 82.7 | 86.4 |
| Goal | 61.4 | 46.8 | 48.7 |
| Long | 53.2 | 44.5 | 43.8 |

- LIBERO-Pro numbers include unperturbed tasks (64.5 on average; 62.1 over the four perturbations alone).
- Figure 10c LIBERO-Plus perturbation values in chunk: Background 70.8, Lighting 69.8, Language 68.4, Camera 67.5, Layout 65.4, Noise 60.0, Initial state 37.9 (10,030 episodes; dashed line marks LIBERO 74.4).
