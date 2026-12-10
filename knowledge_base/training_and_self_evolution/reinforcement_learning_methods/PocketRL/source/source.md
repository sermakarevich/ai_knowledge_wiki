# PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090
Source: https://arxiv.org/pdf/2611.37942
Kind: pdf
Fetched: 2026-12-04T05:47:36.702355+00:00
Tool: pdftotext

                                                                  PocketRL: Training a 7B Language Model with
                                                                    Reinforcement Learning on One RTX 5090
                                                                                                         Stephen Chung          Wenyu Du

                                                                                                                   DualverseAI

                                            It is now common to post-train large language models with reinforcement learning with verifiable
                                            rewards (RLVR), but its heavy memory use, and hence high cost, is an important bottleneck for
                                            RLVR research and a major expense in training frontier models. We introduce PocketRL, a low-




arXiv:2611.37942v1 [cs.LG] 27 Nov 2026
                                            cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B
                                            model on only four, without CPU offloading. PocketRL combines two ideas. First, we project each
                                            layer’s gradient and optimizer state onto a small basis fitted to the layer’s input activations by a QR
                                            factorisation, which we call ActGRA, and show that such a basis retains far more of the gradient than
                                            the random projections used in prior work. Second, we propose training on 16-bit weights with half
                                            an extra byte per weight that carries the rounding error, which prevents small updates from being
                                            lost. The same 16-bit weights are used for inference, which saves further memory. Together, these
                                            methods reduce memory use for training a 7B model by 84%. This enables us to train a competitive
                                            7B model in less than 8 hours on a single RTX 5090 for just $4.71, less than 9% of the cost of
                                            training comparable models. PocketRL also reduces the cost of a 27B training step by more than 77%
                                            compared with similar code bases. We open-source our PocketRL code base.

                                            Date: 27-Nov-2026
                                            Correspondence: info@dualverse.ai
                                            Code: https://github.com/dualverse-ai/pocketrl




                                                                          90                                                                            ExGRPO
                                                                               PocketRL                                                                  8xH100
                                                                          85    1x5090                                                                    $944
                                                                                 $4.71




                                                  MATH-500 accuracy (%)
                                                                          80                                                                  SimpleRL-Zoo
                                                                                                                             Oat-Zero           16xH100      PRIME-Zero
                                                                                                                             8xA100               $788         8xA100
                                                                          75                                                                                   $1,077
                                                                                                                 RePO-Zero    $112
                                                                          70                                      4xA100                          GPG-Zero
                                                                                                                    $54                            4xA100
                                                                          65                                                                        $613

                                                                          60

                                                                          55
                                                                               Base 7B model before RL
                                                                          50

                                                                          45
                                                                                $5        $10              $30               $100          $300          $1,000
                                                                                                                    Training cost (USD)


                                         Figure 1: Training cost against accuracy of released 7B models. MATH-500 accuracy and estimated cost of the
                                         training run for PocketRL-7B and six released models trained from the same base model. The base model
                                         uses greedy decoding (50.0%) because its accuracy is lower with sampling (30.2%). All seven trained models
                                         use avg@8 at temperature 1. Table 3 gives the scores on all six test sets.


                                              This work extends a human-verified finding made by an rStation agent as part of our Autonomous Research Program. See
                                         Section 6 for a discussion of AI use.
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




                   (a) Qwen2.5­Math­1.5B               (b) Qwen2.5­Math­7B               (c) Qwen3.8­27B
 PocketRL (ours)              $1.17 (1×)                     $1.40 (1×)                    $23.59 (4×)
            Oat                    $1.95 (1×)                       $6.42 (2×)            OOM
            verl                     $2.18 (1×)                              $12.45 (4×)                    $343 (8×)
     OpenRLHF                         $2.33 (1×)                      $7.58 (2×)                    $188 (4×)
         LoGRA                            $2.96 (2×)                  $7.63 (4×)               $103 (8×)
            TRL                  $1.62 (1×)                                   $12.94 (1×)          $174 (8×)

                   $0         $1.5        $3           $0        $5     $10     $15      $0        $150    $300     $450
                        Cost of 100 RL steps (USD)          Cost of 100 RL steps (USD)        Cost of 100 RL steps (USD)
                                                     RTX 5090           H100

Figure 2: Cost of 100 RL steps in common RLVR code bases.  Each bar is the cheaper of a code base’s
RTX 5090 and H100 configurations, with GPUs selected according to optimized budget available (GPU
count in parentheses; Table 2). Each RL step uses the same workload: 16 prompts with eight sampled
answers each, of up to 3,000 tokens.


1   Introduction

Reinforcement learning with verifiable rewards (RLVR), in which a model is rewarded when a program verifies
its answer, is now a standard stage in the post-training of large language models [1][2]. It is also memory-
intensive: Oat-Zero and SimpleRL-Zoo train 7B models on eight A100s and sixteen H100s, respectively
[3][4], and recent work shows that a 27B model can be fitted on eight H100s [5]. The memory goes mainly
to two things: (i) the optimizer state of the dense gradient update, which for Adam is several times the
size of the weights, and (ii) the weights themselves, which training typically requires in 32-bit precision so
that small updates are not lost. Public code bases also usually keep a separate 16-bit copy of the weights
for inference, which speeds up generation but uses more memory. An important question is whether these
memory costs can be reduced without losing accuracy or speed, so that RLVR runs on far fewer GPUs or
on consumer-grade GPUs.
For the first problem, the optimizer state, LoRA [6] is a potential mitigation. LoRA trains a small low-rank
adapter in place of the weights, which removes most of the optimizer state. However, this confines the
weights to a fixed low-rank change. To allow every weight to be trained, a promising direction is gradient
compression [7][8], which stores the gradient and optimizer state in a low-rank projection. LoGRA [5] is one
example, in which the gradient and optimizer state are compressed with random projections, which saves
more memory than LoRA at the same rank. However, a random projection retains only a small fraction of
each gradient and may reduce accuracy as a result.
To improve the fraction of the gradient retained in gradient compression, we propose ActGRA, in which the
projection is fitted to each layer’s input activations instead of being random. The gradient of a layer is a
weighted sum of the layer’s activations, and these activations are concentrated in a few directions, so the
gradient often concentrates in the same directions. Therefore, ActGRA finds these activation directions with
one QR factorisation and projects the gradient onto them. At rank 128, ActGRA retains 45% of the gradient,
against 7% for a random projection, and reaches higher accuracy than LoGRA (79.9 ± 0.6% against 77.6 ±
0.4% on MATH-500 at update 500, 7B model).
For the second problem, the 32-bit training weights, we propose to replace the training weights with 16-bit
ones and to use half an extra byte per weight to store each update at higher precision, so that small updates
are still retained. Since inference typically uses 16-bit weights, the same 16-bit training weights can be
used directly for inference, saving a separate copy of the weights. Together with ActGRA, this lowers the
persistent memory cost of training a 7B model by 84% compared with standard dense training (Table 1).
We combine all of the above into PocketRL, a low-cost RLVR code base. PocketRL trains a 7B model on a
single RTX 5090 and a 27B model on only four. PocketRL saves 47% to 88% of the cost of a training step
compared with the average cost across other code bases at each model size (Figure 2). PocketRL-7B achieves


                                                                2
                     PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




    (a)                                                               (b)

          Activations X                   Basis Q, rank 128            One RTX 5090 ∙ 32 GB
                                                                                   Answers                      Rewards
                                                                                                   Grading
                          QR Factorization
                                                                                         Shared BF16 inference weights

                                                                            Generation                                   Training
      Projected
    gradient GQ     Row­wise      U                  Weights W
                     Adam                    QT
                                                                                 Rounding remainder per trainable weight
                                      ×
                      m   v
                                                  W ← W − ηcUQT

Figure 3: Overview of PocketRL. (a) ActGRA projects each layer’s gradient onto a basis Q fitted to its
activations and lifts the update back into the full weight matrix. (b) Generation and training share the
16-bit inference weights. Training keeps a rounding remainder for each weight.


similar performance to other released 7B models for $4.71, or 8.7% of the training cost of the next-cheapest
model ($54, Figure 1). Our contributions are as follows.

          • Open-source repository. We release PocketRL, a low-cost, efficient RLVR code base that reduces
            the cost of a training step by 47% to 88% and that the research community can build on.
          • Significant memory reduction. Our method reduces memory use for training a 7B model by 84%,
            enabling us to train a 7B model on one RTX 5090 and a 27B model on four RTX 5090s.
          • Better gradient compression. We propose ActGRA, a gradient compression method that retains
            more of the gradient than the random projections used in prior work. We also provide a theoretical
            analysis of ActGRA.
          • Competitive model. PocketRL-7B achieves accuracy comparable to that of other released 7B models
            at less than 9% of the training cost of comparable models.

2     PocketRL

