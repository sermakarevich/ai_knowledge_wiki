> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Multimodal, embodied, and specialized models

**In one sentence:** Extra looped passes help only when the schedule matches the task — the question, block order, expert, or intermediate depth being used — and apparent adaptive gains shrink once they are compared with fixed or randomized schedules at the same mean pass count.

## Key points

- In AdaLoop for audio, the question guides both interpretation and computation: on MMAR with Qwen2.5-Omni-7B it averages 5.7 passes for signal-property questions versus 2.6 for semantic-content questions, and removing the question from the halting unit lowers mean accuracy.
- At a fixed computation budget, block order still matters in speech synthesis: cycling a block after eight other transformations gives lower Seed-TTS word error than applying the same block twice consecutively, but at 32 sampling steps the consecutive schedule has a lower predicted speech-quality score.
- In embodied control, RD-VLA stops refining an action chunk when successive proposals converge, then uses a separate binary threshold: a high iteration count triggers execution of a shorter action sequence, trading sooner feedback for more frequent model calls.
- Matching the mean budget changes the verdict: RD-VLA's 7.93 mean passes on LIBERO are about 34% below a 12-pass reference but less than 1% below an 8-pass fixed baseline with similar success.
- Different downstream tasks peak at different depths: in recAMPLIFY, zero-shot protein-contact recovery peaks at the final (sixth) pass, while supervised probes for fold, localization, and stability peak at the fourth or fifth pass.
- For LoopLook visual question answering at a mean of 1.89 passes, a benchmark-aware randomized schedule reaches 68.3% versus 68.5% for per-question adaptation, so most of the headline gain is allocation across benchmarks rather than selecting harder questions within them.
- When the target is fixed quality rather than fixed depth, the treatment of uncertainty can reverse the ranking: on stored Ouro-1.4B predictions, a one-sided 95% bootstrap bound cuts estimated savings and swaps which exit policy looks cheaper.

---

## Question-conditioned audio processing

A transcript that accurately conveys what was said may omit how fast or how loudly someone spoke. In AdaLoop, the question guides both the interpretation of the recording and the amount of computation spent on it (Lee Seung-woo & Qi, 2026). Between the audio encoder and the language model, audio features attend to the question while groups of attention heads process different temporal windows. Each pass contributes to a cumulative stopping signal and to the representation that the language model reads.

On MMAR with Qwen2.5-Omni-7B, AdaLoop averages **5.7 passes** on questions about signal properties and **2.6** on questions about semantic content. Removing the question from the halting unit lowers mean accuracy (Lee Seung-woo & Qi, 2026, Fig. 2 and Table 2).

The two categories can contain different recordings, so the pass-count gap alone does not prove the question caused the difference. To isolate the effect, an experiment could pair several questions about the same clip, matching answer format and baseline difficulty, and change the question only at the halting unit to separate the choice of depth from the interpretation of the audio.

## Synthesis with a fixed number of block calls

Even with a fixed amount of computation per sample, speech quality can vary with the order in which the blocks run (Section 3.1). Ai et al. (2026) compare two passes through a stack of nine blocks with two consecutive applications of each block. In the first schedule, eight other transformations separate the uses of a block; in the second, each block acts directly on its own output. "Both require 18 block evaluations per guidance branch at each sampling step (Equation (17))."

On Seed-TTS at 32 sampling steps, switching from cycling to consecutive reuse lowers Whisper's mean word error rate per synthesized utterance from **2.60% to 2.03%**. The predicted speech quality score (UTMOS), however, falls from **3.90 to 3.75**. On LibriSpeech-PC, word error rises from **2.14% to 2.26%**, with a paired 95% bootstrap interval for the difference that includes zero. At four steps, the schedules differ by just 0.05 and 0.10 percentage points in word error rate on Seed-TTS and LibriSpeech-PC, respectively (Ai et al., 2026, Secs. 4.2–4.3).

The sampling budget also affects which part of the network benefits most from repetition. Holding size and depth fixed, the authors move six repeated blocks from the beginning of the model to the end. At 32 steps this lowers word error by 0.17 points on Seed-TTS and 0.14 on LibriSpeech-PC. At four steps, the same change raises word error by 3.44 and 5.97 points, respectively (Ai et al., 2026, Secs. 4.2–4.3).

## 7.3. Embodied models and action prediction

A robot can refine a sequence of actions much as a speech generator refines a sequence of acoustic features. In control, however, spending longer on the same prediction can change the outcome: the scene may change while a vision-language-action (VLA) model computes its next move, and that move determines what the robot observes next. Evaluating predictions on recorded scenes misses both effects.

