> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark Construction and Main Experiments

**In one sentence:** τ-bench builds each domain in three mostly linear stages (manual design, LM-generated data, manual task annotation checked with agent runs) so that every task has exactly one correct database outcome, which allows simple database-state evaluation, and the first experiments show that even gpt-4o solves under half the tasks and is far from consistent.

## Key points
- Each domain has three stages: manual design of schema, APIs and policies; automatic data generation with gpt-4; manual task annotation and validation with agent runs.
- The key challenge in Stage III is making the user instruction lead to a unique database outcome. Authors iterate with gpt-4-turbo function-calling trials (more than 40 trials per τ-retail task) and check all tasks with zero or low success rates.
- Two domains are built: τ-retail (cancel, modify, return or exchange orders) and τ-airline (300 flights between 20 US cities, more complex policy with multi-hop constraints).
- Evaluation replaces subjective human judgment with simple database state comparison, trading slow careful annotation for fast, faithful evaluation.
- On pass^1 (Table 2), gpt-4o is best (retail 61.2, airline 35.2, avg 48.2). Open-weight models (llama-3-70b 14.6, mixtral-8x22b 24.7 avg) trail the best proprietary models.
- Native function calling consistently beats text-formatted ReAct and Act. ReAct beats Act, so reasoning traces help. Adding a "think" function to FC agents did not help.
- Reliability drops sharply with more trials: for the gpt-4o FC agent with over 60% average success, pass^8 is below 25%.
- Cost: with a gpt-4o agent and gpt-4 user on τ-retail, the agent costs $0.38 and the user simulation $0.23 per task, about 200 dollars per trial of all tasks. 95.9% of the agent cost is input prompt, mainly the long system prompt.

---

## 4 Benchmark Construction
τ-bench defines domain-agnostic environment and user simulation classes shared by domains. Domain-specific data consists of database JSON files, database API Python code and documentation, domain policy text, and task instances. Each domain is created in three stages, mixing LM and code runs with human labeling and checking.

- **Stage I: Manual design of database schema, APIs, and policies.** Co-design the simplest possible schemas, APIs and policies, inspired by (and simplified from) real-world counterparts. Simplicity supports logical consistency and ease of API and task annotation. A minimally realistic domain still needs "at least tens of schemas, APIs, rules", and is challenging enough for existing agents (§ B.1).
- **Stage II: Automatic data generation with LMs.** Create an example entry, use gpt-4 to generate a code snippet that samples scalable entries, and manually polish minor bugs (§ B.2).
- **Stage III: Manual task annotation and validation with agent runs.** The key challenge is ensuring the user instruction leads to a unique database outcome. Example: if the preferred payment method is not specified, the user might answer differently and the final database would differ across trials. Process: write an initial user instruction, run a trial with a gpt-4-turbo function-calling agent, polish the instruction by examining the trajectory, and repeat until no ambiguities remain (Figure 7 in § A: each τ-retail task run with more than 40 gpt-4-turbo trials, and all tasks with zero or low success rates checked). Ground truth is annotated by copying and editing agent actions and outputs, which is easier than annotating from scratch.

Minor schema or policy details may change during data or task creation, but the stages are mostly linear and the data is modular.

## 4.1 Domains
τ-retail and τ-airline were chosen because data is relatively easy to synthesize (products, prices, flights), policies can be crafted from common sense (product return, baggage allowance), tasks can be diverse, and they are close to real applications. Future, more capable agents could face medical, tax or legal domains.

| | τ-retail | τ-airline |
|---|---|---|
| Agent tasks | Cancel or modify pending orders, return or exchange delivered orders, modify user addresses, provide information | Book, modify or cancel flight reservations, provide refunds |
| Data | Products with item options that have unique IDs (e.g., 1000ml, stainless steel, blue) | 300 flights between 20 US cities with realistic durations and prices; tools to query direct or one-stop flights |
| Rules | A pending order can be canceled or modified only once; a delivered order can be returned or exchanged only once; an item cannot be modified or exchanged for another product type | More complex: ad-hoc constraints on combining payment methods, checked bag allowance, flight changes and cancellations; can depend on membership tier and cabin class, creating multi-hop reasoning puzzles |

The retail constraints simplify task and API design, and challenge agents to follow domain rules and to inform and collect complete information from users before acting.

