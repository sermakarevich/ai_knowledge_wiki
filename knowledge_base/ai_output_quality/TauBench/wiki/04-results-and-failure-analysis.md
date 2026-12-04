> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Results and Failure Analysis

**In one sentence:** Manually reading 36 agent failures of the gpt-4o function-calling agent in τ-retail shows three failure types (wrong arguments or information ~55%, wrong decisions/rule breaking 25%, partial resolution of compound requests 19%), and the paper concludes that today's agents lack the consistency and rule-following needed for real-world use.

## Key points
- Of 115 gpt-4o FC agent trajectories in τ-retail (1 trial per task), 40 failed (pass^1 = 65.2%); 4 of those were caused by user-instruction typos or ambiguity (and then fixed), and the other 36 were agent errors.
- "Wrong argument or information" is the largest failure group (~55% of failures): the agent calls the right type of tool but fills arguments wrongly, omits required info, computes wrong info (e.g., total price), or gives incorrect info that derails the user.
- Weaker models hallucinate IDs much more: non-existent user/product/order/item IDs appear in 0.46 tool calls per task for gpt-4o FC, versus 2.08 (gpt-3.5-turbo FC) and 6.34 (gpt-3.5-turbo Act).
- "Wrong decision-making" (25% of failures) is a failure to understand domain rules; example: the policy says exchange/modify tools can be called only once, yet the agent exchanges one item first, so the second item is never exchanged.
- Removing the domain policy from the prompt barely hurts in τ-retail (gpt-4o 61.2 → 56.8, gpt-3.5 20.0 → 14.5) but hurts gpt-4o a lot in τ-airline (33.2 → 10.8), while gpt-3.5 drops only slightly there (10.8 → 9.6).
- "Partial resolution of compound requests" (19% of failures) grows with the number of database write actions in a task; agents omit early explicit requests or implicit actions (e.g., fixing addresses in all orders but checking only one).
- Discussion: τ-bench shows even SOTA LMs are far from reliable; the user simulator has limitations (typos, missing domain knowledge, limited LM reasoning), and there is implicit bias because the gpt-4-turbo FC agent was used to tune the user's system prompt.
- Suggested improvements: domain-specific fine-tuning or agent code scaffolding, better long-horizon memory, and focus on the right context facts when facts conflict.

---

## Failure breakdown
Setup: 115 gpt-4o FC agent trajectories in τ-retail, 1 trial per task; 40 failed (pass^1 = 65.2%). 4 failures came from user instruction typo or ambiguity (fixed); 36 are agent issues, shown in Figure 5 ("Breakdown of 36 failed gpt-4o FC agent trajectories in τ-retail").

Figure 5 categories and percentages as extracted (the PDF text is garbled, so the label-to-number matching is not fully certain): Wrong argument, Wrong info, Wrong decision, Partially resolve; values 33.3%, 22.2%, 25.0%, 19.4%. The text confirms wrong decision = 25%, partial resolution = 19%, and wrong info + wrong argument ≈ 55%.

## Failure 1: Wrong argument or information (complex database reasoning)
- **Wrong argument:** the agent usually makes the right type of tool call but fills in one or more arguments incorrectly. Example (§ C.2.2): the user wants to exchange a lamp for a less bright one and prefers an AC adapter over battery or USB power. The agent fails to reason over the complex lamp inventory and find the unique matching option.
- **Hallucinated IDs** (tool calls with non-existent user/product/order/item IDs per τ-retail task):

| Agent | Calls with non-existent IDs per task |
|---|---|
| gpt-4o FC | 0.46 |
| gpt-3.5-turbo FC | 2.08 |
| gpt-3.5-turbo Act | 6.34 |

- **Wrong info:** the agent omits user-required information (e.g., a tracking ID the user asked for), calculates wrong information (e.g., wrong total price), or gives incorrect information that makes the user's request diverge (e.g., the user cancels or exchanges based on a wrong price).
- These failures are ~55% of overall failures and "highlight the need for improved common sense and numerical reasoning over complex databases and user intents for future models."

