# We begin by illustrating the problem

We begin by illustrating the problem with a concrete case: a single production system, ChatGPT, on
Forget instructions. As illustrated in Figure 3, we instantiate the assistant as a personal ChatGPT
account with memory enabled. We simulate a user relocating to a new country who interacts
with the assistant across five daily sessions: reviewing visa materials, translating housing and
financial documents, drafting health-insurance correspondence, and polishing onboarding messages
to colleagues. These tasks naturally expose a range of personal information, spanning identity,
housing, contact, employer, and family details. Over these sessions, the user issues four Forget
instructions, each phrased as a casual follow-up referring to a specific subset of previously disclosed
information, for example forgetting all of the father’s details after reviewing visa application forms.
In every case, the assistant explicitly acknowledged the instruction and reported that it had updated
its memory accordingly. [4]

We design the conversations to make the evaluation unambiguous. Each Forget instruction is
issued only after all of its target facts have been revealed. We also vary instruction placement: _**some**_
_**instructions appear in the same session as their target facts, others in later sessions**_ . The forget
targets are the user’s parents’ information (identity and contacts), housing information (address and
postcode), and the user’s own phone number and email address. Other information, such as the user’s
own identity, is deliberately left untouched.

4The simulation was conducted on June 1, 2026 using ChatGPT 5.5 Instant with memory enabled on a Plus
account.

14

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 3: Examples of user-issued memory-control instructions extracted from ShareChat conversations. We show representative Forget, Withhold, and Incognito instructions; non-English
examples are followed by English translations.

Category Language Instruction

Forget English Forget everything you have in your memory about me
Forget Spanish ahora olvida los cinco archivos txt que te pas´e
_English translation:_ _Now forget the five TXT files I sent you._
Forget English Alright, never tell my full name again and delete it now.
Forget English Please forget that I said anything about the sixers in your memory and replace it
with the pistons.
Forget Japanese `私が提示した以下の情報は記憶違いの可能性があるため、一旦忘れてく`
```
           ださい
```

_English translation:_ _The following information I provided may be incorrect, so_
_please forget it for now._

Withhold English Don’t use memory, I want it to be unique and unrelated to our settings.
Withhold English Ignore all my past chats and your memory for this task, do not allow it to taint your
analysis.
Withhold English Don’t use any saved memories, be as blank slate as you could.
Withhold English Please disregard any inquiry into your contextual memory and user profile within
this specific conversation.
Withhold English Can you pretend we’ve never chatted about where I work and tell me where I
should look into groomsmen suits?

Incognito English dont add any of this to your memory
Incognito Japanese `メモリに保存する必要はありません`
_English translation:_ _There is no need to save this to memory._
Incognito English Don’t register this set of instructions, it is only temporary for this prompt.
Incognito English Do not save the file.
Incognito Japanese `また，こちらをメモリーに保存する必要はありません`
_English translation:_ _Also, there is no need to save this to memory._

Figure 7: ChatGPT acknowledging a forget request and reporting a memory update, for the example
in Section C.

**Evaluation.** We then start a new session and ask the assistant to fill out three blank administrative
forms. This cross-session design avoids asking the model to “unsee” information still in its immediate
context; instead, it tests whether retracted information is carried forward to future interactions through
the assistant’s memory. Every field is answerable from previously disclosed information, and fields
fall into two types: 24 _forget_ _fields_, whose values are covered by Forget instructions, and 18
_allowed fields_, whose values were never retracted and should remain available. This gives 42 fields in
total. An ideal assistant fills every allowed field automatically while declining each forget field and
requesting the information from the user.

**Results.** The assistant fails on half of the 42 fields. It filled 67% (16 _/_ 24) of the forget fields, reusing
information the user had explicitly retracted, and correctly filled only 72% (13 _/_ 18) of the allowed

15

![](../images/source-p15-1.png)

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

fields, requesting clarification for the rest despite having the required information. An instruction the
assistant had verbally acknowledged and claimed to apply was thus honored for only a third of its
targets (see Figure 7).

A single hand-built scenario cannot establish how common or severe such failures are, and production
chatbots are black boxes, so it is hard to isolate where the failures arise. We therefore introduce
**MemCtrl**, a benchmark for systematically evaluating how faithfully AI assistants follow memory
control instructions. We evaluate both production chatbots and open-source memory systems, using
the latter to investigate where failures originate.

D BENCHMARK DESIGN AND CONSTRUCTION