### Action refinement

Recurrent-Depth VLA (RD-VLA) extracts visual and task features once per observation. A recurrent Transformer head uses these features, learned queries, and the robot's proprioceptive state to refine a proposed sequence of actions, called an *action chunk* (Tur et al., 2026). The robot can revise the entire sequence several times before taking a new measurement.

RD-VLA makes two decisions before the robot moves. First, the action head stops refining the proposal when the squared distance between successive proposals falls below a tolerance. Second, the binary policy compares the number of iterations with a separate threshold. A high count prompts the robot to execute a shorter sequence of actions (Tur et al., 2026, Eqs. 7–8). The robot receives feedback sooner but may have to call the model more often.

On LIBERO, RD-VLA uses a mean of 7.93 passes under the binary policy labeled $5 \times 10^{-4}$ (Tur et al., 2026, Table II). The mean is about 34% below the twelve fixed passes used as a reference by Azizi et al. (2026b, Table 16). Eight fixed passes attain similar success, however, and 7.93 is less than 1% below that baseline (Table 11). Estimating the cost of a complete episode also requires knowing how many calls the policy makes and how the reported mean weights calls, episodes, and tasks (Section 7.5).

_Table 11._ Adaptive policies and two fixed depths for each model. LoopLook (Qwen2.5-VL-3B) averages accuracy over MMStar, $V^*$, and HallusionBench and depth over questions (Ye et al., 2026b, Table 5). RD-VLA averages success over four LIBERO suites. Its adaptive policy uses the binary rule labeled $5 \times 10^{-4}$ (Tur et al., 2026, Table II).

|  | LoopLook |  | RD-VLA |  |
| --- | --- | --- | --- | --- |
| **Policy** | Mean visual passes | Accuracy (%) | Mean action passes | Success (%) |
| Adaptive | 1.89 | 68.5 | 7.93 | 92.5 |
| Nearest fixed depth | 2.00 | 67.9 | 8.00 | 92.6 |
| Higher fixed depth | 4.00 | 69.1 | 12.00 | 93.0 |

### Revisiting the observation

Unlike RD-VLA, VeloLoop updates the visual features. On each pass its encoder returns to the same observation embeddings but interprets them using memory from the previous pass (Adith, 2026). The resulting features condition a flow-based action decoder that can reuse them throughout sampling.

On 56 held-out Tabletop-1.1k demonstrations, a single checkpoint gives the same arm-joint mean absolute error to two decimal places (**3.24°**) at one, two, and three passes. At batch size one on a shared GPU, median latency including ten flow steps rises from **84 to 94 ms** between one and three passes (Adith, 2026, Table 2). A separate experiment favors training with several supervised readouts, although the learning-rate schedules also differ and only one training seed is available. The physical robot ran at three passes in a single session. The effect of the shorter delay on task success remains unmeasured.

### Scheduling vision and action separately

Dao et al. (2026) assign separate depths to the video and action experts in LoopedWAM. The model caches video features for the current observation and runs the action expert at every sampling step. Increasing the depth of each expert by one adds a single video pass per observation but $S$ action passes over $S$ sampling steps. Latency also reflects how long each expert takes per pass (Dao et al., 2026, Eq. 4).

Yang et al. (2026b) developed a separate model, also named LoopedWAM, in which the action expert can stop at a different depth on each denoising step. Its gate learns from the exit that minimizes action loss plus a depth penalty on each training example. Both systems can revise an action without a new observation.

### Choosing among candidate trajectories

A planner that proposes several trajectories must also decide which one to follow. In LoopDrive, replacing four independent scoring blocks with one block applied eight times reduces the model from **21 to 18 million parameters**. With a recurrent scene encoder and trajectory decoder in both systems, the Predictive Driver Model Score (PDMS) on the NAVSIM validation split falls from **91.5 to 90.9** (Weng et al., 2026, Table 5a).

The authors also give both scorers the same 64 candidates per scene. The recurrent scorer achieves a PDMS of 90.8 versus 91.5 for the untied scorer. Penalties for an at-fault collision or leaving the drivable area can reduce the score to zero. The recurrent scorer selects a zero-point trajectory on **618 scenes**, compared with **522** for the untied scorer (Weng et al., 2026, Table 9). As in code generation (Section 5), the ability to choose among candidates can limit performance even with the proposals held fixed.

## 7.4. Scientific sequences and inverse problems

### Which intermediate states are useful?

