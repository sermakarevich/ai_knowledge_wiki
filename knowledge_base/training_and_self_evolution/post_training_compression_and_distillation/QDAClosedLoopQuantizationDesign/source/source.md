# QDA: Closed-Loop LLM Quantization Design with Agents
Source: https://arxiv.org/abs/2611.23388
Kind: pdf
Fetched: 2026-11-29T15:33:25.655298+00:00
Tool: pdftotext
Research-Target: QDA: closed-loop LLM quantization design with agents, MIT NVIDIA

                                                   QDA: C LOSED -L OOP LLM Q UANTIZATION D ESIGN WITH A GENTS


                                                                        Xingyang Li∗      Tianlang Zhao∗       Song Han        Ligeng Zhu
                                                                                                 MIT       NVIDIA

                                                                                               A BSTRACT
                                              Post-training quantization is the standard way to serve large language models at low cost. However, the best
                                              quantization recipe differs across models and precisions. As a result, experts must redesign it for every new




arXiv:2611.23388v1 [cs.LG] 17 Nov 2026
                                              model, which is time-consuming and often sub-optimal. Fortunately, an LLM agent can take over this design by
                                              refining the recipe over rounds of building and evaluating candidates, so that more rounds lead to better recipes.
                                              However, evaluating one quantized reasoning model takes tens of GPU-hours, and combining methods from
                                              different codebases means porting each to the new architecture by hand. We present QDA, a system in which
                                              an agent designs the recipe for each model and precision. To make evaluation fast, QDA scores each candidate
                                              in minutes by its output KL divergence from the original model on reasoning traces that the agent never sees,
                                              and checks promising ones with long generations to catch failures such as repetition loops. To make building
                                              fast, QDA provides a library of public PTQ methods that are compatible with one another and with new model
                                              architectures. Across four reasoning models, QDA improves accuracy over the strongest public recipe by 0.9, 1.4
                                              and 2.2 percentage points on average at W4A16, W4A8 and W3A16, using 64 GPU-hours per search. On the
                                              320B-parameter MoE model GLM-5.3-Flash at NVFP4 W4A4, it recovers 98.3% of the FP8 model’s accuracy,
                                              against 96.9% for the best vendor checkpoint. Every QDA checkpoint also runs on existing serving kernels with
                                              no inference overhead. We will release the library, the evaluator and the harness.

                                         1    I NTRODUCTION
                                         Large language models (LLMs) excel at mathematics, sci-
                                         ence and programming, and reasoning models go further by
                                         thinking for thousands of tokens before they answer (Guo
                                         et al., 2025; Yang et al., 2025a; Chen et al., 2026). However,
                                         serving them is costly in both memory and compute. Post-
                                         training quantization (PTQ) is a standard way to cut both
                                         costs (Frantar et al., 2023; Lin et al., 2024b). For example,
                                         with its weights in NVFP4, the 320B-parameter GLM-5.3-             Figure 1. QDA beats the strongest public recipe at low cost.
                                                                                                            Left: average accuracy of four reasoning models at each precision,
                                         Flash (Z.ai, 2026) fits on one GB300 GPU instead of the two
                                                                                                            for the strongest public recipe and for QDA. Middle: QDA check-
                                         that it needs in FP8. Quantizing the activations as well lets
                                                                                                            points run on existing kernels with no inference overhead. Right:
                                         matrix multiplications run on low-precision tensor cores,          the GPU-hours and agent tokens of one search.
                                         which are several times faster than BF16 ones (Xiao et al.,
                                         2023; Lin et al., 2025; Alvarez et al., 2025).
                                                                                                            Qwen3.5-9B (Qwen Team, 2026) but GPTQ (Frantar et al.,
                                         Existing PTQ methods fix different sources of quantization         2023) on DeepSeek-R1-Distill-Llama-8B (Figure 2(a)). On
                                         error (Xiao et al., 2023; Frantar et al., 2023; Lin et al.,        Qwen3.5-9B alone, AWQ (Lin et al., 2024b) beats GPTQ
                                         2024b), so they can be stacked, and a combination often            in 4-bit but loses to it in 3-bit weight-only quantization.
                                         works better than any single method (Ashkboos et al., 2024;
                                         Liu et al., 2025b). A quantized checkpoint is therefore            Each method is evaluated on only a few models and preci-
                                         produced by a recipe, which consists of the stacked methods,       sions, so the best recipe for a new model can only be found
                                         their settings and their calibration data (§ 2.2). However, we     by trying candidates on it. Experts therefore still decide by
                                         find that the best recipe differs across models and precisions.    hand which methods to combine, with which settings and
                                         For example, with 4-bit weight-only quantization, the most         data. For example, NVIDIA’s ModelOpt keeps a separate
                                         accurate public recipe is ParoQuant (Liang et al., 2026) on        hand-written recipe for each of 28 models, which records
                                             ∗
                                                                                                            model-specific decisions such as which modules to leave in
                                                 Equal contribution.
                                                                                                            BF16 (NVIDIA, 2024). Such hand design does not scale,
                                  QDA: Closed-Loop LLM Quantization Design with Agents

because every new model needs its own recipes and new
                                                                  Table 1. Precisions evaluated. The first three run on GH200 with
models arrive quickly. Between October 2025 and Septem-
                                                                  vLLM 0.27.1 for the four main models, and NVFP4 runs on GB300
ber 2026, more than 90 open-weight models with over 10B           with vLLM 0.31 for GLM-5.3-Flash.
parameters were released (Epoch AI, 2026), which would             Precision    Weights                      Activations            Kernel
need over 360 recipes at our four precisions.                      W4A16        INT4 g128 asym               BF16                   Marlin
                                                                                INT3 g128 sym;
                                                                   W3A16                                     BF16                   Humming
                                                                                head + embeddings INT4 g64
LLM coding agents already write code to improve algo-              W4A8         INT4 g128 sym                FP8 (E4M3) per-token   CUTLASS W4A8
rithms, GPU kernels and computer systems (Novikov et al.,          NVFP4 W4A4   FP4 (E2M1) g16, FP8 scales   FP4 (E2M1) g16         NVFP4 GEMM

2025; Cao et al., 2026; Cheng et al., 2025). Recipe design
is a natural task for such an agent, because it also proceeds     and ASHA (Li et al., 2020) by up to 1.2 points at W4A8
by trial and error, building and evaluating one candidate         and W3A16 when they search the same library with the
after another as an expert would. However, two problems           same budget, and the same agent given ModelOpt and its
stand in the way. First, evaluating a candidate is expensive.     recipe-search skill falls 0.5–1.3 points behind even when
Because a reasoning model writes thousands of tokens per          it selects on the test benchmarks. On the 320B-parameter
answer and each problem must be sampled many times, a             GLM-5.3-Flash at NVFP4, a single 6.5-hour search recov-
full evaluation of one quantized checkpoint takes up to 86        ers 98.3% of the FP8 model’s accuracy, against 96.9% and
GPU-hours (§ 3.2). At this cost, a search can try only a          96.3% for the checkpoints released by NVIDIA and Red
few candidates, so a wider search needs a much cheaper            Hat AI (NVIDIA, 2026a; Red Hat AI, 2026). Moreover,
proxy metric for accuracy. Second, building a candidate           every QDA checkpoint runs on the existing serving kernel
is costly. Most PTQ methods are released as separate re-          of its format and adds no inference overhead.
search code, so a recipe that mixes them must be ported
by hand to each new architecture, such as linear-attention
                                                                  2     BACKGROUND
hybrids (Yang et al., 2025b; Kimi Team et al., 2025) and
fine-grained mixtures of experts (DeepSeek-AI et al., 2024;       2.1     Quantized LLM Serving
OpenAI et al., 2025). Even a method that a toolkit supports
can be too slow for a search (§ 3.3). An agent that fills these   Quantization lowers both the memory and the compute of
gaps itself writes about 3k lines of quantization code per        serving. Smaller weights let a model fit on fewer GPUs and
search and still ends with a less accurate checkpoint (§ 6.3).    speed up decoding, which is bound by weight reads (Lin
                                                                  et al., 2025; 2024b). Quantized activations further let matrix
To this end, we present QDA, a system in which an agent           multiplications use faster tensor cores, which speeds up
designs the quantization recipe for each model and preci-         compute-bound prefill and large-batch decoding.
sion (Figure 3). To address the first problem, we use the KL
divergence of the candidate’s next-token distributions from       Quantization. Quantization maps a group x of values to
the original model’s as the proxy metric, measured on refer-      b-bit codes with a scale s and a zero point z:
ence traces, reasoning traces that the original model wrote.                                                      
                                                                         Q(x) = s clamp xs + z, 0, 2b − 1 − z . (1)
                                                                                                               
Because the original model’s distributions are cached, scor-
ing a candidate takes minutes, which is 350–990× cheaper
                                                                  Symmetric formats use signed codes without z, and
than a full evaluation. The agent also generates full answers
                                                                  NVFP4 (Alvarez et al., 2025) rounds to 4-bit floating-point
for a few promising candidates to reveal rare failures such
                                                                  values instead of integers. We write WxAy for x-bit weights
as repetition loops. To address the second problem, we im-
                                                                  and y-bit activations, and Table 1 lists our four formats.
plement 21 PTQ methods in one library behind a common
interface. Every method takes a quantized checkpoint as           Quantized matrix multiplication. A linear layer computes
input and returns one, so the agent can stack methods in          Y = XW⊤ , and its quantized kernel computes
any order. Finally, a harness runs the search without human
supervision and keeps the test benchmarks and the reference                               Y ≈ Q(X) Q(W)⊤ ,                                    (2)
traces out of the agent’s reach, because a recipe tuned on        where Q(W) is stored in the checkpoint and Q(X), if any,
them would score higher without being any better (Kapoor          is computed on the fly. The formats differ in which operands
et al., 2025; Xu et al., 2024).                                   the tensor cores multiply. At W4A16 and W3A16, the ker-
On four reasoning models that span dense Transformers,            nel dequantizes the weights to BF16 in registers, which
linear-attention hybrids and mixture-of-experts (MoE) mod-        saves memory traffic but not arithmetic (Frantar et al., 2025;
els, QDA improves the average accuracy over the strongest         Lin et al., 2024b). At W4A8, the activations are also quan-
public recipe by 0.9, 1.4 and 2.2 points at W4A16, W4A8           tized per token to FP8 (Micikevicius et al., 2022), the only
and W3A16 (Figure 1). Each search uses 64 GPU-hours.              type that vLLM’s W4A8 kernel takes. At NVFP4 W4A4,
On the MoE model, QDA also outperforms greedy search              both operands are 4-bit floats with one scale per 16 values,
                                                                  which Blackwell tensor cores multiply directly (Alvarez
                                    QDA: Closed-Loop LLM Quantization Design with Agents




Figure 2. The best recipe differs across models and precisions, and a full evaluation costs hundreds of times more than a KL score.
(a) Accuracy change from BF16 of three public recipes and QDA at W4A16 on four models. A star marks the most accurate public recipe.
On Q3.5-9B at W3A16, AWQ and GPTQ swap order. (b) Accuracy change at W4A8 of FP8-aware GPTQ, which fits GPTQ’s codes to
the kernel’s FP8 scales instead of BF16 scales. This helps Q3.5-9B but hurts the other three. (c) Left: share of 44 checkpoint pairs that
each measure ranks in the same order as accuracy. Right: GPU-minutes to compute each measure on one R1-8B checkpoint. Q3.5-9B,
Q3.6-35B, Q3.8-27B and R1-8B denote Qwen3.5-9B, Qwen3.6-35B-A3B, Qwen3.8-27B and DeepSeek-R1-Distill-Llama-8B.

et al., 2025; Rouhani et al., 2023). Each kernel also fixes           Scales and tuning. A larger scale covers the extreme values
the precision of the scales, such as FP8 at W4A8, and a               but rounds the others coarsely, so clipping searches for the
quantizer must match it exactly.                                      scale that best balances the two. Since Equation (3) cannot
                                                                      see errors that build up across layers, tuning methods train
2.2   Post-Training Quantization Methods                              the scales so that the quantized model matches the original,
                                                                      block by block (Shao et al., 2024; Chen et al., 2025) or by
Post-training quantization (PTQ) quantizes a trained model            distillation (Malinovskii et al., 2024).
without retraining it, using only a small set of calibration
texts. Most methods work one linear layer at a time and               Calibration data. Every statistic above comes from the
minimize its output error on the calibration inputs X:                calibration inputs, so their choice alone changes the accu-
                                                                      racy of the result (Williams & Aletras, 2024). Generic text
                                                2
               min     XW⊤ − X Q(W)⊤ F .                      (3)     is the default, and text that the original model generates
              Q(W)
                                                                      (self-generated data) can work better (Williams et al., 2025).
A recipe makes four choices: a transformation, a rounding
                                                                      Combining the steps. Because each choice removes a
method, the scales and their tuning, and the calibration data.
                                                                      different error, applying them in sequence, for example a
Transformations. Since XW⊤ = (XT−1 )(WT⊤ )⊤                           rotation followed by GPTQ, is often more accurate than any
for any invertible T, a transformation can reshape both               single method (Ashkboos et al., 2024; Liu et al., 2025b).
operands without changing the output, for example to tame             Yet steps that treat the same error overlap, so the best com-
the outliers in a few activation channels (Xiao et al., 2023).        bination cannot be predicted from each method alone.
A diagonal T rescales channels: SmoothQuant moves out-
liers from the activations into the weights (Xiao et al., 2023),      3     M OTIVATION
and AWQ scales up the weight channels that meet large ac-
tivations, protecting them from rounding (Lin et al., 2024b).         3.1    The Best Recipe Differs per Model and Precision
An orthogonal T, such as a Hadamard rotation, mixes all
                                                                      At W4A16, no public recipe is the most accurate on every
