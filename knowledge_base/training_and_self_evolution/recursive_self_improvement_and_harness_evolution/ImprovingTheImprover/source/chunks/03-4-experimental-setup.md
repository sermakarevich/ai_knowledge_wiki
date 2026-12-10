# **4 Experimental Setup**

### **4 Experimental Setup**


**4.1** **Research Questions**


Our experiments focus on web search agents and are designed to address the following three research questions:


6

- **RQ1 (Existence)** : Does recursive harness improvement emerge during creator–executor co-evolution?


   - **RQ2 (Benefits):** Does creator–executor co-evolution yield greater performance gains on web search

tasks than fixed-creator iterative harness optimization?


   - **RQ3 (Evolutionary Patterns):** What patterns characterize successful creator–executor co-evolution in

web search agents?


**4.2** **Datasets**


We conduct experiments on three web search benchmarks. We use **BrowseComp-Plus** [3], along with

**DeepSearchQA** [9] and **WideSearch** [28]. These benchmarks cover challenging fact-finding and broad

information-gathering tasks. Due to the computational cost of recursive harness improvement, we sample 120

tasks from each benchmark and partition them into an evolution set evo and a meta-evaluation set meta at a
D D
ratio of 1:2. The meta-evaluation set is further divided equally into adaptation and test splits for creator-level

evaluation. The test split of the meta-evaluation also serves as the held-out evaluation set for executor-level

analysis, as these tasks are excluded from co-evolution feedback.


**4.3** **Evaluation**


**4.3.1** **Task-Level Evaluation.**


To evaluate task completion, we follow the benchmark-specific evaluation metrics. For BrowseComp-Plus, we

report Accuracy, Evidence Recall, and Search Calls. For DeepSearchQA, we report F1, Precision, Recall, All

Answers Correct, Fully Incorrect, and Correct with Excessive Answers. For WideSearch, we report Item-level

F1, Row-level F1, and Success Rate. Detailed definitions of these metrics are provided in Appendix B.

For integrity evaluation, we employ an LLM-as-a-judge approach, with the evaluation prompt provided in

Appendix A.


**4.3.2** **Research-Question-Level Evaluation.**



Following the evaluation protocol in Section 3.4, we investigate our three research questions. For RQ1, we

measure creator harness-improvement capability _𝑄_ _𝑥_ _𝐶𝑡_ ; _𝑘_ across generations on the meta-test split. For
( )
RQ2, we compare generation-wise executor performance _𝑟_ ¯ _𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [and improvement acceleration] _[ 𝑎]_ _𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [across]


different optimization settings on both evolution and held-out test tasks. For RQ3, we conduct a qualitative

analysis of co-evolution trajectories to identify the behaviors and modification patterns.


**4.4** **Models and Harness Configurations**


**Models.** For the cross-model co-evolution comparison, we use DeepSeek-V4.1-Flash [4], GPT-6 Luna [24],

and Claude Haiku 5.5 [2]. In each co-evolution experiment, the creator and executor share the same underlying

base model, following our self-improvement setting. For consistency, we use DeepSeek-V4.1-Flash as the

LLM judge across all experiments.


**Harness Evolution Rounds.** All harness optimization experiments run for _𝐾_ = 8 evolution rounds.


7

**Seed** **Harness** **Configurations.** We use LangChain’s Deep Agents as our underlying agent framework

and initialize both the creator and executor with minimal seed harnesses. For BrowseComp-Plus, web

access is disabled, and agents retrieve information exclusively from the fixed corpus using BM25 search,

embedding-based search (Qwen3-Embedding-0.6B), and full-document retrieval tools. For DeepSearchQA

and WideSearch, both agents use `tavily_search` and `tavily_extract` from the official LangChain

Tavily integration, with a maximum of 10 search results per query and Tavily’s generated answers disabled.

Additionally, both the creator and executor are equipped with built-in file-system and shell execution tools

across all benchmarks.


**4.5** **Baselines**


We design the following comparisons to address our three research questions:


   - **RQ1** **(Existence).** We compare successive creator generations _𝐶_ 0 _, . . ., 𝐶𝐾_ under identical meta
evaluation conditions to examine whether harness-improvement capability increases across generations.


   - **RQ2 (Benefits).** We compare full creator–executor co-evolution against three settings: (1) _Static Ex-_
_ecutor_, which retains its initial harness without modifications; (2) _Fixed-Creator Iterative Optimization_,

where the creator iteratively improves the executor harness while its own harness remains fixed; and (3)

_Partial Co-Evolution_, where creator evolution is stopped at a predefined generation _𝑡_ _[★]_ = 4. The creator

_𝐶𝑡★_ is then frozen and continues to optimize the executor for the remaining rounds.


   - **RQ3 (Evolutionary Patterns).** We analyze successful and unsuccessful co-evolution trajectories to

identify the behaviors and modification patterns associated with different evolutionary outcomes.
