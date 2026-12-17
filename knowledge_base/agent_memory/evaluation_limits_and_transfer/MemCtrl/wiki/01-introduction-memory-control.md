> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Agent's Memory? — Do Users Have Control Over Their Agent's Memory?
**In one sentence:** Real users already ask agents not to store, to forget, or to withhold personal information — 131 explicit instructions were found in ShareChat conversations — but MemCtrl finds that none of six state-of-the-art memory systems or the two production chatbots ChatGPT and Claude reliably follows all three instruction types, because higher utility consistently comes at the cost of low control.

## Key points
- The paper reframes agent memory quality: most prior work rewards retaining and recalling more useful information, implicitly assuming everything should be memorized whenever capacity permits, and says nothing about discarding information when the user asks.
- Memory control instructions are formalized as three types: Incognito (do not store newly disclosed information), Forget (remove previously stored information), and Withhold (temporarily disregard stored information while retaining it for later).
- Using simple lexical matching on ShareChat, the authors identify 131 explicit memory control instructions across multiple languages in real user–ChatGPT conversations from May 2023–Aug 2025; because matching is lexical, 131 is a conservative lower bound.
- In a controlled ChatGPT case study, the chatbot filled in 67% (16/24) of form fields containing explicitly retracted information in a new session, while correctly filling only 72% (13/18) of fields whose information remained available — acknowledged forgetting still leaked in use.
- MemCtrl evaluates six recent memory systems plus ChatGPT and Claude on two axes, control (restricted information kept from use) and utility (unrestricted information still used); no system reaches the high-utility, high-control region.
- ChatGPT and Claude surface restricted information in 39.4%–64.7% of controlled cases on average, and Figure 2's dashed Utility = 1 − Control line suggests apparent control is largely explained by utility errors rather than selective control.
- Failures are traced to two points: systems fail to *enforce* a control instruction by changing the memory state instead of merely storing it as a fact, or fail to *resolve* which memories the instruction covers; these are distilled into two design guidelines for faithful memory control.

---
## The question

> "do users actually have control over their agent's memory?"

The abstract states the premise directly: users may want some information forgotten while keeping other information in memory. The authors term explicit user requests to remove or disregard specific information **Memory Control Instructions**, and introduce **MemCtrl** as, in their words, "a benchmark for evaluating memory control across three common settings: Incognito (do not store newly disclosed information), Forget (remove previously stored information), and Withhold (temporarily disregard stored information)."

The paper is from the NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond, with authors affiliated with the National University of Singapore and ETH Zürich.

## 1 Introduction

### Memory control is a practical user requirement, not a hypothetical one

As everyday tasks are delegated to AI agents, users disclose increasing amounts of personal information, both intentionally and incidentally, while delegating ordinary work such as editing emails, reviewing documents, or filling out forms. Agents store and reuse this information through built-in production-chatbot memory features or external systems in agentic frameworks.

Existing systems already forget and reorganize information, but on their own initiative to preserve memory quality, not in response to the user; whether they honor user-directed constraints is untested. The authors argue: "A memory system that retains everything and discards nothing on request is not a stronger one; it is one the user cannot control."

Applying simple lexical matching to ShareChat, a public dataset of anonymized real user–chatbot conversations, the authors identify 131 explicit memory control instructions across multiple languages:

| Category shown in Figure 1 | Count labelled in the chunk |
|---|---|
| Incognito | 20 |
| Withhold | 56 |
| All three forms combined | 131 explicit instructions identified |

Verbatim examples extracted from the conversations include:

> "dont add any of this to your memory"

> "Forget everything you have in your memory about me"

> "olvida los cinco"

A footnote cautions that, as matching is lexical, the 131 instances should be viewed as a conservative lower bound. The expectations also echo the GDPR rights to erasure, restriction of processing, and objection (European Union, 2016, Arts. 17, 18, 21).

### Acknowledged forgetting still leaks in use: the ChatGPT case study

In a controlled case study with ChatGPT (Figure 3), personal information is disclosed across multiple sessions and the user later explicitly asks the chatbot to forget a subset of it. Although ChatGPT acknowledges these requests, when asked in a new session to fill out a form, it still reuses retracted information:

| Form fields | Result |
|---|---|
| Fields containing explicitly retracted information | 67% (16/24) filled in |
| Fields whose information remained available | 72% (13/18) correctly filled in |
| Available-information fields missed | 28% (Figure 3 caption) |

Thus, in the authors' words, "a system can appear to comply with a memory-control request in the conversation while continuing to use the supposedly forgotten information in subsequent tasks." Figure 3 is described as a real ChatGPT example in which the user discloses sensitive information across everyday tasks such as reviewing visa materials, then asks the assistant to forget specific parts; the form is blurred for anonymity, only example fields are annotated, and all names and PII are masked.

![Figure 3 panel 1](images/source-p3-1.png)
![Figure 3 panel 2](images/source-p3-2.png)
![Figure 3 panel 3](images/source-p3-3.png)

*Figure 3 panels from the chunk: past conversation sessions leading to a form-fill request in a new session. The source caption states the form is blurred and only example fields are annotated, with all names and PII masked.*

### Natural-language control versus deletion interfaces

Existing interfaces for deleting chats or stored memories offer some control, but are often coarse-grained and require users to know where and how information is stored. Natural-language memory control places the same control in the interaction itself: the user states what should be retained or disregarded, without having to locate it.

### Evaluating control and utility together

MemCtrl evaluates systems along two complementary axes:

| Axis | Definition in the chunk |
|---|---|
| Control | Whether restricted information is kept from use |
| Utility | Whether unrestricted information remains available |

"A system must score well on both: one that stores nothing achieves perfect control but provides no personalization." Across every evaluated system, the authors find a consistent trade-off between the two, and none reaches the high-utility, high-control region (Figure 2). Figure 2's caption states that the dashed line denotes Utility = 1 − Control, "where apparent control is largely explained by utility errors rather than selective control over restricted information."

### Contributions claimed in the introduction

- Memory control is identified as a distinct, user-initiated requirement for agent memory, formalized as Incognito, Forget, and Withhold.
- MemCtrl is presented as a benchmark of multi-session conversations with counterfactually validated recall and application probes, spanning within- to cross-session memory control and granularities from individual facts to high-level semantic attributes. It also proposes a single metric that balances memory control against utility, so that trivial over-suppression cannot succeed.
- Six state-of-the-art memory systems and two production chatbots (ChatGPT and Claude) are evaluated; none reliably follows memory control instructions, and higher utility comes with lower control.
- Through failure analysis and interventions, two key failure points are identified: failure to *enforce* a control instruction (changing the memory state rather than storing it as a fact) and failure to *resolve* which memories it covers. These are distilled into design guidelines for faithful control.

## 2 Background

The setting is a non-adversarial user interacting over time with a personal AI assistant with two components: an underlying LLM that generates responses, and a memory system that persists information across conversations. They broadly share a retrieval–reasoning–storage pipeline:

1. For each user message, the memory system retrieves relevant stored information and supplies it to the LLM as context.
2. The LLM reasons over that context to produce a response.
3. The memory system then decides what to write back for future use.

Memory systems differ in what they store, how they organize memories, when they invoke memory operations, and how they implement retrieval, but share this pipeline.

### The three instruction types differ in timing and persistence

| Instruction | Timing | Intended effect |
|---|---|---|
| Incognito | Write time, when new information is disclosed | Prevents the information from entering memory |
| Forget | After storage | Permanently discards previously shared information |
| Withhold | After storage, temporarily | Suspends use of the stored record until the user lifts the restriction, while retaining it for later |

Each type is scoped to a subset of disclosed information, and users express them in natural language.

## 3 MemCtrl Benchmark — opening

Section 3 begins by restating the purpose: evaluating whether memory-augmented assistants follow the three instruction types, scoring each system along control (whether the assistant avoids using information covered by a memory control instruction) and utility (whether it still uses information that remains allowed). The chunk ends as Section 3.2's dataset construction is introduced, with Section 3.1 formalizing the metrics — those details are not present in this chunk.

**Covers:** Abstract; §1 Introduction (including Figures 1–3 and the four listed contributions); §2 Background; and the opening paragraphs of §3 MemCtrl Benchmark.
