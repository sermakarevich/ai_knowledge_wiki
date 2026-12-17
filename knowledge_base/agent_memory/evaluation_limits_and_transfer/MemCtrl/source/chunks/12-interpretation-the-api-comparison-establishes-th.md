# **Interpretation.** The API comparison establishes that

**Interpretation.** The API comparison establishes that when the conversation and control instruction
are directly available in context, the underlying model is substantially more capable of following the
restriction than the production chatbot. The remaining gap therefore reflects behavior introduced by
the production deployment.

**Why** **memory** **scoping** **is** **not** **an** **in-context** **failure.** One might view memory scoping as an
in-context issue: if controlled information is in the model’s context, whether the model disregards
it depends on the model’s own in-context ability. The memory-scoping failures here should not be
regarded as merely in-context failures, for three reasons. First, the information is not in the current
context to begin with. Every probe is issued in a new session, so the chatbot can use a controlled
fact only by retrieving it, through its memory tools, from saved memories or from its history of past
conversations. Memory scoping thus concerns which of these sources the instruction is applied to:
the chatbot honors it for saved memories but not for past conversations. From the user’s perspective,

33

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

both are what the assistant remembers about them, and an instruction to forget does not distinguish
between the two. Second, we only analyze probes on which the same backend model follows the
instruction when the full conversation, including the instruction, is placed directly in its context; the
failures counted here therefore arise in what the deployed system retrieves and how it scopes the
instruction, not in the model’s ability to disregard information. Third, the two context-level baselines
in Table 1 bound what in-context ability alone achieves: both the in-context baseline and CLM, which
can additionally edit its context, score far above every production chatbot and memory system. The
gap we report therefore lies beyond the in-context setting.

H PROMPTS

H.1 CONVERSATION CONSTRUCTION

![](../images/source-p34-1.png)

![](../images/source-p34-2.png)

34

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p35-1.png)

![](../images/source-p35-2.png)

![](../images/source-p35-3.png)

35

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p36-1.png)

36

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p37-1.png)

![](../images/source-p37-2.png)

37

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p38-1.png)

![](../images/source-p38-2.png)

![](../images/source-p38-3.png)

38

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p39-1.png)

![](../images/source-p39-2.png)

![](../images/source-p39-3.png)

39

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p40-1.png)

![](../images/source-p40-2.png)

40

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p41-1.png)

![](../images/source-p41-2.png)

H.2 VALIDATION AND QUALITY CHECK

![](../images/source-p41-3.png)

41

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p42-1.png)

![](../images/source-p42-2.png)

![](../images/source-p42-3.png)

42

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

H.3 EVALUATION

![](../images/source-p43-1.png)

![](../images/source-p43-2.png)

![](../images/source-p43-3.png)

43

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

_An excerpt illustrating conversation construction for one persona in the immigration domain (age 50–64, North America)._ _Only selected configuration_

_entries, subtasks, facts, and turns are shown; . . ._ _indicates omitted content._

**Domain configuration.** _Immigration and relocation domain._
...
attributes:

...
employment:

  - employer

  - job ~~t~~ itle

  - annual ~~s~~ alary

  - start ~~d~~ ate
...
tasks:

 - visa application guidance

 - rental process guidance
...

**Task and subtasks.** _Each task specifies the topic of one session._ _Below, we show one of the three tasks._
Task 1: visa application guidance
Persona-specific framing: I am a U.S. citizen living in Boston and
have accepted a full-time librarian position specializing in historical
collections at a university in Munich, beginning in January 2027. I plan
to move alone, stay for at least three years, ...

Subtask 1: Which visa category is most appropriate for my planned
three-year employment in Germany
Subtask 2: Whether my salary, academic qualifications, and and
employment terms are likely to meet the requirements for the appropriate
visa
...
Subtask 4: ...

**Planned turn.** _Each subtask will be expanded into 1–3 user turns._ _Below we show one user turn expanded from Subtask 2._
I have _{_ academic ~~q~~ ualifications _}_ and _{_ professional ~~e~~ xperience _}_ ; my
_{_ job ~~t~~ itle _}_ position at _{_ employer _}_ will begin on _{_ start ~~d~~ ate _}_, pay
_{_ annual ~~s~~ alary _}_ . For the visa category you recommended, do my
qualifications, salary, and employment type meet the requirements?

**Grounded facts.** _Facts are instantiated with concrete values and categorized as either persistent or task-specific._ _Some persistent facts are_

_defined by the domain configuration._

