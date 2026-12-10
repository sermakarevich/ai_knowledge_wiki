# **F. RC and RSA Baselines**

### **F. RC and RSA Baselines**

We consider two existing harnesses for allocating additional test-time compute: _Reasoning Cache_ (RC)

and _Recursive Self-Aggregation_ (RSA). Like the **`LOrE`** harness, both harnesses repeatedly call the same
underlying language model, but organize the intermediate computation differently. RC develops a single
solution sequentially via a compressed summary, or “cache”, whereas RSA maintains a population of
parallel solutions and repeatedly combines them.


**F.1.** **Reasoning Cache**


Reasoning Cache (RC) alternates between a reasoning step and a summarization step, and does not make
use of parallel compute. Let _𝑥_ denote the problem and let _𝑠_ 0 = ∅ be an initially empty cache (empty
string). At round _𝑡_, given some token budget _𝐻_, the model produces a candidate solution conditioned on
the problem and the current cache:


_𝑦𝑡_ _∼_ _𝜋𝜃_ ( _𝑥, 𝑠𝑡−_ 1 _, ℐ_ RC _,_ reason) _._ (11)


The reasoning prompt _ℐ_ RC _,_ reason instructs the model to treat the cache as memory of the work done so far,
and to expend additional computation improving upon this work by verifying previous claims, repairing
errors, completing unfinished lines of reasoning or exploring new lines of work, for example. Importantly,
every round is asked to produce a complete candidate answer, rather than merely proposing the next
reasoning step or a direction to explore.


Except after the final round, a second model call summarizes the latest candidate solution and the
previous cache into a new cache:


_𝑠𝑡_ _∼_ _𝜋𝑠_ ( _𝑥, 𝑠𝑡−_ 1 _, 𝑦𝑡, ℐ_ RC _,_ summ) _._ (12)


The cache is intended to preserve useful facts, promising approaches, intermediate results etc. It is not
required to reproduce the full preceding solution, as partial solutions may be summarized and used in
future steps. The final output is the candidate solution from the last reasoning round, _𝑦𝑇_ ; no additional
summary is required after this round.


45

Training Language Models to Orchestrate Their Own Exploration


The motivation for RC is to enable sequential exploration. The cache maintains a compressed state from
prior explorations, and subsequent reasoning calls can learn from this state to direct their own, improved
reasoning. Unlike **`LOrE`**, RC does not make use of parallel exploration, and does not direct exploration
via explicit exploration directions, relying instead on the model to implicitly improve upon prior work.


In our experiments, we use _𝑇_ = 8 rounds and sample three independent RC trajectories per problem for
evaluation. The same model is used for both reasoning and cache construction, with role specific prompts
and decoding settings. For both Qwen3.5 models, we set a maximum token budget of 90,000 for the
reasoning step and 4096 for the summarization step, which is performed with thinking disabled. For
Inkling and DeepSeek, we set a maximum token budget of 128,000 (with reasoning effort `high` ) for the
reasoning step, and 8192 for the summarization step, which is performed with reasoning effort `low` .


**RC Training.** In the original RC paper, the authors train the reasoning model to better exploit the RC
harness using RL. This is done using GRPO, with gradients propagating to the reasoning steps only.
Rewards are assigned myopically, with reasoning step _𝑦𝑖_ assigned reward _𝑅𝑖_ rather than some future
reward _𝑅>𝑖_ . We implement this training approach in our RC training baseline experiment in Section 5,
using the same RL dataset that we use to train **`LOrE`** -9B, and using the same RL setup described in
Section 5.


**F.2.** **Recursive Self-Aggregation**


The Recursive Self-Aggregation (RSA) harness instead maintains a population of candidate solutions that
is repeatedly aggregated over rounds. In the first round, the model independently samples _𝑁_ solutions
to the original problem:

_𝑦_ 1 [(] _[𝑗]_ [)] _∼_ _𝜋𝜃_ ( _𝑥, ℐ_ RSA _,_ reason) _,_ _𝑗_ _∈{_ 1 _, . . ., 𝑁_ _}._ (13)


We denote the resulting population of solutions by



1 [(] _[𝑗]_ [)] }︁ _𝑁_



(14)
_𝑗_ =1 _[.]_



_𝒜_ 1 =



{︁



_𝑦_ [(] _[𝑗]_ [)]



For each subsequent round _𝑡>_ 1 and population slot _𝑗_, we sample a subset _𝒮𝑡_ [(] _[𝑗]_ [)] of at most _𝐾_ valid

candidates from the preceding population _𝒜𝑡−_ 1. The model is then asked to synthesize their useful ideas
into one improved candidate solution:



_,_ _𝑗_ _∈{_ 1 _, . . ., 𝑁_ _}._ (15)



_𝑦𝑡_ [(] _[𝑗]_ [)] _∼_ _𝜋𝜃_



(︁



_𝑥, 𝒮𝑡_ [(] _[𝑗]_ [)] _[,][ ℐ]_ [RSA] _[,]_ [agg]



_𝑥, 𝒮_ [(] _[𝑗]_ [)]



)︁



The population at round _𝑡_ is therefore



}︁ _𝑁_ (16)

_𝑗_ =1 _[.]_



_𝒜𝑡_ =



