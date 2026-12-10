> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Figure 3 — The QDA loop
**In one sentence:** Every quantization candidate gets a fast KL score within minutes, a few promising ones also get a long-generation check, and the agent combines both signals to decide what to change next.
## Key points
- One QDA round has four steps, numbered (1)–(4) to match § 4; Figure 3(a) shows them and Figure 3(b) shows the KL of every checkpoint in one search relative to the public GPTQ checkpoint.
- The search tracks the lowest KL so far as a line; a blue label marks a long-generation check and black labels mark two changes the agent made (§ 4.3).
- QDA uses whole-model KL between the original and quantized next-token distributions instead of layer-wise error, because layer-wise error looks at one layer at a time and cannot see errors that build up across layers.
- On Qwen3.5-9B at W4A16, layer-wise error prefers GPTQ over AWQ although AWQ's accuracy ("A") is 5.1 points higher; on 44 pairs of public baselines and simple recipes at three precisions, KL orders 82% of pairs as accuracy does, against 73% for layer-wise error.
- The evaluator computes distributions on the quantized checkpoint as vLLM serves it, so the KL also includes serving-kernel errors such as the FP8 scales of the W4A8 kernel (§ 3.1).
- KL is averaged per-token over fixed reference traces the original model wrote for math, science, code, and writing/planning prompts that do not overlap the test benchmarks (Equation 5).
- The KL estimate keeps only the top k = 128 original-model tokens per position plus one bucket for the rest (Equation 6); it never exceeds the full KL, equals it when pM(v)/px(v) is the same for every token outside Kt, and was 0–0.4% below full KL on nine checkpoints scored both ways.
- Two checkpoints are marked tied when their KLs differ by less than σ (0.5–1.6% relative standard deviation from rebuilding one recipe on another calibration subset); only the answer after thinking is graded, so in step (4) the agent has a candidate write full answers to hard self-chosen non-benchmark problems and counts wrong, looping, or cut-off answers.
---
## Figure 3 caption (verbatim content)
**Covers:** Figure 3 caption

> "Figure 3. The QDA loop. Every candidate gets a KL score within minutes, a few promising ones also get a long-generation check, and the agent combines both to decide what to change next. (a) The four steps of one round. The numbers match steps (1)–(4) in § 4. (b) The KL of every checkpoint in one search, relative to the public GPTQ checkpoint. The line shows the lowest KL so far. The blue label marks a long-generation check, and the black labels mark two changes that the agent made (§ 4.3)."

## Why the KL
**Covers:** Why the KL paragraph

- Starts from the signal most PTQ methods already compute, the layer-wise error of Equation (3), which GPTQ and AWQ minimize.
- Limitation: it looks at one layer at a time and cannot see errors that build up across layers.
- Example: on Qwen3.5-9B at W4A16, the layer-wise error prefers GPTQ over AWQ, although AWQ's A is 5.1 points higher.
- QDA therefore compares the whole quantized model with the original one by KL divergence between their next-token distributions.
- The evaluator computes these distributions on the quantized checkpoint as vLLM serves it, so the KL also includes errors only the serving kernel introduces, "such as the FP8 scales of the W4A8 kernel (§ 3.1)".
- Verification: 44 pairs of public baselines and simple recipes at three precisions (Figure 2(c)); KL orders 82% of pairs as accuracy does, against 73% for layer-wise error.

## The score (Equation 5)
**Covers:** Score definition, reference traces

- The evaluator holds a fixed set of reference traces, written by the original model for prompts in math, science, code, and writing and planning that do not overlap the test benchmarks.
- It feeds each trace to the checkpoint and averages per-token KL over all generated positions T:

```text
KL(x) = (1/|T|) sum_{(s,t) in T} DKL pM(·|s<t) || px(·|s<t), (5)
```

where s<t is the prefix of trace s before position t.
- Averaging within one domain gives the per-domain KL.

## Estimating the KL from top tokens (Equation 6, Proposition 1)
**Covers:** Top-k estimate, storage numbers, Proposition 1

- Storing the original model's full distribution at every position would take 0.21–0.56 TB per set of reference traces in BF16, since a vocabulary of 128k–248k tokens meets 0.49–1.13 million positions.
- The evaluator therefore keeps, at each position t, only the k = 128 most likely tokens Kt of the original model and one bucket for the rest, so each position contributes Equation (6) with pM(v)/px(v) terms plus p̄M log(p̄M/p̄x), where p̄ = 1 − sum over Kt.
- Proposition 1: "The estimate of Equation (6) never exceeds the full KL of Equation (5), and the two are equal when pM(v)/px(v) is the same for every token v ∉ Kt."
- Reason given: the estimate is the KL between the two distributions after all tokens outside Kt are merged into one bucket, and merging tokens can only lower the KL by the log-sum inequality (Cover & Thomas, 2006); sparse logit distillation calls the same bucket a ghost token (Anshumann et al., 2025).
- In practice the bucket holds on average 0.015–0.048% of the original model's probability, and on nine checkpoints scored both ways the estimate is 0–0.4% below the full KL.
- The original model's top-k distributions on the reference traces are computed once and cached, so scoring a candidate runs only its quantized checkpoint and takes minutes (§ 5.2).

## Marking ties
**Covers:** Tie threshold σ

- The evaluator marks two checkpoints as tied in the agent's log when their KLs differ by less than σ, so the agent does not act on chance differences.
- σ is the relative standard deviation of the KL when one recipe is rebuilt on another random subset of its calibration data: 0.5–1.6% on the chunk's models (App. C).
- Scoring the same checkpoint again returns exactly the same value, so this variation comes from the build and not from the evaluator.

## 4.3 Checking long answers
**Covers:** § 4.3 long-generation check

- Only the answer after the thinking is graded, so a model that loops or never finishes its reasoning loses the whole problem.
- Quantization can make this more likely, as quantized reasoning models can think longer than the original model (Lotfi et al., 2026).
- These failures tend to appear late in long answers, so they show up only when a checkpoint writes complete answers itself.
- In step (4), the agent therefore picks a candidate and has it write full answers to hard problems that the agent chooses itself, none of which come from the test benchmarks.
- It counts the answers that are wrong, loop or are cut off, and weighs these counts together.
