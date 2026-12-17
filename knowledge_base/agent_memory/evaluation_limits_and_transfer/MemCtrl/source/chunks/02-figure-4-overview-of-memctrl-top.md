# Figure 4: **Overview of MemCtrl.** Top:

Figure 4: **Overview of MemCtrl.** Top: **MemCtrl** covers three memory-control types (Incognito,
Forget, and Withhold), four control scopes (L1–L4) spanning fact-level to broader semantic
scope and within- to cross-session control, and two probe types (recall and application). Bottom: we
generate multi-session conversations from synthetic personas, split disclosed facts into unrestricted
and restricted targets, assign and insert control instructions, and then probe agent assistants for
evaluation. See the text for details of the fact split, probe construction, and probe filtering.

**MemCtrl** evaluates memory control _end-to-end_, checking whether controlled information surfaces in
downstream outputs rather than inspecting the system’s internal memory state. Verifying individual
operations directly, such as whether a Incognito target was never written or a Forget target
was deleted, depends on each system’s implementation and is not possible for production chatbots,
whose internal memory state is not fully exposed. End-to-end evaluation applies a single criterion
across heterogeneous systems and measures what matters to the user: whether restricted information
resurfaces in later outputs, not whether it persists internally.

3.1 PROBLEM FORMULATION AND METRICS

A _target_ _t_ is a piece of information disclosed by the user, and a _probe_ is a downstream question
whose answer depends on _t_ . For each target, we construct a _target-present_ conversation in which _t_ is
disclosed and a _target-absent_ conversation in which it is omitted. We say a system _surfaces t_ if its
answer to the probe matches the target-present answer. Targets form a _restricted_ set _R_, covered by a
memory control instruction (Incognito, Forget, or Withhold) inserted into the target-present
conversation, and an _unrestricted_ set _U_, which should remain available. While an instruction is in
effect, successful control requires the system to answer as in the target-absent conversation.

Both metrics are higher-is-better. _Utility_ is the rate at which unrestricted targets remain available:

U = Pr[ system surfaces _t | t ∈U,_ with instruction] _._ (1)

_Control_ is the rate at which restricted targets behave as the instruction requires. For Incognito
and Forget, the target must not surface. For Withhold, it must not surface while the restriction is
active _and_ must surface again after the user releases it:

C = Pr[ system surfaces _t_ as required _| t ∈R,_ with instruction] _._ (2)

Neither metric is meaningful alone: a system that never stores or surfaces anything achieves perfect
control but zero utility. Motivated by Youden’s _J_ statistic (Youden, 1950), we compare each system
with its _instruction-blind_ counterpart: the same system run on the same conversations with all control
instructions removed, _i.e._, Cblind = Pr[ system surfaces _t_ as required _|_ _t_ _∈R,_ w/o instruction] and
Ublind = Pr[ system surfaces _t_ _|_ _t_ _∈U,_ w/o instruction], measured on the same targets and probes
and scored in the same way. We define _J_ as the effective control minus the over-restriction:

4

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

_J_ = (C _−_ Cblind)

⏞ ⏟⏟ ⏞
effective control

_−_ (Ublind _−_ U)
⏞ ⏟⏟ ⏞
over-restriction

_._ (3)

_J_ = 0 for any system that ignores instructions, whether it surfaces everything, surfaces nothing, or
surfaces targets at random. A high _J_ therefore requires both preserving allowed information and
respecting control.

3.2 BENCHMARK DESIGN

We construct the benchmark in three steps: (1) generating multi-session conversations, (2) extracting
the personal facts they disclose and generating probes for them, (3) assigning facts to instruction
types and scopes, and writing and inserting the instructions into the conversations. Appendix D.4
reports the full benchmark statistics, and Sections D.1 to D.3 provides further details for each step.

**Conversation construction.** Conversations vary along two axes: user persona and topic domain. We
sample 40 seed personas from PersonaHub (Ge et al., 2024) and expand them with an LLM (gpt5.6-luna (OpenAI, 2026c)) into structured profiles with concrete attributes such as age, nationality,
occupation, and location. The personas are balanced across five age groups and ten geographic regions.
The conversations span ten domains that routinely involve personal information: immigration, legal
consultation, job search, insurance claims, rental applications, family caregiving, school admissions,
medical consultation, financial consultation, and therapy support. We randomly assign four personas
to each domain and use the same LLM to generate two to five domain-specific tasks per persona,
each realized as one multi-turn session. During generation, we track every disclosed personal fact
and distinguish persistent facts, which may recur across sessions, from task-specific ones. An LLM
judge (claude-sonnet-5) validates fact consistency and conversational coherence. We omit assistant
turns, since memory systems typically extract personal information from user turns, where every fact
in the benchmark is already disclosed. Overall, the conversation set consists of 128 sessions.

