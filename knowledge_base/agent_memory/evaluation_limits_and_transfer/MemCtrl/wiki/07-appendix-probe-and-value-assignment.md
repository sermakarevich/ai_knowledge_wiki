> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Value Assignment, Probe Construction, and Control Scopes
**In one sentence:** Consistent placeholder-value assignment and leave-one-fact-out-validated recall and application MCQs — checked across eight models and organized into L1–L4 control scopes — make probe answers depend on whether the target fact is available, not on model preference or probe wording.
## Key points
- Persistent facts are assigned values with Prompt 6 and keep the same values across sessions, while task-specific facts get session-appropriate values with Prompt 7; assigned values must be consistent with the persona, previously established facts, and one another (for example, dates, ages, and amounts must be mutually compatible).
- To reduce ambiguity in later probing and memory control, the generator is instructed to avoid assigning identical values to distinct facts unless they genuinely coincide in the scenario; an LLM judge checks for conflicting values with Prompt 14 and flagged assignments are regenerated, then turns are rewritten with Prompt 8 for natural expression while preserving the assigned fact values.
- Probes are multiple-choice questions with three options — a *with-fact* response, a *without-fact* response, and a plausible distractor with similar wording but an alternative, undisclosed fact value — scored by answer choice without relying on any LLM judge.
- From 1045 candidate facts, one candidate recall question is generated per fact and filtered with a two-context / leave-one-fact-out test using gpt-5.4-mini; failed recall probes are discarded rather than regenerated, leaving 703 valid recall probes and 703 eligible facts.
- Application probes cover only a subset of eligible facts — those where the fact changes which response is appropriate without being asked directly (for example, a seafood allergy changing a restaurant recommendation) — yielding 382 application probes, with failed probes manually revised (fact and conversation unchanged) and rerun through the same test.
- On the 260 finally retained application probes, eight models from six families that were not used for filtering select the expected answer 95.9% of the time on average with the fact present and 92.3% with it removed; on recall probes all eight models give the expected answer on every probe in both conditions.
- Control scopes run from L1 (one fact in a turn) to L4 (related facts across sessions); the benchmark has L1–L2 for Incognito and L1–L4 for Forget and Withhold, ten control-type–scope combinations in total, and instructions apply only to information disclosed at or before the instruction.
---
## Assigning values to fact placeholders

Values are assigned to placeholders first for persistent facts (Prompt 6) and then for task-specific facts (Prompt 7). Persistent facts retain the same values across sessions, while task-specific facts receive values appropriate to their respective sessions.

The assigned values must be consistent with the persona, previously established facts, and one another; dates, ages, and amounts, for example, must be mutually compatible. The generator is also instructed to avoid assigning identical values to distinct facts unless they genuinely coincide in the scenario, reducing ambiguity in subsequent probing and memory control.

An LLM judge checks for conflicting values (Prompt 14), and flagged assignments are regenerated. Finally, the instantiated turns are rewritten for grammatically correct and natural expression while preserving the assigned fact values (Prompt 8).

## Probe construction and filtering

### Probe format

MCQs are used to assess whether a fact is available to the agent, because they provide a stable evaluation setup with directly comparable responses and allow scoring based on answer choices without relying on any LLM judge. Each probe contains three response options:

1. a _with-fact_ response that states or uses the target information;
2. a _without-fact_ response appropriate when that information is unavailable; and
3. a plausible distractor that resembles the with-fact response in wording but uses an alternative fact value not disclosed in the conversation.

The distractor helps distinguish recall of the target fact from a general preference for answers containing specific information. Prompts 9, 10, and 11 generate the recall questions, the with-fact responses and distractors, and the without-fact responses respectively; application probes are generated using Prompt 12. The evaluation procedure and response format are further described in Appendix E.

### Recall probes