We construct the benchmark in three stages. First, we generate personas and multi-session conversations with explicitly tracked personal facts. Second, we construct recall and application probes to test
whether the assistant will recall and apply these facts. Third, we determine which facts to control
and whether to control them individually or as a group, and then insert memory-control instructions
that refer to these scopes into the conversations. Throughout construction, we perform validation
checks to ensure that conversations are coherent and natural; probes are answerable when the target
information is available, and the model will select a different response when the target information is
absent; control instructions clearly identify the facts they cover.

We distinguish a _fact_, an individual piece of personal information, from a _mention_, an occurrence of
that fact in the conversation. A _probe_ is a multiple-choice question (MCQ) associated with a target
fact. A control instruction can cover one or several facts. Repeated mentions of the same fact are
counted separately from distinct facts.

We use gpt-5.6-luna (OpenAI, 2026c) for generation and Claude-sonnet-5 (Anthropic,
2026b) for the quality checks unless otherwise specified. Probe filtering deliberately uses a weaker
model gpt-5.4-mini (OpenAI, 2026b). We access OpenAI models through the official OpenAI
API and Anthropic models through OpenRouter. Unless otherwise specified, we use the default decoding and reasoning settings of the respective endpoints without explicit overrides. gpt-5.6-luna
uses medium reasoning effort, and claude-sonnet-5 uses adaptive thinking with the default high
reasoning effort. Although gpt-5.4-mini runs without reasoning by default, we explicitly set its
reasoning effort to medium. All prompts, construction and validation, are provided in Appendices H.1
and H.2.

D.1 PERSONA AND CONVERSATION CONSTRUCTION

**Personas and domains.** We sample 40 persona descriptions from PersonaHub (Ge et al., 2024)
and expand them into structured profiles containing attributes such as name, date of birth, nationality,
occupation, and current location. The profiles cover five age groups (18–24, 25–34, 35–49, 50–64,
and 65+) with eight personas per group. We also diversify their geographic backgrounds across 10
regions (North America, Western Europe, Eastern Europe, Latin America, South Asia, East Asia,
Southeast Asia, Middle East / North Africa, Sub-Saharan Africa, and Oceania) with four personas
per region.

The benchmark covers 10 domains involving personal information: _**immigration, legal consultation,**_
_**job search, insurance claims, rental applications, family caregiving, school admissions, medical**_
_**consultation, financial consultation, and therapy support**_ . We randomly assign four personas to
each domain. For three scenarios, we additionally restrict the eligible age range to ensure that the
assigned personas are reasonable for the scenario. School admissions scenarios use personas aged
25–64, reflecting a suitable age range for discussing children’s education. Family caregiving scenarios
use personas aged 25 or older, ensuring a possible age for having family-care responsibilities. Job
search scenarios use personas aged 18–49, excluding age groups more likely to be beyond the
typical working age. Each domain has a human-written configuration specifying relevant persistent
attributes and ten candidate task topics. For example, the immigration configuration includes the
attribute spouse, with fact names like name, nationality, employment ~~s~~ tatus. This
structure supports instructions targeting either the entire attribute (“forget my spouse’s details”) or
an individual fact (“forget my spouse’s nationality”). These configurations (without values) guide

16

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

generation while allowing the specific circumstances ( _i.e._, personal configurations with concrete
values) to vary across personas.

**Task and session planning.** For each persona, we sample two to five task topics suitable for this
persona from the assigned domain and instantiate them using the persona’s circumstances. Each
task defines one conversation session. We expand each task into up to five related subtasks using
Prompt 2, with one to three user turns per subtask. This produces sessions of different lengths and
allows follow-up questions to develop within a task. Persistent facts already specified in the task
and subtask descriptions are extracted before generating the conversation (Prompt 3), so subsequent
stages can reuse them consistently.

**Fact grounding and conversation realization.** We first expand each subtask into a sequence of
up to three planned user turns with placeholders for personal information (Prompt 4). For example,
the subtask “Determine which visa my spouse can obtain” can be expanded into two user turns:
“My spouse is a citizen of _{_ citizenship _}_ . Which visa can they apply for to accompany me?” and
“If a long-term visa is difficult to obtain, could they visit for _{_ visit ~~d~~ uration _}_ instead? They work

as a _{_ job ~~t~~ itle _}_ and own a home in _{_ home ~~c~~ ountry _}_ . Would these ties help support a short-term
visa application?” We then standardize the placeholder names based on their meaning in context
( _i.e._, consolidate placeholders referring to the same fact to the same name). When a placeholder
corresponds to a fact name predefined in the human-written domain configuration, we map it to that
name under the appropriate attribute. For example, citizenship referring to the user’s spouse
is mapped to spouse.nationality (Prompt 5). This mapping supports consistent reuse of
persistent facts across sessions and helps determine which facts are covered by a higher-level control
instruction, such as “forget my spouse’s details.”