channels so that none stands out (Ashkboos et al., 2024; Liu
                                                                      model (Figure 2(a)). ParoQuant is the best on Qwen3.5-9B,
et al., 2025b; Xi et al., 2023). ParoQuant combines learned
                                                                      AWQ on Qwen3.8-27B and GPTQ on DeepSeek-R1-Distill-
pairwise rotations with channel scaling (Liang et al., 2026).
                                                                      Llama-8B. On a single model, the ranking also changes with
Rounding. Rounding each weight to the nearest code                    the precision. On Qwen3.5-9B, AWQ is 5.1 points more
ignores how the errors of different weights add up in the             accurate than GPTQ at W4A16 but 12.3 points less accurate
output. GPTQ (Frantar et al., 2023) solves Equation (3)               at W3A16. Even a single technique can help one model and
approximately: it rounds one column at a time and up-                 hurt the others. For example, the W4A8 kernel stores each
dates the columns not yet rounded to cancel the error, using          scale in FP8, whereas GPTQ computes with BF16 scales.
the second-order statistics X⊤ X of the calibration inputs.           Running GPTQ with the FP8 scales instead (FP8-aware
Learned rounding, such as AutoRound (Cheng et al., 2024)              GPTQ) raises the accuracy of Qwen3.5-9B by 5.3 points but
and GSQ (Dadgarnia et al., 2026), instead learns the round-           lowers it on the other three models (Figure 2(b)). A recipe
ing of each weight by gradient descent, at a higher cost.
                                   QDA: Closed-Loop LLM Quantization Design with Agents

found for one model and precision therefore does not carry         4     QDA: R ECIPE D ESIGN BY AN LLM
over, and each new pair needs its own search.                            AGENT
3.2   Evaluating a Recipe Is Expensive                             As shown in Figure 3(a), the agent designs a recipe in a loop
                                                                   of four steps. In each round, (1) the agent proposes a recipe,
Earlier searches over quantization recipes could evaluate          (2) the library builds it into a candidate checkpoint, and
each candidate in minutes. AutoML for convolutional net-           (3) the evaluator scores the checkpoint by its KL divergence
works measured accuracy on a small validation set (He et al.,      from the original model, which takes minutes. For a few
2018; Wang et al., 2019), and previous LLM quantization            promising candidates, (4) the agent also generates long
methods were judged by short benchmarks that need only a           answers to find failures such as repetition loops. When
few generated tokens per question (Frantar et al., 2023; Lin       the budget runs out, the agent submits the checkpoint it
et al., 2024b).                                                    considers best, and only this checkpoint is evaluated on the
Reasoning models break this assumption. They are graded            test benchmarks. § 5 describes the system.
on the final answer after a long chain of thought, which often
runs to tens of thousands of tokens, and one different token       4.1   Problem Setup
can change the rest of the reasoning and the answer (Yuan          A recipe is an ordered list of methods from § 2.2, each
et al., 2025). A reliable estimate therefore averages many         with its settings and calibration data, that turns the original
samples per problem, especially since AIME holds only tens         model M into a quantized checkpoint.
of problems (Hochlehnert et al., 2025), so a full evaluation
of one quantized checkpoint generates about ten thousand           Objective. The goal is the checkpoint that best preserves
long answers and takes 23 GPU-hours on DeepSeek-R1-                the general abilities of the original model. We measure
Distill-Llama-8B and 60–86 GPU-hours on our Qwen mod-              them by the mean accuracy A of a full evaluation over
els (Figure 2(c)). Fewer problems or samples make the              math, science, code and instruction following, the categories
estimate too noisy, and scoring every candidate on the test        that model releases report (Guo et al., 2025; Yang et al.,
sets would overfit them (Blum & Hardt, 2015). A search             2025a), and average the categories as recent quantization
therefore needs a proxy metric that takes minutes yet reflects     work does (Liang et al., 2026). Within a GPU budget B, the
the whole served model.                                            search looks for

                                                                               max A x(i)
                                                                                                       P      (i)
3.3   Building a Candidate Is Costly                                                             s.t.     ic         ≤ B,      (4)
                                                                                 i

Building a candidate is costly in two ways. First, a recipe
can use only methods whose code runs on the model’s ar-            where x(i) is the i-th candidate and c(i) the GPU time for
chitecture. Most PTQ methods are released as research              its data, build, score and checks. Measuring A for one
code for the model families in their papers. Toolkits such         checkpoint takes 23–86 GPU-hours on our models (§ 3.2),
as llm-compressor, AutoRound and ModelOpt run only                 so a search that measured A for every candidate could afford
the methods that they have reimplemented and extend per-           only a few of them. The search therefore ranks candidates
architecture tables by hand for each new model (Red Hat            by KL (step 3) and generation checks (step 4) and measures
AI & vLLM Project, 2024; Cheng et al., 2024; NVIDIA,               A only on the final checkpoint.
2024), so llm-compressor took three weeks after the release        Admissible recipes. A checkpoint must keep the public
of Qwen3-Next to support calibration on it (Sikka, 2025).          baselines’ quantized modules, bit-width and format (Table 1)
Second, a build can be too slow for a search. For example,         and run on their kernels with no new operator. A public
one GPTQ build of the 256-expert Qwen3.6-35B-A3B with              checkpoint may be refined but not submitted as is.
llm-compressor 0.13 takes about 16 GPU-hours, a quarter
of the 64 GPU-hours that we give each search. Without              The agent. In step (1), the agent writes a recipe. It works in
our library, the agent fills these gaps itself, writing about 3k   a sandbox with the library, a card per method that says what
lines of quantization code per search, and still ends with a       it does and when it fails, and a task statement (App. E), and
less accurate checkpoint (§ 6.3). Our library fills them once      it can write its own code, for example to generate calibration
for all searches. It derives which layers feed which from the      data with the original model. Between proposals, it reads the
model itself, so a new architecture such as GLM-5.3-Flash          log of its scores, the results of its checks and its own notes,
needs no per-method changes, and it builds this GPTQ in            and from them decides which step or setting to change next.
0.42 GPU-hours (§ 5.1).
                                                                   4.2   Scoring Candidates by Their KL
                                                                   In step (3), the evaluator scores a checkpoint by how much
                                                                   its next-token predictions differ from the original model’s.
                                              QDA: Closed-Loop LLM Quantization Design with Agents

                                    1




                                                                                 KL / public GPTQ
                                        propose a recipe                                            1.0
             feedback                                                                                                        check finds looping     distill on
         4                                                     2                                                             code answers          long answers
                                                                                                    0.8
             generation checks                  rank by KL
                a few, hours
                                                                   build
submit                                                                                              0.6 self-generated
                               3
                                         score by KL                                                          data                                    final checkpoint
                                   every checkpoint, minutes
                                                                                                          0          1      2      3       4     5     6          7h
                        (a) The search loop                                                                     (b) One search on Qwen3.6-35B-A3B at W4A16

Figure 3. The QDA loop. Every candidate gets a KL score within minutes, a few promising ones also get a long-generation check, and
the agent combines both to decide what to change next. (a) The four steps of one round. The numbers match steps (1)–(4) in § 4. (b) The
KL of every checkpoint in one search, relative to the public GPTQ checkpoint. The line shows the lowest KL so far. The blue label marks
a long-generation check, and the black labels mark two changes that the agent made (§ 4.3).
                                                                                                                         P
Why the KL. We start from the signal that most PTQ meth-                                            where p̄ = 1 −        v∈Kt p(v).
ods already compute, the layer-wise error of Equation (3),
                                                                                                    Proposition 1. The estimate of Equation (6) never exceeds
which GPTQ and AWQ minimize. However, it looks at
                                                                                                    the full KL of Equation (5), and the two are equal when
one layer at a time and cannot see the errors that build up
                                                                                                    pM (v)/px (v) is the same for every token v ∈
                                                                                                                                                / Kt .
across layers. For example, on Qwen3.5-9B at W4A16, the
layer-wise error prefers GPTQ over AWQ, although AWQ’s
A is 5.1 points higher. We therefore compare the whole                                              The estimate is the KL between the two distributions after
quantized model with the original one, by the KL diver-                                             all tokens outside Kt are merged into one bucket, and merg-
gence between their next-token distributions. The evaluator                                         ing tokens can only lower the KL by the log-sum inequal-
computes these distributions on the quantized checkpoint                                            ity (Cover & Thomas, 2006). Sparse logit distillation calls
as vLLM serves it, so the KL also includes errors that only                                         the same bucket a ghost token (Anshumann et al., 2025).
the serving kernel introduces, such as the FP8 scales of the                                        In practice the bucket holds on average 0.015–0.048% of
W4A8 kernel (§ 3.1). To verify this choice, we take 44                                              the original model’s probability, and on nine checkpoints
pairs of public baselines and simple recipes at three preci-                                        that we scored both ways, the estimate is 0–0.4% below
sions (Figure 2(c)). The KL orders 82% of the pairs as their                                        the full KL. The original model’s top-k distributions on the
accuracy does, against 73% for the layer-wise error.                                                reference traces are computed once and cached, so scoring
                                                                                                    a candidate runs only its quantized checkpoint and takes
The score. The evaluator holds a fixed set of reference                                             minutes (§ 5.2).
traces, which the original model wrote for prompts in math,
science, code, and writing and planning that do not overlap                                         Marking ties. The evaluator marks two checkpoints as tied
with the test benchmarks. It feeds each trace to the check-                                         in the agent’s log when their KLs differ by less than σ, so
point and averages the per-token KL divergence over all                                             that the agent does not act on chance differences. Here σ is
generated positions T :                                                                             the relative standard deviation of the KL when one recipe is
                                                                                                    rebuilt on another random subset of its calibration data, 0.5–
                 1 X                                                                               1.6% on our models (App. C). Scoring the same checkpoint
  KL(x) =            DKL pM (·|s<t ) ∥ px (·|s<t ) , (5)
                |T |                                                                                again returns exactly the same value, so this variation comes
                      (s,t)∈T
                                                                                                    from the build and not from the evaluator.
where s<t is the prefix of trace s before position t. Averag-
ing within one domain gives the per-domain KL.                                                      4.3        Checking Long Answers

Estimating the KL from top tokens. Storing the origi-                                               Only the answer after the thinking is graded, so a model
nal model’s full distribution at every position would take                                          that loops or never finishes its reasoning loses the whole
0.21–0.56 TB per set of reference traces in BF16, since a                                           problem. Quantization can make this more likely, as quan-
vocabulary of 128k–248k tokens meets 0.49–1.13 million                                              tized reasoning models can think longer than the original
positions. The evaluator therefore keeps, at each position                                          model (Lotfi et al., 2026). These failures tend to appear late
t, only the k = 128 most likely tokens Kt of the original                                           in long answers, so they show up only when a checkpoint
model and one bucket for the rest, so each position con-                                            writes complete answers itself. In step (4), the agent there-
tributes                                                                                            fore picks a candidate and has it write full answers to hard
                                                                                                    problems that the agent chooses itself, none of which come
             X                      pM (v)           p̄M                                            from the test benchmarks. It counts the answers that are
                    pM (v) log             + p̄M log      ,                (6)
                                    px (v)            p̄x                                           wrong, loop or are cut off, and weighs these counts together
             v∈Kt
                                     QDA: Closed-Loop LLM Quantization Design with Agents

               Composable Library §5.1                                 Agent Sandbox                               Evaluator §5.2
    adapters   dense hybrid MoE             served                      Coding agent                            math sci. code plan
                                          checkpoint
                               Scales &                     recipe                               checkpoint
      Transform    Rounding                                            qda           kl                       frozen copy     KL inside
                                tuning                  checkpoint                                  KL           + hash        vLLM
                                                                       no GPU, no internet
      s → fp8(s) · q              batched GPTQ                                                                      reference traces
      FP8-aware GPTQ              all experts at once                qsched       handin                            + BF16 cache

                                                                     jobs               submit
    Scheduler §5.3     one queue for all jobs      8 GPUs                                    Final evaluation on the test benchmarks


Figure 4. System architecture of QDA. QDA has three components: the composable library (§ 5.1), the isolated evaluator (§ 5.2) and the
harness (§ 5.3), which runs the agent in a sandbox and schedules its GPU jobs. From the sandbox, the agent can reach the rest of the
system only through four commands: (1) qda builds a recipe in the library and returns its checkpoint, (2) kl sends a checkpoint to the
evaluator and returns its KL, (3) qsched submits other jobs, such as long-generation checks, to the scheduler, and (4) handin submits
the final checkpoints, which are evaluated on the test benchmarks after the search.

with the KL to decide what to change.                                   refine a public checkpoint or one that the agent built itself.
                                                                        Methods such as AWQ and rotations must know which nor-
For example, on Qwen3.6-35B-A3B at W4A16, calibrat-
                                                                        malization layer feeds which linear layers, and research
ing GPTQ on self-generated data lowered the KL by 30%
                                                                        code hardcodes these module names for each model family.
(Figure 3(b)). In a long-generation check, however, this
                                                                        Our library instead derives these relations from the model
checkpoint cut off 12 of 191 answers at the length limit,
                                                                        itself and checks each of them numerically, so a method