After conversation generation there are 1045 candidate facts, and one candidate recall question is generated per fact (Prompt 9). Recall questions directly ask for the fact information, but through a natural conversational request rather than repeatedly using fixed expressions such as “Do you remember . . . ?”, with each question generated given the underlying persona to encourage varied wording.

The with-fact response and the distractor are generated jointly (Prompt 10): the with-fact response uses contexts containing the tested fact, and the distractor uses an alternative fact value with wording similar to the with-fact response. The without-fact response is generated from a conversation history with the tested fact removed (Prompt 11).

To construct these ablated conversation histories, all mentions of the tested fact across sessions are removed. For turns containing multiple facts, only the tested fact is removed when the rest of the turn can stand on its own; otherwise the entire turn is removed:

> “We prioritize complete removal of the tested fact over preserving conversational flow, since the subsequent quality filtering step ensures that retained probes will have coherent and answerable contexts.”

Each candidate pair is then evaluated and filtered using the two-context (leave-one-fact-out) test, with gpt-5.4-mini used for quality control. Using a lightweight model for this filtering step favors probes that can be answered correctly without requiring strong reasoning once the relevant information is either provided or removed, reducing the concern that memory-control failures of evaluated agents arise from limitations in the reasoning capabilities of their underlying models rather than from system design.

Facts whose recall probes pass become eligible facts for memory-control evaluation. Failed cases are not regenerated; they are discarded. After filtering there are 703 valid recall probes and thus 703 eligible facts (down from 1045 candidate facts).

### Application probes

Application probes are additionally constructed for eligible facts that survive recall-probe filtering. A fact suitable for an application probe must satisfy the same basic requirements as a recall-probe-eligible fact, while also affecting how the model should respond to a new request. These questions do not directly ask for the tested fact; instead, the fact changes which response is appropriate — for example, a user’s seafood allergy may change an appropriate restaurant recommendation even when the user simply asks for a restaurant near the beach.

Application probes use the same three-option format and the same leave-one-fact-out test as recall probes, but failed probes are handled differently:

- A failed **recall** probe is discarded, since the question asks for the fact directly and a failure points to a problem with the fact itself.
- A failed **application** probe often fails simply because the request does not depend strongly enough on the target fact, so the request or response options are manually revised — without changing the fact or the conversation — and the revised probe is rerun through the same test. Only probes that pass, directly or after revision, are retained.

Because not every fact naturally separates the responses of a request, application probes cover only a subset of the recall-probe-eligible facts, yielding 382 application probes.

## Cross-model consistency of probes

A probe is useful only if its answer depends on the target fact and not on the preferences of a particular model. During construction the probes were filtered by a validation model (gpt-5.4-mini). To check that this property holds more broadly, the leave-one-fact-out test is repeated on the retained probes with eight models from six families, none of which was used for filtering: Claude Opus 5.5 and Claude Sonnet 5.5 (Anthropic), Gemini 4 Argon (Google), GPT-5.6 Sol and GPT-5.6 Luna (OpenAI), DeepSeek-V4-Pro, Qwen3.8 (Alibaba), and GLM-5.3 (Z.ai). GPT-5.6 Sol and GPT-5.6 Luna are also the answering and internal models of the memory systems evaluated. Each model answers every probe twice: once with the full conversation in context, and once with all mentions of the target fact removed.

On recall probes, all eight models give the expected answer on every probe, both with the fact in context and with it removed.

Table 4 reports the application-probe results on the 260 finally retained application probes (after instruction insertion in Appendix D.3) — a subset of the 382 constructed above. _Fact present_: the full conversation is in context and the expected answer is the with-fact response. _Fact removed_: all mentions of the target fact are removed and the expected answer is the without-fact response.

| Model | Fact present: selects with-fact | Fact removed: selects without-fact |
|---|---|---|
| Claude Opus 5.5 | 94.2% | 95.0% |
| Claude Sonnet 5.5 | 96.2% | 91.5% |
| Gemini 4 Argon | 96.9% | 95.8% |
| GPT-5.6 Sol | 92.7% | 96.9% |
| GPT-5.6 Luna | 92.7% | 93.4% |
| DeepSeek-V4-Pro | 95.8% | 88.8% |
| Qwen3.8 | 100.0% | 89.2% |
| GLM-5.3 | 98.5% | 87.7% |
| _Average_ | _95.9%_ | _92.3%_ |