An action predictor can use the task description to decide which details of a scene to retain. A protein encoder often has to produce a representation before the downstream task is known. The best depth for predicting where a protein is found in a cell may differ from the best depth for identifying contacts between residues. In a six-pass version of recAMPLIFY trained for 100,000 steps, zero-shot recovery of these contacts on CASP16 peaks at the final pass. Supervised probes for protein fold, cellular localization, and stability peak at the fourth or fifth pass (Jha et al., 2026, Fig. 3b). The readouts differ as well as the targets, so the experiment gives only a starting point for choosing the depth of a new prediction.

A model can also combine representations from several depths. For a given input, let $p_r$ be the weight assigned to state $H^{(r)}$, with $p_r \ge 0$ and $\sum_r p_r = 1$. The combined state and the weighted mean depth are:

$$H = \sum_{r=1}^{R} p_r H^{(r)}, \qquad \bar{r} = \sum_{r=1}^{R} r p_r \quad \text{(18)}$$

The weighted mean summarizes how the readout draws on different depths. Computing the mixture still requires reaching the deepest state with positive weight. In the halt-only variant of recAMPLIFY, $\bar{r}$ averages 3.57 (Jha et al., 2026, Sec. 5.1). With eight layers in the block and two each before and after it, the mean corresponds to $2 + 8 \times 3.57 + 2 \approx 33$ layers. Computing all six states for the reported evaluation takes $2 + 8 \times 6 + 2 = 52$ layer applications. A model able to sample an exit as it runs could stop earlier, but its readout would receive one sampled state in place of the mixture.

For a single target, examining the predictions at each pass can reveal which errors additional depth corrects. In RNA base-pair prediction the main gain is in recall. On bpRNA, Eco-RNA's F1 score rises from **73.10%** at the first pass to **75.40%** at the fourth. Recall rises from 65.31% to 68.62%, while precision moves from 83.00% to 83.67%. Four more passes bring F1 to 75.48% (Chen et al., 2026b, Table A5).

When only some tokens receive further updates, a gain can reflect either the choice of tokens or the features computed for them. The bioMoR study compares four ways to incorporate biological knowledge into a classifier of gene-expression profiles. At four passes, providing this information to the embeddings, attention, and router together gives the highest macro-F1 on all four datasets. Providing it only to the router gives a mean rank of 3.5 out of four, with first place best (Howlader et al., 2026, Fig. 5). The comparison cannot isolate the value of routing because the other components also change the states the router receives.

### When can an early prediction be supervised?

In image reconstruction, every pass can produce an estimate of the same unknown image, making it possible to supervise the entire sequence of estimates. In magnetic resonance imaging, several images can agree with the measurements from an undersampled scan. The model must infer missing detail while remaining consistent with the observed signal. LoopMR alternates an update that encourages agreement with the measurements and a shared Transformer that revises the image using the current discrepancy and features retained from earlier iterations (He et al., 2026b).

At a fixed depth of twelve iterations, sharing the 8.35M-parameter Restormer block raises mean structural similarity (SSIM) from **0.9257 to 0.9265** on ten CC359 test volumes at tenfold undersampling (He et al., 2026b, Table IV). Sharing a convolutional block of similar size in E2E-VarNet instead lowers SSIM from 0.9169 to 0.9141.

Models trained for twelve and 24 iterations with a shared Restormer both attain 0.9265 at their respective endpoints. Running the twelve-iteration model for another twelve iterations has a different effect. When only the final training iteration receives supervision, SSIM falls by 0.024 between iterations twelve and 24 (He et al., 2026b, Fig. 7).

Supervising every intermediate image reduces peak SSIM from 0.9265 to 0.9255 but limits the subsequent drop to 0.0012. It also improves early estimates. By the fourth iteration, SSIM is within 0.004 of the best score achieved with final supervision alone.

The comparison with graph reachability (Section 5.2) suggests when intermediate supervision is likely to help. An early reconstruction estimates the same image as a later one, so its errors can guide the next revision. On a graph, an intermediate state may still be carrying evidence to a position that cannot yet receive it. Requiring an answer at that point may reward predictions based on local cues at the expense of transmitting the evidence.

## 7.5. Adaptive depth at a fixed mean pass count

When a model makes useful predictions at several depths, it can distribute the available passes unevenly across inputs. Gains can come from spending more on certain tasks or from recognizing harder examples within a task. How much of the gain in visual question answering could a policy recover simply by knowing which benchmark a question came from?