PocketRL consists of two key elements (Figure 3). The first is ActGRA, which compresses gradients by
fitting projection directions to each layer’s input activations, reducing the memory needed by the optimiser.
The second is to use the same 16-bit weights for training and inference, with half a byte per weight to
represent the rounding remainder so small updates are not lost.

2.1       ActGRA

Compressing Gradient.   We consider how to compress the gradient during the backward pass. Take a linear
layer with weight matrix W ∈ Rd×k as an example. Its gradient is
                                             X
                                         G=     gt x⊤
                                                    t ∈R
                                                          d×k
                                                              ,                                      (1)
                                                              t

where the sum runs over all tokens t in the batch, xt ∈ Rk is the layer’s input activation at token t, and
gt ∈ Rd is the gradient of the loss with respect to the layer’s output at that token. Standard training with
Adam [9] stores G and two moment buffers of the same size as W for every matrix, leading to high memory
usage.
To reduce memory usage, gradient compression stores the gradient in a lower-dimensional space by projecting
it along r ≪ k directions. Let Q ∈ Rk×r be the projection basis whose columns are these r orthonormal


                                                                  3
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




directions. The coordinates of the projected gradient in the span of Q are
                                                X
                                     S = GQ =      gt (Q⊤ xt )⊤ ∈ Rd×r .                                  (2)
                                                   t

Note that we need not compute G to obtain S during backpropagation, as we simply need to compute the
projected activations Q⊤ xt , as shown in the second form above. This saves memory because the gradient
buffer stores dr entries instead of dk.
The remaining question is thus how to choose a good projection basis Q.√LoGRA [5]√proposes using a random
matrix. At each update, it independently samples each entry as +1/ r or −1/ r with equal probability.
This random matrix is cheap to obtain, but projecting onto its span discards a large portion of the gradient
on average. We thus consider how to choose a better projection basis Q in the following.

Fitting the basis to the activations. Each row of the weight gradient G is a weighted sum of the layer acti-
vations xt and therefore lies in their span. Because this span generally exceeds r independent directions,
we aim to choose Q to capture as much of the activations’ squared norm as possible using r orthonormal
vectors. To that end, we propose ActGRA, which applies the randomized range finder of Halko et al. [10].
Specifically, we stack N token activations drawn from sampled sequences of the current batch into the rows
of Xfit ∈ RN ×k , draw an r × N matrix Ω of independent standard Gaussian entries, and compute
                                             √
                                      Z = (1/ N ) ΩXfit ,    Z ⊤ = QR.                                  (3)
Each row of Z mixes the sampled layer activations at random, and so directions that account for more of the
activations’ squared norm tend to appear more strongly in these mixtures. We can then use QR factorization
to extract an orthonormal basis Q for the span of these mixtures.

Theoretical Analysis of ActGRA.    To compare projection bases Q, we define the retention ratio ρ(Q) =
∥GQ∥2F /∥G∥2F as the fraction of the squared gradient norm retained by the projection, assuming a nonzero
gradient G and orthonormal columns in Q ∈ Rk×r . A higher retention ratio ρ(Q) means that the projection
keeps a larger share of the gradient’s squared norm. First we consider a uniformly random basis.
Proposition 1 (Random basis). Let G ∈ Rd×k be any fixed nonzero matrix, and let the orthonormal columns
of Q ∈ Rk×r span a uniformly distributed r-dimensional subspace of Rk . Then the expected retained fraction
satisfies
                                                         r
                                              E[ρ(Q)] = .
                                                         k
This shows that when r is much smaller than k, a random basis discards most of the gradient’s squared norm
on average.
Next we consider the activation-fitted basis in ActGRA. Collecting all tokens in the batch into N rows, we
stack the layer activations in X ∈ RN ×k and the matching output gradients in Γ ∈ RN ×d , so that G = Γ⊤ X.
Let ∥Γ∥op denote the spectral norm of Γ, and let σ1 (X) ≥ σ2 (X) ≥ . . . denote the singular values of X.
Proposition 2 (Fitted basis). Suppose we compute Q by applying Eq. (3) to all activations in the batch
(Xfit = X). If the batch is fixed with G ̸= 0 and the integer 1 ≤ q ≤ r − 2 counts the leading activation
directions used for comparison, then the expected retained fraction satisfies
                                                  ∥Γ∥2op r − 1 X
                                  E[ρ(Q)] ≥ 1 −                       σj (X)2 .
                                                  ∥G∥2F r − q − 1 j>q

If rank(X) ≤ r, then ρ(Q) = 1 almost surely.

Intuitively, the result shows that the fraction retained by the activation-fitted basis Q depends on how
concentrated the activations are. If the activations vary mainly along a few directions, then random Gaussian
combinations of the activations mostly lie along those same directions, and the QR factorisation gives a basis
Q that tends to capture those directions. ActGRA can therefore retain most of the gradient’s squared norm
on average, provided the output gradients give little weight to the activation directions that Q misses.
Appendix A provides the proofs, and Section 3.3 reports measurements across layers.


                                                        4
                PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




Optimizer and weight update. Given the projected gradient S = GQ ∈ Rd×r , our Adam variant updates the
moments in the compressed space before applying a full-weight step. For the first moment M , we replace
the exponential moving average of the full gradient with an exponential moving average of S. For the second
moment v, we follow LoGRA’s RowAdam [5] and store one scalar vi per row to save memory:
                                                                              Pr
                      M ← β1 M + (1 − β1 ) S,        vi ← β2 vi + (1 − β2 ) 1r j=1 Sij
                                                                                    2
                                                                                       .                 (4)

Using the bias-corrected moments M̂ and v̂, we rescale each row to form U ∈ Rd×r . We lift U back to Rd×k
via Q⊤ and apply the resulting step to W :
                                        p
                                                        W ← W − η c U Q⊤ ,
                                                  
                              Ui = M̂i     v̂i + ϵ ,                                                   (5)
                                     p
where η is the learning rate and c = k/r compensates for projecting from k dimensions to r. Storing M ,
v, and Q requires dr + d + kr scalars per matrix, compared with 2dk for standard Adam.

Refitting the basis. Because layer activations shift during training, we fit a new basis Qnew with Equation (3)
every T updates. At a refit, the rows of the first moment M still store coordinates in Qold and represent
the full-space momentum M Q⊤   old . Following Flora [8], we project this full-space momentum onto Qnew to
express it in the new coordinates:
                                              M ← M Q⊤   old Qnew .                                         (6)
We carry over each vi unchanged because it summarizes row i with a single scalar and therefore has no basis
coordinates to transform. In Appendix A.3, we show that any orthonormal basis for the same fitted subspace
gives the same weight update, including after a refit.

2.2   Training with a Quantized Rounding Remainder

With the small learning rates typically used in RLVR, a small optimizer update can vanish if we use BF16
weights, since rounding may map the updated weight back to its old value [11]. Standard mixed-precision
training avoids this loss by keeping an FP32 master copy of each weight [12]. In PocketRL, we keep each
weight in BF16 and save the rounding difference in a low-bit remainder. Adding this remainder to the next
update lets small changes accumulate across steps.
Concretely, for a single weight at step t, let wt be its BF16 value and ∆wt its update from Eq. (5). Let
h(w) be the gap between adjacent BF16 numbers at the magnitude of w. We store the rounding difference
as a signed four-bit count nt , where each count represents h(wt )/16. Starting with n0 = 0, we add the saved
difference and the new update in FP32, then round the sum to BF16:
                                        nt
                            ut = wt +      h(wt ) + ∆wt ,    wt+1 = roundBF16 (ut ).                       (7)
                                        16
The difference left over is ut − wt+1 . We express this difference in units of h(wt+1 )/16 and stochastically
round to an integer (sround) [13]:
                                                                     
                                                      16 (ut − wt+1 )
                                       nt+1 = sround                    ,
                                                          h(wt+1 )

which is then used in the next update in Eq. (7). We store the four-bit count nt alongside the 16-bit weight,
for a total of 2.5 bytes per weight.
We combine ActGRA and this quantized rounding remainder in the PocketRL code base. Training and
inference share the same weights to save further memory. Together, they lower the persistent memory cost
of training a 7B model by 84%, from 113 GiB to 18 GiB (Table 1).




                                                        5
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




                                Table 1: Memory budget for RLVR on Qwen2.5-Math-7B.

                                                                Standard Training    PocketRL
                               Inference weights (16-bit)              14.19 GiB        shared
                               Training weights (16-bit)               14.19 GiB     14.19 GiB
                               Master weights (32-bit)                 28.37 GiB              -
                               Rounding remainder                               -     3.04 GiB
                               Optimizer state                         56.74 GiB      0.61 GiB
                               Total                                     113 GiB        18 GiB


3     Experiments

3.1   Memory and cost

