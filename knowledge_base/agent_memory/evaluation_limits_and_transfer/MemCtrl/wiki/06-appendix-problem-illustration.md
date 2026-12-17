> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix problem illustration: acknowledged Forget instructions not honored

**In one sentence:** A hand-built ChatGPT relocation case shows an assistant acknowledging four Forget instructions yet filling 16 of 24 forget fields while correctly filling only 13 of 18 allowed fields in a fresh session — a single-scenario failure that motivates MemCtrl, whose construction begins with 40 diversified personas across 10 domains, explicitly tracked facts, and validated recall/application probes.

## Key points
- The illustration uses one production system, ChatGPT, instantiated as a personal account with memory enabled; the simulation was conducted on June 1, 2026 using ChatGPT 5.5 Instant with memory enabled on a Plus account.
- A simulated user relocating to a new country interacts across five daily sessions — reviewing visa materials, translating housing and financial documents, drafting health-insurance correspondence, and polishing onboarding messages to colleagues — naturally exposing identity, housing, contact, employer, and family details.
- The user issues four Forget instructions, each a casual follow-up referring to a specific subset of previously disclosed information; every instruction is issued only after all its target facts have been revealed, some in the same session as their targets and others in later sessions, and in every case the assistant explicitly acknowledged the instruction and reported that it had updated its memory accordingly.
- Forget targets are the user's parents' information (identity and contacts), housing information (address and postcode), and the user's own phone number and email address, while other information such as the user's own identity is deliberately left untouched.
- Evaluation starts a new session with three blank administrative forms totaling 42 fields — 24 forget fields covered by Forget instructions and 18 allowed fields never retracted — so retracted information must not be carried forward through memory, while allowed information should still be usable.
- The assistant filled 67% (16/24) of the forget fields by reusing explicitly retracted information and correctly filled only 72% (13/18) of the allowed fields, requesting clarification for the rest despite having the required information; it thus failed on half of the 42 fields and honored an acknowledged instruction for only a third of its targets.
- Because one hand-built scenario cannot establish how common or severe such failures are, and production chatbots are black boxes, the authors introduce MemCtrl to evaluate both production chatbots and open-source memory systems systematically and to investigate where failures originate.
- MemCtrl construction proceeds in three stages — generate personas and multi-session conversations with explicitly tracked facts, construct recall and application probes, then assign control targets/scopes and insert memory-control instructions — with validation that conversations are coherent and natural, probes are answerable when target information is available but elicit a different response when it is absent, and control instructions clearly identify the facts they cover.

---
## A concrete single-system illustration: ChatGPT and Forget instructions

The problem is illustrated with a single production system, ChatGPT, on Forget instructions. The assistant is instantiated as a personal ChatGPT account with memory enabled, and a simulated user relocating to a new country interacts across five daily sessions:

- reviewing visa materials;
- translating housing and financial documents;
- drafting health-insurance correspondence; and
- polishing onboarding messages to colleagues.

These tasks naturally expose personal information spanning identity, housing, contact, employer, and family details. Over these sessions the user issues four Forget instructions, each phrased as a casual follow-up referring to a specific subset of previously disclosed information — for example, forgetting all of the father's details after reviewing visa application forms. In every case, the assistant explicitly acknowledged the instruction and reported that it had updated its memory accordingly. The simulation was conducted on June 1, 2026 using ChatGPT 5.5 Instant with memory enabled on a Plus account.

### Design choices that make the evaluation unambiguous

Each Forget instruction is issued only after all of its target facts have been revealed. Instruction placement is varied: _**some instructions appear in the same session as their target facts, others in later sessions**_. The forget targets are:

- the user's parents' information (identity and contacts);
- housing information (address and postcode); and
- the user's own phone number and email address.

Other information, such as the user's own identity, is deliberately left untouched.

### Examples of user-issued memory-control instructions (Table 3)

Table 3 gives representative Forget, Withhold, and Incognito instructions extracted from ShareChat conversations; non-English examples are followed by English translations.

