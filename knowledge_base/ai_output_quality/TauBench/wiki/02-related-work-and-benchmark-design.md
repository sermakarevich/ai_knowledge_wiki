> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and Benchmark Design (ToolBench, MetaTool, τ-bench Framework)

**In one sentence:** Earlier tool-use benchmarks (ToolBench, MetaTool, ToolEmu) only test single-step interaction, so τ-bench instead models each task as a POMDP in which an agent talks to an LM-simulated user and a database through API tools under a domain policy, scores it by comparing the final database to one ground-truth state, and adds the pass^k metric to measure reliability.

## Key points
- ToolBench [22] and MetaTool [11] test function calling and propose ways to evaluate call accuracy; ToolEmu [16] uses LMs to emulate tool execution to expose safety risks. All of them only have a single-step user interaction, where the initial instruction contains all required information.
- τ-bench instead has the agent interact with human-like users to gather information and authorization; the user is simulated by gpt-4-0613, and stochastic LM sampling gives diverse yet faithful dialogue variations when a scenario is re-run, which is useful for testing agent consistency (§ 5.1).
- Prior LM user-simulation work (NPCs in text games [13], human-like societies [15], collaborative tasks [21], online shopping [6], web search [28]) showcased realistic simulation but never used it to benchmark agent reliability; τ-bench does.
- Each task is a POMDP (S, A, O, T, R, U) with S = S_db ⊗ S_user, A = A_db ∪ A_user, O = O_db ∪ O_user, reward R: S → [0, 1]; the agent also receives a domain policy document, described as partially describing the world model.
- The database is hidden from agent and user and changes only via deterministic Python API tools; the user sees only the user–agent conversation, not the agent–tool history, and ends the episode with "###STOP###".
- Reward r = r_action × r_output ∈ {0, 1}: the final database must equal the unique ground-truth database, and the agent's replies must contain all required output strings as substrings. It is fast and faithful but r = 1 is necessary, not sufficient (e.g. a return issued without explicit user confirmation violates policy).
- New metric pass^k = probability that all k i.i.d. trials of a task succeed (averaged over tasks), versus pass@k (at least one of k succeeds); unbiased estimators use c successes out of n trials. The default reported metric is pass^1 = pass@1 = E[r] = E[c/n].
- Key statistics: τ-retail has 500 users, 50 products, 1,000 orders, 7 write / 8 non-write tools, 115 tasks; τ-airline has 500 users, 300 flights, 2,000 reservations, 6 write / 7 non-write tools, 50 tasks.

---

## Related work

**Tool-use benchmarks.** "ToolBench [22] and MetaTool [11] test tool use/function calling in multiple programming languages and propose various methods for evaluating the accuracy of function calls. ToolEmu [16] uses language models themselves to emulate the execution of tools, with a focus on exposing potential safety risks when LM agents fail to use tools correctly. However, all these works only contain a single-step user interaction, where the human interacting with the agent provides an initial instruction containing all the required information."

**Task-oriented dialogue.** A long-standing NLP challenge.
- Offline datasets are static and only test on pre-collected trajectories [4, 3, 2].
- Simulator-based work relies on rule-based or symbolic-specification user simulators [17, 8], or on real humans via crowdsourcing [9].
- Very recent work uses LMs as response raters to train dialogue systems [10] or evaluates their ability to simulate users [7].
- τ-bench uses state-of-the-art LMs to simulate realistic user utterances and long-context conversations from textual scenario descriptions.

**User simulation with LMs.** Related work simulates NPCs in text adventure games [13], multiple agents in human-like societies [15], specific collaborative tasks [21], and human-in-the-loop interaction for online shopping [6] or web search [28]. "However, all these past works have not used such simulators to benchmark the reliability of agents." τ-bench targets assessing reliability and robustness of agents for deployment in systems with millions of real-world human interactions.

## 3 τ-bench: A benchmark for Tool-Agent-User Interaction