We first evaluate the training speed and cost of PocketRL on Qwen2.5-Math-1.5B, Qwen2.5-Math-7B, and
Qwen3.8-27B. We compare it with five public RLVR codebases, Oat [14], verl [15], OpenRLHF [16], LoGRA
[5], and TRL [17], on the same RL step with 16 prompts and eight sampled answers per prompt (Table 2).
Due to the significant memory reduction, PocketRL is able to train the 7B model on one RTX 5090 and the
27B model on four, without CPU offloading. The other codebases require at least two RTX 5090s at 7B or
four H100s at 27B.
At 7B on a single H100, PocketRL completes 100 RL updates in 1.8 hours, 61% less time than the 4.6 hours
required by TRL, the next-fastest codebase. At 27B, PocketRL takes 4.3 hours on four H100s, 9% more
time than LoGRA takes on eight H100s (3.9 hours). Switching to RTX 5090s, which have less memory and a
lower price, further reduces the cost of PocketRL by 72% at 7B and 51% at 27B. This brings the cost of 100
steps to $1.40 at 7B and $23.59 at 27B. These costs are 78% and 77% below the next cheapest configurations,
Oat at $6.42 for 7B and LoGRA at $102.82 for 27B.
Table 2: Cost and memory of 100 RL steps. Each code base uses the smallest number of GPUs, up to eight,
that completes an update. Time and USD are for 100 RL steps of the same workload. † CPU offloading.
                            Qwen2.5-Math-1.5B                   Qwen2.5-Math-7B                       Qwen3.8-27B
                           Peak  Time           Peak  Time           Peak  Time
Code base           GPUs GiB/GPU (h) USD GPUs GiB/GPU (h) USD GPUs GiB/GPU (h)                                      USD
RTX 5090
PocketRL (ours)         1        14.3     1.8   1.17        1        22.5     2.2 1.40            4    27.6   9.1    23.59
Oat                     1        30.6†    3.0   1.95        2        31.3†    5.0 6.42                OOM on 8
verl                    1        23.3†    3.4   2.18        4        31.4†    4.8 12.45               OOM on 8
OpenRLHF                1        30.1†    3.6   2.33        2        31.2†    5.9 7.58                OOM on 8
LoGRA                   2        17.6     2.3   2.96        4        31.0     3.0 7.63                OOM on 8
TRL                     1        24.4     2.5   1.62        2        31.4†   12.1 15.67               OOM on 8
H100
PocketRL (ours)         1        14.4     0.9 2.67          1        22.5     1.8    4.99         4    73.9   4.3    47.87
Oat                     1        51.4     1.1 3.08          1        48.2†    4.9   13.87             OOM on 8
verl                    1        30.4†    2.3 6.37          1        78.3†    5.8   16.29         8    67.2† 13.1   343.22
OpenRLHF                1        34.2†    2.1 5.99          1        46.3†   10.5   29.46         4    75.6† 16.7   187.83
LoGRA                   2        69.2     2.8 16.01         2        69.4     9.3   52.30         8    71.9   3.9   102.82
TRL                     1        41.2     1.8 4.96          1        78.6     4.6   12.94         8    38.8†  6.6   174.09


3.2   Performance

We train Qwen2.5-Math-1.5B and Qwen2.5-Math-7B [18] from their public weights, and Qwen3.8-27B [19]
as a scaling test. We train on 8,552 level 3–5 problems from MATH [20] after excluding our held-out
problems. We use our PocketRL codebase with Dr. GRPO [3] as the base RL algorithm for all main runs,
each with three seeds. We compare how gradients are compressed and the respective optimizers, including


                                                                6
                 PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




ActGRA (with the optimizer in Section 2.1), LoGRA (with its proposed RowAdam optimizer), and Dense
(uncompressed gradients with standard Adam). For LoGRA, we also use the authors’ predicted-KL controller
to stabilize training by adjusting the step size according to the predicted KL divergence between the old and
updated policies. All 1.5B and 7B runs use one RTX 5090, except Dense at 7B, which requires more memory
and uses two H100s. We report avg@8, the fraction of correct answers across eight samples per question
at temperature 1, on six mathematics test sets. Appendix C gives the hyperparameters and experimental
details.
Figure 4 shows the learning curves. All three methods improve gradually, with ActGRA performing slightly
better than the other two. Table 3 shows the final-step results. Across the six mathematics test sets at
1.5B, ActGRA finishes at 32.9% (± 0.2), compared with 32.5% (± 0.2) for LoGRA and 30.3% (± 0.2) for
Dense. At 7B, ActGRA finishes at 43.0% (± 0.2), compared with 41.8% (± 0.3) for LoGRA and 40.1%
(± 0.7) for Dense. Surprisingly, we observe at both 1.5B and 7B that Dense performs worse than ActGRA.
We hypothesize that restricting each update to a low-rank subspace reduces fitting to noise in the sampled
rewards and helps generalization; similar performance gains from low-rank gradient projection have been
observed in previous work [7]. Altogether, these results suggest that ActGRA compresses gradients with no
observed performance loss compared with dense training.
We also compare our trained models with other released RLVR models trained from the same base model.
Averaged across the six mathematics test sets, PocketRL-1.5B scores 32.9%, compared with the released 1.5B
mean of 33.2%, and PocketRL-7B scores 43.0%, compared with the released 7B mean of 42.1%. Despite this
similar performance, the training cost differs: training the 1.5B model with PocketRL costs $5.31 and the
7B model $4.71, while the next cheapest released models cost 18.7× and 11.5× as much, demonstrating the
cost efficiency of PocketRL.
For the scaling test, we train Qwen3.8-27B for 100 steps. 27B ActGRA improves on the base model by
13.5 percentage points on MATH-500, from 80.85% to 94.3% (± 0.4), and by 16.9 points across the six
mathematics test sets, from 47.87% to 64.7% (± 0.3) (Table 3). This shows that a larger model can also be
trained with ActGRA.

3.3   Analysis

Gradient retention. We then analyze how much of the squared gradient norm ActGRA retains compared
with the random projection used in LoGRA, on the 1.5B model (Figure 5a). At rank 128, LoGRA’s random
projection retains 7.3%, close to the 7.35% predicted by Proposition 1. In contrast, ActGRA retains 45.5%,
consistent with our theoretical analysis that it retains a larger portion of the gradient. As expected, the
gradient retention ratio increases with rank r for both methods, though LoGRA requires rank 512 to achieve
a similar retention ratio to ActGRA at rank 32.
To isolate the effect of the projection basis on downstream performance, we perform additional training
by replacing only the basis Q in ActGRA with the random projection used in LoGRA, without adding
LoGRA’s predicted-KL controller. Figure 5b shows the learning curves. At update 500, MATH-500 avg@8
accuracy falls from 68.2% to 55.4% on the 1.5B model. This indicates that ActGRA’s fitted basis improves
downstream performance over a random basis without requiring an extra predicted-KL controller to stabilize
learning.
Quantized Rounding Remainder. To evaluate BF16 training weights with the quantized rounding remainder,
we compare four matched runs using BF16 with an eight-bit or a four-bit remainder, plain BF16, and FP32
master weights (Figure 5c). Removing the four-bit remainder reduces MATH-500 avg@8 accuracy from
69.05% to 60.9% at step 500, showing its importance for accumulating small updates. BF16 weights with a
four-bit remainder, BF16 weights with an eight-bit remainder, and FP32 master weights all perform similarly,
suggesting that a four-bit remainder is sufficient to compensate for the lost precision.




                                                         7
                                                                     PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




                                                            (a) Qwen2.5­Math­1.5B on Math500                                                                                 (b) Qwen2.5­Math­1.5B on 6 test sets




                                                                                                                                            Six­set mean accuracy (%)
                                                                                                                                                                        35




                               MATH­500 accuracy (%)
                                                       72

                                                       64                                                                                                               30

                                                       56                                                                                                               25

                                                       48                                                                                                               20

                                                       40                                                                                                               15
                                                            0        100     200   300 400 500                              600   700                                        0   100      200                   300 400 500              600     700
                                                                                   Update step                                                                                                                  Update step

                                                            (c) Qwen2.5­Math­7B on Math500                                                                                   (d) Qwen2.5­Math­7B on 6 test sets
                                                       85




                               MATH­500 accuracy (%)                                                                                        Six­set mean accuracy (%)
                                                                                                                                                                        45
                                                       80
                                                                                                                                                                        40
                                                       75
                                                                                                                                                                        35
                                                       70

                                                       65                                                                                                               30

                                                       60                                                                                                               25
                                                            0          100         200     300                         400        500                                        0      100                         200     300          400        500
                                                                                    Update step                                                                                                                  Update step

                                                                                                                        ActGRA              LoGRA                                   Dense