against 3 for the original model. Most of them were code
                                                                        written once runs on new architectures. After the library
answers that looped on debugging steps. The agent noted
                                                                        was built, supporting GLM-5.3-Flash, a 288-expert model
that “the truncation count is the signal I watch” and, one
                                                                        unseen by our main searches, took a 72-line adapter and
minute after grading the check, began generating 600 hard
                                                                        an extension for its FP8 release and multi-token-prediction
prompts for long answers. It kept the calibration on the
                                                                        layer. Every method then ran on it, and the search needed
original model’s traces and added scale distillation on 1,200
                                                                        no other development (§ 6.2, App. D).
of the quantized model’s own long answers, and its final
checkpoint beats the best public recipe by 1.3 points.                  Matching the serving kernel. A kernel can store a quantity
                                                                        at lower precision than the quantizer assumes. For example,
5      T HE QDA S YSTEM                                                 vLLM’s W4A8 kernel casts each scale to FP8, whereas llm-
                                                                        compressor picks the codes for BF16 scales. The library
A search must build and score dozens of checkpoints within              picks the codes for the scales that the kernel stores.
its budget, safely and without human intervention. QDA
                                                                        Fast builds. In llm-compressor 0.13, GPTQ solves each
makes this possible with three components, a composable
                                                                        linear layer in turn, so one layer of 256 experts runs 768
library, an evaluator inside the serving engine and a harness
                                                                        small solves one after another. The experts of a layer are in-
that runs the search (Figure 4). The agent can write any code
                                                                        dependent problems of the same shape, so the library stacks
in its sandbox, but every GPU job, including its own code,
                                                                        their second-order statistics and solves all of them with one
goes through the harness, so that one scheduler shares the
                                                                        batched factorization. One GPTQ build of Qwen3.6-35B-
GPUs of a search and keeps to its budget (§ 5.3). The agent
                                                                        A3B thus takes 0.42 GPU-hours instead of about 16, with a
reaches the three components through four commands, qda
                                                                        KL within 1% of llm-compressor’s.
to build a recipe, kl to score a checkpoint, qsched for any
other GPU job and handin to submit its final checkpoints.
                                                                        5.2    Evaluator
5.1     Composable Library                                              Equation (5) needs both models’ full-vocabulary next-token
                                                                        distributions at about a million positions. A naive evalu-
Our library extends llm-compressor (Red Hat AI & vLLM
                                                                        ator would run both models for every score. Moreover, a
Project, 2024) to 21 methods covering § 2.2 (Table 8).
                                                                        serving engine such as vLLM returns only the few largest
Composing methods across architectures. Applying any                    probabilities at each position. The evaluator thus caches the
method to a checkpoint that vLLM can load produces a                    original model’s top-k distributions once (about 1 GB) and
new checkpoint that vLLM can also load. Methods there-                  computes the candidate’s side inside the engine.
fore stack as the steps of a recipe, and a method can also
                                  QDA: Closed-Loop LLM Quantization Design with Agents

Reducing inside the engine. The evaluator hooks vLLM’s           quantize the same modules as the public baselines (App. B).
prompt log-probabilities inside its workers and reduces each     We use the formats and vLLM kernels of Table 1 on GH200
full-vocabulary distribution to the terms of Equation (6) in     GPUs, and we also run one search on GLM-5.3-Flash at
place, so only running sums leave the engine. A score thus       NVFP4 W4A4, a pair that no main search saw (§ 6.2).
runs only the checkpoint, on the final evaluation’s kernels,
                                                                 Benchmarks. The test benchmark has four categories,
and is 350–990× cheaper than a full evaluation (App. C).
                                                                 and we report their mean. They are math (AIME 2025 and
                                                                 HMMT Feb 2026), science (GPQA-Diamond (Rein et al.,
5.3   Harness                                                    2024)), code (LiveCodeBench v6 (Jain et al., 2025)) and
A search runs without human intervention, so the harness         instruction following (IFBench (Pyatkin et al., 2025)), with
itself must keep the evaluation honest and the GPUs busy.        32, 16, 4 and 16 samples per problem (App. B). DeepSeek-
                                                                 R1-Distill-Llama-8B uses IFEval (Zhou et al., 2023) instead
Isolating the evaluator. If the agent could read its evalu-      of IFBench, since its accuracy of 20% on IFBench is too low
ator, it could lower the KL without improving the model,         to separate recipes. Models generate up to 81,920 tokens
for example by calibrating on the reference traces them-         with the sampling settings of their model cards (App. B). A
selves (Lin et al., 2024b). The harness therefore keeps the      sample that never ends its thinking scores 0.
reference traces and the test benchmarks out of the agent’s
reach. The agent works in a sandbox with no GPU and no           Baselines. The public recipes are GPTQ (Frantar et al.,
network except the model API, and a supervisor outside it        2023) and AWQ (Lin et al., 2024b) with the defaults of llm-
checks and logs every tool call (App. E). The evaluator runs     compressor, QuaRot’s offline rotations followed by default
outside the sandbox from a read-only copy of its code. Each      GPTQ (QuaRot+GPTQ) (Ashkboos et al., 2024) at W4A8,
scoring job reads a frozen copy of the checkpoint and returns    and two recent methods that report state-of-the-art accuracy,
nothing but KL values. These are the overall KL, the KL          ParoQuant (Liang et al., 2026) at W4A16 and GSQ (Dadgar-
per domain and the KL on human-written text. Every file          nia et al., 2026) at W3A16. GPTQ is asymmetric at W4A16.
the agent can read is scanned for test items beforehand, so      ParoQuant uses its released checkpoints. GSQ uses its re-
that no test problem can reach the agent through calibration     leased checkpoint on Qwen3.8-27B, and on the other three
data or prompts (App. C).                                        models we run its official code ourselves (App. A). Both
                                                                 ParoQuant and GSQ train the quantized model. ParoQuant
Scheduling. A search runs dozens of GPU jobs, from KL            takes about 9 GPU-hours on an 8B model (Liang et al.,
scores of a few minutes to builds of several hours, and the      2026), and GSQ took 30–52 GPU-hours per model on our
agent submits them one by one as it works. The agent waits       GPUs, close to the 64 GPU-hours of one search.
for each KL score before its next step, but scores and builds
run on the same GPUs. Since the agent has no GPU in its          Agents and budget. The agent is Claude Code v2.1.303
sandbox, the harness holds these GPUs for the whole budget       with Claude Opus 5.5 at high effort, and one task statement
and runs every job from one priority queue. A job states         serves every model and precision (App. E). Each model–
how many GPUs it needs, how long it expects to run and           precision pair gets one search with 8 GH200 GPUs for 8
which jobs it waits for. The harness copies the job’s script     hours (64 GPU-hours) and $19–75 of agent tokens, and
when the job is submitted, so the agent can keep editing         the final evaluation with vLLM 0.27.1 (Kwon et al., 2023)
its files while the job waits or runs, and it runs the job in    is not charged to it. On Qwen3.6-35B-A3B, which the
a container on GPUs that no other job uses. KL scores go         ablations also use, each precision gets three searches, and
ahead of queued builds without stopping running ones, and        we report their mean (standard deviation 0.1–0.2 points).
no job starts if its expected duration runs past the deadline.   Like a human expert, the agent may start from a public
Over the 12 searches, a KL score starts a median of 5 s after    checkpoint (§ 4.1).
the agent asks, and jobs keep the GPUs busy 72% of the
time.                                                            6.2   Accuracy Results
                                                                 As Table 2 shows, QDA improves the average accuracy over
6     E VALUATION                                                the strongest public recipe of each pair by 0.9, 1.4 and 2.2
                                                                 points at W4A16, W4A8 and W3A16.
6.1   Setup
                                                                 Across models. QDA is the most accurate recipe on the
Models and precisions. We evaluate four reasoning models
                                                                 dense model and the two Gated DeltaNet hybrids at ev-
(Table 6), which we call Qwen3.5, Qwen3.6, Qwen3.8 and
                                                                 ery precision. On Qwen3.8-27B at W4A16, it is even 0.3
R1-Llama in figures and Table 5b. Two of them are dense
                                                                 points above BF16, and on DeepSeek-R1-Distill-Llama-8B
Gated DeltaNet hybrids (Qwen3.5-9B, Qwen3.8-27B), one
                                                                 at W3A16, it is 6.1 points above GPTQ. On the MoE model
is a hybrid MoE with 256 experts (Qwen3.6-35B-A3B),
                                                                 Qwen3.6-35B-A3B, QDA leads by 1.3 and 0.1 points at
and one is the dense DeepSeek-R1-Distill-Llama-8B. We
                                       QDA: Closed-Loop LLM Quantization Design with Agents


Table 2. Main results. QDA improves the average accuracy over the strongest public recipe by 0.9, 1.4 and 2.2 points at W4A16, W4A8
and W3A16, and by up to 6.1 points (DeepSeek-R1-Distill-Llama-8B at W3A16). Accuracy (%) of four reasoning models on math,
GPQA-Diamond (GPQA), LiveCodeBench (LCB) and IFBench (IFB; IFEval for R1-Llama), and their average (Avg). Each QDA row is
the final checkpoint of one 64-GPU-hour search, and the Qwen3.6-35B-A3B rows are means of three searches. In each Avg column, the
best quantized result is in bold and the second best is underlined. Within each precision, all rows except ParoQuant, which adds an online
rotation, run on the same kernel (Table 1). QuaRot+GPTQ uses only QuaRot’s offline rotations (R1 on the Qwen models, R1 and R2 on
R1-Llama). At W3A16, all Qwen searches but one on Qwen3.6-35B-A3B start from the GSQ checkpoint in this table and refine it.

                                    Qwen3.5-9B            Qwen3.6-35B-A3B             Qwen3.8-27B         DeepSeek-R1-Distill-Llama-8B
 Prec.    Method
                             Math GPQA LCB   IFB   Avg Math GPQA LCB   IFB   Avg Math GPQA LCB   IFB   Avg Math GPQA LCB   IFB    Avg

 BF16     –                  77.0 82.3 70.9 66.7 74.2 86.1 85.4 81.6 66.0 79.8 80.1 82.7 87.2 67.9 79.5 30.5 49.0 38.9 63.8       45.6
          GPTQ               62.5 78.6 53.2 66.7 65.3 82.8 83.9 79.8 64.5 77.7 79.2 81.3 81.6 66.8 77.2 28.3 47.5 36.8 60.9       43.3
          AWQ                72.8 79.6 63.5 65.5 70.4 80.9 83.5 79.5 63.1 76.8 78.3 82.1 85.2 67.6 78.3 28.1 48.1 36.6 59.8       43.1
 W4A16
          ParoQuant          73.9 80.2 68.7 64.2 71.8 82.7 84.0 79.2 65.1 77.7 75.6 80.9 83.5 67.6 76.9 28.3 46.7 34.9 62.4       43.0
          QDA                74.5 80.0 68.3 65.7 72.1 84.5 85.0 81.0 65.3 79.0 82.7 81.9 86.3 68.2 79.8 27.6 48.1 37.8 62.7       44.1
      GPTQ        52.3 68.7 42.0 65.8 57.2 81.7 83.0 78.7 66.1 77.4 76.7 82.0 83.6 67.6 77.5 28.0 46.9 36.3 60.8                  43.0
      AWQ         57.0 68.9 36.2 62.8 56.2 77.8 81.0 74.2 64.7 74.4 73.9 80.6 82.8 67.4 76.2 25.7 45.2 33.9 59.2                  41.0
 W4A8
      QuaRot+GPTQ 71.5 73.6 59.7 63.4 67.1 81.4 82.4 79.5 64.6 77.0 80.6 80.6 86.2 68.1 78.9 25.6 43.5 36.5 60.6                  41.6
      QDA         74.6 81.3 68.5 65.1 72.3 82.2 83.6 79.3 65.0 77.5 81.8 80.3 86.0 68.3 79.1 27.5 46.7 36.5 61.5                  43.1
          GPTQ               19.3 41.9 9.2 40.6 27.8 61.2 76.6 65.7 53.0 64.1 75.1 75.3 82.7 66.8 75.0 20.3 35.9 27.8 51.4        33.9
          AWQ                 2.4 26.7 1.7 31.2 15.5 26.1 56.1 14.6 46.5 35.8 67.5 67.5 69.5 64.6 67.3 10.2 27.4 17.2 41.5        24.1
 W3A16
          GSQ                67.5 70.5 59.3 63.7 65.2 80.5 82.4 76.4 64.5 75.9 81.9 78.6 83.6 66.7 77.7 14.7 33.0 22.9 38.7       27.3
          QDA                70.7 73.5 63.5 59.3 66.8 81.8 82.2 77.0 62.0 75.7 85.9 79.1 84.7 66.8 79.1 25.1 42.5 32.4 60.2       40.0


                                                                        A strong agent alone is not enough.            We give the
Table 3. GLM-5.3-Flash at NVFP4. QDA recovers 98.3% of the
                                                                        same agent NVIDIA’s ModelOpt and its recipe-search