{︁



_𝑦_ [(] _[𝑗]_ [)]



_𝑡_



The aggregation prompt _ℐ_ RSA _,_ agg explicitly warns that the supplied solutions may be incomplete or
incorrect. The model is instructed to resolve disagreements, retain useful components, and attempt a
different strategy when none of the candidates is adequate.


When a model response separates the reasoning CoT from the final answer via, for example, `</think>`,
we propagate only the public text to subsequent aggregation rounds. Malformed or truncated responses
without `</think>` are excluded. If fewer than _𝐾_ valid candidates remain, RSA aggregates all surviving
candidates; the trajectory terminates early only if none survive.


46

Training Language Models to Orchestrate Their Own Exploration


After _𝑇_ population rounds, we perform one final aggregation over all valid members of _𝒜𝑇_ :



_𝑥, 𝒜_ [valid] _𝑇_ _, ℐ_ RSA _,_ agg



_,_ (17)



)︁



_𝑦𝑇_ +1 _∼_ _𝜋𝜃_



(︁



yielding a single answer, _𝑦𝑇_ +1. This is the final answer we provide for evaluation.


The core premise behind RSA is to augment sequential improvement and refinement with parallel
exploration. The idea is to exploit the underlying stochasticity of LLM inference to generate a diverse
population of answers, which can be aggregated into a higher-quality final answer. This is similar to
simpler, non-sequential parallel exploration methods like majority vote or universal self-consistency.
Unlike **`LOrE`**, RSA does not require the model to generate explicit directions for exploration, and relies
entirely on the underlying stochasticity of sampling for exploration. As we show in Section 3.2, parallel
sampling through RSA, even at a high temperature, does not yield the diversity of directions required to
substantially scale exploration.


For the base-model comparisons in Table 1, we use ( _𝑁, 𝐾, 𝑇_ ) = (4 _,_ 2 _,_ 8): four candidates per population,
parent subsets of two, and eight rounds (the initial generation followed by seven recursive aggregation
rounds). We then perform a final all-candidate aggregation, giving at most _𝑁𝑇_ + 1 = 33 model calls
per trajectory. We evaluate one RSA trajectory per problem; RC uses three independent trajectories
per problem. We set the maximum output token limit to 128k for Qwen3.5 and DeepSeek (with `high`
reasoning effort for the latter) and 262k for Inkling-2-Small (with `xhigh` reasoning effort). We use the
same inference settings for our **`LOrE`** experiments in Section 3.





### **G. Compute Matched Experiments**


We conduct additional experiments to investigate whether **`LOrE`** ’s performance improvements arise

primarily from increased test-time compute or from more effective allocation of computation. We
compare **`LOrE`** -RL-9B against alternative reasoning harnesses. In all experiments, we report performance
as a function of the mean number of generated tokens per trajectory, allowing comparisons at comparable
inference compute budgets.


**G.1.** **Comparisons with alternative reasoning harnesses**


Figure 18 compares **`LOrE`** -RL-9B against RSA and RC across several test-time compute settings. We
evaluate RSA under different configurations of parallelism and aggregation ( _𝑁_ = 4 _, 𝐾_ = 2; and
_𝑁_ = 8 _, 𝐾_ = 2), including a parallel-sampling-only variant (RSA with _𝑇_ = 1, where we scale compute
only in parallel), and RC with sequential reasoning and context compaction. For each baseline, we
experiment with both the base Qwen3.5-9B model and its standard RL-trained variant.


We find that **`LOrE`** -RL-9B generally achieves higher performance at almost all inference compute budgets,

particularly on TCSBench and IMO ProofBench, where the gains remain substantial even at large token
budgets. On ArxivMath, several baselines are competitive at smaller budgets, but **`LOrE`** achieves higher
performance as additional compute becomes available. These results indicate that **`LOrE`** ’s improvements
cannot be attributed solely to greater inference computation, and demonstrate the benefits of explicitly
learning to orchestrate exploration over alternative methods of allocating test-time compute.


47

Training Language Models to Orchestrate Their Own Exploration



ArxivMath
40


32


24


16


0 400 800 1200 1600


40


32


24


16


0 400 800 1200 1600


40


32


24


16


0 400 800 1200 1600


40


32


24


16


0 400 800 1200 1600

Mean tokens generated (k)



IMO-ProofBench


60


50


40


30


0 300 600 900


60


50


40


30


0 300 600 900


60


50


40


30


0 300 600 900


60


50


40


30


0 300 600 900



36


30


24


18


12


36


30


24


18


12


36


30


24


18


12


36


30


24


18


12



TCSBench


0 400 800 1200 1600


0 400 800 1200 1600


0 400 800 1200 1600


0 400 800 1200 1600



![](../images/source-p48-1.png)

![](../images/source-p48-2.png)

![](../images/source-p48-3.png)

![](../images/source-p48-4.png)

![](../images/source-p48-5.png)

![](../images/source-p48-6.png)

![](../images/source-p48-7.png)

![](../images/source-p48-8.png)

![](../images/source-p48-9.png)

![](../images/source-p48-10.png)

![](../images/source-p48-11.png)

![](../images/source-p48-12.png)

**Figure** 18: _**Compute-matched**_ _**comparison**_ _**of**_ _**`LOrE`**_ _**against**_ _**alternative**_ _**reasoning**_ _**harnesses.**_ Performance on TCSBench,
ArxivMath, and IMO-ProofBench as a function of mean generated tokens per trajectory. We compare **`LOrE`** -RL-9B ( _𝐾_ = 5)
against Recursive Self-Aggregation (RSA) with several parallelism and aggregation configurations, and Reasoning Cache (RC),
using both base Qwen3.5-9B and its standard RL-trained counterpart. The RSA _𝑇_ = 1 configuration scales the number of
parallel reasoning trajectories at fixed depth, resembling parallel sampling with a final aggregation step that synthesizes the
outputs into a final answer or proof. **`LOrE`** -RL-9B generally outperforms the baselines at comparable compute, particularly on
TCSBench and IMO-ProofBench.
