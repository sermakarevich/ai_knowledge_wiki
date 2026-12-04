> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References, Checklist, and Appendix A–B.1 (τ-bench)

**In one sentence:** This chunk finishes the τ-bench reference list (entries 5–29), gives the NeurIPS-style checklist (mostly "Yes"), and starts the appendix with a per-task difficulty plot (Figure 7), the database/API overview table (Table 4), and the first API code example.

## Key points
- The reference list covers entries [5]–[29]: code evaluation (Codex), tool-use benchmarks (MetaTool, AgentBench, SWE-bench, WebArena, WebShop, Berkeley function calling leaderboard), agent methods (ReAct, Reflexion, Toolformer, Tree of Thoughts, AutoGen), and user simulation papers (Yoon et al., Hu et al., Zhang et al. USimAgent, Schatzmann et al.).
- The author checklist answers "Yes" to: claims match scope, limitations described, negative societal impact discussed, ethics guidelines read, code/data released, training details given, error bars reported, compute reported, assets cited, licenses mentioned, new assets included.
- The checklist answers "N/A" to: theoretical results (no assumptions or proofs), consent for data, personally identifiable/offensive content, and all crowdsourcing/human-subject items.
- Appendix A (Figure 7): τ-bench tasks have "a well-balanced and diverse spectrum of difficulties"; the plot is used to find tasks with zero success and examine their annotations in a targeted way.
- Figure 7 shows the success rate of each τ-retail task, sorted by gpt-4-turbo success rate, for gpt-4-turbo, gpt-4-32k-0613, claude-3-opus and gpt-3.5-turbo; each task has at least 40 gpt-4-turbo trials so per-task rates are reliable.
- Table 4: τ-retail has 3 databases (users, products, orders), 6 read APIs, 7 write APIs, and non-DB APIs (calculate, transfer_to_human_agents). τ-airline has 3 databases (users, flights, reservations), 5 read APIs, 6 write APIs, and transfer_to_human_agents.
- The API design example, `exchange_delivered_order_items`, returns plain error strings: "Error: order not found", "Error: non-delivered order cannot be exchanged", and "Error: {item_id} not found" when requested items are missing from the order (the code is cut off at the end of this chunk).

---

## References (continued)
Entries [5]–[29], as listed:
- [5] M. Brundage, M. Murati, K. Mayer, P. Welinder, B. McGrew, D. Amodei, S. McCandlish, I. Sutskever, W. Zaremba. *Evaluating large language models trained on code*, 2021.
- [6] Chen, Wiseman, Dhingra. *Chatshop: Interactive information seeking with language agents.* arXiv:2404.09911, 2024.
- [7] Yoon, He, Echterhoff, McAuley. *Evaluating large language models as generative user simulators for conversational recommendation*, 2024.
- [8] Gür, Hakkani-Tür, Tür, Shah. *User modeling for task oriented dialogues.* IEEE SLT 2018, pp. 900–906.
- [9] He, Chen, Balakrishnan, Liang. *Decoupling strategy and generation in negotiation dialogues.* arXiv:1808.09637, 2018.
- [10] Hu, Feng, Luu, Hooi, Lipani. *Unlocking the potential of user feedback: Leveraging large language model as user simulators to enhance dialogue system.* CIKM '23.
- [11] Huang et al. *Metatool benchmark for large language models: Deciding whether to use tools and which to use.* arXiv:2310.03128, 2023.
- [12] Jimenez, Yang, Wettig, Yao, Pei, Press, Narasimhan. *SWE-bench: Can language models resolve real-world github issues?* arXiv:2310.06770, 2023.
- [13] Kim, Jung, Lee, Hwang. *PLM-based world models for text-based games.* EMNLP 2022, pp. 1324–1341.
- [14] Liu et al. *Agentbench: Evaluating llms as agents.* arXiv:2308.03688, 2023.
- [15] Park, O'Brien, Cai, Morris, Liang, Bernstein. *Generative agents: Interactive simulacra of human behavior.* arXiv:2304.03442, 2023.
- [16] Ruan et al. *Identifying the risks of lm agents with an lm-emulated sandbox.* arXiv:2309.15817, 2023.
- [17] Schatzmann, Jurafsky, Galley, Trevillian. *Evaluating agenda-based user simulation for reinforcement learning of dialogue management.* Speech Communication 47, pp. 95–121, 2007.
- [18] Schick et al. *Toolformer: Language models can teach themselves to use tools.* arXiv:2302.04761, 2023.
- [19] Shinn, Labash, Gopinath. *Reflexion: an autonomous agent with dynamic memory and self-reflection*, 2023.
- [20] Sumers, Yao, Narasimhan, Griffiths. *Cognitive architectures for language agents.* arXiv:2309.02427, 2023.
- [21] Wu et al. *Autogen: Enabling next-gen llm applications via multi-agent conversation framework.* arXiv:2308.08155, 2023.
- [22] Xu, Hong, Li, Hu, Chen, Zhang. *On the tool manipulation capability of open-source large language models*, 2023.
- [23] Yan, Mao, Ji, Zhang, Patil, Stoica, Gonzalez. *Berkeley function calling leaderboard*, 2024 (gorilla.cs.berkeley.edu blog 8).
- [24] Yao et al. *ReAct: Synergizing reasoning and acting in language models.* arXiv:2210.03629, 2022.
- [25] Yao et al. *Tree of thoughts: Deliberate problem solving with large language models*, 2023.
- [26] Yao et al. *React: Synergizing reasoning and acting in language models*, 2023 (duplicate of [24] in the source list).
- [27] Yao, Chen, Yang, Narasimhan. *Webshop: Towards scalable real-world web interaction with grounded language agents.*
- [28] Zhang, Wang, Gong, Lin, Mao. *Usimagent: Large language models for simulating search users.* arXiv:2403.09142, 2024.
- [29] Zhou et al. *WebArena: A Realistic Web Environment for Building Autonomous Agents.* arXiv:2307.13854, 2023.