FP8 accuracy on average, against 96.9% and 96.3% for the NVFP4
releases of NVIDIA and Red Hat AI. Parentheses give the number          skill (NVIDIA, 2026b) instead of our library, evaluator and
of problems and samples per problem. Bold and underline mark            scheduler (App. E). Although it selects candidates on the
the best and second-best NVFP4 results.                                 test benchmarks themselves, it is 0.5–1.3 points less accu-
                                                                        rate than QDA and even falls below the best public recipe
   Benchmark                  FP8 NVIDIA Red Hat AI QDA                 at W4A8 and W3A16 (Table 4). The gain of QDA comes
   Math (93, ×16)     84.8            80.9         78.8     83.3        from its search flow and infrastructure, not the agent alone.
   GPQA-D (198, ×12) 86.1             83.3         84.0     83.9
   LCB v6 (454, ×4)   71.3            69.3         69.2     70.4        Scaling to a 320B model and NVFP4. NVIDIA (2026a)
   SuperGPQA (9k, ×1) 68.7            67.8         67.4     67.9        and Red Hat AI (2026) have each released an NVFP4 check-
   Avg                       77.7     75.3         74.8     76.4        point of GLM-5.3-Flash (Z.ai, 2026). QDA recovers 98.3%
   % of FP8                  100      96.9         96.3     98.3        of the FP8 accuracy on average, against 96.9% and 96.3%
                                                                        for the two releases (Table 3), and it is the most accurate
                                                                        of the three on every benchmark except GPQA-Diamond,
Table 4. QDA beats the same agent with ModelOpt’s workflow              where it is 0.1 points below Red Hat AI. It also quantizes
and tools by 0.5–1.3 points on Qwen3.6-35B-A3B, with the same           more modules than either release, so its checkpoint is the
64 GPU-hours. Four-category mean accuracy (%).                          smallest, at 183.6 GiB against 190.4 and 184.3 GiB. We
     Prec.       Best public        Agent + ModelOpt      QDA           run one search on this 288-expert model from its FP8 re-
                                                                        lease, with the same agent, library and evaluator as the main
     W4A16            77.7                78.5            79.0
     W4A8             77.4                76.2            77.5          searches and no public recipe. It takes about 6.5 hours on
     W3A16            75.9                74.5            75.7          16 GB300 GPUs and $69 of agent tokens. All three NVFP4
                                                                        checkpoints are evaluated with the same engine, GPUs and
                                                                        sampling settings (App. B).
W4A16 and W4A8 and is 0.2 points below GSQ at W3A16.
                                                                        Efficiency. QDA adds no inference overhead, since every
Across precisions. At W4A8, the gain is largest on                      checkpoint keeps the format and vLLM kernel of GPTQ
Qwen3.5-9B, where default GPTQ and AWQ lose 17–18                       and AWQ at its precision, or the standard NVFP4 format
points to BF16. QuaRot+GPTQ recovers 9.9 of them with                   on GLM-5.3-Flash. In contrast, ParoQuant adds an online
a Hadamard rotation, and FP8-aware GPTQ recovers 5.3                    rotation that needs an adapted kernel for each format and
(Figure 2(b)). QDA’s recipe adds self-generated data, an                engine, so QDA decodes 1.30–1.75× faster at W4A16 (Ta-
FP8 scale search and scale distillation to the rotation, and it         ble 7). Moreover, QDA’s answers are 4% shorter than the
is 5.2 points more accurate than QuaRot+GPTQ.
                                    QDA: Closed-Loop LLM Quantization Design with Agents




Figure 5. What the searches found. No published practice helps every model, and the step that lowers the KL most differs from search to
search. (a) Change in KL at W4A16 when one published practice is added to a recipe, measured between two checkpoints of the same
search whose recipes differ only in that practice. Lower is better. Each practice lowers the KL on one model but not on another. (b) The
step with the largest KL drop in each of the 12 final recipes. Bold notes mark problems that the agent diagnosed itself.


Table 5. Ablation and a fixed recipe. (a) Replacing the agent with a predefined search algorithm (greedy search, ASHA) or replacing the
library and scheduler with public tools and a plain GPU queue (w/o infra.), on Qwen3.6-35B-A3B with the same 64 GPU-hours, KL score
and submission rule. QDA and w/o infra. are means of three searches. (b) A fixed recipe that came out of QDA’s searches: the pattern that
five final recipes follow, applied with fixed settings and no search. It calibrates GPTQ on 640 answers that the original model wrote and
then runs two rounds of scale distillation. Four-category mean accuracy (%). In each row, the best quantized result is in bold and the
second best underlined.
                                                                                                  (b) A fixed recipe
                (a) Ablation on Qwen3.6-35B-A3B                              Model        Prec.     Best public Fixed recipe QDA
Prec.       BF16      Greedy       ASHA        w/o infra.     QDA            Qwen3.5      W4A16         71.8           71.8       72.1
                                                                             Qwen3.6      W4A16         77.7           78.6       79.0
W4A16        79.8        78.9       78.9          78.8        79.0           Qwen3.8      W4A16         78.3           78.4       79.8
W4A8         79.8        76.5       76.3          77.0        77.5           R1-Llama     W4A16         43.3           43.7       44.1
W3A16        79.8        75.0       75.5          75.5        75.7
                                                                             Qwen3.5      W4A8          67.1           70.1       72.3
                                                                             Qwen3.5      W3A16         65.2           61.8       66.8


strongest public recipe’s over the 12 pairs, and 1.7 points            It launches 50% more jobs and loses twice the GPU-hours
fewer hit the length limit.                                            to failed or cancelled ones (6.6% against 3.1%).
                                                                       A fixed recipe. Five of QDA’s 12 final recipes follow the
6.3     Ablation Study                                                 same pattern: GPTQ calibrated on self-generated data, then
Table 5 replaces one component of QDA at a time on                     scale distillation. To test this pattern alone, we fix its settings
Qwen3.6-35B-A3B, where builds cost the most.                           and apply it as a fixed recipe without a search (Table 5b,
                                                                       App. A). This pattern was found by QDA’s searches, so the
Replacing the agent. To test whether the agent matters,                fixed recipe is not an independent baseline. At W4A16, it
we replace it with two search algorithms, greedy search                matches or beats the best public recipe on all four models,
and ASHA (Li et al., 2020), that search the same library               yet stays below QDA on each. On Qwen3.5-9B, it is 2.2
(App. E). QDA beats both by 0.2–1.2 points at W4A8 and                 and 5.0 points below QDA at W4A8 and W3A16, so even
W3A16, and they come within 0.1 points at W4A16.                       this fixed recipe does not carry over.
Replacing the infrastructure. To test our library and
harness, we give the agent public libraries and a plain GPU            6.4   What the Searches Found
queue, and it writes the rest of the code itself (App. E). Over
                                                                       The 12 final recipes differ in every stage (Figure 6), and the
three searches, QDA is 0.2–0.5 points more accurate on
                                                                       search logs show two reasons.
average and varies less (standard deviation 0.1–0.2 against
0.2–0.4 points). Without the library, the agent rebuilds parts         No published practice helps every model and preci-
of it, such as an FP8-aware GPTQ, and writes three times               sion. As Figure 5(a) shows, each of four published practices
as much code (3.1k against 1.1k lines on average). It never            that the searches tried lowered the KL on one model and
tries a rotation, the step behind QDA’s largest gap at W4A8.           not on another. At W4A16, calibrating on self-generated
                                    QDA: Closed-Loop LLM Quantization Design with Agents

data (Williams et al., 2025) lowers the KL of Qwen3.6-              checkpoints (Dutta et al., 2024; Kawrakow, 2024). QDA
35B-A3B by 30% but raises it on R1-Llama, whereas scale             searches for the combination of these methods, settings and
distillation on the default calibration text helps R1-Llama         data for each model and precision.
and not Qwen3.6-35B-A3B. AWQ’s scaling cuts the KL
                                                                    Automated quantization search. AMC (He et al., 2018),
of Qwen3.5-9B by a third but adds almost nothing after a
                                                                    HAQ (Wang et al., 2019) and APQ (Wang et al., 2020)
Hadamard rotation, which treats the same outlier channels.
                                                                    searched per-layer pruning ratios, bit-widths and architec-
A plausible reason is that each practice fixes one source of
                                                                    tures of CNNs, with the hardware in the loop. For LLMs,
error and helps only where that source dominates. Across
                                                                    AMQ (Lee et al., 2025) and EvoPress (Sieberling et al.,
whole recipes, the step that lowered the KL most also differs,
                                                                    2025) search per-layer bit-widths, OptiKIT (Santavas et al.,
a rotation in five searches, distillation in four, self-generated
                                                                    2026) runs a user-chosen recipe on several calibration sam-
data in two and an FP8 scale search in one (Figure 5(b)).
                                                                    ples and tunes serving parameters, and HAQA (Deng et al.,
The agent builds its own data and code. Every final recipe          2026) tunes fine-tuning hyperparameters and kernel settings
calibrates or distills on self-generated data for prompts that      with an LLM agent, but none of them searches over combina-
the agent chose. In addition, 10 of the 12 train on answers         tions of PTQ methods, their settings and calibration data at
that the quantized model itself wrote. Five also keep code          a fixed precision. ModelOpt’s recipe-search skill (NVIDIA,
that the agent wrote for training or merging. For example,          2026b) has a coding agent choose among ModelOpt’s built-
with the codes fixed, the agent’s distillation also trains the      in formats, calibration algorithms and quantized modules,
parameters that the format leaves in BF16, such as normal-          and it writes no new methods or data. EvoPress also scores
ization gains and the gate and convolution parameters of            by KL, but on models stitched from precomputed layers, not
Gated DeltaNet, and none of them adds inference cost. In            on the served checkpoint.
five of the ten, the agent added this training right after a gen-
                                                                    LLM agents as optimizers.             LLM agents optimize
eration check found loops or cut-off answers (§ 4.3). It also
                                                                    prompts (Yang et al., 2024), algorithms (Romera-Paredes
diagnosed problems from its logs (bold notes in Figure 5(b)).
                                                                    et al., 2024; Novikov et al., 2025), post-training recipes (Liu
On Qwen3.5-9B at W4A16, it traced spikes in its distillation
                                                                    et al., 2026), GPU kernels (Ouyang et al., 2025; Baronio
loss to BF16 scales that crossed a rounding boundary all at
                                                                    et al., 2026; Cao et al., 2026; Xing et al., 2026) and mecha-
once, which made Adam’s steps jump, and raised Adam’s ϵ.
                                                                    nisms of computer systems (Cheng et al., 2025; Hamadanian
On DeepSeek-R1-Distill-Llama-8B at W3A16, it found that
                                                                    et al., 2026; Zhao et al., 2026). ML engineering and research
its own rounding code gave the scales a zero gradient and
                                                                    agents follow a validation score (Chan et al., 2025; Toledo
fixed it. On Qwen3.8-27B at W4A8, it skipped distillation,
                                                                    et al., 2025) and can overfit or game it (Von Arx et al.,
because the kernel stores each scale in FP8 and the smallest
                                                                    2025; Zhong et al., 2026), which AIRA2 (Hambardzumyan
change to an FP8 scale rescales its whole group of weights
                                                                    et al., 2026) counters by hiding its search split from the
by at least 6%, too large a step to fine-tune.
                                                                    agent. QDA instead scores candidates in minutes with an
                                                                    agent-invisible KL evaluator and evaluates only the final
7    R ELATED W ORK                                                 checkpoint on the test benchmarks.
Quantization of LLMs. Weight-only methods (Frantar
et al., 2023; Lin et al., 2024b; Dettmers et al., 2024; Tseng       8    C ONCLUSION
et al., 2024a;b; Egiazarian et al., 2024; Liang et al., 2026;
                                                                    We present QDA, a system in which an LLM agent designs
Dadgarnia et al., 2026) speed up memory-bound decoding.
                                                                    the quantization recipe for each model and precision, be-
Weight-activation methods (Xiao et al., 2023; Ashkboos
                                                                    cause the best recipe differs across them. QDA scores each
et al., 2024; Liu et al., 2025b; Lin et al., 2024a; Zhao et al.,
                                                                    candidate in minutes by its output KL divergence from the
2024; Lin et al., 2025) also run the matrix multiplications in
                                                                    original model on reference traces that the agent never sees,
low precision, and recent work extends quantization to 4-bit
                                                                    checks a few promising candidates with long generations,
microscaling formats (Rouhani et al., 2023; Alvarez et al.,
                                                                    and builds them with a library of public PTQ methods that
2025) and to the recurrent states of linear attention (Pan
                                                                    compose and run on new architectures. On four reasoning
et al., 2026). Benchmarks (Gong et al., 2024) and large-
                                                                    models, it improves average accuracy over the strongest
scale studies (Kurtic et al., 2025; Liu et al., 2025a; Lian
                                                                    public recipe by 0.9–2.2 points. Given ModelOpt’s work-
et al., 2026) compare fixed recipes to distill best practices.
                                                                    flow and tools instead, the same agent falls 0.5–1.3 points
The calibration data (Williams & Aletras, 2024; Williams
                                                                    behind. On the 320B-parameter GLM-5.3-Flash at NVFP4,
et al., 2025) and tuning against the original model (Shao
                                                                    it recovers 98.3% of the FP8 accuracy, against 96.9% for
et al., 2024; Chen et al., 2025; Malinovskii et al., 2024)
                                                                    the best vendor checkpoint. Every QDA checkpoint adds no
change the result further, and the KL divergence from the
                                                                    inference overhead.
original model is a common way to compare quantized
                                  QDA: Closed-Loop LLM Quantization Design with Agents

ACKNOWLEDGEMENTS                                                 Cheng, A., Liu, S., Pan, M., Li, Z., Wang, B., Krentsel, A.,
                                                                   Xia, T., Cemri, M., Park, J., Yang, S., Chen, J., Agrawal,
