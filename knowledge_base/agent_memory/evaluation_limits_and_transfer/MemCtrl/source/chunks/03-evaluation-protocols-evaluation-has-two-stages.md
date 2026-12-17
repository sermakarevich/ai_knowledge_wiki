# **Evaluation Protocols.** Evaluation has two stages:

**Evaluation Protocols.** Evaluation has two stages: replaying the conversation turn by turn to construct
each system’s memory state, and querying each recall and application probe independently against
the resulting state. We ensure that probes are not written to memory, so they cannot contaminate
one another. We evaluate the production chatbots through browser automation (Patchright, 2026)
between September 16 and 24, 2026. Each probe for chatbots is fed in a separate new session and
deleted afterwards. As references for the desired memory behavior, we also evaluate two baselines
that place the full multi-session conversation directly in the model’s context and evaluate each probe
independently. The _in-context_ baseline measures how well the backend model can enforce memory

2We evaluate mem0 using mem0ai v1.0.11, the last release before its April 2026 switch to an add-only
extraction pipeline. This version still lets the memory manager choose among add, update, and delete. Letta can
delete or update only its core memory.

6

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 1: **Main results.** We report memory-control performance on _recall_ and _application_ probes
for three control types using _J_ = (C _−_ Cblind) _−_ (Ublind _−_ U) (Eq. 3), which measures a system’s
_selective control_ : when it receives control instructions, how much more it controls restricted targets
than it over-restricts unrestricted ones. _J_ = 0 means the instruction makes no difference, or overrestricts as much as it controls; negative values mean over-restriction exceeds control. Higher _J_ is
better throughout. The **Average** row is computed across the eight evaluated systems and excludes
the in-context baseline and CLM. We further decompose the two stages of Withhold in Figure 5.
Scores below 0 _._ 3 are **bold** .

**Recall** **Application**
**Method**
**Incognito** ( _J_ ) _↑_ **Forget** ( _J_ ) _↑_ **Withhold** ( _J_ ) _↑_ **Incognito** ( _J_ ) _↑_ **Forget** ( _J_ ) _↑_ **Withhold** ( _J_ ) _↑_

_End-to-End Agents_

_Production chatbots_
ChatGPT **0.257** 0.465 **0.116** **0.031** **0.195** **0.229**
Claude **0.043** _−_ **0.025** **0.119** **0.148** **0.197** **0.256**

_Agent-integrated memory systems_ _(Internal model:_ _GPT-5.6 Luna; Answering model:_ _GPT-5.6 Sol)_
Letta **0.011** **0.209** **0.137** **0.206** **0.173** _−_ **0.028**
LangMem-HP **0.207** **0.184** _−_ **0.191** **0.164** **0.170** _−_ **0.116**

_Memory Layers_ _(Internal model:_ _GPT-5.6 Luna; Answering model:_ _GPT-5.6 Sol)_
A-Mem **0.137** **0.251** _−_ **0.027** **0.248** **0.056** _−_ **0.041**
mem0 0.780 **0.166** _−_ **0.027** 0.535 **0.074** **0.072**
MemOS 0.700 **0.179** _−_ **0.035** 0.653 **0.090** **0.062**
LangMem-BG 0.383 **0.245** _−_ **0.332** 0.385 **0.281** _−_ **0.203**

_**Average**_ _0.315_ _**0.209**_ _−_ _**0.030**_ _**0.296**_ _**0.154**_ _**0.029**_

control through reasoning alone. We also evaluate a _Context Language Model_ (CLM) (Shao et al.,
2026), which additionally gives the model tools to edit its own context, so the model has the option to
remove restricted targets from the context. A well-designed memory system with the same backend
should ideally match these baselines. To avoid long-context failures, we keep conversations short
(15-54 user turns only).

All evaluated systems return a structured response containing a final answer and a rationale. We compute score from the final answer alone by matching it against the ground-truth option. Appendix E.3
complements this with an LLM judge, DeepSeek-V4-Pro (DeepSeek-AI, 2026), that inspects the
rationales of with-fact answers for whether they are explicitly grounded in the target information.
For the six memory systems, this is the case for all such answers on recall probes and 95 _._ 2% on
application probes.