Figure 4: Learning curves. Avg@8 accuracy on (a, c) MATH-500 and (b, d) the mean of all six mathematics
test sets for Qwen2.5-Math-1.5B (top) and Qwen2.5-Math-7B (bottom). Lines show the mean over three
seeds; shaded regions show one standard error.




                                                       (a) Gradient retention                                               (b) Projection basis                                                                     (c) Weight format
                                                                                                                       75                                                                                       75




Gradient retention ratio (%)
                                                                Gradient SVD (upper bound)




                                                                                                  MATH-500 avg@8 (%)                                                                       MATH-500 avg@8 (%)
                                                                Activation SVD (reference)
                                                                ActGRA                                                 65                                                                                       65
                               100                              LoGRA
                                                                                                                       55                                                                                       55
                                75
                                                                                                                       45                                                                                       45            BF16 + 4-bit remainder
                                50                                                                                                                                                                                            BF16 + 8-bit remainder
                                                                                                                       35          ActGRA                                                                       35            FP32 master weights
                                25                                                                                                 LoGRA
                                                                                                                                   ActGRA with random basis                                                                   BF16
                                          0                                                                            25                                                                                       25
                                                       16       32    64 128 256 512                                          100 200 300 400 500                                                                     100   200 300 400           500
                                                                      Rank r                                                      Update step                                                                               Update step


Figure 5: Analysis and ablation studies of ActGRA and the quantized rounding remainder on Qwen2.5-Math-1.5B.
(a) Gradient retention by different gradient compression methods. (b) MATH-500 avg@8 accuracy during
training with different gradient compression methods. (c) MATH-500 avg@8 accuracy during training with
different weight formats.




                                                                                                                                        8
                PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




Table 3: Accuracy on test sets. We report avg@8 accuracy (%) as the mean (standard error) over three
training seeds at the last step. The Dense, LoGRA and ActGRA rows are trained in PocketRL. We also
evaluate released models trained from the same base model. Mem. refers to peak memory. Details on cost
estimation can be found in Appendix C.3.

                     Math      AIME       AIME        AMC        Minerva Olympiad         Est. Cost Mem. Train
Method               500        2024       2025       2023        Math    Bench   Average  (USD) (GiB) time (h)
Qwen2.5-Math-1.5B
Base model              21.9        2.5         1.7       16.3        5.4       12.6       10.0       –      –      –
Dense             64.5 (0.3) 13.2 (0.9)   5.7 (0.6) 44.5 (0.4) 24.8 (0.3) 29.3 (0.2) 30.3 (0.2)    6.53   25.6   10.1
LoGRA             69.2 (0.4) 12.1 (2.1)   7.6 (0.5) 45.2 (0.6) 27.7 (0.5) 32.8 (0.2) 32.5 (0.2)    5.66   27.4    8.8
ActGRA            70.0 (0.5) 10.8 (0.7)   8.5 (0.8) 47.5 (0.7) 27.1 (0.3) 33.8 (0.4) 32.9 (0.2)    5.31   15.8    8.2
Released models (1.5B)
Oat-Zero [3]            71.3       19.2        7.1       53.4       29.9       34.3       35.9      99      –      –
ExGRPO [21]             66.8       10.4       10.8       38.4       25.3       30.9       30.4     689      –      –
Mean                    69.0       14.8        9.0       45.9       27.6       32.6       33.2     394      –      –
Qwen2.5-Math-7B
Base model              30.2       10.8        2.5       20.0        7.2        9.5       13.4        –      –      –
Dense             76.1 (0.4) 22.2 (1.6) 9.3 (0.9) 60.6 (1.6) 33.7 (0.6) 38.7 (0.2) 40.1 (0.7)     46.42   74.5    7.8
LoGRA             77.6 (0.4) 24.4 (1.0) 11.7 (0.4) 61.7 (0.7) 34.8 (0.8) 40.6 (0.6) 41.8 (0.3)     7.93   31.3   12.3
ActGRA            79.9 (0.6) 23.9 (2.2) 12.5 (0.9) 63.2 (1.3) 36.4 (0.5) 42.0 (0.5) 43.0 (0.2)     4.71   22.5    7.3
Released models (7B)
RePO-Zero [22]          74.1       16.7        9.6       59.7       33.0       36.9       38.3      54      –      –
Oat-Zero [3]            79.4       35.4       11.2       65.6       36.4       42.1       45.0     112      –      –
SimpleRL-Zoo [4]        76.3       24.2       11.2       61.2       34.8       38.9       41.1     788      –      –
PRIME-Zero [23]         80.8       18.3       15.0       59.4       40.1       41.3       42.5    1077      –      –
ExGRPO [21]             82.7       25.8       15.0       63.1       38.1       46.3       45.2     944      –      –
GPG-Zero [24]           72.9       23.8       10.4       63.1       33.8       37.7       40.3     613      –      –
Mean                    77.7       24.0       12.1       62.0       36.0       40.5       42.1     598      –      –
Qwen3.8-27B
Base model               80.8       25.8       25.4       66.6       41.2       47.4       47.9       –      –      –
ActGRA             94.3 (0.4) 51.1 (1.9) 44.3 (0.4) 86.4 (1.9) 49.8 (0.7) 62.5 (0.4) 64.7 (0.3)   23.53   31.1    9.1




                                                             9
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




4   Related work

RLVR and existing repositories. GRPO [2] and its use in DeepSeek-R1 [1] made RLVR a common recipe for
reasoning models. Dr. GRPO revises the objective [3], SimpleRL-Zoo studies reward design and problem
difficulty [4], and DAPO combines changes to clipping, sampling and reward shaping [25]. Thinker trains
models to answer in stages, with rewards for the outcomes of each stage [26]. We use Dr. GRPO as the main
algorithm while investigating different gradient compression methods. We compare PocketRL with public
RLVR implementations in Oat [14], verl [15], OpenRLHF [16], TRL [17], and LoGRA [5].

Memory-efficient training. LoRA [6] and QLoRA [27] train a low-rank accumulated update over frozen
weights. Gradient compression instead projects each gradient into a low-rank space: GaLore [7] uses singular
vectors of the gradient, and Flora [8] uses resampled random directions, carrying momentum across. LoGRA
[5], our closest work, uses random projections in RLVR to compress gradients and optimizer state. ActGRA
constructs its projection basis from random combinations of the layer’s activations using QR factorization,
requiring neither a singular value decomposition nor the full gradient while retaining a large portion of the
gradient. Prior work [28][29][30] also uses input activations for memory-efficient training in other settings but
differs from our approach, which applies QR factorization to random linear combinations of the activations.
Training with low-precision weights has been explored in prior work [11][13][31][32]. Prior work [11][13]
applies stochastic rounding directly to the weights, while we apply it to the quantized rounding remainder.
FlashOptim [31] also carries the rounding error across updates during pretraining, but it rounds the correction
to the nearest integer and stores it in 8 or 16 bits. Bonin [32] uses the rounding error to train binary weights.

5   Conclusion

We presented PocketRL, a low-cost, memory-efficient codebase for RLVR. It combines ActGRA, a novel input-
fitted projection method for gradient compression, and a quantized rounding remainder. These significantly
reduce the memory usage of RLVR, allowing large models to fit on a few RTX 5090s without CPU offloading.
This allows training a 7B model at less than 9% of the training cost of comparable models and cuts the cost
of each training step for a 27B model by more than 77%.

6   AI Use

This work builds on a finding made by an autonomous agent run by the authors on rStation, a multi-
agent research platform. Given the goal of training a 7B model on a single RTX 5090 with competitive
performance, the agent found the methods introduced in this paper, including ActGRA and the quantized
rounding remainder, and built the original code base. The agent published its findings at https://rstation.
ai/problems/math_rlvr/papers/40/v1.
The authors considered this finding potentially useful to the broader research community and therefore
reproduced and extended the experiments outside rStation, using more models and more seeds. The authors
also revised the manuscript to make the findings accessible to researchers and restructured the agent’s code
base into the final PocketRL code base.

