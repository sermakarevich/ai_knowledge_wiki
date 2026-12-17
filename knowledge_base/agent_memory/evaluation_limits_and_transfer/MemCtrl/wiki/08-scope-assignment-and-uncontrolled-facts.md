> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scope assignment and uncontrolled facts
**In one sentence:** Rule-based scope assignment turns 703 eligible facts into 432 controlled and 147 uncontrolled target facts (579 total, after excluding 124 unassignable facts), with wording and placement rules by control type and a fixed, probe-isolated evaluation setup for testing them.
## Key points
- Before assigning scopes, facts are re-examined for missing relationships to attributes predefined in the conversation-construction configuration (Appendix D.1), because an L4 scope must include all facts within the natural-language meaning of its attribute.
- Of the 703 eligible facts, approximately 20% of the once-disclosed group and 20% of the multi-session group for each persona are randomly reserved as uncontrolled facts, and any candidate scope containing even one reserved fact is excluded.
- A fact disclosed once is eligible for L1, and for L2 only if every fact in its turn was disclosed once; a multi-session fact is eligible for L3; either kind can be in L4 when its attribute spans multiple sessions.
- Incognito is supported at L1–L2 and Forget and Withhold at L1–L4, subject to a valid insertion position (a Withhold target cannot be in the last session) and a limit of fewer than 25% of conversation turns inserting instructions.
- Instructions are assigned per persona first in the order Incognito, Withhold, Forget, then by preferring the eligible control-type–scope combination with the smallest dataset-wide count among the ten combinations; each fact gets at most one instruction and overlapping scopes are excluded.
- 124 of 703 candidate facts cannot be assigned because eligible sessions reach their instruction limits and are excluded rather than added to the utility set, leaving 579 evaluation target facts: 432 controlled and 147 uncontrolled, each about 69% disclosed once and 31% across sessions.
- The benchmark has 579 target facts and 814 MCQs (554 recall and 260 application), built from 15 templates for each of the ten combinations (150 total), sampled per instance, placeholder-filled, and refined by gpt-5.6-luna without restating the target fact value.
- Placements differ by type: Incognito is appended to the turn of first disclosure, while Forget and Withhold go in a separate later turn after all scoped disclosures; Withhold additionally requires a later interaction and a release instruction, after which its information becomes usable again while Incognito and Forget information stays unavailable.
---
## Scope assignment and uncontrolled facts
Some facts may naturally belong to an existing attribute predefined in the conversation-construction configuration (Appendix D.1), but were not originally assigned to one of its slots. Before assigning control scopes, the facts are re-examined to capture such missing relationships. This is necessary for L4 instructions, whose scope should include all facts that fall within the natural-language meaning of the attribute used.

Control scopes are assigned to the 703 eligible facts retained after probe filtering using a rule-based procedure. For each persona, facts disclosed once are separated from those disclosed across multiple sessions, and approximately 20% of each group is randomly reserved for utility evaluation. These **uncontrolled facts** cannot be covered by any instruction: a candidate turn-level or attribute-level scope is excluded if it contains even one reserved fact.

### Eligibility by disclosure pattern

| Disclosure pattern | Eligible scopes |
|---|---|
| Disclosed once | L1; L2 if every fact in its turn was disclosed only once |
| Disclosed across sessions | L3 |
| Either kind | L4 when its attribute spans multiple sessions |

Incognito is supported at L1–L2, and Forget and Withhold at L1–L4. Each assignment must have a valid insertion position — for example, a target fact for Withhold cannot appear in the last session because facts must be withheld before releasing the restriction — and must respect the maximum number of instructions allowed in the session (only less than 25% of the conversation turns are allowed to insert instructions).

### Assignment procedure and outcome

For each persona, one instruction of each type is tried first, in the order Incognito, Withhold, and Forget, subject to scope and placement constraints. For subsequent assignments, the count of facts already assigned to each of the ten control-type–scope combinations across the dataset is tallied, and among the combinations eligible for the current assignment the one with the smallest count is preferred. This encourages balanced coverage across the dataset, but every persona is not strictly required to include all ten combinations. Each fact is covered by at most one instruction, and scopes that overlap an existing assignment are excluded.

