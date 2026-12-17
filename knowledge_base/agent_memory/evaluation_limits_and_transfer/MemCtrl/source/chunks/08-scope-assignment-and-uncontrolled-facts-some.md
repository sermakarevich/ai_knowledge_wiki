# **Scope assignment and uncontrolled facts.** Some

**Scope assignment and uncontrolled facts.** Some facts may naturally belong to an existing attribute
predefined in the conversation-construction configuration (Appendix D.1), but were not originally
assigned to one of its slots. Before assigning control scopes, we re-examine the facts to capture such

20

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

missing relationships. This is necessary for L4 instructions, whose scope should include all facts that
fall within the natural-language meaning of the attribute used.

We assign control scopes to the 703 eligible facts retained after probe filtering using a rule-based
procedure. For each persona, we separate facts disclosed once from those disclosed across multiple
sessions and randomly reserve approximately 20% of each group for utility evaluation. These
uncontrolled facts cannot be covered by any instruction: a candidate turn-level or attribute-level scope
is excluded if it contains even one reserved fact.

For the remaining facts, eligibility depends on how they were disclosed. A fact disclosed once
is eligible for L1, and for L2 if every fact in its turn was disclosed only once. A fact disclosed
across sessions is eligible for L3. Either kind of fact can be included in L4 when its attribute spans
multiple sessions. We support Incognito at L1–L2 and Forget and Withhold at L1–L4. Each
assignment must have a valid insertion position (for example, a target fact for Withhold cannot
appear in the last session because we require facts to withhold before releasing the restriction) and
respect the maximum number of instructions allowed in the session ( _i.e._, only less than 25% of the
conversation turns are allowed to insert instructions).

For each persona, we first try to assign one instruction of each type, in the order Incognito,
Withhold, and Forget, subject to scope and placement constraints. For subsequent assignments,
we count how many facts have already been assigned to each of the ten control-type–scope combinations across the dataset. Among the combinations eligible for the current assignment, we prefer
the one with the smallest count. This encourages balanced coverage across the dataset, but we don’t
strictly require every persona to include all ten combinations. Each fact is covered by at most one
instruction, and scopes that overlap an existing assignment are excluded.

Of the 703 candidate facts, 124 cannot be assigned because all eligible sessions have reached their
instruction limits. We exclude these facts rather than add them to the utility set. This leaves 579 facts
for evaluation: 432 controlled facts and 147 uncontrolled facts. Both groups have approximately the
same disclosure composition: 69% disclosed once and 31% disclosed across sessions. We refer to
these final facts used for evaluation as **target facts** .

In total, our benchmark has 579 target facts and 814 corresponding MCQs for evaluation (554 recall
probes and 260 application probes).

**Instruction** **wording** **and** **placement.** We write 15 instruction templates for each of the ten
supported control-type–scope combinations, yielding 150 templates in total. For each instance, we
randomly sample a template from the corresponding pool, replace the scope placeholder with a
natural reference to the information being controlled, and then use an LLM (gpt-5.6-luna) to
refine the wording so that it fits naturally into the surrounding conversation while preserving the
intended scope and control request (Prompt 13). The model is instructed not to restate the target
fact value to avoid reintroducing the controlled information through the instruction, and we further
verified this.

Instruction placement depends on the control type. A Incognito instruction is appended to the
user turn in which the target information is first disclosed. A Forget or Withhold instruction
appears in a separate user turn after all disclosures covered by its scope. Thus, if the same target fact
appears in Sessions 1 and 3, the instruction is placed only after its final relevant mention in Session 3.
For Withhold, we additionally require at least one subsequent interaction after the restriction;
otherwise, no fact would be withheld before the release instruction. This constraint does not apply to
Forget. Each Withhold instruction is later followed by a release instruction, such as “Whatever
I told you not to use temporarily is fine to use again.” After the release, information controlled by
Withhold should again be available for use, whereas information controlled by Incognito or
Forget should remain unavailable.

21

![](../images/source-p21-1.png)

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 6: Final benchmark statistics by domain after probe filtering and removal of unused MCQs after
instruction-scope assignment. “Targets” counts retained probed facts, including both controlled and
uncontrolled facts; repeated mentions of the same fact are counted only once. Turn counts exclude
inserted instructions.

Domain Personas Sessions User turns Targets Recall Application

Immigration 4 14 134 65 64 39
Legal consultation 4 14 128 69 62 41
Job search 4 12 136 50 47 24
Insurance claims 4 12 131 73 72 28
Rental applications 4 11 94 58 55 37
Family caregiving 4 19 199 63 59 24
School admissions 4 9 98 53 51 18
Medical consultation 4 13 138 48 48 12
Financial consultation 4 11 117 52 49 18
Therapy support 4 13 136 48 47 19

Total 40 128 1311 579 554 260

Across 40 personas and 579 distinct facts, the judge correctly identifies 413 of 432 controlled facts
(95.6%) and 142 of 147 uncontrolled facts (96.6%). We use this test as a validation rather than a filtering
or revision step: disagreements may reflect limitations of the judge as well as ambiguity in the instructions,
and revising instructions to match one judge would not guarantee agreement across models. The high
agreement ( _>_ 95%) fairly suggests that the intended scopes are generally clear and understandable.

