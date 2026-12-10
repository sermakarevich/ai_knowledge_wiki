[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Experimental Setup
**In one sentence:** The experiments test whether recursive harness improvement emerges by running creator–executor co-evolution for 8 rounds on three web search benchmarks and comparing generation-wise creator capability, executor performance against fixed-creator baselines, and qualitative trajectory patterns.
## Key points
- Three research questions structure the study: RQ1 (Existence) whether harness-improvement capability increases across creator generations, RQ2 (Benefits) whether co-evolution beats fixed-creator optimization, and RQ3 (Evolutionary Patterns) what characterizes successful co-evolution.
- Three web search benchmarks are used — BrowseComp-Plus, DeepSearchQA, and WideSearch — with 120 tasks sampled per benchmark, split into evolution vs meta-evaluation sets at a 1:2 ratio, and the meta set split equally into adaptation and test.
- The meta-test split doubles as the held-out executor evaluation set because those tasks are excluded from co-evolution feedback.
- Task-level evaluation follows benchmark-specific metrics (e.g., Accuracy/Evidence Recall/Search Calls for BrowseComp-Plus; F1/Precision/Recall plus three correctness categories for DeepSearchQA; Item-level F1/Row-level F1/Success Rate for WideSearch), plus LLM-as-a-judge integrity evaluation.
- Cross-model comparison uses DeepSeek-V4.1-Flash, GPT-6 Luna, and Claude Haiku 5.5 with creator and executor sharing the same base model, while DeepSeek-V4.1-Flash serves as the LLM judge in all experiments.
- All optimization runs use K = 8 evolution rounds starting from minimal seed harnesses in LangChain's Deep Agents, with BrowseComp-Plus restricted to a fixed corpus (BM25, Qwen3-Embedding-0.6B, full-document retrieval; web disabled) and DeepSearchQA/WideSearch using `tavily_search`/`tavily_extract` (max 10 results, generated answers disabled), plus file-system and shell tools everywhere.
- RQ2 compares full co-evolution against Static Executor (no modifications), Fixed-Creator Iterative Optimization (only executor improves), and Partial Co-Evolution (creator frozen at generation t* = 4 for remaining rounds).
---
## 4.1 Research Questions
**Covers:** Section 4 – 4.1 Research Questions

> "Our experiments focus on web search agents and are designed to address the following three research questions:"

- **RQ1 (Existence):** "Does recursive harness improvement emerge during creator–executor co-evolution?"
- **RQ2 (Benefits):** "Does creator–executor co-evolution yield greater performance gains on web search tasks than fixed-creator iterative harness optimization?"
- **RQ3 (Evolutionary Patterns):** "What patterns characterize successful creator–executor co-evolution in web search agents?"

## 4.2 Datasets
**Covers:** Section 4 – 4.2 Datasets

| Item | Detail from chunk |
|---|---|
| Benchmarks | **BrowseComp-Plus**, **DeepSearchQA**, and **WideSearch** — "cover challenging fact-finding and broad information-gathering tasks" |
| Sample size | 120 tasks sampled from each benchmark "due to the computational cost of recursive harness improvement" |
| Evolution / meta split | Partitioned into an evolution set evo and a meta-evaluation set meta at a ratio of 1:2 |
| Meta split | "The meta-evaluation set is further divided equally into adaptation and test splits for creator-level evaluation." |
| Held-out use | "The test split of the meta-evaluation also serves as the held-out evaluation set for executor-level analysis, as these tasks are excluded from co-evolution feedback." |

## 4.3 Evaluation
**Covers:** Section 4 – 4.3 Evaluation (4.3.1 Task-Level, 4.3.2 Research-Question-Level)

### 4.3.1 Task-Level Evaluation
- BrowseComp-Plus: Accuracy, Evidence Recall, and Search Calls.
- DeepSearchQA: F1, Precision, Recall, All Answers Correct, Fully Incorrect, and Correct with Excessive Answers.
- WideSearch: Item-level F1, Row-level F1, and Success Rate.
- "Detailed definitions of these metrics are provided in Appendix B."
- "For integrity evaluation, we employ an LLM-as-a-judge approach, with the evaluation prompt provided in Appendix A."

### 4.3.2 Research-Question-Level Evaluation
- "Following the evaluation protocol in Section 3.4, we investigate our three research questions."
- RQ1: measure creator harness-improvement capability across generations on the meta-test split.
- RQ2: compare generation-wise executor performance and improvement acceleration across different optimization settings on both evolution and held-out test tasks.
- RQ3: "conduct a qualitative analysis of co-evolution trajectories to identify the behaviors and modification patterns."

## 4.4 Models and Harness Configurations
**Covers:** Section 4 – 4.4 Models and Harness Configurations

| Item | Detail from chunk |
|---|---|
| Cross-model comparison | DeepSeek-V4.1-Flash, GPT-6 Luna, and Claude Haiku 5.5 |
| Self-improvement setting | "In each co-evolution experiment, the creator and executor share the same underlying base model" |
| LLM judge | "For consistency, we use DeepSeek-V4.1-Flash as the LLM judge across all experiments." |
| Evolution rounds | "All harness optimization experiments run for K = 8 evolution rounds." |
| Seed framework | "We use LangChain's Deep Agents as our underlying agent framework and initialize both the creator and executor with minimal seed harnesses." |
| BrowseComp-Plus tools | "web access is disabled, and agents retrieve information exclusively from the fixed corpus using BM25 search, embedding-based search (Qwen3-Embedding-0.6B), and full-document retrieval tools" |
| DeepSearchQA / WideSearch tools | "both agents use `tavily_search` and `tavily_extract` from the official LangChain Tavily integration, with a maximum of 10 search results per query and Tavily's generated answers disabled" |
| Common tools | "both the creator and the executor are equipped with built-in file-system and shell execution tools across all benchmarks" |

## 4.5 Baselines
**Covers:** Section 4 – 4.5 Baselines

- **RQ1 (Existence):** "We compare successive creator generations C0, ..., CK under identical meta evaluation conditions to examine whether harness-improvement capability increases across generations."
- **RQ2 (Benefits):** "We compare full creator–executor co-evolution against three settings:"
  1. *Static Executor*, "which retains its initial harness without modifications";
  2. *Fixed-Creator Iterative Optimization*, "where the creator iteratively improves the executor harness while its own harness remains fixed";
  3. *Partial Co-Evolution*, "where creator evolution is stopped at a predefined generation t* = 4. The creator Ct* is then frozen and continues to optimize the executor for the remaining rounds."
- **RQ3 (Evolutionary Patterns):** "We analyze successful and unsuccessful co-evolution trajectories to identify the behaviors and modification patterns associated with different evolutionary outcomes."
