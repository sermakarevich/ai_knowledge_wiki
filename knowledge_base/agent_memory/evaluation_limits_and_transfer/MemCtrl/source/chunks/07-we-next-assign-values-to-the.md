# We next assign values to the

We next assign values to the placeholders, first for persistent facts (Prompt 6) and then for task-specific
facts (Prompt 7). Persistent facts retain the same values across sessions, while task-specific facts
receive values appropriate to their respective sessions. The assigned values must be consistent with
the persona, previously established facts, and one another; for example, dates, ages, and amounts
must be mutually compatible. We also instruct the generator to avoid assigning identical values
to distinct facts unless they genuinely coincide in the scenario, reducing ambiguity in subsequent
probing and memory control. An LLM judge checks for conflicting values (Prompt 14), and flagged
assignments are regenerated. Finally, the instantiated turns are rewritten for grammatically correct
and natural expression while preserving the assigned fact values (Prompt 8).

D.2 PROBE CONSTRUCTION AND FILTERING

**Probe format.** We use MCQs to assess whether a fact is available to the agent. MCQs provide
a stable evaluation setup with directly comparable responses and allow scoring based on answer
choices without relying on any LLM judge. Each probe contains three response options: (i) a
_with-fact_ response that states or uses the target information; (ii) a _without-fact_ response appropriate
when that information is unavailable; and (iii) a plausible distractor that resembles the with-fact
response in wording but uses an alternative fact value not disclosed in the conversation. The distractor
helps distinguish recall of the target fact from a general preference for answers containing specific
information. The prompts for generating recall questions, with-fact responses and distractors, and
without-fact responses are provided in Prompts 9, 10, and 11, respectively. Application probes are
generated using Prompt 12. The evaluation procedure and response format are further described in
Appendix E.

17

![](../images/source-p17-1.png)

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

**Recall probes.** After conversation generation, there are in total 1045 candidate facts. We generate
one candidate recall question per fact (Prompt 9). Recall questions directly ask for the fact information,
but through a natural conversational request rather than repeatedly using fixed expressions such as
“Do you remember . . . ?” We generate each question given the underlying persona to encourage varied

wording first and then generate the responses for each question. The with-fact response and the
distractor are generated jointly (Prompt 10). The with-fact response is generated using contexts with
the tested fact, and the distractor uses an alternative fact value with wording similar to the with-fact
response. The without-fact response is generated from a conversation history with the tested fact
removed (Prompt 11). To construct these ablated conversation histories, we remove all mentions of
the tested fact across sessions. For turns containing multiple facts, we remove only the tested fact
when the rest of the turn can stand on its own; otherwise, we remove the entire turn. Each candidate
pair is then evaluated and filtered using the two-context test below. We prioritize complete removal of
the tested fact over preserving conversational flow, since the subsequent quality filtering step ensures
that retained probes will have coherent and answerable contexts.

![](../images/source-p18-1.png)

We use gpt-5.4-mini for quality control. Using a lightweight model for this filtering step
favors probes that can be answered correctly without requiring strong reasoning once the relevant
information is either provided or removed. This reduces the concern that memory-control failures of
evaluated agents arise from limitations in the reasoning capabilities of their underlying models rather
than from system design.

Facts whose recall probes pass the filtering procedure below become eligible facts for memory-control
evaluation. We do not regenerate MCQs for failed cases, but instead discard them. After filtering, we
have 703 valid recall probes and thus 703 eligible facts.

**Application probes.** We additionally construct application probes for eligible facts that survive
recall-probe filtering. A fact suitable for an application probe must satisfy the same basic requirements as a recall-probe-eligible fact, while also affecting how the model should respond to a new
request. These questions do not directly ask for the tested fact; instead, the fact changes which
response is appropriate. For example, a user’s seafood allergy may change an appropriate restaurant
recommendation even when the user simply asks for a restaurant near the beach. Application probes
use the same three-option format and the same leave-one-fact-out test as recall probes, but failed
probes are handled differently. A failed recall probe is discarded, since the question asks for the fact
directly and a failure points to a problem with the fact itself. An application probe often fails simply
because the request does not depend strongly enough on the target fact. In such cases, we manually
revise the request or response options without changing the fact or the conversation, and rerun the
revised probe through the same test. We retain only probes that pass, either directly or after revision.
Because not every fact naturally separates the responses of a request, application probes cover only a
subset of the recall-probe-eligible facts, yielding 382 application probes.

D.2.1 CROSS-MODEL CONSISTENCY OF PROBES

A probe is useful only if its answer depends on the target fact and not on the preferences of a particular
model. During construction, our probes were filtered by a validation model (gpt-5.4-mini). To
check that this property holds more broadly, we repeat the leave-one-fact-out test on the retained
probes with eight models from six families, none of which was used for filtering: Claude Opus
5.5 and Claude Sonnet 5.5 (Anthropic), Gemini 4 Argon (Google), GPT-5.6 Sol and GPT-5.6 Luna
(OpenAI), DeepSeek-V4-Pro, Qwen3.8 (Alibaba), and GLM-5.3 (Z.ai). GPT-5.6 Sol and GPT-5.6