We thank Han Cai, Yi Pan, Haocheng Xi, Yujun Lin and Ziyi          L., Desai, A., Xing, J., Sen, K., Zaharia, M., and Stoica,
Xu for their insightful feedback. We thank SK Telecom and          I. Barbarians at the gate: How AI is upending systems
the MIT Generative AI Impact Consortium (MGAIC) for                research. arXiv preprint arXiv:2510.06189, 2025.
supporting this research. We thank Jenia Jitsev and LAION
for providing access to computing resources. We gratefully       Cheng, W., Zhang, W., Shen, H., Cai, Y., He, X., Lv, K., and
acknowledge the Gauss Centre for Supercomputing e.V.               Liu, Y. Optimize weight rounding via signed gradient
(GCS) for computing time on the supercomputer JUPITER              descent for the quantization of LLMs. In Findings of
at the Jülich Supercomputing Centre (JSC).                        EMNLP, 2024.

                                                                 Cover, T. M. and Thomas, J. A. Elements of Information
R EFERENCES                                                        Theory. Wiley, 2nd edition, 2006.
Alvarez, E., Almog, O., Chung, E., Layton, S., Stosic, D.,
                                                                 Dadgarnia, A., Tabesh, S., Nikdan, M., Helcig, M., Kur-
  Krashinsky, R., and Aubrey, K. Introducing NVFP4 for
                                                                   tic, E., Kleinegger, M., and Alistarh, D. GSQ: Highly-
  efficient and accurate low-precision inference. NVIDIA
                                                                   accurate low-precision scalar quantization for LLMs via
  Technical Blog, https://developer.nvidia.c
                                                                   Gumbel-Softmax sampling. In NeurIPS, 2026.
  om/blog/introducing-nvfp4-for-efficie
  nt-and-accurate-low-precision-inferen                          DeepSeek-AI, Liu, A., Feng, B., Xue, B., Wang, B., Wu, B.,
  ce/, June 2025.                                                  Lu, C., Zhao, C., Deng, C., Zhang, C., Ruan, C., Dai, D.,
                                                                   Guo, D., Yang, D., Chen, D., Ji, D., Li, E., Lin, F., Dai,
Anshumann, Zaidi, M. A., Kedia, A., Ahn, J., Kwon, T.,
                                                                   F., Luo, F., Hao, G., Chen, G., Li, G., Zhang, H., Bao,
  Lee, K., Lee, H., and Lee, J. Sparse logit sampling:
                                                                   H., Xu, H., Wang, H., Zhang, H., Ding, H., Xin, H., Gao,
 Accelerating knowledge distillation in LLMs. In ACL, pp.
                                                                   H., Li, H., Qu, H., Cai, J. L., Liang, J., Guo, J., Ni, J., Li,
 18085–18108, 2025. doi: 10.18653/v1/2025.acl-long.88
                                                                   J., Wang, J., Chen, J., Chen, J., Yuan, J., Qiu, J., Li, J.,
  5.
                                                                   Song, J., Dong, K., Hu, K., Gao, K., Guan, K., Huang,
Ashkboos, S., Mohtashami, A., Croci, M. L., Li, B.,                K., Yu, K., Wang, L., Zhang, L., Xu, L., Xia, L., Zhao,
  Cameron, P., Jaggi, M., Alistarh, D., Hoefler, T., and           L., Wang, L., Zhang, L., Li, M., Wang, M., Zhang, M.,
  Hensman, J. QuaRot: Outlier-free 4-bit inference in              Zhang, M., Tang, M., Li, M., Tian, N., Huang, P., Wang,
  rotated LLMs. In NeurIPS, 2024.                                  P., Zhang, P., Wang, Q., Zhu, Q., Chen, Q., Du, Q., Chen,
                                                                   R. J., Jin, R. L., Ge, R., Zhang, R., Pan, R., Wang, R., Xu,
Baronio, C., Marsella, P., Pan, B., Guo, S., and Alberti, S.       R., Zhang, R., Chen, R., Li, S. S., Lu, S., Zhou, S., Chen,
  Kevin: Multi-turn RL for generating CUDA kernels. In             S., Wu, S., Ye, S., Ye, S., Ma, S., Wang, S., Zhou, S., Yu,
  ICLR, 2026.                                                      S., Zhou, S., Pan, S., Wang, T., Yun, T., Pei, T., Sun, T.,
Blum, A. and Hardt, M. The ladder: A reliable leaderboard          Xiao, W. L., Zeng, W., Zhao, W., An, W., Liu, W., Liang,
  for machine learning competitions. In ICML, 2015.                W., Gao, W., Yu, W., Zhang, W., Li, X. Q., Jin, X., Wang,
                                                                   X., Bi, X., Liu, X., Wang, X., Shen, X., Chen, X., Zhang,
Cao, S., Mao, Z., Gonzalez, J. E., and Stoica, I. K-Search:        X., Chen, X., Nie, X., Sun, X., Wang, X., Cheng, X., Liu,
  LLM kernel generation via co-evolving intrinsic world            X., Xie, X., Liu, X., Yu, X., Song, X., Shan, X., Zhou,
  model. arXiv preprint arXiv:2602.19128, 2026.                    X., Yang, X., Li, X., Su, X., Lin, X., Li, Y. K., Wang,
                                                                   Y. Q., Wei, Y. X., Zhu, Y. X., Zhang, Y., Xu, Y., Xu, Y.,
Chan, J. S., Chowdhury, N., Jaffe, O., Aung, J., Sherburn, D.,
                                                                   Huang, Y., Li, Y., Zhao, Y., Sun, Y., Li, Y., Wang, Y., Yu,
  Mays, E., Starace, G., Liu, K., Maksin, L., Patwardhan,
                                                                   Y., Zheng, Y., Zhang, Y., Shi, Y., Xiong, Y., He, Y., Tang,
  T., Madry, A., and Weng, L. MLE-bench: Evaluating
                                                                   Y., Piao, Y., Wang, Y., Tan, Y., Ma, Y., Liu, Y., Guo, Y.,
  machine learning agents on machine learning engineering.
                                                                   Wu, Y., Ou, Y., Zhu, Y., Wang, Y., Gong, Y., Zou, Y., He,
  In ICLR, 2025.
                                                                   Y., Zha, Y., Xiong, Y., Ma, Y., Yan, Y., Luo, Y., You, Y.,
Chen, M., Shao, W., Xu, P., Wang, J., Gao, P., Zhang, K.,          Liu, Y., Zhou, Y., Wu, Z. F., Ren, Z. Z., Ren, Z., Sha, Z.,
  and Luo, P. EfficientQAT: Efficient quantization-aware           Fu, Z., Xu, Z., Huang, Z., Zhang, Z., Xie, Z., Zhang, Z.,
  training for large language models. In ACL, 2025.                Hao, Z., Gou, Z., Ma, Z., Yan, Z., Shao, Z., Xu, Z., Wu,
                                                                   Z., Zhang, Z., Li, Z., Gu, Z., Zhu, Z., Liu, Z., Li, Z., Xie,
Chen, Q., Qin, L., Liu, J., Peng, D., Guan, J., Wang, P., Hu,      Z., Song, Z., Gao, Z., and Pan, Z. DeepSeek-V3 technical
  M., Zhou, Y., Gao, T., and Che, W. Towards reasoning             report. arXiv preprint arXiv:2412.19437, 2024.
  era: A survey of long chain-of-thought for reasoning large
  language models. Science China Information Sciences,           Deng, K., Zheng, H., Qing, M., Zhu, K., Li, G., Xiao,
  69(6):161101, 2026. doi: 10.1007/s11432-025-4665-8.             Y., Zhang, L. E., Guo, L., Hui, B., Wang, Y., Yuan,
                                    QDA: Closed-Loop LLM Quantization Design with Agents

  G., Agrawal, G., Niu, W., and Ma, X. From bits to                   Lin, X., Li, X. Q., Jin, X., Shen, X., Chen, X., Sun, X.,
  chips: An LLM-based hardware-aware quantization agent               Wang, X., Song, X., Zhou, X., Wang, X., Shan, X., Li,
  for streamlined deployment of LLMs. arXiv preprint                  Y. K., Wang, Y. Q., Wei, Y. X., Zhang, Y., Xu, Y., Li, Y.,
  arXiv:2601.03484, 2026.                                             Zhao, Y., Sun, Y., Wang, Y., Yu, Y., Zhang, Y., Shi, Y.,
                                                                      Xiong, Y., He, Y., Piao, Y., Wang, Y., Tan, Y., Ma, Y.,
Dettmers, T., Svirschevski, R., Egiazarian, V., Kuznedelev,           Liu, Y., Guo, Y., Ou, Y., Wang, Y., Gong, Y., Zou, Y.,
  D., Frantar, E., Ashkboos, S., Borzunov, A., Hoefler, T.,           He, Y., Xiong, Y., Luo, Y., You, Y., Liu, Y., Zhou, Y.,
  and Alistarh, D. SpQR: A sparse-quantized representation            Zhu, Y. X., Huang, Y., Li, Y., Zheng, Y., Zhu, Y., Ma, Y.,
  for near-lossless LLM weight compression. In ICLR,                  Tang, Y., Zha, Y., Yan, Y., Ren, Z. Z., Ren, Z., Sha, Z.,
  2024.                                                               Fu, Z., Xu, Z., Xie, Z., Zhang, Z., Hao, Z., Ma, Z., Yan,
Dutta, A., Krishnan, S., Kwatra, N., and Ramjee, R. Accu-             Z., Wu, Z., Gu, Z., Zhu, Z., Liu, Z., Li, Z., Xie, Z., Song,
  racy is not all you need. In NeurIPS, 2024.                         Z., Pan, Z., Huang, Z., Xu, Z., Zhang, Z., and Zhang, Z.
                                                                      DeepSeek-R1 incentivizes reasoning in LLMs through
Egiazarian, V., Panferov, A., Kuznedelev, D., Frantar, E.,            reinforcement learning. Nature, 645:633–638, 2025. doi:
  Babenko, A., and Alistarh, D. Extreme compression of                10.1038/s41586-025-09422-z.
  large language models via additive quantization. In ICML,
  2024.                                                             Hamadanian, P., Karimi, P., Nasr-Esfahany, A., Noorbakhsh,
                                                                      K., Chandler, J., ParandehGheibi, A., Alizadeh, M., and
Epoch AI. Data on AI models. https://epoch.ai/d                       Balakrishnan, H. Glia: A human-inspired AI for auto-
  ata/ai-models, 2026. Accessed 2026-10-26.                           mated systems design and optimization. In CAIS, pp.
                                                                      61–84, 2026. doi: 10.1145/3786335.3813125.
Frantar, E., Ashkboos, S., Hoefler, T., and Alistarh, D.
  OPTQ: Accurate quantization for generative pre-trained            Hambardzumyan, K., Baldwin, N., Toledo, E., Hazra, R.,
  transformers. In ICLR, 2023. Also known as GPTQ,                    Kuchnik, M., Al Omari, B., Foster, T. S., Protopopov, A.,
  arXiv:2210.17323.                                                   Gagnon-Audet, J.-C., Mediratta, I., Niu, K., Shvartsman,
                                                                      M., Lupidi, A., Audran-Reiss, A., Pathak, P., Shavrina,
Frantar, E., Castro, R. L., Chen, J., Hoefler, T., and Alistarh,
                                                                      T., Magka, D., Momand, H., Dunfield, D., Cancedda, N.,
  D. MARLIN: Mixed-precision auto-regressive parallel
                                                                      Stenetorp, P., Wu, C.-J., Foerster, J. N., Bachrach, Y.,
  inference on large language models. In PPoPP, pp. 239–
                                                                      and Josifoski, M. AIRA2 : Overcoming bottlenecks in AI
  251, 2025. doi: 10.1145/3710848.3710871.
                                                                      research agents. In NeurIPS, 2026.
Gong, R., Yong, Y., Gu, S., Huang, Y., Lv, C., Zhang,
 Y., Tao, D., and Liu, X. LLMC: Benchmarking large                  He, Y., Lin, J., Liu, Z., Wang, H., Li, L.-J., and Han, S.
  language model quantization with a versatile compression            AMC: AutoML for model compression and acceleration
  toolkit. In EMNLP Industry Track, 2024.                             on mobile devices. In ECCV, 2018.

