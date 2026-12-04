[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# PocketRL: Training a 7B Language Model
**In one sentence:** PocketRL combines ActGRA activation-fitted gradient projection with 16-bit training weights plus a half-byte rounding remainder to train a 7B model on one RTX 5090, cutting persistent memory by 84% and training cost to $4.71 in under 8 hours.
## Key points
- PocketRL is a low-cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B model on only four, without CPU offloading.
- It combines two ideas: ActGRA, which projects each layer's gradient and optimizer state onto a small basis fitted to input activations by QR factorisation, and 16-bit weights with half an extra byte per weight carrying the rounding error.
- At rank 128, ActGRA retains 45% of the gradient versus 7% for a random projection, and reaches 79.9 ± 0.6% versus 77.6 ± 0.4% on MATH-500 at update 500 (7B model) compared with LoGRA.
- The same 16-bit weights are used for inference, saving a separate inference copy; together with ActGRA this reduces memory for training a 7B model by 84%.
- PocketRL-7B trains in less than 8 hours on a single RTX 5090 for $4.71, less than 9% of the cost of training comparable models.
- PocketRL reduces the cost of a 27B training step by more than 77% compared with similar code bases, and saves 47% to 88% of the cost of a training step versus the average across other code bases at each model size.
- The two memory bottlenecks addressed are (i) Adam dense-gradient optimizer state several times the size of the weights and (ii) 32-bit training weights plus a separate 16-bit inference copy.
---
## Abstract: low-cost RLVR on one GPU
> "It is now common to post-train large language models with reinforcement learning with verifiable rewards (RLVR), but its heavy memory use, and hence high cost, is an important bottleneck for RLVR research and a major expense in training frontier models."

- Paper: PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090, Stephen Chung and Wenyu Du, DualverseAI, dated 27-Nov-2026, arXiv:2611.37942v1 [cs.LG].
- Correspondence: info@dualverse.ai; code: https://github.com/dualverse-ai/pocketrl.
- Claims: trains 7B on a single RTX 5090 and 27B on only four, without CPU offloading.
- Methods: (1) "we project each layer's gradient and optimizer state onto a small basis fitted to the layer's input activations by a QR factorisation, which we call ActGRA"; (2) "we propose training on 16-bit weights with half an extra byte per weight that carries the rounding error, which prevents small updates from being lost."
- Results: "Together, these methods reduce memory use for training a 7B model by 84%" and enable "a competitive 7B model in less than 8 hours on a single RTX 5090 for just $4.71, less than 9% of the cost of training comparable models."

## Figure 1: training cost against accuracy
- Caption: "Training cost against accuracy of released 7B models. MATH-500 accuracy and estimated cost of the training run for PocketRL-7B and six released models trained from the same base model."
- Evaluation note: "The base model uses greedy decoding (50.0%) because its accuracy is lower with sampling (30.2%). All seven trained models use avg@8 at temperature 1."
- Plotted points (MATH-500 accuracy %, cost):
  - PocketRL, 1x5090, $4.71, ~90%
  - ExGRPO, 8xH100, $944, ~90%
  - SimpleRL-Zoo, 16xH100, $788, ~80%
  - PRIME-Zero, 8xA100, $1,077, ~80%
  - Oat-Zero, 8xA100, $112, ~80%
  - RePO-Zero, 4xA100, $54, ~75%
  - GPG-Zero, 4xA100, $613, ~70%
- X-axis: training cost USD from $5 to $1,000; y-axis: MATH-500 accuracy 45% to 90%.

## Figure 2: cost of 100 RL steps
- Caption: "Cost of 100 RL steps in common RLVR code bases. Each bar is the cheaper of a code base's RTX 5090 and H100 configurations."
- Workload: "Each RL step uses the same workload: 16 prompts with eight sampled answers each, of up to 3,000 tokens."
- Table values (cost of 100 RL steps, USD; GPU count in parentheses):

| Code base | Qwen2.5-Math-1.5B | Qwen2.5-Math-7B | Qwen3 8-27B |
|---|---|---|---|
| PocketRL (ours) | $1.17 (1x) | $1.40 (1x) | $23.59 (4x) |
| Oat | $1.95 (1x) | $6.42 (2x) | OOM |
| verl | $2.18 (1x) | $12.45 (4x) | $343 (8x) |
| OpenRLHF | $2.33 (1x) | $7.58 (2x) | $188 (4x) |
| LoGRA | $2.96 (2x) | $7.63 (4x) | $103 (8x) |
| TRL | $1.62 (1x) | $12.94 (1x) | $174 (8x) |

## 1 Introduction: the two memory problems
- RLVR definition: "Reinforcement learning with verifiable rewards (RLVR), in which a model is rewarded when a program verifies its answer, is now a standard stage in the post-training of large language models."
- Scale context: "Oat-Zero and SimpleRL-Zero train 7B models on eight A100s and sixteen H100s, respectively, and recent work shows that a 27B model can be fitted on eight H100s."
- Memory goes mainly to: "(i) the optimizer state of the dense gradient update, which for Adam is several times the size of the weights, and (ii) the weights themselves, which training typically requires in 32-bit precision so that small updates are not lost."
- Extra cost: "Public code bases also usually keep a separate 16-bit copy of the weights for inference, which speeds up generation but uses more memory."
- Research question: "whether these memory costs can be reduced without losing accuracy or speed, so that RLVR runs on far fewer GPUs or on consumer-grade GPUs."

## Optimizer state: LoRA vs gradient compression vs ActGRA
- LoRA: "trains a small low-rank adapter in place of the weights, which removes most of the optimizer state. However, this confines the weights to a fixed low-rank change."
- Gradient compression: "stores the gradient and optimizer state in a low-rank projection" to allow every weight to be trained; "LoGRA is one example, in which the gradient and optimizer state are compressed with random projections, which saves more memory than LoRA at the same rank."
- Random-projection weakness: "a random projection retains only a small fraction of each gradient and may reduce accuracy as a result."
- ActGRA mechanism: "the gradient of a layer is a weighted sum of the layer's activations, and these activations are concentrated in a few directions, so the gradient often concentrates in the same directions. Therefore, ActGRA finds these activation directions with one QR factorisation and projects the gradient onto them."
- Headline numbers: "At rank 128, ActGRA retains 45% of the gradient, against 7% for a random projection, and reaches higher accuracy than LoGRA (79.9 ± 0.6% against 77.6 ± 0.4% on MATH-500 at update 500, 7B model)."

## Training weights: 16-bit plus rounding remainder
- Proposal: "replace the training weights with 16-bit ones and to use half an extra byte per weight to store each update at higher precision, so that small updates are still retained."
- Inference saving: "Since inference typically uses 16-bit weights, the same 16-bit training weights can be used directly for inference, saving a separate copy of the weights."
- Combined effect: "Together with ActGRA, this lowers the persistent memory cost of training a 7B model by 84% compared with standard dense training (Table 1)."
- System claim: "PocketRL trains a 7B model on a single RTX 5090 and a 27B model on only four. PocketRL saves 47% to 88% of the cost of a training step compared with the average cost across other code bases at each model size (Figure 2)."

## Attribution note
- "This work extends a human-verified finding made by an rStation agent as part of our Autonomous Research Program. See Section 6 for a discussion of AI use."

**Covers:** Covers PocketRL intro: low-cost memory-efficient RLVR for a 7B model on one RTX 5090.
