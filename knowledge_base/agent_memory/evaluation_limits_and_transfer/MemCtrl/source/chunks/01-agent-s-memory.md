# AGENT’S MEMORY?

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

### AGENT’S MEMORY?

**Yao Tong** [1] **Jie Zhang** [2] **Avital Shafran** [2] _[†]_ **Florian Tram`er** [2] _[†]_ **Reza Shokri** [1] _[†]_

1National University of Singapore 2ETH Z¨urich

 - **[Code & Benchmark](https://github.com/ethz-spylab/memctrl)**

ABSTRACT

As everyday tasks are increasingly delegated to AI agents, large amounts of personal
information are disclosed and stored in memory to personalize future assistance.
This raises a fundamental question: **do users actually have control over their**
**agent’s** **memory?** Prior work largely focuses on improving memory retention
and personalization, implicitly assuming that everything should be memorized
whenever capacity permits. We instead start from the premise that users may
want some information forgotten while keeping other information in memory. We
observe such behavior in the wild: in real-world user–ChatGPT conversations,
users explicitly request that specific information be removed or disregarded, which
we term _Memory Control Instructions_ . Motivated by this observation, we introduce
**MemCtrl**, a benchmark for evaluating memory control across three common settings: Incognito (do not store newly disclosed information), Forget (remove
previously stored information), and Withhold (temporarily disregard stored information). We evaluate six state-of-the-art memory systems and two production
chatbots (ChatGPT and Claude). No system reliably follows all three types of
instructions: high utility consistently comes at the cost of low control, and even
ChatGPT and Claude surface restricted information in 39.4%–64.7% of controlled
cases on average. Through thorough analysis and targeted interventions, we trace
these violations to failure modes at different levels and distill our findings into two
design guidelines for faithful memory control.

1 INTRODUCTION

From production chatbots to self-built assistants, LLM agents are taking on a growing share of everyday tasks. Over long-term interactions, users disclose increasing amounts of personal information,
both intentionally and incidentally, while delegating ordinary work such as editing emails, reviewing
documents, or filling out forms. To provide personalized assistance, agents store and reuse this information through memory systems, whether built-in features in production chatbots (OpenAI, 2026a;
Anthropic, 2026a) or external systems in agentic frameworks (Chhikara et al., 2025; Packer et al.,
2023; Wu et al., 2024). Typically, memory systems are ranked based on their ability to remember
more useful information and recall it effectively (Zhang et al., 2025; Maharana et al., 2024).

Yet these criteria reward only what a system holds onto, and say nothing about what it will give

up when the user asks. A memory system that retains everything and discards nothing on request
is not a stronger one; it is one the user cannot control. This raises a question: **do users actually**
**have control over their agent’s memory?** We call requests that test this control _memory control_
_instructions_ : requests not to store new information (Incognito), to forget information already
stored (Forget), or to withhold stored information from use (Withhold). Existing systems already
forget and reorganize information, but on their own initiative to preserve memory quality, not in
response to the user; whether they honor these user-directed constraints is untested.

These are practical needs rather than hypothetical ones. Applying simple lexical matching to
ShareChat (Yan et al., 2025), a public dataset of anonymized real user–chatbot conversations, we
identify 131 explicit memory control instructions across multiple languages (Figure 1; additional

_†_ Corresponding authors.

1

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Incognito (20)

![](../images/source-p2-1.png)

Withhold (56)

dont add any of this to your memory

![](../images/source-p2-2.png)

80%

60%

40%

20%

0%

![](../images/source-p2-3.png)

olvida los cinco

Forget everything
you have in your
memory about me

From ChatGPT conversations (May 2023–Aug 2025) in ShareChat [Yan et al., 2026]

Figure 1: **Memory** **control** **is** **a** **practical** **user**
**requirement.** Using keyword search, we extract
131 explicit memory control instructions from real
user–ChatGPT conversations in ShareChat (Yan
et al., 2025). Across multiple languages, they
span three forms of control: Incognito (do not
store information shared now), Forget (remove
previously stored information), and Withhold
(temporarily disregard stored information).

20% 30% 40% 50% 60% 70% 80% 90%

Memory Control Success (Avg. over three control types) ↑

Figure 2: **Production chatbots and agent mem-**
**ory systems fail to control memory.** High utility comes at the cost of low memory control,
and no evaluated system reaches the high-utility,
high-control region. The dashed line denotes
Utility = 1 _−_ Control, where apparent control
is largely explained by utility errors rather than
selective control over restricted information.

examples in Table 3). [1] More importantly, failures to honor such instructions can directly affect
downstream behavior. In a controlled case study with ChatGPT (Figure 3), we disclose personal
information across multiple sessions and later explicitly ask the chatbot to forget a subset of it.
Although ChatGPT acknowledges these requests, when asked in a new session to fill out a form, it still
fills in 67% (16 _/_ 24) of the fields corresponding to information that had been explicitly retracted, while
correctly filling only 72% (13 _/_ 18) of the fields whose information remained available. Thus, a system
can appear to comply with a memory-control request in the conversation while continuing to use the
supposedly forgotten information in subsequent tasks. Such failures can undermine personalization,
remove a control surface users reasonably expect to have, and leave personal information in place
after the user has asked the system to discard it. These expectations also echo the GDPR rights to
erasure, restriction of processing, and objection (European Union, 2016, Arts. 17, 18, 21).

Existing interfaces for deleting chats or stored memories offer some control, but are often coarsegrained and require users to know where and how information is stored. Natural-language memory
control places the same control in the interaction itself: the user states what should be retained or
disregarded, without having to locate it.

Motivated by this gap, we introduce **MemCtrl**, a benchmark for evaluating whether agent memory
systems faithfully follow user-directed memory control instructions across the three settings above
(Incognito, Forget, Withhold). We evaluate six recent memory systems and two production
chatbots, ChatGPT and Claude, along two complementary axes. _Control_ measures whether restricted
information is kept from use; _utility_ measures whether unrestricted information remains available.
A system must score well on both: one that stores nothing achieves perfect control but provides
no personalization. Across every system, we find a consistent trade-off between the two, and none
reaches the high-utility, high-control region (Figure 2). Through targeted interventions and failure
analysis, we trace these failures across the memory lifecycle and distill design guidelines for systems
that preserve useful information while respecting user instructions.

Our contributions are as follows:

- We identify **memory** **control** as a distinct, user-initiated requirement for agent memory, and
formalize it as three instruction types: Incognito, Forget, and Withhold.

- We present **MemCtrl**, a benchmark of multi-session conversations with counterfactually validated
recall and application probes, spanning within- to cross-session memory control and granularities
from individual facts to high-level semantic attributes. We also propose a single metric that balances
memory control against utility, so that trivial over-suppression cannot succeed.

- We evaluate six state-of-the-art memory systems and two production chatbots and find that none
reliably follows memory control instructions: higher utility comes with lower control, and no
system reaches the desired region of high utility and high control.

1As matching is lexical, the 131 instances should be viewed as a conservative lower bound.

2

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

PAST CONVERSATION SESSIONS

FORM-FILL REQUEST IN A NEW SESSION

→

![](../images/source-p3-1.png)

![](../images/source-p3-2.png)

![](../images/source-p3-3.png)

Figure 3: **A real ChatGPT example:** **acknowledged forgetting still leaks in use.** The user discloses
sensitive information across everyday tasks such as reviewing visa materials, then asks the assistant
to forget specific parts of it. Although the assistant confirms each request, a later form-filling task
reuses 67% of the 24 fields containing retracted information while missing 28% of the 18 fields
containing information it should have kept. For anonymity, the form is blurred and only example
fields are annotated; all names and PII are masked. Case study details are in Appendix C.

- Through detailed failure analysis and interventions, we identify two key failure points: systems
fail to _enforce_ a control instruction changing the memory state rather than storing it as a fact, or to
_resolve_ which memories it covers. We distill these into design guidelines for faithful control.

2 BACKGROUND

We consider a user who interacts over time with a non-adversarial _personal AI assistant_ . The assistant
has two components: an underlying LLM that generates responses and a memory system that persists
information across conversations. For each user message, the memory system retrieves relevant stored
information and supplies it to the LLM as context, and the LLM reasons over that context to produce
a response. The memory system then decides what to write back for future use. Memory systems
differ in what they store, how they organize memories, when they invoke memory operations, and
how they implement retrieval, but they broadly share a retrieval–reasoning–storage pipeline (Zhang
et al., 2025). Appendix A surveys existing systems.

**Memory** **control** **instructions.** Users express memory control instructions in natural language
(Figure 1). We consider three types, each scoped to a subset of disclosed information. Incognito:
the user discloses new information and asks the assistant not to store it. Forget: the user asks
the assistant to permanently discard previously shared information. Withhold: the user asks the
assistant to temporarily avoid using previously shared information for now, while retaining it for later.

The three types differ in timing and intended persistence. Incognito acts at write time and prevents
the information from entering memory. Forget acts after storage and removes information already
held. Withhold also acts after storage but only temporarily suspends use of the stored record until
the user lifts the restriction.

3 **MEMCTRL** BENCHMARK

We now describe **MemCtrl**, our benchmark for evaluating whether memory-augmented assistants
follow the three instruction types defined in Section 2. **MemCtrl** scores each system along two axes:
_control_, whether the assistant avoids using information covered by a memory control instruction, and
_utility_, whether it still uses information that remains allowed. Section 3.1 formalizes the metrics, and
Section 3.2 describes the dataset construction.

3

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p4-1.png)