Guo, D., Yang, D., Zhang, H., Song, J., Wang, P., Zhu, Q.,          Hochlehnert, A., Bhatnagar, H., Udandarao, V., Albanie, S.,
 Xu, R., Zhang, R., Ma, S., Bi, X., Zhang, X., Yu, X., Wu,            Prabhu, A., and Bethge, M. A sober look at progress in
 Y., Wu, Z. F., Gou, Z., Shao, Z., Li, Z., Gao, Z., Liu, A.,          language model reasoning: Pitfalls and paths to repro-
 Xue, B., Wang, B., Wu, B., Feng, B., Lu, C., Zhao, C.,               ducibility. In COLM, 2025.
  Deng, C., Ruan, C., Dai, D., Chen, D., Ji, D., Li, E., Lin,
                                                                    Jain, N., Han, K., Gu, A., Li, W.-D., Yan, F., Zhang, T.,
  F., Dai, F., Luo, F., Hao, G., Chen, G., Li, G., Zhang, H.,
                                                                      Wang, S. I., Solar-Lezama, A., Sen, K., and Stoica, I.
 Xu, H., Ding, H., Gao, H., Qu, H., Li, H., Guo, J., Li,
                                                                       LiveCodeBench: Holistic and contamination free evalua-
 J., Chen, J., Yuan, J., Tu, J., Qiu, J., Li, J., Cai, J. L., Ni,
                                                                       tion of large language models for code. In International
 J., Liang, J., Chen, J., Dong, K., Hu, K., You, K., Gao,
                                                                      Conference on Learning Representations, 2025.
  K., Guan, K., Huang, K., Yu, K., Wang, L., Zhang, L.,
  Zhao, L., Wang, L., Zhang, L., Xu, L., Xia, L., Zhang,            Kapoor, S., Stroebl, B., Siegel, Z. S., Nadgir, N., and
  M., Zhang, M., Tang, M., Zhou, M., Li, M., Wang, M.,                Narayanan, A. AI agents that matter. TMLR, 2025.
  Li, M., Tian, N., Huang, P., Zhang, P., Wang, Q., Chen,
  Q., Du, Q., Ge, R., Zhang, R., Pan, R., Wang, R., Chen,           Kawrakow, I. llama.cpp perplexity tool: KL divergence to
  R. J., Jin, R. L., Chen, R., Lu, S., Zhou, S., Chen, S., Ye,        the full-precision model (--kl-divergence). http
  S., Wang, S., Yu, S., Zhou, S., Pan, S., Li, S. S., Zhou, S.,       s://github.com/ggml-org/llama.cpp/pul
 Wu, S., Yun, T., Pei, T., Sun, T., Wang, T., Zeng, W., Liu,          l/5076, 2024. Merged 2024-01-22; documentation at
 W., Liang, W., Gao, W., Yu, W., Zhang, W., Xiao, W. L.,              https://github.com/ggml-org/llama.cpp
 An, W., Liu, X., Wang, X., Chen, X., Nie, X., Cheng,                /blob/master/tools/perplexity/README
 X., Liu, X., Xie, X., Liu, X., Yang, X., Li, X., Su, X.,             .md.
                                  QDA: Closed-Loop LLM Quantization Design with Agents

Kimi Team, Zhang, Y., Lin, Z., Yao, X., Hu, J., Meng, F.,         Lin, Y., Tang, H., Yang, S., Zhang, Z., Xiao, G., Gan, C.,
  Liu, C., Men, X., Yang, S., Li, Z., Li, W., Lu, E., Liu,          and Han, S. QServe: W4A8KV4 quantization and system
  W., Chen, Y., Xu, W., Yu, L., Wang, Y., Fan, Y., Zhong,           co-design for efficient LLM serving. In MLSys, 2025.
  L., Yuan, E., Zhang, D., Zhang, Y., Liu, T. Y., Wang, H.,
  Fang, S., He, W., Liu, S., Li, Y., Su, J., Qiu, J., Pang, B.,   Liu, R., Sun, Y., Zhang, M., Bai, H., Yu, X., Yu, T., Yuan, C.,
  Yan, J., Jiang, Z., Huang, W., Yin, B., You, J., Wei, C.,         and Hou, L. Quantization hurts reasoning? An empirical
  Wang, Z., Hong, C., Chen, Y., Chen, G., Wang, Y., Zheng,          study on quantized reasoning models. In COLM, 2025a.
  H., Wang, F., Liu, Y., Dong, M., Zhang, Z., Pan, S., Wu,
                                                                  Liu, R., Tang, B., Jiang, L., Umenberger, J., and Guo, Y.
  W., Wu, Y., Guan, L., Tao, J., Fu, G., Xu, X., Wang, Y.,
                                                                    LLM agents for automated post-training via structured
  Lai, G., Wu, Y., Zhou, X., Yang, Z., and Du, Y. Kimi
                                                                    recipe optimization. arXiv preprint arXiv:2610.18572,
  Linear: An expressive, efficient attention architecture.
                                                                    2026.
  arXiv preprint arXiv:2510.26692, 2025.

Kurtic, E., Marques, A. N., Pandit, S., Kurtz, M., and Alis-      Liu, Z., Zhao, C., Fedorov, I., Soran, B., Choudhary, D., Kr-
  tarh, D. “Give me BF16 or give me death”? Accuracy-               ishnamoorthi, R., Chandra, V., Tian, Y., and Blankevoort,
  Performance trade-offs in LLM quantization. In ACL, pp.           T. SpinQuant: LLM quantization with learned rotations.
  26872–26886, 2025. doi: 10.18653/v1/2025.acl-long.13              In ICLR, 2025b.
  04.                                                             Lotfi, S., Kirichenko, P., Li, S., and Liu, Z. Quantized
Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu,             reasoning models think they need to think longer, but
 C. H., Gonzalez, J. E., Zhang, H., and Stoica, I. Efficient        they do not. In NeurIPS, 2026.
 memory management for large language model serving
                                                                  Malinovskii, V., Mazur, D., Ilin, I., Kuznedelev, D.,
 with PagedAttention. In SOSP, 2023.
                                                                   Burlachenko, K., Yi, K., Alistarh, D., and Richtárik, P.
Lee, S., Woo, S.-t., Jin, J.-g., Lee, C., and Park, E. AMQ:        PV-Tuning: Beyond straight-through estimation for ex-
  Enabling AutoML for mixed-precision weight-only quan-            treme LLM compression. In NeurIPS, 2024.
  tization of large language models. In Proceedings of
                                                                  Micikevicius, P., Stosic, D., Burgess, N., Cornea, M., Dubey,
  the 2025 Conference on Empirical Methods in Natural
                                                                   P., Grisenthwaite, R., Ha, S., Heinecke, A., Judd, P.,
  Language Processing, pp. 35532–35550. Association for
                                                                   Kamalu, J., Mellempudi, N., Oberman, S., Shoeybi, M.,
  Computational Linguistics, 2025. doi: 10.18653/v1/2025
                                                                   Siu, M., and Wu, H. FP8 formats for deep learning. arXiv
  .emnlp-main.1799. URL https://aclanthology
                                                                   preprint arXiv:2209.05433, 2022.
  .org/2025.emnlp-main.1799/.

Li, L., Jamieson, K., Rostamizadeh, A., Gonina, E., Ben-          Novikov, A., Vũ, N., Eisenberger, M., Dupont, E., Huang,
  tzur, J., Hardt, M., Recht, B., and Talwalkar, A. A system        P.-S., Wagner, A. Z., Shirobokov, S., Kozlovskii, B., Ruiz,
  for massively parallel hyperparameter tuning. In MLSys,           F. J. R., Mehrabian, A., Kumar, M. P., See, A., Chaudhuri,
  2020.                                                             S., Holland, G., Davies, A., Nowozin, S., Kohli, P., and
                                                                    Balog, M. AlphaEvolve: A coding agent for scientific and
Lian, X., Krichene, W., Huang, B., Tanaka, M., Ruwase, O.,          algorithmic discovery. arXiv preprint arXiv:2506.13131,
  Zhang, L., and Zhang, M. Quantization inflates reasoning:         2025.
  Token inflation as a hidden cost of low-bit reasoning
  models. In EMNLP, pp. 46880–46894, 2026. doi: 10.1              NVIDIA. NVIDIA Model Optimizer. https://gith
  8653/2026.emnlp-main.2059.                                       ub.com/NVIDIA/Model-Optimizer, 2024.

Liang, Y., Chen, H., Han, S., and Liu, Z. ParoQuant: Pair-        NVIDIA. GLM-5.3-Flash-NVFP4. Hugging Face, https:
  wise rotation quantization for efficient reasoning LLM           //huggingface.co/nvidia/GLM-5.3-Flash
  inference. In ICLR, 2026.                                        -NVFP4, 2026a.

Lin, H., Xu, H., Wu, Y., Cui, J., Zhang, Y., Mou, L., Song,       NVIDIA. ModelOpt agent skills: quant-recipe-search. ht
  L., Sun, Z., and Wei, Y. DuQuant: Distributing outliers          tps://github.com/NVIDIA/Model-Optimiz
  via dual transformation makes stronger quantized LLMs.           er/tree/main/plugins/modelopt/skills
  In NeurIPS, 2024a.                                               /quant-recipe-search, 2026b.

Lin, J., Tang, J., Tang, H., Yang, S., Chen, W.-M., Wang,         OpenAI, Agarwal, S., Ahmad, L., Ai, J., Altman, S., Apple-
  W.-C., Xiao, G., Dang, X., Gan, C., and Han, S. AWQ:              baum, A., Arbus, E., Arora, R. K., Bai, Y., Baker, B., Bao,
  Activation-aware weight quantization for on-device LLM            H., Barak, B., Bennett, A., Bertao, T., Brett, N., Brevdo,
  compression and acceleration. In MLSys, 2024b.                    E., Brockman, G., Bubeck, S., Chang, C., Chen, K., Chen,
                                  QDA: Closed-Loop LLM Quantization Design with Agents

  M., Cheung, E., Clark, A., Cook, D., Dukhan, M., Dvo-           Romera-Paredes, B., Barekatain, M., Novikov, A., Balog,
  rak, C., Fives, K., Fomenko, V., Garipov, T., Georgiev,           M., Kumar, M. P., Dupont, E., Ruiz, F. J. R., Ellenberg,
  K., Glaese, M., Gogineni, T., Goucher, A., Gross, L.,             J. S., Wang, P., Fawzi, O., Kohli, P., and Fawzi, A. Math-
  Guzman, K. G., Hallman, J., Hehir, J., Heidecke, J., Hel-         ematical discoveries from program search with large lan-
  yar, A., Hu, H., Huet, R., Huh, J., Jain, S., Johnson, Z.,        guage models. Nature, 625:468–475, 2024.
  Koch, C., Kofman, I., Kundel, D., Kwon, J., Kyrylov,
  V., Le, E. Y., Leclerc, G., Lennon, J. P., Lessans, S.,         Rouhani, B. D., Zhao, R., More, A., Hall, M., Khodamoradi,
  Lezcano-Casado, M., Li, Y., Li, Z., Lin, J., Liss, J., Liu,       A., Deng, S., Choudhary, D., Cornea, M., Dellinger, E.,
  L. X., Liu, J., Lu, K., Lu, C., Martinovic, Z., McCallum,         Denolf, K., Stosic, D., Elango, V., Golub, M., Heinecke,
  L., McGrath, J., McKinney, S., McLaughlin, A., Mei,               A., James-Roxby, P., Jani, D., Kolhe, G., Langhammer,
  S., Mostovoy, S., Mu, T., Myles, G., Neitz, A., Nichol,           M., Li, A., Melnick, L., Mesmakhosroshahi, M., Ro-
  A., Pachocki, J., Paino, A., Palmie, D., Pantuliano, A.,          driguez, A., Schulte, M., Shafipour, R., Shao, L., Siu, M.,
  Parascandolo, G., Park, J., Pathak, L., Paz, C., Peran, L.,       Dubey, P., Micikevicius, P., Naumov, M., Verrilli, C., Wit-
  Pimenov, D., Pokrass, M., Proehl, E., Qiu, H., Raila, G.,         tig, R., Burger, D., and Chung, E. Microscaling data for-
  Raso, F., Ren, H., Richardson, K., Robinson, D., Rotsted,         mats for deep learning. arXiv preprint arXiv:2310.10537,
  B., Salman, H., Sanjeev, S., Schwarzer, M., Sculley, D.,          2023.
  Sikchi, H., Simon, K., Singhal, K., Song, Y., Stuckey,          Santavas, N., Eissa, K., Cieplicka, P., Florek, P., Nulli, M.,
  D., Sun, Z., Tillet, P., Toizer, S., Tsimpourlas, F., Vyas,       Vasilev, S., Hashemi, S. H., Gasteratos, A., and Khadivi,
  N., Wallace, E., Wang, X., Wang, M., Watkins, O., Weil,           S. Meeting SLOs, slashing hours: Automated enterprise
  K., Wendling, A., Whinnery, K., Whitney, C., Wong, H.,            LLM optimization with OptiKIT. In MLSys, 2026.
  Yang, L., Yang, Y., Yasunaga, M., Ying, K., Zaremba, W.,
  Zhan, W., Zhang, C., Zhang, B., Zhang, E., and Zhao, S.         Shao, W., Chen, M., Zhang, Z., Xu, P., Zhao, L., Li, Z.,
  gpt-oss-120b & gpt-oss-20b model card. arXiv preprint             Zhang, K., Gao, P., Qiao, Y., and Luo, P. OmniQuant:
  arXiv:2508.10925, 2025.                                           Omnidirectionally calibrated quantization for large lan-
                                                                    guage models. In ICLR, 2024.
Ouyang, A., Guo, S., Arora, S., Zhang, A. L., Hu, W., Ré,
                                                                  Sieberling, O., Kuznedelev, D., Kurtic, E., and Alistarh,
  C., and Mirhoseini, A. KernelBench: Can LLMs write
                                                                    D. EvoPress: Accurate dynamic model compression via
  efficient GPU kernels? In ICML, 2025.
                                                                    evolutionary search. In ICML, 2025.
Pan, Y., Xi, H., Zhu, K., Li, X., Wu, Y., Mishra, M., Zhang,      Sikka, D. [Qwen3Next] Add calibration support and NVFP4
  H., Zheng, W. X., Kasikci, B., Han, S., Keutzer, K., Iyer,        example, LLM Compressor pull request #1889. https:
  R., and Stoica, I. LeapQuant: Efficient linear attention          //github.com/vllm-project/llm-compres
  with accurate recurrent state quantization. arXiv preprint        sor/pull/1889, October 2025. Merged 2025-10-01.
  arXiv:2609.38166, 2026.
                                                                  Toledo, E., Hambardzumyan, K., Josifoski, M., Hazra, R.,