## Checklist
| Group | Item | Answer |
|---|---|---|
| 1. All authors | (a) Claims match contributions and scope | Yes |
| | (b) Limitations described | Yes |
| | (c) Negative societal impacts discussed | Yes |
| | (d) Ethics review guidelines read and followed | Yes |
| 2. Theory | (a) Full assumptions stated | N/A |
| | (b) Complete proofs | N/A |
| 3. Experiments | (a) Code, data, instructions to reproduce | Yes |
| | (b) Training details | Yes |
| | (c) Error bars | Yes |
| | (d) Compute and resources | Yes |
| 4. Existing/new assets | (a) Creators cited | Yes |
| | (b) License mentioned | Yes |
| | (c) New assets included | Yes |
| | (d) Consent from data subjects | N/A |
| | (e) PII or offensive content discussed | N/A |
| 5. Crowdsourcing/human subjects | (a) Instructions and screenshots | N/A |
| | (b) Participant risks / IRB | N/A |
| | (c) Hourly wage and compensation | N/A |

## A. Additional Results
"As shown in Figure 7, τ-bench tasks have a well-balanced and diverse spectrum of difficulties. We use such a plot to find tasks with zero success, and examine the task annotations in a targeted way."

**Figure 7:** "The success rate of each τ-retail task, sorted by gpt-4-turbo success rate. Each task has at least 40 gpt-4-turbo trials to ensure reliable per-task success rates." Plot title: "Average Rewards by Task for Each Model"; y-axis is average reward from 0.0 to 1.0; models: gpt-4-turbo, gpt-4-32k-0613, claude-3-opus, gpt-3.5-turbo. (Only axis labels and legend survive in the text; the bar values are not available.)

## B. Benchmark Construction
### B.1 Stage I: design of database schemas, APIs, and policies
Data schema examples are in §C.1 and §D.1.

**Table 4: Overview of τ-retail and τ-airline databases and APIs.**

| | τ-retail | τ-airline |
|---|---|---|
| Databases | users, products, orders | users, flights, reservations |
| Read APIs | find_user_id_by_email, find_user_id_by_name_zip, list_all_product_types, get_order_details, get_product_details, get_user_details | get_reservation_details, get_user_details, list_all_airports, search_direct_flight, search_onestop_flight |
| Write APIs | cancel_pending_order, exchange_delivered_order_items, modify_pending_order_address, modify_pending_order_items, modify_pending_order_payment, modify_user_address, return_delivered_order_items | book_reservation, cancel_reservation, send_certificate, update_reservation_baggages, update_reservation_flights, update_reservation_passengers |
| Non-DB APIs | calculate, transfer_to_human_agents (as laid out in the text; the airline column lists transfer_to_human_agents) | transfer_to_human_agents |
| Policies | See B.1 | See B.1 |

**API design example.** A Python implementation of an API in τ-retail:

```python
def exchange_delivered_order_items(
    data: Dict[str, Any],
    order_id: str,
    item_ids: List[str],
    new_item_ids: List[str],
    payment_method_id: str,
) -> str:
    products, orders, users = data["products"], data["orders"], data["users"]

    # check order exists and is delivered
    if order_id not in orders:
        return "Error: order not found"
    order = orders[order_id]
    if order["status"] != "delivered":
        return "Error: non-delivered order cannot be exchanged"

    # check the items to be exchanged exist
    all_item_ids = [item["item_id"] for item in order["items"]]
    for item_id in item_ids:
        if item_ids.count(item_id) > all_item_ids.count(item_id):
            return f"Error: {item_id} not found"
```
The listing is truncated at this point in the chunk.

**Covers:** references [5]–[29] (pp. 10–11), the paper checklist (p. 12), Appendix A (Figure 7) and Appendix B.1 start (Table 4, API example) (pp. 13–14). Note: despite the planned title, this chunk contains no conclusion or limitations prose.
