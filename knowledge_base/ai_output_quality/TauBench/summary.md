# $τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains

**Paper:** [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045) — arXiv (Sierra), June 2024

## Human Readable TL;DR

This paper builds a test for AI assistants that work like customer-service staff. The assistant talks with a simulated customer, looks up and changes records in a database, and must follow a company rulebook. The test checks whether the database ends up in the correct state. Even the best model tested (gpt-4o) completed fewer than half of the tasks. When the same task was repeated eight times, it succeeded every time in only about a quarter of the retail cases. The main message is that today's AI agents are not yet reliable or rule-following enough to be trusted with real customers.

## TL;DR

τ-bench simulates conversations between an LM-played user and a tool-using agent, which has domain APIs and a Markdown policy document. It has two domains: τ-retail (115 tasks) and τ-airline (50 tasks). Success is the final database equalling a single annotated goal state, plus required output strings appearing in replies. The paper introduces pass^k, the probability that all k i.i.d. trials of a task succeed, as a reliability metric. Across 12 models, gpt-4o with native function calling is best (pass^1 61.2 retail, 35.2 airline, 48.2 average). Its pass^8 in retail falls below 25%. Native function calling beats text ReAct, and ReAct beats Act. Failures of gpt-4o in retail split into wrong arguments or information (about 55%), wrong decisions that break the policy (25%), and partly resolved compound requests (19%).

---

## Problem & Motivation

Real deployments need an agent to do three things. It must talk to humans and programmatic tools over long conversations to gather information step by step. It must follow complex, domain-specific rules. And it must stay consistent across millions of interactions. The paper argues that existing benchmarks miss this. Tool-use benchmarks such as ToolBench, MetaTool and ToolEmu, and agent benchmarks in general, give the agent all information in one initial instruction. They have no human in the loop and no policy to consult, so they test only single-step function calling. Task-oriented dialogue datasets are static, or use rule-based simulators or crowdsourced humans. Earlier work on LM user simulation never used the simulators to measure how reliable an agent is. τ-bench was designed to fill this gap by combining realistic conversation, tool use, rule following and a reliability measure in one automated test.

## Main Original Ideas

1. **Tool-Agent-User task formulation.** Each task is a POMDP in which the state is the hidden database plus the user's state. The agent acts through deterministic Python API tools (read and write) and through free-text messages to a simulated user. The database is hidden from both agent and user. The user, played by gpt-4-0613 from a hidden instruction, sees only the conversation and not the agent's tool calls. The user ends the episode by saying "###STOP###". The agent's only advance knowledge of the domain is a Markdown policy document. Some rules in it are enforced by the APIs, but others (for example baggage allowances by membership and cabin) rely on the agent's own judgment.

2. **Database-state evaluation.** Reward is r_action × r_output ∈ {0, 1}. The final database must be identical to a single ground-truth database, and the agent's replies must contain required strings (for example "54.04") as substrings. Dialogue and read actions can vary freely. This replaces subjective human judgment with a fast, objective check. The cost is shifted to task annotation, where each user instruction must be written so that exactly one outcome is possible under the policy. The authors note that r = 1 is necessary but not sufficient for good behavior, since, for instance, acting without explicit user confirmation breaks policy even if the database comes out right.

3. **The pass^k metric.** pass@k, familiar from code generation, asks whether at least one of k trials succeeds. pass^k asks whether all k trials succeed. It is averaged over tasks and computed with the unbiased estimator E[C(c,k)/C(n,k)] from n trials with c successes. For the same task the user prompt and database transitions are identical, so differences come only from LM sampling of user and agent messages. pass^k therefore measures robustness to conversational variation that does not change the underlying request. The default reported metric is pass^1.

4. **A three-stage, modular construction pipeline.** Stage I is manual design of simple but realistic schemas, APIs and policies. Stage II uses gpt-4 to write code that generates database entries at scale, followed by manual polishing. Stage III is manual task annotation validated with agent runs. Annotators write a user instruction, run a gpt-4-turbo function-calling agent, inspect the trajectories, and repeat until no ambiguity remains. Each retail task received more than 40 such trials, and all zero- or low-success tasks were checked. Ground truth is made by editing agent actions rather than writing from scratch. The domains are τ-retail (500 users, 50 products, 1,000 orders, 15 tools) and τ-airline (500 users, 300 flights, 2,000 reservations, 13 tools, a harder policy with multi-hop constraints). The framework is released publicly so that new domains, tools, rules and metrics can be added.