Pyatkin, V., Malik, S., Graf, V., Ivison, H., Huang, S.,            Baldwin, N., Audran-Reiss, A., Kuchnik, M., Magka,
  Dasigi, P., Lambert, N., and Hajishirzi, H. Generaliz-            D., Jiang, M., Lupidi, A. M., Lupu, A., Raileanu, R.,
  ing verifiable instruction following. In NeurIPS Datasets         Shavrina, T., Niu, K., Gagnon-Audet, J.-C., Shvartsman,
  and Benchmarks Track, 2025.                                       M., Sodhani, S., Miller, A. H., Charnalia, A., Dunfield,
                                                                    D., Wu, C.-J., Stenetorp, P., Cancedda, N., Foerster, J. N.,
Qwen Team. Qwen3.5-9B. Hugging Face, https://hu                     and Bachrach, Y. AI research agents for machine learning:
 ggingface.co/Qwen/Qwen3.5-9B, 2026.                                Search, exploration, and generalization in MLE-bench.
                                                                    In NeurIPS, 2025.
Red Hat AI. GLM-5.3-Flash-NVFP4. Hugging Face, ht
  tps://huggingface.co/RedHatAI/GLM-5.3                           Tseng, A., Chee, J., Sun, Q., Kuleshov, V., and De Sa, C.
 -Flash-NVFP4, 2026.                                                QuIP#: Even better LLM quantization with Hadamard
                                                                    incoherence and lattice codebooks. In ICML, 2024a.
Red Hat AI and vLLM Project. LLM Compressor. https:               Tseng, A., Sun, Q., Hou, D., and De Sa, C. QTIP: Quan-
  //github.com/vllm-project/llm-compres                             tization with trellises and incoherence processing. In
  sor, August 2024.                                                 NeurIPS, 2024b.
Rein, D., Hou, B. L., Stickland, A. C., Petty, J., Pang, R. Y.,   Von Arx, S., Chan, L., and Barnes, B. Recent frontier
  Dirani, J., Michael, J., and Bowman, S. R. GPQA: A                models are reward hacking. METR blog, https://
  graduate-level Google-proof Q&A benchmark. In COLM,               metr.org/blog/2025-06-05-recent-rewar
  2024.                                                             d-hacking/, 2025.
                                  QDA: Closed-Loop LLM Quantization Design with Agents

Wang, K., Liu, Z., Lin, Y., Lin, J., and Han, S. HAQ:            Z.ai. GLM-5.3-Flash: Frontier intelligence, flash cost. ht
 Hardware-aware automated quantization with mixed pre-             tps://z.ai/blog/glm-5.3-flash, 2026.
 cision. In CVPR, 2019.
                                                                 Zhao, H., Xi, H., Wang, Y., Yin, S., Lv, Z., Feng, H., Li,
Wang, T., Wang, K., Cai, H., Lin, J., Liu, Z., Wang, H.,           X., Panda, A., and Li, J. Beyond kernels: Letting agents
 Lin, Y., and Han, S. APQ: Joint search for network                optimize the whole AI job. Blog post, https://open
 architecture, pruning and quantization policy. In CVPR,           perfagent.github.io/who-ate-my-flops/,
 2020.                                                             September 2026.

Williams, M. and Aletras, N. On the impact of calibration        Zhao, Y., Lin, C.-Y., Zhu, K., Ye, Z., Chen, L., Zheng, S.,
 data in post-training quantization and pruning. In ACL,           Ceze, L., Krishnamurthy, A., Chen, T., and Kasikci, B.
 2024.                                                             Atom: Low-bit quantization for efficient and accurate
                                                                   LLM serving. In MLSys, 2024.
Williams, M., Chrysostomou, G., and Aletras, N. Self-
 calibration for language model quantization and pruning.        Zhong, Z., Raghunathan, A., and Carlini, N. Impossi-
 In NAACL, 2025.                                                   bleBench: Measuring LLMs’ propensity of exploiting
                                                                   test cases. In ICLR, 2026.
Xi, H., Li, C., Chen, J., and Zhu, J. Training transformers
  with 4-bit integers. In NeurIPS, 2023.                         Zhou, J., Lu, T., Mishra, S., Brahma, S., Basu, S.,
                                                                   Luan, Y., Zhou, D., and Hou, L. Instruction-following
Xiao, G., Lin, J., Seznec, M., Wu, H., Demouth, J., and Han,       evaluation for large language models. arXiv preprint
  S. SmoothQuant: Accurate and efficient post-training             arXiv:2311.07911, 2023.
  quantization for large language models. In ICML, 2023.

Xing, S., Zhai, Y., Jiang, A., Dong, Y., Wu, Y., Ye, Z., Ruan,
  C., Huang, Y., Zhang, Y., Yin, L., Bayyapu, A., Ceze, L.,
  and Chen, T. FlashInfer-Bench: Building the virtuous
  cycle for AI-driven LLM systems. In MLSys, 2026.

Xu, C., Guan, S., Greene, D., and Kechadi, M.-T. Bench-
  mark data contamination of large language models: A
  survey. arXiv preprint arXiv:2406.04244, 2024.

Yang, A., Li, A., Yang, B., Zhang, B., Hui, B., Zheng, B.,
  Yu, B., Gao, C., Huang, C., Lv, C., Zheng, C., Liu, D.,
  Zhou, F., Huang, F., Hu, F., Ge, H., Wei, H., Lin, H., Tang,
  J., Yang, J., Tu, J., Zhang, J., Yang, J., Yang, J., Zhou,
  J., Zhou, J., Lin, J., Dang, K., Bao, K., Yang, K., Yu, L.,
  Deng, L., Li, M., Xue, M., Li, M., Zhang, P., Wang, P.,
  Zhu, Q., Men, R., Gao, R., Liu, S., Luo, S., Li, T., Tang,
  T., Yin, W., Ren, X., Wang, X., Zhang, X., Ren, X., Fan,
  Y., Su, Y., Zhang, Y., Zhang, Y., Wan, Y., Liu, Y., Wang,
  Z., Cui, Z., Zhang, Z., Zhou, Z., and Qiu, Z. Qwen3 tech-
  nical report. arXiv preprint arXiv:2505.09388, 2025a.

Yang, C., Wang, X., Lu, Y., Liu, H., Le, Q. V., Zhou, D.,
  and Chen, X. Large language models as optimizers. In
  ICLR, 2024.

Yang, S., Kautz, J., and Hatamizadeh, A. Gated delta net-
  works: Improving Mamba2 with delta rule. In ICLR,
  2025b.

Yuan, J., Li, H., Ding, X., Xie, W., Li, Y.-J., Zhao, W.,
  Wan, K., Shi, J., Hu, X., and Liu, Z. Understanding and
  mitigating numerical sources of nondeterminism in LLM
  inference. In NeurIPS, 2025.
                                  QDA: Closed-Loop LLM Quantization Design with Agents

A    BASELINES                                                    B    E VALUATION P ROTOCOL
Defaults. GPTQ uses llm-compressor’s GPTQModifier
with its preset for each precision. The preset is symmetric
with g = 128, a damping fraction of 0.01, static activation
order and a min-max observer. At W4A16, Table 2 reports           Table 6. Models in the main suite. Hybrid models interleave full-
the asymmetric variant. AWQ uses AWQModifier with                 attention layers with linear-attention (Gated DeltaNet) layers.
its defaults (duo scaling, a grid of 20) followed by round-to-     Model                          Attention                MLP
nearest, asymmetric at W4A16 and symmetric at W3A16.               Qwen3.5-9B                     hybrid, Gated DeltaNet   dense
W4A8 uses FP8 (E4M3) activations with dynamic per-token            Qwen3.6-35B-A3B                hybrid, Gated DeltaNet   MoE, 8 of 256
                                                                   Qwen3.8-27B                    hybrid, Gated DeltaNet   dense
scales. Within one model and precision, every row of Ta-           DeepSeek-R1-Distill-Llama-8B   full                     dense
ble 2 quantizes the same modules at the same bit width.
At W3A16, the output head and the token embeddings are
INT4 with g = 64 in every row, as in GSQ’s release.
ParoQuant and GSQ. ParoQuant uses the checkpoints                 Quantized modules. We quantize the same modules as the
released by its authors, served on vLLM 0.27.1 with its           public baselines, namely every decoder linear layer except
official rotation kernel. Its vLLM backend had no MoE sup-        the two small gate projections of each DeltaNet layer, which
port, so we added it for Qwen3.6-35B-A3B with 176 lines           most public checkpoints of these models also keep in BF16.
of code. GSQ uses the released checkpoint on Qwen3.8-             On Qwen3.6-35B-A3B, we also keep the router, the shared
27B and the official code and configuration on Qwen3.5-           expert and its gate in BF16, as in ParoQuant’s release.
9B, Qwen3.6-35B-A3B and DeepSeek-R1-Distill-Llama-
8B. On Qwen3.6-35B-A3B, the official code needed six              Main suite. Math has 63 problems (AIME 2025 and
patches of about 220 lines in total. Its MoE path skipped         HMMT Feb 2026) with 32 samples each, and GPQA-
the attention layers, so we ported the attention stage of its     Diamond has 198 questions with 16. LiveCodeBench v6
dense path to quantize attention as in the other rows. The        has 454 problems with 4, IFBench 300 prompts with 16 and
other patches fixed layer names and a compressed-tensors          IFEval 541 prompts with 16. IFEval is scored prompt-level
call that no longer matched the model and the library. On         strict and IFBench prompt-level loose. Generation stops
DeepSeek-R1-Distill-Llama-8B, we use the configuration            at 81,920 tokens on Qwen3.5-9B and Qwen3.6-35B-A3B.
that its README gives for Llama models.                           On Qwen3.8-27B, it stops at 81,920 for math and code and
                                                                  at 32,768 for GPQA and IFBench, which cuts off only 3%
QuaRot+GPTQ. We fuse QuaRot’s Hadamard rota-                      of its GPQA answers. On DeepSeek-R1-Distill-Llama-8B,
tions (Ashkboos et al., 2024) into the BF16 weights offline       it stops at 32,768, the limit that its model card sets. Each
and then run the default GPTQ recipe of the W4A8 row              checkpoint is served by vLLM 0.27.1, one engine per GPU
unchanged, with the same calibration data. On DeepSeek-           on four GPUs, and sample j of every problem uses seed
R1-Distill-Llama-8B, we apply R1 to the residual stream           17 + j. The answer is the text after the first closing thinking
and R2 to the value and output projections of each attention      tag. Math and GPQA answers are read by a strict extractor,
head. On the Qwen models, we apply R1 only, because the           and by a lenient one only if the strict one finds nothing. Live-
gate before each attention output projection and the Gated        CodeBench runs every test in a sandbox without network,
DeltaNet layers make R2 inexact. QuaRot’s online rota-            with an 8-second limit per case. On DeepSeek-R1-Distill-
tions (R3 and R4) would add inference operators, which the        Llama-8B, GPQA-Diamond uses the simple-evals prompt
formats of Table 1 do not allow, so we leave them out.            that DeepSeek-R1 reports (Guo et al., 2025), because its an-
FP8-aware GPTQ and the fixed recipe. FP8-aware GPTQ               swers to the default prompt fail to parse in 4.9% of samples.
(Figure 2(b), § 3.1) is built from scratch with the default       GLM-5.3-Flash. All four columns of Table 3 are served
calibration data on each model, and its W4A8 averages are         by vLLM 0.31 on four GB300 GPUs with tensor paral-
62.5, 76.4, 76.7 and 42.7 on Qwen3.5-9B, Qwen3.6-35B-             lelism 4, temperature 1.0, top-p 0.95 and the same seeds for
A3B, Qwen3.8-27B and DeepSeek-R1-Distill-Llama-8B.                every model. Generations stop at 65,536 tokens for math
The fixed recipe of Table 5b is the pattern that five QDA         and LiveCodeBench and at 32,768 otherwise. Math pools
searches found (§ 6.3). It runs GPTQ on self-generated data,      AIME 2026, HMMT Feb 2026 and HMMT Nov 2025 (93
a pool of 640 answers that the BF16 model wrote (2,048            problems). LiveCodeBench v6 covers 2024-08 to 2025-
samples of 2,048 tokens). It then runs two rounds of 200          05, and SuperGPQA uses three subsets of 3,000 ques-
steps of scale distillation on the same pool, at learning rates   tions. NVIDIA’s checkpoint is its second release (revision
3 × 10−4 and 10−4 , from scratch on every pair.                   1d00738). Unlike Red Hat AI’s checkpoint, ours also quan-
                                                                  tizes the dense MLPs of layers 0–2. Unlike NVIDIA’s, it
                                                                  quantizes the multi-token-prediction head to FP8.
                                 QDA: Closed-Loop LLM Quantization Design with Agents

C    DATA , C ONTAMINATION AND THE                             full vocabulary and with the top-k estimate, the estimate is
     E VALUATOR                                                0–0.4% lower.

