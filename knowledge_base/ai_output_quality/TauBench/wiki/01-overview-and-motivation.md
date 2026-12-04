> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# τ-bench: Overview and Motivation

**In one sentence:** τ-bench tests language agents in simulated customer-service conversations with an LM-played user, domain API tools and a policy document, scores them by comparing the final database state to a goal state, and introduces pass^k to show that even gpt-4o is unreliable (under 50% success, pass^8 under 25% in retail).

## Key points
- Existing benchmarks do not test agents on interaction with human users or on following domain-specific rules, both vital for real-world deployment.
- τ-bench ("Tool-Agent-User Interaction Benchmark") emulates dynamic conversations between an LM-simulated user and an agent given domain-specific API tools and policy guidelines.
- Evaluation compares the database state at the end of a conversation with the annotated goal state. This is objective, yet allows stochastic variation, since the user may phrase the same request differently and reach the same end state.
- The new metric pass^k measures the reliability and robustness of agent behavior across k i.i.d. trials.
- gpt-4o with function calling gets pass^1 of ~61% on τ-retail and ~35% on τ-airline; pass^8 on τ-retail falls to ~25%.
- Failure analysis shows agents struggle with complex reasoning over databases, understanding and following ad-hoc policies, and handling compound (more than one) requests.
- Simple LM constructs (function calling, ReAct) perform poorly, pointing to a need for more sophisticated agent architectures.
- Two domains are built: τ-retail and τ-airline. Construction has three stages: manual schema and API design, LM-assisted generation of data entries, and manual scenario generation and verification for the user simulator.

---

## Abstract
Authors: Shunyu Yao, Noah Shinn, Pedram Razavi, Karthik Narasimhan (Sierra; work done during internship). Code and data: https://github.com/sierra-research/tau-bench.

The benchmark emulates "dynamic conversations between a user (simulated by language models) and a language agent provided with domain-specific API tools and policy guidelines." Findings: "even state-of-the-art function calling agents (like gpt-4o) succeed on < 50% of the tasks, and are quite inconsistent (pass^8 < 25% in retail)." The authors call for "methods that can improve the ability of agents to act consistently and follow rules reliably."

## 1 Introduction
Real-world deployment requires agents to:
1. Interact with humans and programmatic APIs over long horizons to incrementally gather information and resolve intents.
2. Accurately adhere to complex policies and rules specific to a task or domain.
3. Maintain consistency and reliability at scale, across millions of interactions.

Airline example (Figure 1): to change a reservation to a different destination airport, the agent gathers information from the user, checks the airline policies, finds new flights and (if possible) rebooks using complex reservation APIs. It should also behave consistently across different users with the same request, and be robust to small changes in conversation flow that should not affect the outcome.

Existing benchmarks often give the agent all the information upfront, with no human in the loop and no domain-specific guidelines to consult.

### The τ-bench framework
Modular, with (1) realistic databases and APIs, (2) domain-specific policy documents, and (3) instructions for diverse user scenarios with ground truth annotations. The first demonstration is customer service in two domains, τ-retail and τ-airline. LMs are used for data creation and user simulation, together with manual annotation and verification.

### Figure 1
(a) Setup: the agent has tools (e.g. get_user_details, book_reservation, cancel_reservation, update_reservation_flights), a domain policy as system prompt, and talks to a user driven by an instruction as system prompt. (b) Example τ-airline trajectory: the user (mia_li_2017) wants to change their most recent reservation to fly to SF instead of LA. Policy says basic economy cannot be modified, but can be cancelled within 24 hours of booking. The agent reads reservation JK9O19 (read database), explains it is basic economy but within 24h, offers to cancel and rebook; the user agrees, and the agent calls cancel_reservation (write database). This challenges the agent in "long-context zero-shot reasoning over complex databases, rules, and user intents."

### Results preview
| Model / setup | τ-retail | τ-airline |
|---|---|---|
| gpt-4o, function calling, pass^1 | ~61% | ~35% |
| gpt-4o, function calling, pass^8 | ~25% | not stated here |

"This showcases the fragile nature of such agents in handling stochasticity and partial information, which is common in human-agent interaction."

## 2 Related Work (start)
Most existing agent and task-oriented dialogue benchmarks evaluate either conversational or tool-use capabilities; τ-bench aims to unify both under realistic settings while testing consistent policy following. Tool-use benchmarks focus on generating the right function calls from an API's function set, e.g. the Berkeley Function Calling Leaderboard (BFCL). The chunk ends mid-sentence here.

**Covers:** Title, abstract, Section 1 (Introduction), Figure 1, and the opening of Section 2 (Related Work).