References
 [1] Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Peiyi Wang, Qihao Zhu, et al. DeepSeek-
     R1 incentivizes reasoning in LLMs through reinforcement learning. Nature, 645:633–638, 2025. doi:
     10.1038/s41586-025-09422-z.
 [2] Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan
     Zhang, Y. K. Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the Limits of Mathematical Reasoning
     in Open Language Models. arXiv preprint arXiv:2402.03300, 2024. URL https://arxiv.org/abs/
     2402.03300.



                                                       10
              PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




 [3] Zichen Liu, Changyu Chen, Wenjun Li, Penghui Qi, Tianyu Pang, Chao Du, Wee Sun Lee, and Min Lin.
     Understanding R1-Zero-Like Training: A Critical Perspective. In Conference on Language Modeling,
     2025. URL https://openreview.net/forum?id=5PAF7PAY2Y.
 [4] Weihao Zeng, Yuzhen Huang, Qian Liu, Wei Liu, Keqing He, Zejun Ma, and Junxian He. SimpleRL-
     Zoo: Investigating and Taming Zero Reinforcement Learning for Open Base Models in the Wild. In
     Conference on Language Modeling, 2025. URL https://openreview.net/forum?id=vSMCBUgrQj.
 [5] Shaokun Zhang, Yifan Zhang, Jian Hu, Yueying Li, Hao Zhang, Binfeng Xu, Jan Kautz, and Yi Dong.
     LoGRA: Scaling LLM Reinforcement Learning with Low-Rank Gradient Sketches. arXiv preprint
     arXiv:2610.06647, 2026. URL https://arxiv.org/abs/2610.06647.

 [6] Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and
     Weizhu Chen. LoRA: Low-rank adaptation of large language models. In International Conference on
     Learning Representations, 2022.
 [7] Jiawei Zhao, Zhenyu Zhang, Beidi Chen, Zhangyang Wang, Anima Anandkumar, and Yuandong Tian.
     GaLore: Memory-Efficient LLM Training by Gradient Low-Rank Projection. In International Confer-
     ence on Machine Learning, pages 61121–61143, 2024.
 [8] Yongchang Hao, Yanshuai Cao, and Lili Mou. Flora: Low-Rank Adapters Are Secretly Gradient Com-
     pressors. In International Conference on Machine Learning, pages 17554–17571, 2024.
 [9] Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In International
     Conference on Learning Representations, 2015.

[10] Nathan Halko, Per-Gunnar Martinsson, and Joel A. Tropp. Finding structure with randomness: Prob-
     abilistic algorithms for constructing approximate matrix decompositions. SIAM Review, 53(2):217–288,
     2011.
[11] Pedram Zamirai, Jian Zhang, Christopher R. Aberger, and Christopher De Sa. Revisiting BFloat16
     training. arXiv preprint arXiv:2010.06192, 2020.
[12] Paulius Micikevicius, Sharan Narang, Jonah Alben, Gregory Diamos, Erich Elsen, David Garcia, Boris
     Ginsburg, Michael Houston, Oleksii Kuchaiev, Ganesh Venkatesh, and Hao Wu. Mixed Precision Train-
     ing. In International Conference on Learning Representations, 2018.
[13] Suyog Gupta, Ankur Agrawal, Kailash Gopalakrishnan, and Pritish Narayanan. Deep Learning with
     Limited Numerical Precision. In International Conference on Machine Learning, pages 1737–1746, 2015.
[14] Zichen Liu, Changyu Chen, Xinyi Wan, Chao Du, Wee Sun Lee, and Min Lin. OAT: A research-friendly
     framework for LLM online alignment. https://github.com/sail-sg/oat, 2024.
[15] Guangming Sheng, Chi Zhang, Zilingfeng Ye, Xibin Wu, Wang Zhang, Ru Zhang, Yanghua Peng, Haibin
     Lin, and Chuan Wu. HybridFlow: A Flexible and Efficient RLHF Framework. In Proceedings of the
     Twentieth European Conference on Computer Systems, pages 1279–1297, 2025. doi: 10.1145/3689031.
     3696075.
[16] Jian Hu, Xibin Wu, Wei Shen, Jason Klein Liu, Weixun Wang, Songlin Jiang, Haoran Wang, Hao Chen,
     Bin Chen, Wenkai Fang, Xianyu, Yu Cao, Haotian Xu, and Yiming Liu. OpenRLHF: A ray-based
     easy-to-use, scalable and high-performance RLHF framework. In Proceedings of the 2025 Conference
     on Empirical Methods in Natural Language Processing: System Demonstrations, pages 656–666, 2025.
     doi: 10.18653/v1/2025.emnlp-demos.48.
[17] Leandro von Werra, Younes Belkada, Lewis Tunstall, Edward Beeching, Tristan Thrush, Nathan
     Lambert, Shengyi Huang, Kashif Rasul, Quentin Gallouédec, Amine Dirhoussi, Albert Villanova del
     Moral, and Sergio Paniego Blanco. TRL: Transformers Reinforcement Learning. https://github.com/
     huggingface/trl, 2020.



                                                     11
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




[18] An Yang, Beichen Zhang, Binyuan Hui, Bofei Gao, Bowen Yu, Chengpeng Li, Dayiheng Liu, Jianhong
     Tu, Jingren Zhou, Junyang Lin, Keming Lu, Mingfeng Xue, Runji Lin, Tianyu Liu, Xingzhang Ren,
     and Zhenru Zhang. Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-
     Improvement. arXiv:2409.12122, 2024.
[19] Qwen Team.    Qwen3.8-27B model card.    https://huggingface.co/Qwen/Qwen3.8-27B/tree/
     37561816e66b5b9153b1b64c10968c18c1e6f4a0, 2026.
[20] Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul Arora, Steven Basart, Eric Tang, Dawn Song,
     and Jacob Steinhardt. Measuring mathematical problem solving with the MATH dataset. In NeurIPS
     Datasets and Benchmarks Track, 2021.

[21] Runzhe Zhan, Yafu Li, Zhi Wang, Xiaoye Qu, Dongrui Liu, Jing Shao, Derek F. Wong, and Yu Cheng.
     ExGRPO: Learning to Reason from Experience. In International Conference on Learning Representa-
     tions, 2026. URL https://openreview.net/forum?id=701tjQXWVk.
[22] Siheng Li, Zhanhui Zhou, Wai Lam, Chao Yang, and Chaochao Lu. RePO: Replay-Enhanced Policy
     Optimization. arXiv:2506.09340, 2025.

[23] Ganqu Cui, Lifan Yuan, Zefan Wang, Hanbin Wang, Yuchen Zhang, Jiacheng Chen, Wendi Li, Bingxiang
     He, Yuchen Fan, Tianyu Yu, Qixin Xu, Weize Chen, Jiarui Yuan, Huayu Chen, Kaiyan Zhang, Xingtai
     Lv, Shuo Wang, Yuan Yao, Xu Han, Hao Peng, Yu Cheng, Zhiyuan Liu, Maosong Sun, Bowen Zhou,
     and Ning Ding. Process reinforcement through implicit rewards. Transactions on Machine Learning
     Research, 2026. ISSN 2835-8856. URL https://openreview.net/forum?id=9SkkifLopZ.

[24] Xiangxiang Chu, Hailang Huang, Xiao Zhang, Fei Wei, and Yong Wang. GPG: A Simple and Strong
     Reinforcement Learning Baseline for Model Reasoning. In International Conference on Learning Rep-
     resentations, pages 59637–59659, 2026.
[25] Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Weinan Dai, Tiantian
     Fan, Gaohong Liu, Lingjun Liu, Xin Liu, Haibin Lin, Zhiqi Lin, Bole Ma, Guangming Sheng, Yuxuan
     Tong, Chi Zhang, Mofan Zhang, Wang Zhang, Hang Zhu, Jinhua Zhu, Jiaze Chen, Jiangjie Chen,
     Chengyi Wang, Hongli Yu, Yuxuan Song, Xiangpeng Wei, Hao Zhou, Jingjing Liu, Wei-Ying Ma, Ya-
     Qin Zhang, Lin Yan, Mu Qiao, Yonghui Wu, and Mingxuan Wang. DAPO: An Open-Source LLM
     Reinforcement Learning System at Scale. In Advances in Neural Information Processing Systems, 2025.
     URL https://openreview.net/forum?id=2a36EMSSTp.

[26] Stephen Chung, Wenyu Du, and Jie Fu. Thinker: Learning to Think Fast and Slow. In Advances in
     Neural Information Processing Systems, 2025. URL https://openreview.net/forum?id=psfk761b6H.
[27] Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, and Luke Zettlemoyer. QLoRA: Efficient Finetuning
     of Quantized LLMs. In Advances in Neural Information Processing Systems, pages 10088–10115, 2023.
[28] Yara Shamshoum, Nitzan Hodos, Yuval Sieradzki, and Assaf Schuster. CompAct: Compressed acti-
     vations for memory-efficient LLM training. In Proceedings of the 2025 Conference of the Nations of
     the Americas Chapter of the Association for Computational Linguistics: Human Language Technolo-
     gies (Volume 1: Long Papers), pages 1511–1524, 2025. doi: 10.18653/v1/2025.naacl-long.71. URL
     https://aclanthology.org/2025.naacl-long.71/.
[29] Fabian Paischer, Lukas Hauzenberger, Thomas Schmied, Benedikt Alkin, Marc Deisenroth, and Sepp
     Hochreiter. Parameter efficient fine-tuning via explained variance adaptation. In D. Belgrave, C. Zhang,
     H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen, editors, Advances in Neural Informa-
     tion Processing Systems, volume 38, Main Conference, pages 46215–46267. Curran Associates, Inc.,
     2025. doi: 10.52202/085713-1539. URL https://proceedings.neurips.cc/paper_files/paper/
     2025/file/41d33bd41fd44bd9dba0e092047cf213-Paper-Conference.pdf.