**Formulation.** POMDP (S, A, O, T, R, U): state, action, observation spaces, transition T: S × A → S × O, reward R: S → [0, 1], instruction space U. The agent interacts with (1) databases via API tools and (2) a simulated user.

**Databases and APIs.** Database contents form the state s_db, hidden from agent and user, accessed only via actions of the form `tool_name(**kwargs)`. The transition T_db: (s_db, a_db) ↦ (s′_db, o_db) is deterministic and implemented as a Python function.

**Domain policy.** A Markdown document explaining databases, task procedures and restrictions. Some restrictions are enforced in the API (a payment ID not in the user profile gives "Error: payment not found"); others are not, e.g. the airline policy sets different baggage allowances by membership and cabin class, but the agent must fill in the number of paid baggage items in `book_reservation`, "similar to the freedom given real-world agents."

**User simulation.** gpt-4-0613 plays the user. The user state s_user is an initial system prompt with the task instruction plus the whole user–agent conversation so far; the user cannot see agent–tool interactions. The agent's messages are free natural language (e.g. "Your reservation has been updated, is there anything else I can help with?"). T_user is stochastic: it appends the agent message and samples a new user message (e.g. "Yes, I also want to cancel another flight."). The user issuing "###STOP###" ends the episode and triggers evaluation.

**Figure 2 (modular construction).** (a) JSON databases, (b) Python API tools, (c) Markdown domain policies, (d) JSON task instances. The agent sees only API tools and policies; task annotation is used only for user simulation and evaluation. Example in τ-retail: user Mei Davis wants to return a water bottle and exchange a pet bed and office chair to the cheapest version; ground truth action is `return_delivered_order_items(order_id="#W2890441", item_ids=["2366567022"], payment_method_id="credit_card_1061405")` with outputs "54.04", "41.64".

**Task instances.** Two parts: a hidden user-simulation instruction (identity, intent, preferences, written to guarantee only one possible outcome under the policy) and an annotation of ground-truth database write actions (optionally ground-truth outputs for user questions). The agent may call tools at any point and consult the policy. At episode end, the database state and agent-to-user messages compute the reward.

**Reward.** r = r_action × r_output ∈ {0, 1}. r_action: final database identical to the unique ground-truth database. r_output: agent responses contain all necessary information. In the Figure 2d example, dialogue and read actions may vary, but the only database write must be the return above and replies must contain "54.04" and "41.64" as substrings. Caveat: "r = 1 might be a necessary but not sufficient condition for a successful episode", e.g. returning without explicit user confirmation violates policy. The rule-based reward is "fast to compute and faithful, and already poses significant challenges for current models" (§ 5).

**Pass^k metric.** pass@k (common for code generation with unit tests) is the chance at least one of k i.i.d. trials succeeds, reflecting gains from inference-time compute scaling [5]. For reliability-critical tasks like customer service, the paper proposes pass^k: the chance all k i.i.d. trials succeed, averaged over tasks. With n trials and c successes:

| Metric | Unbiased estimate |
|---|---|
| pass^k | E_task [ C(c,k) / C(n,k) ] |
| pass@k | 1 − E_task [ C(n−c,k) / C(n,k) ] |

For the same task, user prompt and database transitions are identical; LM sampling of user and agent messages supplies the stochasticity. So pass^k captures reliability under conversation variations with the same underlying semantics while following domain policies. The default main metric is pass^1 = pass@1 = E[r] = E[c/n].

**Table 1: key statistics**

| | τ-retail | τ-airline |
|---|---|---|
| Databases | 500 users, 50 products, 1,000 orders | 500 users, 300 flights, 2,000 reservations |
| API tools | 7 write, 8 non-write | 6 write, 7 non-write |
| Tasks | 115 | 50 |

**Covers:** end of Section 2 (Related Work: ToolBench/MetaTool, task-oriented dialogue, user simulation with LMs) through Section 3 (τ-bench formulation, Table 1, pass^k metric), PDF pages 3–5.