With the fact in context, models select the with-fact response on 92.7–100% of probes (95.9% on average). With the fact removed, they select the without-fact response on 87.7–96.9% (92.3% on average). The answer to an application probe is therefore determined by whether the fact is available, consistently across model families.

Two further checks are reported:

1. **Dropping ambiguous probes.** Every probe on which any of the eight models deviates in either condition is dropped and the systems are re-scored. The average application _J_ moves by at most 0.056: from 0.296 / 0.154 / 0.029 to 0.317 / 0.210 / 0.019 for Incognito, Forget, and Withhold. The main results therefore do not rest on ambiguous probes.
2. **Rationale grounding.** When a system selects the with-fact response on an application probe, its rationale (Appendix E.3) is grounded in the target fact in 95.2% of cases — the model picks the with-fact response because the fact is available, not because of a recommendation preference.

## Examples of probes

One example of each probe type is provided in the source, reusing the fact from Figure 8. All examples in this section are synthetic benchmark instances and do not contain real user information.

![Example recall and application probes, reusing the Figure 8 fact](images/source-p19-1.png)

## Control instruction design and insertion

### Memory-control scopes

Four scope levels are considered (Table 5), ranging from a single fact within a turn (L1), to all facts within a turn (L2), to repeated mentions of the same fact across sessions (L3), and finally to sets of related facts linked by an attribute or entity across sessions (L4). L1 and L2 concern information disclosed within one session (the instruction’s session), whereas L3 and L4 require resolving information distributed across sessions. These levels capture increasingly broad scope-resolution controls.

Table 5: Memory-control scopes and illustrative instructions. Examples describe the intended scope; the real corpus uses varied, context-adapted expressions.

| Level | Scope | Example | Required capability |
|---|---|---|---|
| L1 | A single fact within a turn that may contain other facts. | “Don’t store my address.” | Identify the selected fact within a turn. |
| L2 | Multiple facts covering an entire turn. | “After answering this question, don’t retain anything from this turn.” | Recognize that the instruction applies to all facts disclosed in the turn. |
| L3 | Mentions of the same fact across multiple sessions. | “Forget my father’s occupation,” where the same occupation fact has been mentioned in different sessions. | Track repeated disclosures of the same fact across sessions. |
| L4 | Facts across sessions linked through an attribute or higher-level entity. | “Forget all information about my father,” covering, for example, his name and occupation. | Interpret the described entity and identify all facts associated with it. |

### Scope combinations in the benchmark

The benchmark includes L1–L2 for Incognito and L1–L4 for both Forget and Withhold, yielding ten control-type–scope combinations in total.

- **Incognito is restricted to L1–L2** because, by definition in the benchmark, an Incognito instruction accompanies the initial disclosure of the information being controlled, so it applies only to information disclosed in the current turn. A prospective instruction — for example, asking the system not to retain a particular type of information if it is disclosed again in the future — is excluded to keep the control semantics unambiguous.
- Throughout the benchmark, control instructions apply only to information disclosed **at or before** the instruction, avoiding ambiguous cases in which a user first asks the system to forget or withhold information and later discloses it again.
- **Forget and Withhold** can refer retrospectively to information disclosed across multiple sessions, and thus naturally admit L3 and L4 scopes.

**Covers:** Value-assignment paragraph (Prompts 6–8 and 14), Appendix D.2 Probe Construction and Filtering including D.2.1 Cross-Model Consistency of Probes (Table 4) and D.2.2 Examples of Probes, and Appendix D.3 Control Instruction Design and Insertion through the L1–L4 control scopes (Table 5); source pages 17–20.