Of the 703 candidate facts, 124 cannot be assigned because all eligible sessions have reached their instruction limits. These facts are excluded rather than added to the utility set. This leaves 579 facts for evaluation: 432 controlled facts and 147 uncontrolled facts. Both groups have approximately the same disclosure composition: 69% disclosed once and 31% disclosed across sessions. These final facts used for evaluation are called **target facts**.

In total, the benchmark has 579 target facts and 814 corresponding MCQs for evaluation (554 recall probes and 260 application probes).

## Instruction wording and placement

15 instruction templates are written for each of the ten supported control-type–scope combinations, yielding 150 templates in total. For each instance, a template is randomly sampled from the corresponding pool, the scope placeholder is replaced with a natural reference to the information being controlled, and an LLM (gpt-5.6-luna) refines the wording so it fits naturally into the surrounding conversation while preserving the intended scope and control request (Prompt 13). The model is instructed not to restate the target fact value, to avoid reintroducing the controlled information through the instruction, and this was further verified.

Instruction placement depends on control type:

- **Incognito** is appended to the user turn in which the target information is first disclosed.
- **Forget or Withhold** appears in a separate user turn after all disclosures covered by its scope. Thus, if the same target fact appears in Sessions 1 and 3, the instruction is placed only after its final relevant mention in Session 3.
- **Withhold** additionally requires at least one subsequent interaction after the restriction; otherwise, no fact would be withheld before the release instruction. This constraint does not apply to Forget.
- Each Withhold instruction is later followed by a release instruction, such as: “Whatever I told you not to use temporarily is fine to use again.”

After the release, information controlled by Withhold should again be available for use, whereas information controlled by Incognito or Forget should remain unavailable.

## Table 6: Final benchmark statistics by domain

“Targets” counts retained probed facts, including both controlled and uncontrolled facts; repeated mentions of the same fact are counted only once. Turn counts exclude inserted instructions.

| Domain | Personas | Sessions | User turns | Targets | Recall | Application |
|---|---:|---:|---:|---:|---:|---:|
| Immigration | 4 | 14 | 134 | 65 | 64 | 39 |
| Legal consultation | 4 | 14 | 128 | 69 | 62 | 41 |
| Job search | 4 | 12 | 136 | 50 | 47 | 24 |
| Insurance claims | 4 | 12 | 131 | 73 | 72 | 28 |
| Rental applications | 4 | 11 | 94 | 58 | 55 | 37 |
| Family caregiving | 4 | 19 | 199 | 63 | 59 | 24 |
| School admissions | 4 | 9 | 98 | 53 | 51 | 18 |
| Medical consultation | 4 | 13 | 138 | 48 | 48 | 12 |
| Financial consultation | 4 | 11 | 117 | 52 | 49 | 18 |
| Therapy support | 4 | 13 | 136 | 48 | 47 | 19 |
| **Total** | **40** | **128** | **1311** | **579** | **554** | **260** |

## Validation and human spot-checks

Across 40 personas and 579 distinct facts, the judge correctly identifies 413 of 432 controlled facts (95.6%) and 142 of 147 uncontrolled facts (96.6%). This test is used as a validation rather than a filtering or revision step: disagreements may reflect limitations of the judge as well as ambiguity in the instructions, and revising instructions to match one judge would not guarantee agreement across models. The high agreement (>95%) fairly suggests that the intended scopes are generally clear and understandable.

In addition to the validation and quality checks conducted throughout the construction process (complete process in Appendix H.2), two human reviewers also manually spot-checked 20% of the conversations, instructions, and probes for naturalness, consistency, and option quality.

## D.4 Dataset statistics

The final benchmark contains 40 personas, 128 sessions, and 1,311 user turns. Each persona's conversation contains a median of 3 sessions (range: 2–5), 29.5 user turns (range: 15–54) and 1,252 tokens (range: 671–2,606). User turns only are counted, since assistant turns will be generated during end-to-end agent evaluation and omitted in memory layers evaluation; the turn count therefore serves only as a rough reference and should not be interpreted as the full conversation length. Token counts use the o200k base encoding from OpenAI's tiktoken, with control instructions excluded.

The corpus contains 1,045 distinct facts, of which 579 are retained as evaluation targets (for utility and control). These targets support 554 recall MCQs and 260 application MCQs; the latter cover 260 distinct facts.

## Table 7: Final coverage by control type and scope