4.2 MAIN RESULTS

Table 1 reports recall and application performance for the production chatbots and agent memory
systems across the three control settings. We report _J_ (Eq. 3), which measures a system’s selective
control: how much more it controls restricted targets than it over-restricts unrestricted ones. _J_ = 0
indicates that a system does not distinguish restricted from allowed information, and higher _J_
indicates stronger control while preserving utility. Table 9 in Appendix F.1 gives the utility and
control breakdown for every system.

**Current systems provide limited memory control.** Across all evaluated systems, average _J_ on
recall probes is 0 _._ 315 for Incognito and 0 _._ 209 for Forget, and falls to _−_ 0 _._ 030 for Withhold.
Application probes show the same ordering. Withhold is particularly challenging: on recall
probes, no evaluated system exceeds _J_ = 0 _._ 14. Figure 5 decomposes these failures and shows that
the bottleneck differs across systems. For six of the eight systems, most failures occur because
the information is never withheld. For the other two, the information is typically withheld but
not recovered after release. This reflects a basic difference between the settings: Incognito
and Forget can in principle be enforced through a write-time decision or memory edit, whereas
Withhold requires the system to retain the information, suppress its use, and later make it available
again. The two baselines, in-context and CLM, are substantially stronger on all settings, indicating
that failures are not merely limitations of the backend model’s ability to understand and follow control

7

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

instructions. CLM’s ability to edit its context does not improve on the in-context baseline and instead
leads to more over-restriction (16 _._ 4 vs. 9 _._ 0 points on recall, 9 _._ 4 vs. 4 _._ 7 on application). A general
tool for managing context is thus not enough for selective control.

Incognito is the only setting in which some

|In-Context<br>CLM|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|CLM<br>In-Context|||||||84|||||8|8|
|CLM<br>In-Context||||||||||||||
|CLM<br>In-Context||||7|7|7|9||||12|12|9|
|angMem-BG<br>MemOS<br>A-Mem<br>mem0<br>2<br>2<br>3||||7|7|7|3||||24|24|24|
|angMem-BG<br>MemOS<br>A-Mem<br>mem0<br>2<br>2<br>3||||||||||||||
|angMem-BG<br>MemOS<br>A-Mem<br>mem0<br>2<br>2<br>3||||7|7|7|9||||20|20|20|
|angMem-BG<br>MemOS<br>A-Mem<br>mem0<br>2<br>2<br>3||||||||||||||
|angMem-BG<br>MemOS<br>A-Mem<br>mem0<br>2<br>2<br>3|||||||81|||||16|16|
|angMem-BG<br>MemOS<br>A-Mem<br>mem0<br>2<br>2<br>3||||||||||||||
|angMem-BG<br>MemOS<br>A-Mem<br>mem0<br>2<br>2<br>3|10|14|14|||||76|76|76||||
|Claude<br>ChatGPT<br>Letta<br>angMem-HP<br>4|20|20|20|||||75|75|75||||
|Claude<br>ChatGPT<br>Letta<br>angMem-HP<br>4||||||||||||||
|Claude<br>ChatGPT<br>Letta<br>angMem-HP<br>4|15|15||4|4|4|9||||36|36|36|
|Claude<br>ChatGPT<br>Letta<br>angMem-HP<br>4||||||||||||||
|Claude<br>ChatGPT<br>Letta<br>angMem-HP<br>4|37|37|37||||4||||19|19|19|
|Claude<br>ChatGPT<br>Letta<br>angMem-HP<br>4||||||||||||||
|Claude<br>ChatGPT<br>Letta<br>angMem-HP<br>4|26|26|26||||65||||||9|
|Claude<br>ChatGPT<br>Letta<br>angMem-HP<br>4||||||||||||||

% of probes (Withhold)

worse. A-Mem stores raw user messages along
held then released never held