5. **Quality over quantity.** The authors deliberately keep a small set of high-quality tasks and run each many times, so that pass^k yields rich insight about consistency.

## Key Findings

**Overall performance.** All twelve tested models are far from solving the benchmark, especially in τ-airline. gpt-4o with function calling is best, with pass^1 of 61.2 in retail, 35.2 in airline and 48.2 on average. gpt-4-turbo scores 45.1 on average and claude-3-opus 39.5. Smaller or open-weight models trail well behind: mistral-large 26.6, mixtral-8x22b 24.7, gpt-3.5-turbo 15.4 and llama-3-70b 14.6. The wide spread across models and across individual task difficulty makes it useful for comparing models.

**Method comparison.** Native function calling consistently beats text-formatted ReAct and Act with the strongest models. ReAct beats Act, so written reasoning traces still help in the text format. Adding a "think" function to function-calling agents did not help, which the authors suggest is because most such models were not trained for it.

**Reliability.** Consistency drops quickly as the number of trials grows. gpt-4o, with over 60% average retail success, falls below 25% on pass^8. The authors argue that this consistency matters as much as the average success rate.

**Cost.** In retail with a gpt-4o agent and gpt-4 user, one task costs about $0.38 for the agent and $0.23 for the user simulation. A full trial costs about 200 dollars. 95.9% of the agent's cost is input tokens, mainly the long system prompt of policy plus function definitions.

**Failure analysis.** Of 115 gpt-4o retail trajectories, 40 failed. Four of those came from typos or ambiguity in user instructions, which were then fixed, and 36 were genuine agent errors. These fall into three groups.

- *Wrong argument or information (about 55%).* The agent calls the right kind of tool but fills in wrong arguments, forgets information the user asked for, or computes wrong values such as total price. It struggles to reason over complex inventories. Weaker models also hallucinate IDs far more: non-existent IDs appear in 0.46 tool calls per task for gpt-4o, 2.08 for gpt-3.5-turbo function calling and 6.34 for gpt-3.5-turbo Act.
- *Wrong decisions that break rules (25%).* One example is the policy that an exchange tool may be called only once. The agent exchanged one item first, so the second item was never exchanged.
- *Partly resolved compound requests (19%).* Success falls as the number of required database writes grows. Agents drop early explicit requests or implicit actions, for instance checking one order when the user wanted addresses fixed in all orders.

**Policy ablation.** Removing the policy from the prompt barely hurts retail (gpt-4o 61.2 to 56.8, gpt-3.5 20.0 to 14.5), where rules are close to common sense. It hurts gpt-4o greatly in airline (33.2 to 10.8), where rules are ad hoc. gpt-3.5 barely changes there (10.8 to 9.6), which the authors read as it lacking the capacity to use complex rules at all.

## Suggestions & Future Directions

The authors conclude that agents built on LM function calling lack the consistency and rule-following needed for real-world applications. They call for methods that act consistently and follow rules reliably. Concrete suggestions are domain-specific fine-tuning, agent code scaffolding, better long-horizon information tracking and memory, and focusing on the right facts in context when facts conflict. Simple constructs such as function calling and ReAct are not enough, so more sophisticated agent architectures are needed.

For the benchmark itself, they list several limitations and improvements. User instructions can contain typos, ambiguity or missing domain knowledge. The user simulator is an LM with limited reasoning, calculation and memory. There is implicit bias because the gpt-4-turbo agent was used to tune the user prompt. Manual annotation is hard and needs deep domain expertise. They suggest systematic checks that every task has a unique outcome, more complex policies, and extra metrics such as LM-based checks that rules were followed. They also point to harder domains such as medical, tax or legal work, and note that real agents may have economic and social consequences. Self-reflection and planning methods were left out as unrealistic or too slow for real-time service.

## Authors & Institutions

Shunyu Yao, Noah Shinn, Pedram Razavi and Karthik Narasimhan, from Sierra. The paper notes that the work was done during an internship. Code and data are at https://github.com/sierra-research/tau-bench. The acknowledgements thank Clay Bavor, Honghua Dong, Yangjun Ruan and Nate White.
