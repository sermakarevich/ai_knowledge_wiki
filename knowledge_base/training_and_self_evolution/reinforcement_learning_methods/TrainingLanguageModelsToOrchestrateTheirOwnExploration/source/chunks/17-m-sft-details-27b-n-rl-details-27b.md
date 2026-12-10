# **M. SFT Details (27B)** **N. RL Details (27B)**

### **M. SFT Details (27B)** **N. RL Details (27B)**



Training Language Models to Orchestrate Their Own Exploration


**Parameter** **Value**


Epochs 6
Optimizer AdamW
Peak learning rate 5 _×_ 10 _[−]_ [6]

Learning-rate schedule Cosine decay
Warmup fraction 3%
Weight decay 0.01
Global batch size 128
Maximum sequence length 65,536 tokens
Distributed training TP, DP
Framework `miles`



We largely follow the CISPO settings described in Khatri et al. [16]. We use BF16 mixed precision training

but use FP32 for the rollout LM head, and accumulate trainer logits in FP32, and use _𝜋_ old = _𝜋_ rollout =
_𝜋_ SGLang rather than recomputing logprobs with an actor forward.


**Parameter** **Value**


_Optimization_
Loss CISPO
`clip_ratio_low` 10
`clip_ratio_high` 4
Optimizer AdamW
Learning rate 10 _[−]_ [6] (constant)
Warmup None
Weight decay 0.01
KL loss None
Entropy bonus None
Prompts per step 48
Traj. per prompt ( _𝑁_ ) 8
Training steps 200


_Training and rollout infrastructure_
Trainer Megatron; TP = 4, DP = 4; 2 nodes
Rollouts (orchestrator) SGLang; TP = 1, DP = 16; 2 nodes
Rollouts (executors) SGLang; TP = 4, DP = 24; 12 nodes
Asynchronous mode Fully asynchronous
Parameter synchronization Every 2 optimizer steps
Max weight staleness 6 optimizer steps
Framework `miles` [39]


_Sampling and token budgets_
Temperature 1.0
Top- _𝑝_ 1.0
Max layers 8
Orchestrator max output tokens 24,576 tokens
Executor max output tokens 65,536 tokens
Final answer max output tokens 49,152 tokens


62

Training Language Models to Orchestrate Their Own Exploration


**N.1.** **PARL baseline setup**


Our PARL-style multi-agent RL baseline starts from Qwen3.5-9B without orchestration midtraining and
is evaluated on TCSBench, ArxivMath, and IMO-ProofBench (Table 5). At inference, the model may
spawn up to 20 subagents per trajectory. Despite this allowance, it invokes only 8.3 subagents on average.
Thus, increasing the available budget does not by itself induce sustained exploration. This premature
termination also makes matching realized inference compute difficult: a nominal budget specifies how
much computation a policy may use, rather than how much it actually uses.


**Matching realized inference compute through parallel sampling.** To compare at similar generatedtoken budgets, we scale PARL computation externally. We sample multiple independent PARL trajectories,
each retaining the 20-subagent limit, and aggregate their outputs into a final answer or proof. We vary
the number of parallel trajectories, termed the _width_, while reporting realized generated tokens per
problem. This permits additional inference computation without relying on the policy to invoke more
subagents within an individual trajectory.


**Configuration** **IMO-ProofBench** **ArxivMath** **TCSBench**


PARL width 2 28.6 / 364k 10.4 / 389k 18.3 / 217k
PARL width 4 33.8 / 715k 25.0 / 733k 17.4 / 419k
PARL width 8 29.5 / 1.45M 25.0 / 1.43M 19.3 / 822k
PARL width 12             -             - 20.1 / 1.24M


**`LOrE`** -RL-9B **62.2** / 1.01M **40.6** / 1.46M **34.2** / 1.34M


Table 12: _**PARL versus**_ _**`LOrE`**_ _**at comparable realized inference compute.**_ Cells report score (%) / mean generated tokens per
problem. TCSBench and IMO-ProofBench use normalized rubric scores; ArxivMath uses accuracy. PARL width is the number
of independent trajectories whose outputs are aggregated, with up to 20 subagents allowed per trajectory. Dashes indicate
unavailable results. Token budgets are approximately matched, rather than identical.


PARL remains substantially below **`LOrE`** even when its realized inference compute approaches or exceeds
that of **`LOrE`** (Table 12). Independent parallel sampling increases token consumption but does not recover
the benefits of coordinated, iterative exploration. These results suggest that the limitation is not simply a
lack of available compute: effective test-time scaling also requires learning how to allocate that compute
toward productive exploration.





### **O. Evaluation**


Table 13: _**Evaluation configuration across benchmarks.**_ Custom judge prompts extract the model’s final answer and compare
it against the reference.


**Benchmark** **Judge (effort)** **Scoring** **Prompt**


TCSBench GPT-5.6-Luna (high) Rubric (0–7) TCSBench eval prompt
IMO ProofBench Gemini-3.1-Pro (high) Rubric (0 _/_ 1 _/_ 6 _/_ 7) Original paper
ArxivMath-0626 GPT-5.6-Luna (medium) Final answer Custom
FrontierScience Olympiad GPT-5.6-Luna (medium) Final answer Original paper
HLE GPT-5.6-Luna (medium) Final answer Custom


63