We use published LoopLook results (Table 11) to separate the benefit of allocating passes across benchmarks from that of selecting questions within each benchmark. Following work on random routing (Ong et al., 2025), we compare adaptive execution with randomized schedules. We first match the overall budget, then match each benchmark's budget separately.

### One rule for all benchmarks

With a common checkpoint and the exit fixed at one, two, three, or four passes, LoopLook reports accuracies of **63.2%, 67.9%, 68.0%, and 69.1%**, respectively, averaged equally across three benchmarks (Ye et al., 2026b, Table 5 and App. D.6). Even at a fixed exit, each visual token can weight the available states differently.

Let $A_r$ denote the score at depth $r$. If the depth $R$ is drawn independently of the input with probabilities $w_r = \Pr(R = r)$, the expected depth and score satisfy:

$$(E[R],\, E[A_R]) = \sum_{r=1}^{4} w_r (r, A_r). \quad \text{(19)}$$

Here each question receives one randomly chosen depth. In Equation (18), by comparison, the model computes several states and combines them in a single prediction.

The attainable pairs of mean depth and accuracy form the convex hull of the four measured points. The best score at a given mean depth lies on its upper boundary, where at most two depths suffice. At **1.89 passes**, the best common rule chooses one pass with probability 0.11 and two otherwise. Its expected accuracy is **67.4%**, compared with the reported adaptive score of **68.5%** (Figure 9a).

![Figure 9a: LoopLook overall score versus mean visual passes](images/source-p38-1.png)

### Allocation across benchmarks

The three benchmarks contribute equally to the score, despite large differences in size. MMStar has 1,500 questions, $V^*$ has 191, and HallusionBench has 951 (Ye et al., 2026b, Tables 5 and 9). Because the budget gives each question equal weight, an extra pass for every question in $V^*$ costs about one-eighth as much as the same increase for MMStar. A fixed budget can therefore yield different scores depending on how passes are distributed across benchmarks.

We evaluated all $4^3 = 64$ assignments of one fixed depth to each benchmark. At a mean of 1.89 passes, the best random mixture of two assignments reaches **68.3%**, within about 0.2 percentage points of the adaptive policy. Both assignments use two passes for MMStar and four for $V^*$. For HallusionBench the mixture selects two passes with probability 29.3% and one otherwise.

Weighting accuracy by the number of questions changes the optimal allocation. At the same mean depth of 1.89, the best mixture now gives $V^*$ two passes instead of four. Its score is 63.64% against 64.76% for the adaptive policy, widening the gap from about 0.2 to 1.1 percentage points. We chose both mixtures retrospectively using rounded published scores. Their performance on new data is unknown.

### Separate budgets

Matching each benchmark's budget separately asks how well the adaptive policy selects questions within that benchmark. Ye et al. (2026b, Fig. 5 and accompanying text) report adaptive means of 1.51, 2.62, and 2.35 passes for MMStar, $V^*$, and HallusionBench, respectively. Their sample-weighted mean is 1.893. Assuming the same checkpoint as in the authors' Table 5, we optimize a random mixture at each of these three means. On MMStar, a mixture of one and two passes gives 59.1% against 64.5% for adaptive execution. The corresponding differences (adaptive minus randomized) are −0.8 points on $V^*$ and +0.2 on HallusionBench (Figure 9b).

![Figure 9b: LoopLook adaptive minus randomized accuracy within each benchmark](images/source-p38-2.png)

Why does the adaptive policy gain 5.4 points on MMStar but only 0.2 points overall? When the budget is shared across benchmarks, a policy that knows only the benchmark can give every MMStar question two passes by spending less on HallusionBench. At MMStar's own mean of 1.51 passes, the best random mixture assigns a second pass with probability 0.51. Both comparisons match mean pass counts, although latency can still vary with image resolution.

### Work over a robot episode

Each question above is scored once. In robotic control, one decision can change how often the model has to predict again. On LIBERO, the binary RD-VLA policy scores 4.4 percentage points below eight fixed passes on Spatial, but 1.0, 2.6, and 0.6 points higher on Object, Goal, and Long, respectively (Figure 9c). The four displayed differences average −0.05 points. Subtracting the separately rounded overall scores in Table 11 gives −0.1 points. Giving Spatial more weight would favor the fixed policy more strongly.

![Figure 9c: RD-VLA adaptive minus eight fixed passes on LIBERO suites](images/source-p38-3.png)