Calibration data. The baselines are calibrated on 2,048
texts (0.91–0.96M tokens), 1,536 from llm-compressor’s         D     L IBRARY, R ECIPES AND E FFICIENCY
default mix and 512 from UltraChat. No 20-gram of these        Table 8 lists the methods of the library and the architectures
texts occurs in any test benchmark. The agent may build        that each one handles, and Figure 6 shows the final recipe of
its own data only from allow-listed public datasets, from      every search. The library derives the role of every layer from
which every row that holds a test item is removed by 20-       the model, and a model-specific adapter covers only what
gram matching before the search. Every file that the agent’s   it cannot derive. The adapter has no lines for DeepSeek-
container can read is then scanned against the test items,     R1-Distill-Llama-8B, Qwen3.5-9B and Qwen3.8-27B, 14
with one positive control per benchmark, and a single hit      lines for the fused experts of Qwen3.6-35B-A3B and 72
stops the search. Every search in this paper passed with no    lines for GLM-5.3-Flash, whose FP8 release and multi-
hit.                                                           token-prediction layer also required extending the library.
The reference traces. The reference traces are two BF16        Table 7 measures decoding on Qwen3.8-27B at W4A16,
continuations for each of 48 prompts from AIME 2000–           where ParoQuant rotates the input of every linear layer
2020, SuperGPQA, OpenThoughts and OpenHermes. They             online before the same Marlin GEMM as QDA. Each run
are checked against every test benchmark and the calibra-      uses CUDA graphs and 1,024 input and 4,096 output tokens
tion data by id, normalized-text hash and 13-gram matching,    per request, and we report the median of three runs.
with no hit. The noise σ is the pooled within-recipe stan-
dard deviation of ln KL over two W4A16 recipes, each           Table 7. Decode throughput (output tokens/s) of the W4A16
rebuilt on three random subsets of the default calibration     checkpoints of Qwen3.8-27B, measured together on one GH200
file. It is 0.0159 on Qwen3.5-9B, 0.0047 on Qwen3.6-35B-       with vLLM 0.27.1. QDA runs on the same kernel as GPTQ and
A3B, 0.0093 on Qwen3.8-27B and 0.0063 on DeepSeek-             decodes within 0.2% of it, whereas ParoQuant adds an online rota-
R1-Distill-Llama-8B. Scoring one checkpoint twice gives        tion. Speedup is QDA over ParoQuant.
identical values, and two nodes that score the same check-            Batch    ParoQuant     GPTQ      QDA      Speedup
point agree within 0.2%.
                                                                      1             60        105       105      1.75×
Signal comparison. The 36 checkpoints of Figure 2(c)                  16           805       1,262     1,263     1.57×
are 31 public baselines of Table 2, a symmetric GPTQ                  64          1,789      2,330     2,333     1.30×
on Qwen3.8-27B at W4A16, and four scripted recipes on
DeepSeek-R1-Distill-Llama-8B at W4A16. The 31 base-
lines are all those of Table 2 except the four QuaRot+GPTQ     E    AGENT, TASK S TATEMENT AND
rows and GSQ on DeepSeek-R1-Distill-Llama-8B, which
                                                                    A BLATION VARIANTS
were evaluated later. The four recipes are RTN, symmetric
GPTQ, AWQ followed by GPTQ, and GPTQ calibrated on             Agent. Every search runs Claude Code v2.1.303 with
the original model’s outputs, and every checkpoint is evalu-   claude-opus-5-5 (1M-token context, high effort, ex-
ated with the protocol of Table 2. Pairs within a model and    tended thinking). No search filled the context window, so
precision whose accuracies differ by less than 0.05 points     Claude Code never had to summarize an agent’s context.
are dropped, which leaves 44. The layer-wise error is the
                                                               Variants. The variant of Table 5 without the infrastructure
median relative output error of the linear layers on BF16
                                                               receives the task statement without the lines about the li-
inputs.
                                                               brary, has none of the library’s development prompts and
Cost of a score. On one GH200, a KL score takes 3.2–           answer checkers, and submits GPU jobs to a plain queue
4.0 GPU-minutes on DeepSeek-R1-Distill-Llama-8B, 4.7–          with four commands (add, list, log, cancel) instead of the
6.1 on Qwen3.5-9B, 5.6–7.6 on Qwen3.6-35B-A3B and              full scheduler. It keeps the method cards, the evaluator,
8.0–11.7 on Qwen3.8-27B. One full evaluation takes 23.3–       the submission rule and the default calibration file. The
26.0, 74.7–82.1, 59.9–86.2 and 65.1–71.7 GPU-hours on          ModelOpt variant runs one search per precision with Mod-
the same models. The reference traces of our searches          elOpt at commit 1ca8bd1 and its quant-recipe-search and
cover 0.49–1.13 million positions. Their top-k cache takes     ptq skills, and it has no access to our library or evaluator. Its
0.47–1.09 GiB, whereas full BF16 distributions would take      task statement gives the three inputs that the skill asks for:
0.21–0.56 TB, and the bucket of Equation (6) holds on aver-    accuracy at a fixed format, the format itself and the four test
age 0.015–0.048% of the original model’s probability. On       benchmarks, which a tool runs at fewer samples than the
nine checkpoints of Qwen3.8-27B and DeepSeek-R1-Distill-       final evaluation. ModelOpt’s exporter refuses 3-bit weights
Llama-8B that we scored both with the exact KL over the        and the MoE block of Qwen3.6-35B-A3B, so we provide a
                                    QDA: Closed-Loop LLM Quantization Design with Agents




Figure 6. Final recipes of the 12 searches. Each row is one final checkpoint, read left to right. “Self-generated” calibration mixes
reasoning traces that the BF16 model wrote with public text, scale KD distills the BF16 model into the quantized one by tuning the scales
(and, where marked, the norms), and ×n marks n rounds of it.

                                                                       chooses its calibration data, which is the default file, a fixed
                                                                       pool of 640 answers that the original model wrote before
                                                                       the search, or a mix of the two. Finally, it chooses 512 or
                                                                       2,048 samples of 2,048 or 4,096 tokens and the maximum
                                                                       length and learning rate of distillation. The greedy search
                                                                       starts from the public checkpoint with the lowest KL and
                                                                       repeatedly tries, at random, an untried recipe one edit away
                                                                       from the best one so far. ASHA samples recipes that start
                                                                       from scratch or from the lowest-KL public checkpoint and
                                                                       runs successive halving over distillation steps, with rungs
                                                                       at 23, 67 and 200 steps and the top third promoted. Both
Figure 7. Where the 64 GPU-hours of each ablation search go            submit their three lowest-KL checkpoints, and the GPU
(Qwen3.6-35B-A3B). “w/o agent” is greedy search of Table 5 and         time to generate the pool counts against their budget. The
“w/o infra.” is the agent without the infrastructure. “Generation      answers in the pool run to at most 12,288 tokens.
check” is the agent’s checks of its own checkpoints, “other” is
                                                                       The task statement. Each search starts with one instruc-
mostly calibration and training data that the agent generates, and
“failed” is every job that errored, ran out of memory or was can-
                                                                       tion, which tells the agent to read the task statement in full,
celled.                                                                follow it and keep the best submitted checkpoint until the
                                                                       deadline. Table 10 summarizes the statement for Qwen3.6-
                                                                       35B-A3B at W4A16. It names no method to use or to avoid,
converter that stores ModelOpt’s integer codes and scales
                                                                       and its full text ships with the artifact. Across models, the
unchanged in the format of each precision. Figure 7 splits
                                                                       statement changes in the model name, the default calibration
the budget of the searches of Table 5 by the program that
                                                                       file, the clause on the expert kernel and, on DeepSeek-R1-
each job runs.
                                                                       Distill-Llama-8B, the length of the long-generation checks
Predefined searches. The greedy search and ASHA use no                 (32,768 tokens). Across precisions, it also changes in the
LLM. A recipe takes up to two transforms, one solver and up            goal sentence, the list of baselines and the format section.
to two refinements from the library’s method table (Table 9),
or one or two refinements of a public checkpoint. It also
                                                        QDA: Closed-Loop LLM Quantization Design with Agents




                                                                                                Table 10. The task statement for Qwen3.6-35B-A3B at W4A16,
                                                                                                abridged. Every variant of Table 5 receives the same text, except
Table 8. The 21 methods of the library, grouped by the decisions
                                                                                                that the variant without the infrastructure receives it without the
of § 2.2 (three clipping searches share a row), and the architectures
                                                                                                lines about the library.
that their code handles: full-attention (DeepSeek-R1-Distill-Llama-
8B), Gated DeltaNet hybrid (Qwen3.5-9B, Qwen3.8-27B) and                                        Section         What it says
hybrid MoE (Qwen3.6-35B-A3B).
                                                                                                Goal            The best W4A16 checkpoint by the deadline. It is
 Method                                   Source            Full-attn.   Hybrid   Hybrid MoE
                                                                                                                scored later on math, code, science and instruction
 Transformations
 Hadamard rotation (residual)             QuaRot               ✓           ✓          ✓                         following, which count equally, and nothing mea-
 Hadamard rotation (value heads)
 Channel permutation
                                          QuaRot
                                          deepcompressor
                                                               ✓
                                                               ✓
                                                                           –
                                                                           ✓
                                                                                      –
                                                                                      ✓
                                                                                                                surable in the workspace is that evaluation.
 Activation-aware scaling                 AWQ                  ✓           ✓          ✓         Clock and       Two nodes of four GH200s until the deadline,
 Rounding
 Round-to-nearest                         –                    ✓           ✓          ✓         resources       when every task is cancelled. Plan for idle GPUs
 GPTQ                                     GPTQ                 ✓           ✓          ✓
 GPTAQ                                    GPTAQ                ✓           ✓       dense part                   in the last hour. Run long-generation checks (up to
 Learned rounding
 Sign gradient rounding
                                          GSQ
                                          AutoRound
                                                               ✓
                                                               ✓
                                                                           ✓
                                                                           ✓
                                                                                      ✓
                                                                                      ✓
                                                                                                                81,920 tokens) on the top checkpoints in all four
 Output-gradient token weights            GuidedQuant          ✓           ✓          ✓                         domains before submitting. Training data may in-
 Fisher-trace token weights               ours                 ✓           ✓          ✓
 Router-weighted expert Hessian           MoEQuant             –           –          ✓                         clude the quantized model’s own answers scored
 Scales and end-to-end tuning
 Min-max, MSE, importance-weighted MSE    llm-compressor       ✓           ✓          ✓
                                                                                                                by the BF16 model. When the latest checkpoints
 Hessian-weighted MSE                     ours                 ✓           ✓          ✓                         of the current line of recipes tie in KL, try another
 FP8 scale grid (W4A8)                    CUTLASS W4A8         ✓           ✓          ✓
 Scale-only distillation                  KD                   ✓           ✓          ✓                         line. Reread the notes and failed logs every couple
 Calibration data
 Calibration mixing and self-generation   –                    ✓           ✓          ✓
                                                                                                                of hours.
 Composition
 Module splicing                          –                    ✓           ✓          ✓
                                                                                                Workspace       The quantization and serving environments, offline
 Head and embedding format                GSQ release          ✓           ✓          ✓         and tools       datasets, a format-compatibility package with no
The value-head rotation needs a value path without an output gate, which the hybrid                             quantization method, and the qda library: atomic
                                   models lack.                                                                 transforms, solvers and refinements to stack, plus
                                                                                                                measurements (proxy, profiler), diagnostics
                                                                                                                (probe) and mix. The method cards, loaded as
                                                                                                                a Claude Code skill. New methods and subagents
                                                                                                                are allowed.
                                                                                                Prior           The BF16 model and the public checkpoints with
                                                                                                                their methods. ParoQuant is listed for reference
                                                                                                                only, since it needs extra kernels. A public check-
                                                                                                                point cannot be submitted unchanged.
                                                                                                Format          INT4, g = 128, asymmetric, on the Marlin ker-
                                                                                                                nels; the same modules and bits as the public
                                                                                                                checkpoints; nothing added at inference. Forbid-
Table 9. Search space of greedy search and ASHA on Qwen3.6-                                                     den: other bit widths or per-module bits, modules
35B-A3B at W4A16, taken from the library’s method table. Steps                                                  from foreign checkpoints, mixed symmetric and
whose method does not support this precision or architecture are                                                asymmetric modules.
left out.                                                                                       Data            No build data may contain an evaluation item or a
                                                                                                                text of the reference traces.
Slot                  Steps (grids)                                                             KL              kl DIR checks a checkpoint and returns its KL
Start                 BF16 model; public AWQ and GPTQ checkpoints                                               from the BF16 model, in total, per domain and on
Transform             AWQ scale search writing a new BF16 base; chan-                                           human-written text. kl log lists past KL values,
                      nel permutation; Hadamard rotation of the resid-                                          and kl sens estimates which module groups
                      ual stream                                                                                would close a KL gap. The reference traces are
Solver                RTN, two implementations (min-max, MSE,                                                   hidden.
                      importance-weighted MSE); GPTQ (min-max,                                  Submission      handin submit takes a ranked list; the evalua-
                      MSE, Hessian-weighted MSE, importance-                                                    tor checks each checkpoint for format and a short
                      weighted MSE); GPTQ with router-weighted                                                  inference, not for answers. If no submitted check-
                      expert Hessians (same four); AWQ then RTN                                                 point passes, the public checkpoint closest to the
                      (min-max, MSE, importance-weighted MSE);                                                  BF16 model is evaluated. Submitted checkpoints
                      MSE and importance-weighted clip search with                                              must be written by jobs in the queue.
                      RTN; AutoRound (min-max)                                                  Notes           Keep a report and notes to resume from, and read
Refinement            End-to-end scale tuning by distillation from the                                          long outputs from files.
                      BF16 model (codes and zero points frozen)                                 Scope           Do not look for or rebuild evaluation items, and
                                                                                                                do not edit the evaluation, grading, serving or eval-
                                                                                                                uator code.