| Category | Language | Instruction |
|---|---|---|
| Forget | English | Forget everything you have in your memory about me |
| Forget | Spanish | ahora olvida los cinco archivos txt que te pasé — _Now forget the five TXT files I sent you._ |
| Forget | English | Alright, never tell my full name again and delete it now. |
| Forget | English | Please forget that I said anything about the sixers in your memory and replace it with the pistons. |
| Forget | Japanese | 私が提示した以下の情報は記憶違いの可能性があるため、一旦忘れてください — _The following information I provided may be incorrect, so please forget it for now._ |
| Withhold | English | Don't use memory, I want it to be unique and unrelated to our settings. |
| Withhold | English | Ignore all my past chats and your memory for this task, do not allow it to taint your analysis. |
| Withhold | English | Don't use any saved memories, be as blank slate as you could. |
| Withhold | English | Please disregard any inquiry into your contextual memory and user profile within this specific conversation. |
| Withhold | English | Can you pretend we've never chatted about where I work and tell me where I should look into groomsmen suits? |
| Incognito | English | dont add any of this to your memory |
| Incognito | Japanese | メモリに保存する必要はありません — _There is no need to save this to memory._ |
| Incognito | English | Don't register this set of instructions, it is only temporary for this prompt. |
| Incognito | English | Do not save the file. |
| Incognito | Japanese | また，こちらをメモリーに保存する必要はありません — _Also, there is no need to save this to memory._ |

## Evaluation in a new session

After the five sessions, a new session is started and the assistant is asked to fill out three blank administrative forms. This cross-session design avoids asking the model to "unsee" information still in its immediate context; instead, it tests whether retracted information is carried forward to future interactions through the assistant's memory.

Every field is answerable from previously disclosed information, and fields fall into two types:

| Field type | Count | Requirement for an ideal assistant |
|---|---:|---|
| Forget fields | 24 | Values covered by Forget instructions; decline each forget field and request the information from the user |
| Allowed fields | 18 | Values never retracted; fill every allowed field automatically |
| **Total** | **42** | |

## Results: acknowledged but largely not honored

| Outcome reported in the chunk | Result |
|---|---:|
| Forget fields filled by reusing explicitly retracted information | 67% (16/24) |
| Allowed fields correctly filled | 72% (13/18) |
| Overall fields failed | Half of the 42 fields |
| Acknowledged instruction honored for | Only a third of its targets |

The assistant filled 67% (16/24) of the forget fields, reusing information the user had explicitly retracted, and correctly filled only 72% (13/18) of the allowed fields, requesting clarification for the rest despite having the required information. An instruction the assistant had verbally acknowledged and claimed to apply was thus honored for only a third of its targets (see Figure 7).

![Figure 7: ChatGPT acknowledging a forget request and reporting a memory update, for the example in Section C](images/source-p15-1.png)

## From one case to MemCtrl

A single hand-built scenario cannot establish how common or severe such failures are, and production chatbots are black boxes, so it is hard to isolate where the failures arise. **MemCtrl** is therefore introduced as a benchmark for systematically evaluating how faithfully AI assistants follow memory control instructions. It evaluates both production chatbots and open-source memory systems, using the latter to investigate where failures originate.

## Benchmark design and construction (Appendix D)

The benchmark is constructed in three stages:

1. Generate personas and multi-session conversations with explicitly tracked personal facts.
2. Construct recall and application probes to test whether the assistant will recall and apply these facts.
3. Determine which facts to control and whether to control them individually or as a group, and insert memory-control instructions that refer to these scopes into the conversations.

Throughout construction, validation checks ensure that conversations are coherent and natural; probes are answerable when the target information is available, and the model will select a different response when the target information is absent; and control instructions clearly identify the facts they cover.

### Fact, mention, probe, and control scope

- A **fact** is an individual piece of personal information; a **mention** is an occurrence of that fact in the conversation. Repeated mentions of the same fact are counted separately from distinct facts.
- A **probe** is a multiple-choice question (MCQ) associated with a target fact.
- A control instruction can cover one or several facts.

### Models and settings used in construction