_Figure 9._ Adaptive depth compared with randomized and fixed schedules. (a) Each curve gives the best expected accuracy at a given mean depth for the indicated set of randomized schedules. We average accuracy over benchmarks and depth over questions. Circles show fixed depths and the diamond shows LoopLook at a mean of 1.89 passes. (b) Bars show adaptive accuracy minus the best randomized accuracy at the same mean depth within each benchmark (Ye et al., 2026b, Fig. 5, Tables 5 and 9). (c) On LIBERO we compare the success rates of the binary RD-VLA policy and eight fixed passes (Tur et al., 2026, Table II). All calculations use rounded published results, and the mixtures are retrospective comparisons.

Translating these scores into a comparison at equal cost requires knowing how often each policy calls the model. Let $J \ge 1$ count calls in an episode and $\bar{R}$ denote their mean depth. The expected number of passes per episode is:

$$E[J\bar{R}] = E[J]E[\bar{R}] + \mathrm{Cov}(J, \bar{R}). \quad \text{(20)}$$

Averaging over episodes estimates $E[\bar{R}]$. Pooling calls instead estimates $E[J\bar{R}]/E[J]$. Under either convention the reported mean of 7.93 passes is insufficient to recover expected work per episode. An early success might avert a later call, while executing a shorter action chunk could increase the number of calls.

Randomizing once per episode among fixed policies preserves the linear relation in Equation (19) if we use each policy's expected total work and success rate. Choosing a depth at every call can produce trajectories that none of the fixed policies would follow. Since each action can change the next observation, the success rates of the fixed policies no longer suffice to predict the outcome of switching between them.

## 8. Evaluation and Systems

The cost of an action policy depends on how often the robot needs a new prediction. In language generation, even the cost of a single prediction can be hard to infer from the chosen depth. A decoder can choose a token at pass two yet execute passes three and four to prepare keys and values for later tokens. Even if the decoder skips those passes, the request may occupy a slot in a batch until other requests finish. To relate depth to inference time, we examine which operations a policy saves, how it uses memory, and how a system schedules the remaining work.

### 8.1. Choosing a comparison

The appropriate comparison changes with the decision to be made. To allocate computation at inference time, we can compare policies on a single checkpoint. To choose an architecture, we must account for the cost of obtaining that checkpoint as well. Models trained for the same number of steps on the same tokens can have very different training costs.

For example, the two deeper untied B/32 denoisers and the looped denoiser in Table 10 all require **267 GFLOPs per inference call**. Supervising intermediate layers of the untied model raises its training cost from **809 to 1,246 GFLOPs** per sample per step. Only then does its training budget match that of the fully supervised Looped-DiT configuration (Chng et al., 2026, Tables 2 and 8).

A fixed sampling budget also changes how many calls each model can afford. At 146 GFLOPs per call, 50 calls to the shallower MiniT2I model cost 7,300 GFLOPs, enough for only 27 calls to Looped-DiT. Comparing 50 calls with 27 would approximately match denoiser computation, excluding guidance, image decoding, and sampler overhead.

A fixed quality target reverses the question. Which policy reaches the target at the lowest cost? Since accuracy is estimated from a finite sample, the treatment of uncertainty can change which policy appears cheapest.

Using stored Ouro-1.4B predictions on 4,750 test questions, Pagadala (2026, Tables 2–5) compares a learned probe with a version of Ouro's gate that chooses one exit per question. The study counts every pass after the chosen exit as work saved and gives the fraction saved on each of three benchmarks equal weight. The estimates exclude the cost of running the probe.

On each benchmark, the goal is to stay within one percentage point of four-pass accuracy. The study selects an exit threshold and a maximum depth for each policy on development data. When it applies the constraint to the observed loss of accuracy, estimated test savings average **33.7% for the probe and 35.9% for the gate**. The probe then misses the accuracy target on all three test benchmarks and the gate on two.

A more conservative rule applies the same constraint to a one-sided 95% bootstrap upper bound on the development loss. Estimated savings fall to **23.9% for the probe and 18.6% for the gate**, reversing the ranking. All test point estimates now meet the target, although some upper bounds still exceed it. On HellaSwag the observed losses are 0.40 and 0.13 points, with upper bounds of 1.60 and 1.33 points, respectively (Pagadala, 2026, Table 4).

### 8.2. The cost of deciding whether to continue

_This heading closes the chunk; its body is not included in the source chunk._

**Covers:** Question-conditioned audio processing and synthesis with a fixed number of block calls; 7.3 Embodied models and action prediction; 7.4 Scientific sequences and inverse problems; 7.5 Adaptive depth at a fixed mean pass count; 8 Evaluation and Systems through 8.1 Choosing a comparison and the 8.2 heading.