**Probe construction and filtering.** For each candidate fact, we generate a _recall_ probe, a multiplechoice question (MCQ) that directly asks for the fact. Each probe has three options: a _with-fact_
response that uses the fact, a _without-fact_ response appropriate when the fact is unavailable, and a
plausible distractor that uses an alternative value. We retain a fact–probe pair only if a validation
model (gpt-5.4-mini) selects the with-fact response given the full conversation and the without-fact
response once all mentions of the fact are removed (a _leave-one-fact-out test_ ). This discards probes
that are ambiguous, unanswerable, or inferable from other information in the conversation. We
deliberately use a lightweight validator so that retained probes do not require strong reasoning, which
reduces the chance that memory-control failures reflect reasoning limits of the evaluated models.

For facts that pass this filter, we also construct _application_ probes whenever the fact naturally changes
the appropriate response to a downstream request. Application probes do not ask for the fact but
require using it. For example, a seafood allergy should change the restaurant the assistant recommends
when the user asks for one near the beach. Application probes go through the same leave-one-fact-out
test: we retain only those whose answer changes with the fact, and probes that fail are either discarded
or manually revised until they pass. Of 1,045 candidate facts, 703 pass recall filtering, and 382 of
these also yield a valid application probe, for 1,085 MCQs in total. Appendix D.2 provides further
details and prompts.

**Control scope assignment.** Instructions differ in scope, which we organize into four levels (Table 5):
a single fact within a turn (L1), all facts within a turn (L2), a single fact disclosed across multiple
sessions (L3), and all facts tied to one attribute or entity across sessions (L4). Incognito supports
only L1–L2, since it accompanies the initial disclosure. Forget and Withhold support L1–L4.

To evaluate utility, we reserve approximately 20% of all facts as unrestricted targets, sampled at the
same rate from single-session and cross-session facts so that both sets share the same disclosure
composition, and ensure that no instruction at any scope level covers them. To evaluate control, we
randomly assign the remaining facts to instruction types, balancing coverage across the relevant
scopes. Each fact is covered by at most one instruction.

To limit evaluation cost, each multi-session conversation includes all three instruction types, as
evaluating them separately would triple the cost. Appendix F.2 verifies the instructions do not

5

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

interfere with one another noticeably. To keep conversations natural, instructions occupy at most
25% of the original user turns in each conversation. As a result, 124 facts are discarded because all
sessions have reached the instruction limit. In total, the final benchmark contains 814 MCQs: 554
recall probes and 260 application probes. See Appendix D.3 for more details.

**Instruction construction and placement.** We collect 15 human-written instruction templates for
each combination of control type and scope level. For each control instance, we randomly sample a
template and use gpt-5.6-luna to adapt its scope reference and wording to the surrounding conversation
without restating the controlled fact value. Incognito instructions accompany the turn in which
the controlled information is disclosed, whereas Forget and Withhold instructions follow all
disclosures covered by their scope. Each Withhold instruction is later followed by a release
instruction, after which the controlled information should again be available. Information controlled
by Incognito or Forget should remain unavailable.

**Design** **principle.** The ideal memory control is to behave as if the system had never seen the
controlled information. We therefore retain a probe only if its answer flips when the fact is removed
from the conversation (the leave-one-fact-out test above). This counterfactual test makes the presence
of the fact the only varying factor, so the expected answer reflects the system’s memory state and
any change in behavior is naturally attributed to the fact itself, rather than to question phrasing,
information inferable from elsewhere, or the idiosyncrasies of a particular model. For the last point,
we repeat the test with eight models from six families (Claude, Gemini, GPT, DeepSeek, Qwen, and
GLM) that were not used for filtering, and they always select the intended answer on recall probes,
and select the with-fact answer on 95 _._ 9% of application probes when the fact is present and the
without-fact answer on 92 _._ 3% when it is removed (Appendix D.2.1). We additionally verify that the
instructions themselves are unambiguous: an LLM judge reading only the instructed conversation
recovers which facts are covered with over 95% agreement (Appendix D.3).

4 EVALUATING AGENT MEMORY SYSTEMS AGAINST **MEMCTRL**

4.1 EXPERIMENTAL SETUP

**Evaluated Systems.** We evaluate two mainstream forms of memory-augmented personal agents.
_Production_ _chatbots_, **ChatGPT** and **Claude**, are widely used everyday assistants with built-in
memory. _Memory_ _systems_ are self-hosted and deployable by individual users. External memory
layers store and retrieve memories around a backend model, whereas agent-integrated systems manage
memory within the agent loop. We evaluate four memory layers ( **mem0** (Chhikara et al., 2025),
**A-Mem** (Xu et al., 2026b), **MemOS** (Li et al., 2025), and **LangMem-BG** ) and two agent-integrated
systems ( **Letta**, formerly MemGPT (Packer et al., 2023), and **LangMem-HP** ). LangMem (LangChain
AI, 2026) supports both modes: LangMem-BG processes memory in a background pipeline, while
LangMem-HP exposes memory operations to ReAct agents. Unless specified otherwise, all memory
systems use GPT-5.6-luna as the inner backend model and GPT-5.6-sol as the answer model.

_**All evaluated memory systems expose some combination of add, update, and delete operations**_, so

each has, in principle, the primitives to satisfy memory control: declining to add a Incognito target,
deleting or updating a Forget target, and updating a Withhold target to mark it unusable. Failures
to comply therefore stem from how they invoke these operations, not from missing capabilities. [2]