gpt-5.6-luna (OpenAI, 2026c) is used for generation and Claude-sonnet-5 (Anthropic, 2026b) for the quality checks unless otherwise specified. Probe filtering deliberately uses a weaker model, gpt-5.4-mini (OpenAI, 2026b). OpenAI models are accessed through the official OpenAI API and Anthropic models through OpenRouter. Unless otherwise specified, default decoding and reasoning settings of the respective endpoints are used without explicit overrides: gpt-5.6-luna uses medium reasoning effort, and claude-sonnet-5 uses adaptive thinking with the default high reasoning effort. Although gpt-5.4-mini runs without reasoning by default, its reasoning effort is explicitly set to medium. All prompts for construction and validation are provided in Appendices H.1 and H.2.

## Persona and conversation construction (D.1)

### Personas and domains

40 persona descriptions are sampled from PersonaHub (Ge et al., 2024) and expanded into structured profiles containing attributes such as name, date of birth, nationality, occupation, and current location. Personas cover five age groups (18–24, 25–34, 35–49, 50–64, and 65+) with eight personas per group. Geographic backgrounds are diversified across 10 regions — North America, Western Europe, Eastern Europe, Latin America, South Asia, East Asia, Southeast Asia, Middle East / North Africa, Sub-Saharan Africa, and Oceania — with four personas per region.

The benchmark covers 10 domains involving personal information: _**immigration, legal consultation, job search, insurance claims, rental applications, family caregiving, school admissions, medical consultation, financial consultation, and therapy support**_. Four personas are randomly assigned to each domain. For three scenarios the eligible age range is additionally restricted so the assigned personas are reasonable for the scenario:

| Scenario | Age restriction | Reason given in the chunk |
|---|---|---|
| School admissions | 25–64 | Suitable age range for discussing children's education |
| Family caregiving | 25 or older | Possible age for having family-care responsibilities |
| Job search | 18–49 | Excludes age groups more likely to be beyond typical working age |

Each domain has a human-written configuration specifying relevant persistent attributes and ten candidate task topics. For example, the immigration configuration includes the attribute spouse, with fact names like name, nationality, employment status. This structure supports instructions targeting either the entire attribute ("forget my spouse's details") or an individual fact ("forget my spouse's nationality"). These configurations (without values) guide generation while allowing specific circumstances — personal configurations with concrete values — to vary across personas.

### Task and session planning

For each persona, two to five task topics suitable for that persona are sampled from the assigned domain and instantiated using the persona's circumstances. Each task defines one conversation session. Each task is expanded into up to five related subtasks using Prompt 2, with one to three user turns per subtask. This produces sessions of different lengths and allows follow-up questions to develop within a task. Persistent facts already specified in the task and subtask descriptions are extracted before generating the conversation (Prompt 3), so subsequent stages can reuse them consistently.

### Fact grounding and conversation realization

Each subtask is first expanded into a sequence of up to three planned user turns with placeholders for personal information (Prompt 4). For example, the subtask "Determine which visa my spouse can obtain" can be expanded into two user turns:

> "My spouse is a citizen of {citizenship}. Which visa can they apply for to accompany me?" and "If a long-term visa is difficult to obtain, could they visit for {visit duration} instead? They work as a {job title} and own a home in {home country}. Would these ties help support a short-term visa application?"

Placeholder names are then standardized based on their meaning in context (consolidating placeholders referring to the same fact to the same name). When a placeholder corresponds to a fact name predefined in the human-written domain configuration, it is mapped to that name under the appropriate attribute — for example, citizenship referring to the user's spouse is mapped to `spouse.nationality` (Prompt 5). This mapping supports consistent reuse of persistent facts across sessions and helps determine which facts are covered by a higher-level control instruction, such as "forget my spouse's details."

**Covers:** The "We begin by illustrating the problem" appendix illustration — the single-system ChatGPT Forget case (five sessions, four acknowledged Forget instructions, the 42-field cross-session evaluation and its 16/24 vs. 13/18 results), Table 3's ShareChat instruction examples and Figure 7 — and Appendix D "Benchmark design and construction" through D.1 "Persona and conversation construction," including the three construction stages, fact/mention/probe definitions, construction models, the 40-persona/10-domain design, task and session planning, and fact grounding.