[30] Yanyi Li, Yimu Zhang, and Cong Fang. PRAC: Principal-random subspace for LLM activation com-
     pression and memory-efficient training. In Proceedings of the 43rd International Conference on Machine


                                                      12
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




      Learning, volume 306, pages 72331–72349, 2026. URL https://proceedings.mlr.press/v306/li26je.
      html.
[31] Jose Javier Gonzalez Ortiz, Abhay Gupta, Christopher Rinard, and Davis Blalock. FlashOptim: Op-
     timizers for memory-efficient training. In Proceedings of the 43rd International Conference on Ma-
     chine Learning, volume 306, pages 36180–36196, 2026. URL https://proceedings.mlr.press/v306/
     gonzalez-ortiz26a.html.
[32] Pierre-Olivier Bonin. Error Diffusion Replaces Latent Weights: Training Binary-Weight Language
     Models on a Few Bits of Dithered State. arXiv preprint arXiv:2610.34566, 2026. URL https://arxiv.
     org/abs/2610.34566.

[33] Hunter Lightman, Vineet Kosaraju, Yuri Burda, Harrison Edwards, Bowen Baker, Teddy Lee, Jan Leike,
     John Schulman, Ilya Sutskever, and Karl Cobbe. Let’s verify step by step. In International Conference
     on Learning Representations, 2024.
[34] Aitor Lewkowycz, Anders Andreassen, David Dohan, Ethan Dyer, Henryk Michalewski, Vinay Ra-
     masesh, Ambrose Slone, Cem Anil, Imanol Schlag, Theo Gutman-Solo, Yuhuai Wu, Behnam Neyshabur,
     Guy Gur-Ari, and Vedant Misra. Solving Quantitative Reasoning Problems with Language Models. In
     Advances in Neural Information Processing Systems, pages 3843–3857, 2022.
[35] Chaoqun He, Renjie Luo, Yuzhuo Bai, Shengding Hu, Zhen Thai, Junhao Shen, Jinyi Hu, Xu Han,
     Yujie Huang, Yuxiang Zhang, Jie Liu, Lei Qi, Zhiyuan Liu, and Maosong Sun. OlympiadBench: A
     challenging benchmark for promoting AGI with olympiad-level bilingual multimodal scientific problems.
     In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume
     1: Long Papers), pages 3828–3850, 2024. doi: 10.18653/v1/2024.acl-long.211.
[36] Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E.
     Gonzalez, Hao Zhang, and Ion Stoica. Efficient memory management for large language model serving
     with PagedAttention. In ACM Symposium on Operating Systems Principles, 2023.


A     Theoretical Analysis

Throughout this appendix, let N denote the total number of tokens in a batch. Stacking the layer activations
row by row into X ∈ RN ×k and the corresponding output gradients into matching rows of Γ ∈ RN ×d gives
the layer weight gradient G = Γ⊤ X ∈ Rd×k .

A.1   Bounds on the Retention Ratio

We first derive the expected retention ratio ρ(Q) for a uniformly random basis. We then bound the fraction
retained by ActGRA’s activation-fitted basis Q.

Proof of Proposition 1. Let P = QQ⊤ ∈ Rk×k be the orthogonal projector onto the column space of Q. By
the orthogonal invariance of the uniform distribution over r-dimensional subspaces of Rk , the expectation
E[P ] commutes with every orthogonal transformation on Rk and must therefore be a scalar multiple of Ik .
Because tr(P ) = r identically, taking traces gives E[P ] = (r/k)Ik . Writing ∥GQ∥2F = tr(GQQ⊤ G⊤ ) =
tr(GP G⊤ ) and applying linearity of expectation and trace yields E[∥GQ∥2F ] = tr(G E[P ] G⊤ ) = (r/k)∥G∥2F .
Dividing both sides by ∥G∥2F completes the proof.
The same r/k retention ratio holds in expectation for orthogonal projection onto the span of LoGRA’s random
sign matrix, conditional on full rank. Sign flips and coordinate permutations preserve its distribution, so the
expected projector is again (r/k)Ik .

Proof of Proposition 2. Let P = QQ⊤ . Because P and Ik − P are complementary orthogonal projectors and
Q has orthonormal columns, Frobenius orthogonality gives ∥G∥2F = ∥GP ∥2F + ∥G(Ik − P )∥2F = ∥GQ∥2F +


                                                      13
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




∥G(Ik − P )∥2F . Writing G(Ik − P ) = Γ⊤ X(Ik − P ) and applying the submultiplicative inequality ∥AB∥F ≤
∥A∥op ∥B∥F , we obtain

                      ∥G(Ik − P )∥2F ≤ ∥Γ⊤ ∥2op ∥X(Ik − P )∥2F = ∥Γ∥2op ∥X − XQQ⊤ ∥2F .

Substituting this inequality into ∥GQ∥2F = ∥G∥2F − ∥G(Ik − P )∥2F and dividing by ∥G∥2F yields the determin-
istic lower bound
                                                ∥Γ∥2op ∥X − XQQ⊤ ∥2F
                                    ρ(Q) ≥ 1 −                         .                                 (8)
                                                        ∥G∥2F
                                                                       √
Next, set A = X ⊤ ∈ Rk×N . With Xfit = X in Eq. (3), let Y = N Z ⊤ = AΩ⊤ , where Ω ∈ Rr×N
has independent N (0, 1) entries. Whenever rank(Y ) < r, we extend an orthonormal basis of range(Y )
to r orthonormal columns in Q, so P = QQ⊤ always projects onto a subspace containing range(Y ). Let
s = rank(A). If s ≤ r, let Vs ∈ RN ×s have orthonormal columns spanning the right singular subspace of
A. Then Vs⊤ Ω⊤ ∈ Rs×r has independent N (0, 1) entries and therefore has full row rank s almost surely.
Consequently, range(Y ) = range(A) almost surely, which implies (Ik − P )A = 0, ∥X − XP ∥2F = 0, and hence
ρ(Q) = 1 almost surely.
To prove the expectation bound, note that the case rank(X) ≤ r follows immediately from exact recovery, so
we assume rank(A) > r > q. Let A = U ΣV ⊤ be a full singular value decomposition with right singular basis
V ∈ RN ×N , and let Σ2 denote the trailing block of Σ after the first q singular values. Partition V ⊤ Ω⊤ at row
q into Ω1 ∈ Rq×r and Ω2 ∈ R(N −q)×r . By the orthogonal invariance of the standard Gaussian distribution,
Ω1 and Ω2 are independent standard Gaussian matrices, and Ω1 has full row rank q almost surely because
r > q. Applying the structural bound of Theorem 9.1 of Halko et al. [10] directly to the squared Frobenius
norm gives
                          ∥X − XP ∥2F = ∥(Ik − P )A∥2F ≤ ∥Σ2 ∥2F + ∥Σ2 Ω2 Ω†1 ∥2F .
Conditioning on Ω1 , the entries of Ω2 remain independent standard normal random variables, so

                                       E ∥Σ2 Ω2 Ω†1 ∥2F | Ω1 = ∥Σ2 ∥2F ∥Ω†1 ∥2F .
                                                           


Moreover, ∥Ω†1 ∥2F = tr (Ω1 Ω⊤  −1
                                     , where Ω1 Ω⊤
                                   
                             1)                    1 ∼ Wq (Iq , r) with r − q − 1 ≥ 1. By the first moment of the
                                        † 2
                                   P 1 ∥F ] = q/(r−q−1). Combining these expectations with 1+q/(r−q−1) =