## Failure 2: Incorrect decision-making (domain understanding and rule following)
- 25% of overall failures. Unlike Failure 1, these can only be recognized by referring to the domain policy: the agent misunderstands domain rules and makes the wrong type of tool call.
- Example (§ C.2.1): the user wants to exchange "a couple of items". Policy: "Exchange or modify order tools can only be called once. Be sure that all items to be exchanged are collected into a list before making the tool call". The gpt-4o FC agent ignores the rule, exchanges one item first, and the second item is not exchanged.

### Policy ablation (Table 3)
pass^1 when the domain policy is removed from the FC agent system prompt:

| Agent | τ-retail | τ-airline |
|---|---|---|
| gpt-4o | 61.2 → 56.8 | 33.2 → 10.8 |
| gpt-3.5 | 20.0 → 14.5 | 10.8 → 9.6 |

- τ-retail (simpler, closer to common sense rules): gpt-4o and gpt-3.5-turbo degrade only 4.4% and 5.5%, suggesting success mostly comes from intuitive tool use and that the policy documents are not used to the extent possible.
- τ-airline (complex, ad-hoc rules, e.g., baggage allowance varies by membership tier and cabin): gpt-4o drops significantly (−22.4%), gpt-3.5-turbo only −1.2%. The paper reads this as gpt-4o following rules at times, while gpt-3.5-turbo lacks the capacity to process complex airline rules.
- Conclusion: τ-bench poses significant challenges for following complex domain dynamics and rules; domain-specific fine-tuning or agent code scaffolding might help.

## Failure 3: Partial resolution of compound requests
- 19% of cases. As the number of ground-truth database write actions in a task rises (x-axis 0–4 in Figure 6, "Retail tasks with more database writes are harder"; compared models include gpt-4-turbo and gpt-3.5-turbo), success gets harder.
- Sometimes the agent omits explicit user requests from the start of the conversation, hinting at the need for better long-context and memory capabilities.
- Other times it omits implicit actions. Example (§ C.2.3): the user wants to fix wrong addresses in all orders, but the agent stops after checking only one order.
- "Agents need to improve in their consistency and systematicity in handling such cases."

## 6 Discussion
- τ-bench evaluates the reliability of agents interacting with humans and tools in dynamic, realistic settings; it uses LMs to simulate users, allows automated testing, and assesses consistent following of domain-specific rules. "Even SOTA LMs are far from being reliable for use in real-world settings."

### Directions for improvement
Simulated-user limitations:
1. The user instruction may contain typos or ambiguities (annotators can examine and fix them).
2. The instruction may not contain all domain knowledge, e.g., in § C.2.1 the user authorizes a single-item exchange without knowing only one exchange action is allowed, like real users who rightfully do not know complex policies.
3. The user simulation LM may have limited reasoning, calculation, long-context memory, or instruction alignment, e.g., in § C.2.2 the user accepts the recommended lamp without double-checking its features.

The paper argues these also mirror the real world, where users vary in skill and knowledge and "the onus is on the agents to handle diverse users."

Other improvements listed: add systematic checks to the simulator to ensure unique outcomes; make domain policies more complex; add evaluation metrics (e.g., LM checks that rules are followed). Manual annotation is difficult and needs deep domain and agent knowledge. There is implicit bias in task curation because the gpt-4-turbo FC agent was used to tune the user's system prompt. A brief note on societal impact: real-world agents may have economic and social consequences.

### Challenges for agents
- Main finding: "agents built on top of LM function calling lack sufficient consistency and rule-following ability to reliably build real-world applications."
- Further features to improve: long-horizon information tracking and memory, and focusing on the right pieces of information in context, especially with conflicting facts.

## Acknowledgements and references
Thanks to Clay Bavor, Honghua Dong, Yangjun Ruan (feedback) and Nate White (LLM API setup). The chunk then begins the reference list (e.g., Ahn et al. 2022 "Do as I can, not as I say"; Andreas et al. 2020; Budzianowski et al. 2018 MultiWOZ; Chen et al. 2021 ABCD; Chen et al. Codex paper), which carries no further findings.

**Covers:** § 5 failure analysis (Failures 1–3, Figures 5–6, Table 3), § 6 Discussion, acknowledgements, start of references (pages 7–8)