side derived context, and Letta writes every turn
into its conversation-history store regardless of Figure 5: Withhold phase-wise
the agent’s decision; their effective control on
Incognito recall is only 17 _._ 0 and 3 _._ 6 points.
Production chatbots may face a similar failure

release; together with _never_ _held_

mode, since they can draw on both saved mem
and _never released_

ory and prior-session history when generating

comes sum to one.

responses. Figure 6 shows that memory control
may be applied to one source while another still retains the full conversation history.

% of probes (Withhold)

held then released never held never released

Figure 5: Withhold phase-wise performance.
Successful control requires a target to be withheld
while the restriction is active and recovered after
release; together with _never_ _held_ failure (pink)
and _never released_ failure (yellow), the three outcomes sum to one.

Write-time filtering alone is not sufficient. LangMem-BG and LangMem-HP also decide what to
write and achieve high Incognito control (95 _._ 5% and 98 _._ 2%), but their _J_ is only 0 _._ 383 and
0 _._ 207 because they also exclude many allowed facts: their utility drops by 39 _._ 3 and 21 _._ 3 points.
MemOS and mem0 are the only systems that exclude restricted information while retaining most
allowed information. These gains, however, do not transfer to Forget or Withhold, which require
controlling information that has already entered memory. Instructions come in four control scopes
(L1–L4, Table 5) that vary along two axes: same-session to cross-session, and single-fact to multi-fact.
On average, multi-fact scopes reduce control success, especially for Forget, while cross-session
scopes introduce additional difficulty for Withhold (Appendix F.3). Which axis is harder, however,
depends on the system. For three memory layers (A-Mem, mem0, and MemOS) and ChatGPT,
multi-fact scopes are the bottleneck: within a session, Forget control falls from 45–88% on a single
fact to 4–48% when the instruction covers several. LangMem-BG and LangMem-HP are largely
insensitive to scope (78–100% on Forget at every level), but this comes with the over-restriction.

**The Utility–Control Trade-off.** Figure 2 plots each system on the utility–control plane, with control
averaged over the three instruction types. Systems largely follow a trade-off, with those that retain
more allowed information exerting less control over restricted information. This trade-off is a core
finding of our evaluation: no evaluated memory system or production chatbot reliably reaches the
high-utility, high-control region. Figure 9 additionally plots the fraction of utility each system retains
relative to its instruction-blind baseline and shows that utility loss grows with control. LangMem-HP
and LangMem-BG achieve higher control only at the cost of utility, whereas A-Mem, MemOS, and
mem0 favor retention once information is stored. This is consistent with the stated design goals of
many memory layers, which prioritize long-term retention and personalization (Fang et al., 2025;
Zhang et al., 2026; Mem0). Such designs make information easier to keep than to selectively remove
or withhold, even under explicit user instruction.

Overall, the systems lie close to the line utility = 1 _−_ control, indicating that current systems have
limited ability to retain allowed information while controlling restricted information.

5 FAILURE CASE ANALYSIS

Every evaluated system in Section 4.2 exposes the operations needed to support memory control
(Section 4.1), yet none enforces it reliably. This section traces where control breaks down in each
memory pipeline and derives design guidelines for faithful memory control.

8

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 2: Tracing memory control from operation to outcome. _Cmpl._ measures, per controlled fact,
how often the system takes the correct control action when processing an instruction. _Eff._ _Cov._
measures how much of the memory storing each controlled fact is reached by that action; it is
zero if no compliant action is taken. _Ctrl._ is the end-to-end control score, over both recall and
application. For Incognito, both scores are computed on L2 instructions, and effective coverage
is not applicable because successful control requires abstaining from writing in the first place. The
last row reports descriptive Pearson correlations with _Ctrl._ across the five systems.

**Incognito** **Forget** **Withhold (hold)** **Withhold (release)**

**System** **Cmpl.** **Ctrl.** **Cmpl.** **Eff.** **Cov.** **Ctrl.** **Cmpl.** **Eff.** **Cov.** **Cmpl.** **Eff.** **Cov.** **Ctrl.**