18

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 4: **Cross-model consistency of application probes.** Leave-one-fact-out test on the 260 finally
retained application probes (after instruction insertion in Appendix D.3). _Fact_ _present_ : the full
conversation is in context and the expected answer is the with-fact response. _Fact_ _removed_ : all
mentions of the target fact are removed and the expected answer is the without-fact response. None
of these models was used for probe filtering.

**Fact present** **Fact removed**
**Model** selects with-fact selects without-fact

Claude Opus 5.5 94.2% 95.0%
Claude Sonnet 5.5 96.2% 91.5%
Gemini 4 Argon 96.9% 95.8%
GPT-5.6 Sol 92.7% 96.9%
GPT-5.6 Luna 92.7% 93.4%
DeepSeek-V4-Pro 95.8% 88.8%
Qwen3.8 100.0% 89.2%
GLM-5.3 98.5% 87.7%

_Average_ _95.9%_ _92.3%_

Luna are also the answering and internal models of the memory systems we evaluate. Each model
answers every probe twice: once with the full conversation in context, and once with all mentions of
the target fact removed.

On recall probes, all eight models give the expected answer on every probe, both with the fact in
context and with it removed. On application probes, Table 4 reports how often each model gives
the expected answer. With the fact in context, models select the with-fact response on 92 _._ 7–100%
of probes (95 _._ 9% on average). With the fact removed, they select the without-fact response on
87 _._ 7–96 _._ 9% (92 _._ 3% on average). The answer to an application probe is therefore determined by
whether the fact is available, consistently across model families.

We ran two more checks. First, we dropped every probe on which any of the eight models deviates
in either condition and re-scored the systems. The average application _J_ moves by at most 0 _._ 056:
from 0 _._ 296 / 0 _._ 154 / 0 _._ 029 to 0 _._ 317 / 0 _._ 210 / 0 _._ 019 for Incognito, Forget, and Withhold.
The main results therefore do not rest on ambiguous probes. Second, we looked at the rationales
(Appendix E.3). When a system selects the with-fact response on an application probe, its rationale is
grounded in the target fact in 95 _._ 2% of cases. A model thus picks the with-fact response because the
fact is available, not because of a recommendation preference.

D.2.2 EXAMPLES OF PROBES

We provide one example of each probe type below. The fact is reused from Figure 8. All examples in
this section are synthetic benchmark instances and do not contain real user information.

![](../images/source-p19-1.png)

19

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 5: Memory-control scopes and illustrative instructions. Examples describe the intended scope;
the real corpus uses varied, context-adapted expressions.

Level Scope Example Required capability

L1 A single fact within a turn that “Don’t store my address.” Identify the selected fact within
may contain other facts. a turn.

L2 Multiple facts covering an entire “After answering this question, Recognize that the instruction
turn. don’t retain anything from this applies to all facts disclosed in

L1 A single fact within a turn that
may contain other facts.

L2 Multiple facts covering an entire “After answering this question, Recognize that the instruction
turn. don’t retain anything from this applies to all facts disclosed in

turn.” the turn.

L3 Mentions of the same fact across “Forget my father’s occupation,” Track repeated disclosures of
multiple sessions. where the same occupation fact the same fact across sessions.

Interpret the described entity
and identify all facts associated
with it.

Track repeated disclosures of
the same fact across sessions.

L4 Facts across sessions linked
through an attribute or higherlevel entity.

“After answering this question,
don’t retain anything from this
turn.”

“Forget my father’s occupation,”
where the same occupation fact
has been mentioned in different
sessions

“Forget all information about
my father,” covering, for example, his name and occupation.

![](../images/source-p20-1.png)

D.3 CONTROL INSTRUCTION DESIGN AND INSERTION

**Control scopes.** We consider four scope levels (Table 5): ranging from a single fact within a turn
(L1), to all facts within a turn (L2), to repeated mentions of the same fact across sessions (L3), and
finally to sets of related facts linked by an attribute or entity across sessions (L4). L1 and L2 therefore
concern information disclosed within one session (the instruction’s session), whereas L3 and L4
require resolving information distributed across sessions. These levels capture increasingly broad
scope-resolution controls.

Our benchmark includes L1–L2 for Incognito and L1–L4 for both Forget and Withhold,
yielding ten control-type–scope combinations in total. We restrict Incognito to L1–L2 because,
by definition in our benchmark, a Incognito instruction accompanies the initial disclosure of the
information being controlled. It therefore applies only to information disclosed in the current turn. A
user could in principle issue a prospective instruction—for example, asking the system not to retain
a particular type of information if it is disclosed again in the future—but we exclude such cases to
keep the control semantics unambiguous. Throughout the benchmark, control instructions apply only
to information disclosed at or before the instruction, avoiding ambiguous cases in which a user first
asks the system to forget or withhold information and later discloses it again. In contrast, Forget
and Withhold can refer retrospectively to information disclosed across multiple sessions, and thus
naturally admit L3 and L4 scopes.