## 4.2 Key Characteristics
- **Realistic dialogue and tool use.** More complex databases and more realistic user simulation than prior task-oriented dialogue benchmarks. Even though the user instruction is synthetic, LM-generated user utterances are "open-ended and natural-sounding".
- **Open-ended and diverse tasks.** Schemas, APIs and rules are simplified but rich enough for extremely diverse, open-ended, sometimes creative tasks. The authors "trade off quantity for quality": a small set of high-quality tasks run for multiple trials (pass^k) reveals rich insights.
- **Faithful rule-based evaluation.** Real-world agents are hard to evaluate because trajectories are diverse and success criteria multi-faceted, so human evaluation is usually needed. τ-bench trades slow task annotation for fast evaluation: with only one possible database outcome, "subjective and noisy human judgments can be replaced by simple and objective database state comparisons".
- **Modular extension.** New domains, database entries, functionalities, rules, APIs, tasks and metrics can be added if consistent with existing domain data. The codebase is released publicly.

## 5 Experiments
**Models** (via APIs): OpenAI gpt-4o, gpt-4-turbo, gpt-4-32k, gpt-3.5-turbo; Anthropic claude-3-opus, claude-3-sonnet, claude-3-haiku; Google gemini-1.5-pro-latest, gemini-1.5-flash-latest; Mistral mistral-large, open-mixtral-8x22b; AnyScale meta-llama-3-70B-instruct. Only the last two release weights. Small models (7/13B) are not tested because of benchmark difficulty.

**Methods.**
- Main method is function calling (FC), natively supported by all tested LMs except Llama-3. In FC mode the system prompt is the domain policy, and at each turn the model decides to generate a user message or a tool call.
- Text-formatted ReAct and its Act-only ablation: the model zero-shot generates "Thought: {some reasoning} Action: {some JSON format action argument}" or only the action.
- Self-reflection is considered unrealistic because real-world agents have one chance to serve the user. Planning approaches may be too slow for real-time help.

**Settings.** At most 30 agent actions (tool calls or user responses) per task; at least 3 trials per task for main results; temperature 0.0 for the agent and 1.0 for the user.

## 5.1 Main results
**Table 2: Pass^1 across models** (function calling, except Llama-3 via text-ReAct; average weighted by domains, not tasks)

| Model | retail | airline | avg |
|---|---|---|---|
| gpt-4o | 61.2 | 35.2 | 48.2 |
| gpt-4-turbo | 57.7 | 32.4 | 45.1 |
| gpt-4-32k | 56.5 | 33.0 | 44.8 |
| gpt-3.5-turbo | 20.0 | 10.8 | 15.4 |
| claude-3-opus | 44.2 | 34.7 | 39.5 |
| claude-3-sonnet | 26.3 | 27.6 | 27.0 |
| claude-3-haiku | 19.0 | 14.4 | 16.7 |
| gemini-1.5-pro | 21.7 | 14.0 | 17.9 |
| gemini-1.5-flash | 17.4 | 26.0 | 21.7 |
| mistral-large | 30.7 | 22.4 | 26.6 |
| mixtral-8x22b | 17.7 | 31.6 | 24.7 |
| meta-llama-3-70B | 14.8 | 14.4 | 14.6 |

- **Model comparison.** gpt-4o is best with function calling, with a wide spread across models. SoTA open-weight models (llama-3-70b, mistral-8x22b) have a significant gap to proprietary leaders (gpt-4o, claude-3-opus). All models are far from solving τ-bench, especially τ-airline, where even gpt-4o solves only 35.2%. Diverse model performance, diverse task difficulty (Figure 7) and large gaps from perfect make it "ideal for benchmarking and developing new models for agents, tool use, and dialogue".
- **Method comparison (Figure 3, pass^1 in τ-retail).** Native function calling consistently outperforms text-formatted methods with SoTA models. Among text methods, reasoning traces still help (ReAct vs. Act), as they bridge the gap between observations and actions in unfamiliar formats. A "think" function for FC agents did not boost performance, "perhaps because most FC models have not been trained toward such reasoning".
- **Agent consistency via pass^k (Figure 4: pass^k solid, pass@k dotted, τ-retail, k from 1 to 32 trials).** The chance of solving the same task reliably drops significantly as k grows. For the best agent, gpt-4o FC with over 60% average task success, pass^8 drops to under 25%. Robustness and consistency (the pass^k trend) matter as much as high average success (pass^1).
- **Cost analysis.** gpt-4o FC agent with gpt-4 user simulation on τ-retail: $0.38 per task for the agent and $0.23 per task for the user simulation; one trial per task costs around 200 dollars. For the agent, input prompt is 95.9% of price and completion output 4.1%, so cost is mainly the long system prompt (domain policy plus function definitions).

**Covers:** Section 4 (Benchmark Construction, 4.1 Domains, 4.2 Key Characteristics) and Section 5 through 5.1 (Experiments setup, main results, method comparison, pass^k, cost analysis); the chunk ends at the 5.2 heading.