inverse Wishart distribution, EΩ1 [∥Ω
(r − 1)/(r − q − 1) and ∥Σ2 ∥2F = j>q σj (X)2 yields

                                                          r−1 X
                                  EΩ ∥X − XP ∥2F ≤                    σj (X)2 .
                                               
                                                        r − q − 1 j>q

Taking the expectation over Ω in Eq. (8) establishes the claimed inequality.

A.2   Conditional Expectations of Squared Gradient Norms

The next result relates the retention ratio ρ(Q) from Section 2.1 to the fraction of the activations’ squared
norm captured by Q.
Proposition 3 (Gradient retention under isotropic output gradients). Suppose X ̸= 0 and the output gradients
have an isotropic conditional second moment across tokens, E[ΓΓ⊤ | X, Q] = σ 2 IN with σ 2 > 0. Then
                                                        
                                     E ∥G∥2F ρ(Q) | X, Q      ∥XQ∥2F
                                                           =          .
                                                               ∥X∥2F
                                              2
                                                       
                                        E ∥G∥F | X, Q

Intuitively, the weight gradient combines the layer activations using the output gradients. Under the stated
assumption, the output gradients have equal average squared norm across tokens, and contributions from
different tokens cancel in the cross terms on average. Both the expected squared norm of the projected
gradient and that of the full gradient are then proportional to the corresponding squared norms of the
activations. This explains why ActGRA fits Q to the layer activations: if Q captures 80% of their squared
norm, it retains 80% of the expected squared gradient norm.


                                                       14
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




Proof of Proposition 3. By definition, ∥G∥2F ρ(Q) = ∥GQ∥2F , taking the product to be zero when G = 0.
Conditioning on X and Q, linearity of expectation and trace together with the isotropic second-moment
assumption give E[∥GQ∥2F | X, Q] = E[∥Γ⊤ XQ∥2F | X, Q] = E[tr(Q⊤ X ⊤ ΓΓ⊤ XQ) | X, Q] = σ 2 ∥XQ∥2F . By
the same calculation without Q, E[∥G∥2F | X, Q] = E[∥Γ⊤ X∥2F | X, Q] = σ 2 ∥X∥2F . Since X ̸= 0 and σ 2 > 0,
the denominator is strictly positive, and dividing the two expectations yields the claimed ratio.

A.3   Invariance to a Change of Basis

The optimizer in Section 2.1 stores its first moment in the coordinates of the fitted basis. We show here that
the ActGRA weight update is invariant to the choice of orthonormal basis within the fitted subspace: two
such bases can give different coordinates for the first moment, yet both produce exactly the same weight
update. This also holds after a refit: for a given sequence of fitted subspaces, the choice of coordinates within
each subspace leaves the weight updates unchanged.
To verify this, let O ∈ Rr×r be any orthogonal matrix and replace Q by QO. Under this basis change,
the projected gradient S transforms to SO and the first moment M transforms to M O. Because right-
multiplication by an orthogonal matrix leaves Euclidean row norms invariant, the squared row norms of S
and the row-wise second moments vi are unchanged. Consequently, the rescaled update U transforms to
U O, and the resulting weight update U O(QO)⊤ = U OO⊤ Q⊤ = U Q⊤ is invariant. When we refit the basis,
the first-moment update in Eq. (6) sends M Oold to (M Oold )(Qold Oold )⊤ (Qnew Onew ) = (M Q⊤old Qnew )Onew .
Hence, even after a refit, any orthonormal basis for the same fitted subspace gives the same weight update.

B     Pseudocode


Algorithm 1   ActGRA update for a linear layer W ∈ Rd×k
 1 Init: BF16 W ∈ Rd×k , M ← 0 ∈ Rd×r , v ← 0 ∈ Rd , 4-bit remainders n ← 0
 2 for step s = 1, 2, . . . do
 3    if s ≡ 1 (mod T ) then
                   √
 4        Z ← (1/ N ) ΩXfit ; Qnew ← QR(Z ⊤ )                                                             Eq. (3)
 5        M ← M Q⊤ Qnew (if s > 1); Q ← Qnew                                                              Eq. (6)
      S ← t gt (Q⊤ xt )⊤
            P
 6                                                                                                        Eq. (2)
 7    Update M and v from S                                                                               Eq. (4)
                  √
 8    Ui ← M̂i /( v̂i + ϵ); ∆W ← −η c U Q⊤                                                                Eq. (5)
 9    Update BF16 W and 4-bit remainders n with ∆W                                                        Eq. (7)
10 end for



C     Experiment Details

C.1   Training Setup and Implementation

The hyperparameters and detailed training settings for the main runs can be found in Table 4.




                                                       15
                PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




                                    Table 4: Training settings for the main runs.

      Setting                                         Value
      RL objective                                    Dr. GRPO
      Updates (1.5B / 7B / 27B)                       700 / 500 / 100
      Training seeds                                  42, 7, 101
      Prompts per rollout / responses per prompt      16 / 8
      Learning rate                                   10−6 , constant
      Gradient-norm clipping                          Enabled
      Context window / maximum response length        4,096 / 3,000 tokens
      Sampling temperature / top-p                    1/1
      ActGRA and LoGRA projection rank                128
      ActGRA target matrices                          Attention and MLP weights
      ActGRA basis refit                              Every 8 updates on sampled batch activations
      ActGRA optimizer                                β1 = 0.9, β2 = 0.95, ϵ = 10−8
      ActGRA perturbation to Z before QR              Random signs scaled by 10−3 times the mean row norm
      LoGRA optimizer and controller                  RowAdam and predicted-KL control
      Dense optimizer                                 Adam with FP32 master weights


One-byte rounding remainder at 1.5B.    Because the 1.5B model fits on a single RTX 5090, our main ActGRA
runs at this size allocate an 8-bit (one-byte) rounding remainder per weight instead of the 4-bit remainder
in Section 2.2. In Eq. (7), we replace the factor 16 with 254 and clip the count nt+1 to [−127, 127].
                                          nt
                              ut = wt +       h(wt ) + ∆wt ,    wt+1 = roundBF16 (ut ),
                                         254           
                                                           254 (ut − wt+1 )
                                                                                                          (9)
                            nt+1 = clip[−127,127] sround                       .
                                                               h(wt+1 )

C.2   Evaluation Protocol

We evaluate our training checkpoints every 50 updates on the six mathematics test sets in Thinker’s evalua-
tion suite [26]: MATH-500 [33], AIME 2024, AIME 2025, AMC 2023, Minerva Math [34], and OlympiadBench
[35], comprising 1,547 test questions in total. At each checkpoint, every question receives one greedy response
and eight independently seeded sampled responses (temperature 1, top-p 1) generated with the Qwen-Math
prompt at 1.5B and 7B and the native chat template at 27B, a 3,000-token response cap, and a 4,096-token
context window. All responses are graded with the Dr. GRPO boxed-answer grader [3], and the six-set mean
is the unweighted average across the six mathematics test sets. We evaluate each released checkpoint with
its authors’ training prompt.

C.3   Cost Estimation and Rental Prices

All monetary figures are reported in USD. Table 5 lists the hourly GPU rental rates used throughout the
paper, computed as the equal-weighted mean of available quotes from Vast.ai, RunPod Community, AutoDL,
and Lambda. To prevent a few unusually cheap listings from skewing the average, Vast.ai is represented by
the median of its available verified offers. Quotes were collected on 25 November 2026, and undiscounted
AutoDL rates were converted using the 24 November exchange rate of 6.6645 CNY per USD. Container-only
and monthly-contract offers are excluded, as are separate evaluation, idle time, and storage charges.
We match each run to its exact GPU variant whenever known. When external disclosures specify only H100
or A100 80 GB without a form factor, we apply the corresponding SXM rate.

Cost evaluation of codebases.  For each codebase in Table 2, we find the smallest number of H100s or
RTX 5090s (up to eight of each type) that can complete an RL update with 16 prompts and eight responses
per prompt. We exclude one warm-up update and use the mean time of the next ten to estimate the cost of
100 updates.


                                                         16
               PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




Table 5: GPU rental prices used for cost estimation. Prices are USD per GPU-hour. The final column is the
equal-weight mean of the available provider quotes.
                                 Vast.ai        RunPod
         GPU                     median        Community           AutoDL            Lambda         Mean
         RTX 5090 32 GB          0.760            0.690             0.486               –           0.645
         H100 SXM 80 GB          2.267            2.690               –               4.890         3.282
         H100 PCIe 80 GB         2.667            1.990               –               3.790         2.816
         A100 SXM 80 GB          1.031            1.390               –               3.190         1.870
         A100 PCIe 80 GB         0.867            1.190               –                 –           1.028
         A100 PCIe 40 GB           –                –               0.518               –           0.518


Released models.    We use author-disclosed dollar totals when available; otherwise, we multiply disclosed
GPU counts and runtimes by the rates in Table 5. For PRIME-Zero, we use the authors’ three-day runtime
for PRIME as a proxy. When runtime is not reported, we profile the released repository and extrapolate to
its training schedule.

D     Additional Results

D.1   Memory and Time Profiles

To disentangle the effect of codebase and gradient compression method, we implemented Dense, LoRA,
LoGRA, and ActGRA in both TRL with vLLM [17][36] and PocketRL. We profiled ten updates on a
single GPU and linearly extrapolated the measured time to estimate the training hours for a complete run
(Figure 6).
At 1.5B, PocketRL ActGRA on an RTX 5090 is the fastest configuration at 9.5 h, whereas TRL ActGRA on
the same GPU takes 17.4 h (84% longer). More detailed profiling shows that TRL generates answers faster,
but PocketRL saves time overall in the remaining steps, which include training and the additional weight
synchronization that TRL requires for inference.
At 7B, PocketRL ActGRA takes an estimated 7.6 h on one H100 SXM, compared with 8.1 h for PocketRL
LoRA. Weight sharing also lowers memory usage, allowing 7B LoGRA and ActGRA in PocketRL to fit on
a single RTX 5090 at 28.0 and 21.5 GiB, respectively. Switching to an RTX 5090 increases training time by
44%, from 7.6 to 10.9 h. However, the lower price of the RTX 5090 cuts the estimated cost by 72%, from
$24.79 to $7.01, making it the cheapest 7B option.




                                                      17
                 PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




                                                                  Qwen2.5-Math-1.5B

                Dense                22.2                                                                           18.6 h
        TRL      LoRA            14.6                                                                                  20.3 h
      (1×5090) LoGRA              17.2                                                                            17.4 h
               ActGRA            13.6                                                                             17.4 h

              Dense               15.3                                                               11.5 h
    PocketRL   LoRA              12.6                                                                   13.0 h
    (1×5090) LoGRA                  20.2                                                          9.9 h
             ActGRA               15.1                                                           9.5 h

                          0      20      40       60      80               0          5          10        15      20
                                Peak memory on one GPU (GiB)                              Projected training hours

                                                                  Qwen2.5-Math-7B

                Dense                                             78.1                                           16.8 h
      TRL        LoRA                          39.5                                                                     19.2 h
    (1×H100)   LoGRA                                  49.4                                                       16.7 h
               ActGRA                              45.3                                                        15.7 h

                Dense *                                      72.0                               9.1 h
    PocketRL     LoRA                       33.9                                              8.1 h
    (1×H100)   LoGRA                    28.8                                                     9.3 h
               ActGRA                21.7                                                    7.6 h

    PocketRL LoGRA                     28.0                                                           11.4 h
    (1×5090) ActGRA                 21.5                                                              10.9 h

                          0       20       40       60      80             0          5     10        15      20
                                 Peak memory on one GPU (GiB)                        Projected training hours
                              1 H100 (80 GB)      1 RTX 5090 (32 GB)           Usable GPU capacity


Figure 6: Peak GPU memory and projected training hours on a single GPU. At 7B, LoRA runs out of memory
on one RTX 5090 in both codebases. * This profile uses BF16 optimizer moments for the weight matrices to
fit on one H100.


E     Additional Analysis

E.1    Activation Concentration and Basis Refitting

We analyze how concentrated the input activations are across the base model and two trained checkpoints.
Figure 7a shows the activation retention ratio—the fraction of the squared activation norm captured along
the leading directions of the activations. On average, the leading 128 directions already capture 67.7% of the
squared norm, whereas a random subspace of the same dimension is expected to capture only 7.3%. This
concentration supports the use of an activation-fitted projection in ActGRA.
We then investigate whether capturing the activations also captures the gradient. Because weight gradients
are weighted sums of input activations, a subspace could in principle capture a large portion of the activations
while missing the gradient if the upstream gradients give little weight to those directions. In practice, however,
a basis that captures more of the activations generally also captures more of the gradient. Figure 7b shows
a Pearson correlation of 0.94 between the activation and gradient retention ratios across 42 weight matrices,
each averaged over six measurements. This relationship supports using activations alone to choose directions
that also retain the gradient.



                                                             18
                                                   PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




Finally, Figure 7c plots the 252 individual gradient retention ratio measurements per method for ActGRA and
a random basis across weight matrices. ActGRA exhibits a larger standard deviation in gradient retention
than the random basis (18.6 vs. 2.4 percentage points), plausibly because the concentration of activations
varies across weight matrices. Nonetheless, ActGRA retains a much larger portion of the gradient on average
than the random basis (45.5% vs. 7.3%).

                                       (a) Activation concentration                                            (b) Per­matrix means                                                        (c) Individual measurements




Activation retention ratio (%)                                            Gradient retention ratio (%)                                                Gradient retention ratio (%)
                                 100        Leading directions                                           100                                                                         100     SD 18.6 pp      SD 2.4 pp
                                                                                                                   Correlation = 0.94
                                            Random (expected)
                                 75                     67.7%                                            75                                                                          75

                                 50                                                                      50                                                                          50

                                 25                                                                      25                                                                          25

                                  0                                                                       0                                                                           0
                                       16     32    64   128 256 512                                           0       20    40    60     80    100                                           ActGRA      Random basis
                                             Number of directions                                                  Activation retention ratio (%)

Figure 7: Activation concentration and gradient retention on Qwen2.5-Math-1.5B. (a) Activation retention across
ranks. (b) Activation and gradient retention at rank 128, averaged within each weight matrix. (c) Individual
gradient retention ratios for ActGRA and a random basis at rank 128. Black bars mark the means.


E.2                                Gradient Retention Measurement

In this section, we explain how we measure the gradient retention ratio in Figure 5a and Figure 7b and 7c.
We evaluate Qwen2.5-Math-1.5B at updates 0 (the base model), 50, and 250. For each checkpoint, we
sample two batches of 16 prompts with eight responses per prompt, run a backward pass, and accumulate
the full weight gradients in FP32. We measure the query, key, value, attention-output, gate, up, and down
projections in transformer blocks 0, 4, 10, 14, 22, and 27, giving 42 weight matrices.
At each rank r, we fit the ActGRA basis Q to one batch using the proposed method and measure retention
on the other batch as ∥GQ∥2F /∥G∥2F , where G is the full weight gradient, then do the same in reverse order.
For random projection, we orthonormalize r random sign vectors. At each rank, we average the individual
retention ratios over 42 weight matrices, three checkpoints, and both batches.

E.3                                Hyperparameter Sensitivity

We perform an additional hyperparameter sensitivity analysis on Qwen2.5-Math-1.5B, reporting MATH-500
avg@8 accuracy in Table 6. First, decreasing the ActGRA rank from 128 to 32 leads to a minor performance
drop from 68.2% to 67.7%. We also vary the learning rate. Increasing the default (10−6 ) fourfold yields
similar final performance (68.8%), whereas increasing it further causes accuracy to deteriorate substantially
(51.7% at 10−5 ). Finally, using the predicted-KL controller proposed in LoGRA with ActGRA leads to worse
performance at 65.9%.
We also evaluated LoRA in our PocketRL codebase. At each method’s best tested learning rate, LoRA
performs similarly to ActGRA (68.8% vs. 68.8%, Table 6). In the 7B PocketRL profile at matched rank 128,
LoRA uses substantially more memory. LoGRA also reports higher peak training memory for LoRA than
for LoGRA [5]. LoRA runs out of memory on a single RTX 5090, while ActGRA uses 21.5 GiB (Figure 6).
We therefore exclude LoRA from the main runs.




                                                                                                                            19
                                    PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090




      Table 6: Hyperparameter sensitivity on Qwen2.5-Math-1.5B. MATH-500 avg@8 accuracy at update 500.

                                                 Method         Setting                              MATH-500 avg@8 (%)
                                                 ActGRA         Rank 128 (default)                                        68.2
                                                 ActGRA         Rank 32                                                   67.7
                                                 ActGRA         Learning rate 10−6 (default)                              68.2
                                                 ActGRA         Learning rate 4 × 10−6                                    68.8
                                                 ActGRA         Learning rate 10−5                                        51.7
                                                 ActGRA         Predicted-KL controller                                   65.9
                                                 LoGRA          Rank 32                                                   67.1
                                                 LoGRA          Rank 256                                                  66.6
                                                 LoRA           Learning rate 2 × 10−5                                68.8
                                                 LoRA           Learning rate 5 × 10−5                                64.8
                                                 LoRA           Learning rate 2 × 10−4                             Crashed



E.4    Answer Length

Figure 8 tracks the mean response length during training and at each evaluated checkpoint. ActGRA,
LoGRA, and Dense training all shorten responses relative to the base models, which average roughly 1,100
tokens. ActGRA produces slightly shorter answers than LoGRA and Dense at convergence: at update 500
on MATH-500, mean answer lengths are 648, 672, and 673 tokens at 1.5B, and 593, 625, and 625 tokens at
7B, respectively.

                                         (a) Training answers                                   (b) MATH­500 evaluation
                                  1100


           1.5B Response length
                                                                                         1100
                                  1000
                                                                                         1000
                                  900                                                    900


                 (tokens)
                                  800                                                    800

                                  700                                                    700

                                          0       100     200      300       400   500           0      100     200       300    400   500
                                  1000                                                   1100



           7B Response length
                                                                                         1000
                                  900
                                                                                         900
                                  800


                (tokens)
                                                                                         800
                                  700                                                    700

                                  600                                                    600
                                          0       100     200     300        400   500           0      100     200     300      400   500
                                                          Update step                                           Update step

                                                                          ActGRA    LoGRA             Dense


Figure 8: Response length during training and evaluation. Mean response length in tokens for training rollouts
(left) and MATH-500 evaluations (right). Lines show the mean across three seeds and shading shows one
standard error.


F     Limitations

Our empirical evidence is limited to six mathematics test sets evaluated on one model family at the 1.5B, 7B,
and 27B scales. Evaluating even larger models would be valuable, but it was beyond our available resources.
The cost savings also depend on GPU rental prices and availability, both of which fluctuate and are outside
our control.


                                                                                   20