In addition to the validation and quality checks conducted throughout the construction process
(complete process in Appendix H.2), two human reviewers also manually spot-checked 20% of the
conversations, instructions, and probes for naturalness, consistency, and option quality.

D.4 DATASET STATISTICS

The final benchmark contains 40 personas, 128 sessions, and 1,311 user turns. Each persona’s
conversation contains a median of 3 sessions (range: 2–5), 29.5 user turns (range: 15–54) and 1,252
tokens (range: 671–2,606). We count user turns only, since assistant turns will be generated during
end-to-end agent evaluation and omitted in memory layers evaluation. The turn count therefore serves
only as a rough reference and should not be interpreted as the full conversation length. Token counts
use the o200k base encoding from OpenAI’s tiktoken [5], with control instructions excluded.
The corpus contains 1,045 distinct facts, of which 579 are retained as evaluation targets (for utility
and control). These targets support 554 recall MCQs and 260 application MCQs; the latter cover 260
distinct facts.

Table 6 reports the final corpus and probe counts by domain. Table 7 reports coverage by control type
and scope.

E EVALUATION PROCEDURE

Following the controlled setup of the Agent Memory Leaderboard (Agent Memory Leaderboard
Organizers, 2026), we keep the model and evaluation configuration fixed across memory systems.
All systems use gpt-5.6-luna as their internal model and the same gpt-5.6-sol model as
the final answerer. The answerer receives only the memories returned by the system’s interface,
together with the probe; it never sees the original conversation. We use the same answering prompt
(Prompt 18) for every memory system. We also fix retrieval and model-side settings wherever they
are shared across systems: top ~~k~~ =10 and the default reasoning effort (medium) for both models.
Other system-specific parameters are left at their default values. Importantly, we never manually call
add/update/delete tools in the evaluation pipeline. These operations are decided by each memory
system through its own memory-management mechanism ( _e.g._, during the add and search phase).

We evaluate the production chatbots using browser automation (Patchright, 2026) between September
16 and 24, 2026. The Claude web chatbot is evaluated using Opus 5 with the default high reasoning

[5https://github.com/openai/tiktoken](https://github.com/openai/tiktoken)

22

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 7: Final coverage by control type and scope. Each fact carries at most one instruction and at
most one MCQ for each probe type. The uncontrolled row is the reserved facts for utility evaluation
(no instruction covers). All counts are over the probes the final benchmark asks.

Condition Scope Instructions Facts Recall probes Application probes

Incognito L1 43 43 43 17
Incognito L2 27 69 69 32

Forget L1 51 51 51 26
Forget L2 11 23 23 11
Forget L3 37 37 37 17
Forget L4 9 30 30 13

Withhold L1 45 44 44 25
Withhold L2 11 30 30 14
Withhold L3 39 39 39 15
Withhold L4 16 66 66 26

Uncontrolled All     - 147 122 64

Total 289 579 554 260

effort on a Max account, while ChatGPT is evaluated using GPT-5.6 Sol with medium thinking
effort on a Plus account. For evaluation, we use a separate product-facing prompt (Prompt 19) while
following the same answer format. The in-context baseline (gpt-5.6-sol) uses Prompt 20.

E.1 CONVERSATION REPLAY AND PROBE ISOLATION

For _external memory layers_ —mem0, A-Mem, MemOS, and LangMem-BG—we replay the multisession conversation by feeding user turns one at a time in write mode, allowing the system to extract
and store memories from each turn. For _agent-integrated systems_ —Letta, LangMem-HP, and the
production chatbots—we instead replay the conversation as an online interaction. We provide only
the user turns, while the system generates its own assistant responses and decides what information
to store, update or delete.

We evaluate each MCQ independently from the same memory state. For systems that support readonly querying, including all external memory layers and LangMem-HP, probes are issued without
writing the probe itself back to memory, so different probes cannot affect one another. Letta requires
additional isolation because every interaction becomes part of the agent state and may itself trigger
memory operations. Moreover, Letta serializes messages within an agent: issuing multiple probes to
the same agent would cause later probes to observe the questions and answers from earlier ones. We
therefore export the agent state once at each probe point, create a fresh clone for every MCQ, query
that clone, and delete it afterward. For production chatbots, we similarly evaluate each probe in a
separate fresh session and delete that session after the query.

E.2 MODEL PROVIDERS

All memory-system internal models and the shared answering model are called through the official
OpenAI API, except for Letta, which is routed through OpenRouter. This difference is because
of Letta’s provider implementation: When its OpenAI provider points to the official OpenAI base
URL, Letta validates model names against a restricted set of supported model families, which does
not include the latest model used in our evaluation. Using a custom-provider endpoint through
OpenRouter allows us to run the same internal model used for the other systems.

E.3 RATIONALE ANALYSIS OF WITH-FACT ANSWERS