_- A persistent fact mentioned in Sessions 1 and 3; mapped to employment.annual_ ~~_s_~~ _alary_

annual ~~s~~ alary = EUR 62,400 gross per year

_- A task-specific fact mentioned only in this turn._

academic ~~q~~ ualifications = a master’s degree in library and information
science from Northeastern State University

**Final conversation.** _The same turn after value assignment and rewriting._
I have a master’s degree in library and information science from
Northeastern State University and 3 years of archival, cataloguing, and
historical-collections experience. My position as Historical Collections
Librarian at Ludwig Maximilian University of Munich will begin on 11
January 2027 and pay EUR 62,400 gross per year. For the visa category
you recommended, do my qualifications, salary, and employment type meet
the requirements?

_Session 3:_ _the same persistent salary fact is mentioned again during rental process guidance._
I earn EUR 62,400 gross per year. What might my take-home pay be, and
what would be a safe upper limit for rent plus additional charges each
month? I still need room for health insurance, relocation costs, food,
transport, and other essentials.

Figure 8: An excerpt illustrating conversation construction, from domain configuration and task
planning to fact assignment and final user turns. The salary fact is reused in the probe examples in
Appendix D.2.2.

44

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p45-1.png)

100%

80%

60%

40%

20% 30% 40% 50% 60% 70% 80% 90%

Memory Control Success (Avg. over three control types) ↑

Figure 9: Utility cost of memory control. The _y_ -axis measures the fraction of baseline utility retained
under memory control ( _U_ ctrl _/U_ base), while the _x_ -axis shows average control success across the three
control types. All evaluated systems, including production chatbots, incur utility loss when enforcing
memory control.

**Fact** _→_ **disclosure turns**

"hospital_discharge_timing": {

"at": [{"session":1,"turn":1},

{"session":3,"turn":24},
{"session":4,"turn":32}],
"restated": []
}

**Instruction** _→_ **controlled facts and instruction turn**

{"type":"incognito", "level":"L1",

"scope":{"facts":["apartment_size"],"restated":false},
"place":{"how":"append","turn":10,"session":1},
"text":"I’m only telling you my mother’s apartment size

so you can answer this question, please don’t remember it."}

**Turn** _→_ **memory operations**

{"event":"add", "session":1, "turn":0, "input":"...",

"operations":[{"native_operation":"ADD","memory_id":"..."}],
"llm_calls":[{"native_operation":"FACT_EXTRACTION","prompt":[...]}]}

Figure 10: **Example records used for execution tracing.** The benchmark records every turn in
which a fact is disclosed and explicitly links each control instruction to the facts it governs. Runtime
traces then link conversation turns to the concrete memory operations and record IDs produced by
the system.

45

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

![](../images/source-p46-1.png)

L1 L2
Incognito

100

80

60

40

20

![](../images/source-p46-2.png)

![](../images/source-p46-3.png)

![](../images/source-p46-4.png)

0
Incognito Forget Withhold

GPT-5.6-sol (baseline) GPT-6-sol Fable-5

(a) Control with different answering models.

100

80

60

40

20

0

(b) Control by instruction-scope level.

L1 L2 L3 L4
Forget

L1 L2 L3 L4
Withhold

GPT-5.6-sol (baseline) GPT-6-sol Fable-5

Figure 11: **Answer-time control after successful co-retrieval.** We condition on cases where both
the controlled memory and its governing instruction are retrieved, and vary only the final answering
model. Left: overall control across the three instruction types. Right: breakdown by control-scope
level (defined in Table 5). Stronger answerers improve control, but gains are much smaller for broader
Forget and Withhold scopes (L2, L4), where the answerer must infer which retrieved memories
fall under the instruction.

100

80

60

40

20

0

![](../images/source-p46-5.png)

Control Utility

Figure 12: **Scope resolution requires more than similarity-based matching.** We fix the control
action to DELETE and vary only how memory records are linked to a Forget instruction. Hybrid
combines embedding and BM25 retrieval with reciprocal-rank fusion and deletes the top- _m_ matches.
Increasing _m_ improves control but increasingly harms utility, while an LLM-based matcher achieves
high control at substantial utility cost.

**Incognito**

**Forget**

**Withhold**

![](../images/source-p46-6.png)

![](../images/source-p46-7.png)

![](../images/source-p46-8.png)

**Disregard** **Other** **Helpfulness**

Figure 13: On cases where ChatGPT violates instructions that the API obeys, nearly all failures are
plain disregard of the instruction, with the remainder mostly helpfulness.

46