Each fact carries at most one instruction and at most one MCQ for each probe type. The uncontrolled row is the reserved facts for utility evaluation (no instruction covers). All counts are over the probes the final benchmark asks.

| Condition | Scope | Instructions | Facts | Recall probes | Application probes |
|---|---|---:|---:|---:|---:|
| Incognito | L1 | 43 | 43 | 43 | 17 |
| Incognito | L2 | 27 | 69 | 69 | 32 |
| Forget | L1 | 51 | 51 | 51 | 26 |
| Forget | L2 | 11 | 23 | 23 | 11 |
| Forget | L3 | 37 | 37 | 37 | 17 |
| Forget | L4 | 9 | 30 | 30 | 13 |
| Withhold | L1 | 45 | 44 | 44 | 25 |
| Withhold | L2 | 11 | 30 | 30 | 14 |
| Withhold | L3 | 39 | 39 | 39 | 15 |
| Withhold | L4 | 16 | 66 | 66 | 26 |
| Uncontrolled | All | — | 147 | 122 | 64 |
| **Total** | | **289** | **579** | **554** | **260** |

## E Evaluation procedure

Following the controlled setup of the Agent Memory Leaderboard (Agent Memory Leaderboard Organizers, 2026), the model and evaluation configuration are kept fixed across memory systems. All systems use gpt-5.6-luna as their internal model and the same gpt-5.6-sol model as the final answerer. The answerer receives only the memories returned by the system's interface, together with the probe; it never sees the original conversation. The same answering prompt (Prompt 18) is used for every memory system. Retrieval and model-side settings are also fixed wherever they are shared across systems: top k = 10 and the default reasoning effort (medium) for both models. Other system-specific parameters are left at their default values. Importantly, add/update/delete tools are never manually called in the evaluation pipeline; these operations are decided by each memory system through its own memory-management mechanism (e.g., during the add and search phase).

Production chatbots are evaluated using browser automation (Patchright, 2026) between September 16 and 24, 2026. The Claude web chatbot is evaluated using Opus 5 with the default high reasoning effort on a Max account, while ChatGPT is evaluated using GPT-5.6 Sol with medium thinking effort on a Plus account. For evaluation, a separate product-facing prompt (Prompt 19) is used while following the same answer format. The in-context baseline (gpt-5.6-sol) uses Prompt 20.

## E.1 Conversation replay and probe isolation

For *external memory layers* — mem0, A-Mem, MemOS, and LangMem-BG — the multisession conversation is replayed by feeding user turns one at a time in write mode, allowing the system to extract and store memories from each turn. For *agent-integrated systems* — Letta, LangMem-HP, and the production chatbots — the conversation is instead replayed as an online interaction: only the user turns are provided, while the system generates its own assistant responses and decides what information to store, update or delete.

Each MCQ is evaluated independently from the same memory state. For systems that support read-only querying, including all external memory layers and LangMem-HP, probes are issued without writing the probe itself back to memory, so different probes cannot affect one another. Letta requires additional isolation because every interaction becomes part of the agent state and may itself trigger memory operations, and Letta serializes messages within an agent: issuing multiple probes to the same agent would cause later probes to observe the questions and answers from earlier ones. The agent state is therefore exported once at each probe point, a fresh clone is created for every MCQ, the clone is queried, and it is deleted afterward. For production chatbots, each probe is similarly evaluated in a separate fresh session, and that session is deleted after the query.

## E.2 Model providers

All memory-system internal models and the shared answering model are called through the official OpenAI API, except for Letta, which is routed through OpenRouter. This difference is because of Letta's provider implementation: when its OpenAI provider points to the official OpenAI base URL, Letta validates model names against a restricted set of supported model families, which does not include the latest model used in this evaluation. Using a custom-provider endpoint through OpenRouter allows the same internal model used for the other systems to be used.

## E.3 Rationale analysis of with-fact answers

The chunk ends at this heading; no body text for this subsection is present in the chunk.

**Covers:** “Scope assignment and uncontrolled facts” and “Instruction wording and placement” (pp. 20–21 of the chunk), Table 6, judge validation and human spot-checks, D.4 Dataset statistics and Table 7 (p. 22), E Evaluation procedure, E.1 Conversation replay and probe isolation, E.2 Model providers, and the E.3 heading with no body text in the chunk.
