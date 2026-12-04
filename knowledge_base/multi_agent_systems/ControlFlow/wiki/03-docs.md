[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` component is the Mintlify documentation site that teaches ControlFlow's Tasks/Agents/Flows concepts, usage patterns, configuration guides, worked examples, and glossary (03-docs.md:5093-5259, 03-docs.md:7518-7546).
## Key points
- The component comprises 67 source files under `docs/` (03-docs.md:5).
- Core concepts are taught as three pages: Tasks, Agents, and Flows, with an overview framing them as structured objectives, configurable AI workers, and shared orchestration context (03-docs.md:984-1002).
- Usage patterns cover running tasks, task results, tools, streaming/handlers, interactivity, dependencies, memory, instructions, planning, and history (03-docs.md:5129-5160).
- Configuration guides cover settings via `CONTROLFLOW_<name>` env vars or `controlflow.settings`, LLM selection per agent, default agent precedence, and default memory provider setup (03-docs.md:4366-4400, 03-docs.md:4044-4065, 03-docs.md:4264-4268, 03-docs.md:4299-4348).
- The site navigation in `docs/mint.json` defines groups for Get Started, Core Concepts, Using ControlFlow, Configuration, ControlFlow Features, Core LLM Operations, Agentic Flows, Overview, and three glossaries (03-docs.md:5129-5241).
- Worked examples demonstrate classification, summarization, NER, multi-LLM routing, private flows, memory, early termination, tools, and multi-agent debates (03-docs.md:5172-5205).
- The glossary separates general LLM terms (LLM, prompt-engineering, agents, agentic-workflows, flow-engineering, fine-tuning), ControlFlow terms (cf-task, cf-agent, cf-flow, tools, dependencies), and orchestration terms (task-orchestration, flow-orchestration, workflow) (03-docs.md:5212-5240).
- Setup is `pip install controlflow` with OpenAI GPT-4o as default requiring `OPENAI_API_KEY`, and other providers via LangChain packages (03-docs.md:4474-4503).
---
## Site configuration (`mint.json`, scripts, styles)
`docs/mint.json` configures the Mintlify site name, logos, colors, anchors, and navigation (03-docs.md:5093-5128).

Verbatim header (03-docs.md:5096-5128):
```json
{
    "$schema": "https://mintlify.com/schema.json",
    "name": "ControlFlow",
    "favicon": "/assets/brand/controlflow_logo.svg",
    "search": {
        "prompt": "Ask Marvin..."
    }
}
```

| Group | Pages |
|---|---|
| Get Started | `welcome`, `installation`, `quickstart` (03-docs.md:5129-5137) |
| Core Concepts | `concepts/concepts`, `concepts/tasks`, `concepts/agents`, `concepts/flows` (03-docs.md:5138-5146) |
| Using ControlFlow | `patterns/running-tasks`, `patterns/task-results`, `patterns/tools`, `patterns/streaming`, `patterns/interactivity`, `patterns/dependencies`, `patterns/memory`, `patterns/instructions`, `patterns/planning`, `patterns/history` (03-docs.md:5147-5161) |
| Configuration | `guides/settings`, `guides/configure-llms`, `guides/default-agent`, `guides/default-memory` (03-docs.md:5162-5170) |
| ControlFlow Features | `examples/features/dependent-tasks`, `examples/features/tools`, `examples/features/multi-llm`, `examples/features/private-flows`, `examples/features/memory`, `examples/features/early-termination` (03-docs.md:5172-5181) |
| Core LLM Operations | `examples/sentiment-classifier`, `examples/headline-categorization`, `examples/named-entity-recognition`, `examples/summarization`, `examples/standardize-addresses`, `examples/generate-people`, `examples/translation`, `examples/anonymization`, `examples/code-explanation` (03-docs.md:5182-5195) |
| Agentic Flows | `examples/language-tutor`, `examples/rock-paper-scissors`, `examples/seinfeld-conversation`, `examples/call-routing`, `examples/agent-engineer` (03-docs.md:5196-5205) |

Site assets are `docs/assets/code.css` (Prism token colors, e.g. `.token.keyword { color: #ff7b72; }`, 275 lines) (03-docs.md:6-101), `docs/style.css` (`.version-badge` pink/purple styling, 18 lines) (03-docs.md:7496-7516), `docs/script.js` (`loadScript(src, onload)` plus Amplitude page-view tracking, 125 lines) (03-docs.md:7353-7480), and `docs/snippets/version-badge.mdx` exporting `VersionBadge = ({ version }) => ... "New in version {version}"` (03-docs.md:7482-7494).

## Concepts
`docs/concepts/concepts.mdx` (78 lines) states: "ControlFlow is a framework for building AI workflows... through three core concepts: Tasks, Agents, and Flows" and the typical sequence "1. You define a Flow... 2. Within the Flow, you create Tasks... 3. You assign Agents... 4. The Flow orchestrates..." (03-docs.md:984-1063).

`docs/concepts/tasks.mdx` (443 lines) states tasks are "discrete, well-defined objectives" and "checkpoints" bridging traditional software and AI, created via `Task` class, `@task` decorator, or `cf.run`, with properties `objective` (only required), `result_type` (default `str`), `result_validator`, `instructions`, `agents`, `completion_agents`, `completion_tools` (`"SUCCEED"`/`"FAIL"`), `name`, `context`, `tools` (03-docs.md:1254-1631). Verbatim creation forms (03-docs.md:1297-1355):
```python
task = cf.Task(
    objective="Write a poem about the provided topic",
    instructions="Write four lines that rhyme",
    context={"topic": "AI"}
)
result = task.run()
```
```python
@cf.task
def write_poem(topic: str) -> str:
    """Write four lines that rhyme"""
    return f"The topic is {topic}"
```
`@task` inference table (03-docs.md:1346-1355): `name` from function name; `objective` from docstring and return value; `result_type` from return annotation; `context` from arguments plus return value as "Additional context".

`docs/concepts/agents.mdx` (255 lines) states agents are "configurable AI entities" / "portable LLM configuration" created with `cf.Agent("Marvin")`, with full example using `name`, `description`, `instructions`, `tools=[cf.tools.web.get_url, cf.tools.code.python]`, `model="openai/gpt-4o"`, `interactive=True` (03-docs.md:725-775). Agent assignment rules: tasks with no agents inherit parent agents, then flow default, then `controlflow.defaults.agent` (visible via `get_agents()`); one agent via `agents=[poet]` or `poet.run(...)`; multiple agents via list; `completion_agents` restricts who gets success/fail tools (03-docs.md:836-981). Verbatim (03-docs.md:966-981):
```python
task = cf.Task(
    ...,
    agents=[a1, a2, a3],
    completion_agents=[a1, a2],
)
```

`docs/concepts/flows.mdx` (185 lines) states flows are "high-level containers" / "a specific 'thread'" and that ControlFlow auto-creates a flow per task invocation, with explicit flows needed when tasks relate; `@flow` decorator is preferred for portability (also becomes a Prefect flow) while `Flow` context manager suits ad-hoc threads (03-docs.md:1066-1161). `@flow` inference table (03-docs.md:1184-1199): `name` from function name; `description` from docstring; `context` from arguments listed in `context_kwargs`; plus `flow_kwargs` overrides and `context_kwargs=["x"]` example. Flow config keys: `thread_id` (random or supplied to reload history), `name`, `description`, `tools` (available to all agents/tasks), `default_agent` (called `Agent` in the doc), `context`, parent flow (child sees parent history/tools, not vice versa) (03-docs.md:1225-1251).

## Patterns
`docs/patterns/running-tasks.mdx` (510 lines) states `cf.run(...)` takes the same arguments as `Task` and runs to completion, `run_tasks([...])` shares one flow context, `task.run()` runs a single task, `stream=True` / `stream=cf.Stream.CONTENT` yields `(event, snapshot, delta)`, and multi-agent turns distinguish LLM calls from agent turns with turn strategies (03-docs.md:5953-6167). Turn-strategy table (03-docs.md:6169-6176):

| `TurnStrategy` | Ideal when... |
|---|---|
| `Popcorn` (default; agent picks next agent) | general-purpose, all agents capable |
| `Moderated(moderator=moderator)` | dedicated orchestrator for weaker agents |
| `RoundRobin()` | fixed sequence, e.g. `cf.run(..., turn_strategy=cf.orchestration.turn_strategies.RoundRobin())` |
| `MostBusy` | prioritize agent with most active tasks |
| `Random` | evenly distribute load |
| `SingleAgent` | manual sequencing |

`docs/patterns/task-results.mdx` (380 lines) states `result_type` translates unstructured agent output to structured values, with `str` default, `int`/`float`, `bool`, typed collections like `list[str]`, `Annotated[str, "a 5 digit zip code"]` (not validated, shown to agent as instructions), constrained choice via list/tuple/`Literal`/enum (optimized by index picking; multi-label requires `list[Literal[...]]`, not `list[["A","B"]]`), Pydantic models, and `result_type=None` for side-effect-only tasks (03-docs.md:6489-6781). Validation via Pydantic `@field_validator` or `result_validator` function called after coercion (03-docs.md:6784-6824).

`docs/patterns/tools.mdx` (255 lines) states any Python function (sync, async, or LangChain tool) can be a tool, best with clear docstring name/description, type hints, `Annotated` details, or Pydantic return models; customized with `@tool(description=...)`; attached to tasks (scoped to that task) or agents (all their tasks); debugged with `CONTROLFLOW_TOOLS_VERBOSE` / `cf.settings.tools_verbose` and `CONTROLFLOW_TOOLS_RAISE_ON_ERROR` / `cf.settings.tools_raise_on_error` (03-docs.md:6827-7070). Verbatim minimal tool (03-docs.md:6840-6856):
```python
def roll_die() -> int:
    """Roll a 6-sided diee."""
    return random.randint(1, 6)

rolls = cf.run("Roll a die four times", tools=[roll_die])
```

`docs/patterns/streaming.mdx` (253 lines) exposes streaming (`for event, snapshot, delta in cf.run(..., stream=True)`) versus `Handler`/`AsyncHandler` subclasses (`on_agent_message`, `on_agent_content`, `on_agent_tool_call`, `on_tool_result`, `on_orchestrator_start/end`, `on_agent_turn_start/end`, `on_orchestrator_error`, plus `on_event`), with `Stream` filters `ALL`, `CONTENT`, `TOOLS`, `COMPLETION_TOOLS`, `AGENT_TOOLS`, `TASK_EVENTS` combinable with `|` (03-docs.md:6232-6300, 03-docs.md:6461-6486).

`docs/patterns/memory.mdx` (283 lines) states memories are key-partitioned vector stores (`cf.Memory(key=..., instructions=...)`) assignable to agents or tasks (identical compiled behavior), shareable across agents, with provider strings `chroma-ephemeral`, `chroma-db` (default, `~/.controlflow/memory/chroma`), `chroma-cloud` (needs `CONTROLFLOW_CHROMA_CLOUD_API_KEY/TENANT/DATABASE`), `lancedb` (`~/.controlflow/memory/lancedb`), or a `ChromaMemory(client=..., collection_name=...)` instance; default provider guide at `/guides/default-memory` (03-docs.md:5617-5796). Verbatim (03-docs.md:5657-5665):
```python
memory = cf.Memory(
    key="weather",
    instructions="Stores information about the weather."
)
```

`docs/patterns/dependencies.mdx` (150 lines) offers `depends_on=[...]` upstream dependencies and parent/subtask hierarchies via `parent=parent_task` or `with cf.Task(...) as parent_task:`, with automatic execution of all `depends_on` and subtask dependencies when the final task/flow runs (03-docs.md:5262-5414). `docs/patterns/history.mdx` (110 lines) states each `Flow` owns a thread/history, resumable via `cf.Flow(thread_id="user_123_spanish_lesson")`, isolatable via nested `with cf.Flow():` or `cf.Flow(load_parent_events=False)`, with child flows inheriting parent history by default (03-docs.md:5417-5528). `docs/patterns/instructions.mdx` (31 lines) provides ad-hoc guidance via `with cf.instructions("Talk like a pirate"):` (nestable, applied at run time, not creation) (03-docs.md:5530-5564). `docs/patterns/interactivity.mdx` (47 lines) enables user chat via `interactive=True` on a task (all assigned agents) or agent (all its tasks), implemented as a user-messaging tool defaulting to terminal input (03-docs.md:5566-5615). `docs/patterns/planning.mdx` (43 lines) generates task sequences via `tasks = cf.plan(objective="Analyze customer feedback data", n_tasks=3)` then `cf.run_tasks(tasks)`, optionally passing `agents`, `tools`, and `instructions` to shape dependencies (03-docs.md:5906-5951).

## Guides and settings
`docs/guides/configure-llms.mdx` (161 lines) states agents share context even across models, default model is OpenAI GPT-4o, any LangChain chat+tool-calling LLM works (OpenAI/Azure/Anthropic bundled; others need their LangChain package), auto-loaded from `"{provider key}/{model name}"` such as `openai/gpt-4o-mini`, `anthropic/claude-3-haiku-20240307`, `groq/mixtral-8x7b-32768`, and default overridden via `cf.defaults.model` object or `CONTROLFLOW_LLM_MODEL` env / `cf.defaults.model = "openai/gpt-4o-mini"` string (03-docs.md:4044-4206). Provider table (03-docs.md:4087-4098):

| Provider | Provider key | Required dependencies |
|---|---|---|
| OpenAI | `openai` | (included) |
| Azure OpenAI | `azure-openai` | (included) |
| Anthropic | `anthropic` | (included) |
| Google | `google` | `langchain_google_genai` |
| Groq | `groq` | `langchain_groq` |
| Ollama | `ollama` | `langchain-ollama` |

`docs/guides/default-agent.mdx` (85 lines) sets global default via `cf.defaults.agent = agent` (default agent named Marvin, general instructions, no tools) and flow default via `@cf.flow(default_agent=...)`, with precedence `task.agents` > flow `default_agent` > `controlflow.defaults.agent` (03-docs.md:4209-4296). `docs/guides/default-memory.mdx` (63 lines) defaults provider to `"chroma-db"` (works after `pip install chromadb`), switched via `CONTROLFLOW_MEMORY_PROVIDER="chroma-ephemeral"` or `cf.settings.memory_provider`, or a custom `ChromaMemory(client=chromadb.PersistentClient(path="/custom/path"))` assigned to `cf.defaults.memory_provider` (03-docs.md:4299-4364). `docs/guides/settings.mdx` (93 lines) uses `CONTROLFLOW_<setting>` env vars (optionally via `~/.controlflow/.env` / `CONTROLFLOW_ENV_FILE`) or `cf.settings.llm_model` / `cf.settings.log_level` at runtime, documenting `home_path`, `log_level`/`log_prints`/`log_all_messages`/`enable_default_print_handler`, orchestrator caps (`orchestrator_max_agent_turns=100`, `orchestrator_max_llm_calls=1000`, `task_max_llm_calls=None`), LLM (`llm_model=openai/gpt-4o`, `llm_temperature=0.7`, `max_input_tokens=100000`), debug (`debug_messages`, `tools_raise_on_error`, `tools_verbose=True`), experimental TUI flags, and `prefect_log_level=WARNING` (03-docs.md:4366-4461).

## Blog, quickstart, welcome, examples, glossary, contributor guides
`docs/blog/agentic-loop.mdx` (191 lines) defines the agentic loop as Prompt/Invoke/Evaluate/Repeat `<Steps>`, hard to stop/understand from raw token streams, addressed by `tasks` as completable contracts (`task.is_incomplete()` / `task.run()` / `task.is_successful()`), `run()`/`run(steps=N)` on tasks and flows, `Orchestrator`-compiled prompts with ready-task tools, `result_type`-validated structured results, `instructions()` ad-hoc steering, `flows` with `depends_on`/`context`/`parent`, and per-task agent customization (03-docs.md:286-457). `docs/blog/tasks-and-agents.mdx` (383 lines) separates WHAT (tasks: objective, result type, instructions/constraints) from HOW (agents: instructions/personality, tools/APIs, model params), illustrated by `ResearchAnalyst` with `ChatOpenAI(temperature=0.2)` and patterns for task specificity, agent specialization (`creative_article = writing_task.copy().run(agent=creative_agent)`), adaptive `@cf.flow` branching, composable flows, `task.status`/`task.result` monitoring, and multi-agent peer review (03-docs.md:460-722).

`docs/quickstart.mdx` (263 lines) builds an email pipeline: `cf.run("Write a polite reply...", context=dict(email=emails[0]))`, then a `cf.Agent(name="Email Classifier", model="openai/gpt-4o-mini", ...)` with `result_type=['important','spam']`, then a `@cf.flow process_email(email_content)` branching on `category == "important"` to respond or skip (03-docs.md:7086-7351). `docs/welcome.mdx` (276 lines) defines "ControlFlow is a Python framework for building agentic AI workflows", entry point `cf.run("Write a short poem about artificial intelligence")`, plus `result_type=Poem` (Pydantic), `result_type=[...]` labels, `tools=[roll_dice]`, multi-agent `agents=[scientist, poet]`, `interactive=True`, and `@cf.flow create_story()` composition (03-docs.md:7518-7795). `docs/installation.mdx` (45 lines) gives `pip install controlflow`, `export OPENAI_API_KEY="your-api-key"`, Anthropic via `ANTHROPIC_API_KEY` + `CONTROLFLOW_LLM_MODEL="anthropic/claude-3-5-sonnet-20240620"`, and other providers via the LLM guide (03-docs.md:4463-4509).

Feature examples (each with Code/Key-points sections): `dependent-tasks` (parent `cf.Task("Analyze the given text", result_type=dict, context={"text": text})` with `key_terms` child and `summary` child `depends_on=[key_terms]`) (03-docs.md:2066-2175); `early-termination` (`cf.run_tasks(..., run_until=(AnyComplete(min_complete=2) | MaxLLMCalls(15))`) (03-docs.md:2177-2282); `memory` (`cf.Memory(key="user_preferences", ...)` + `cf.Agent(memories=[...])` across `remember_color`/`recall_color` flows) (03-docs.md:2284-2388); `multi-llm` (`Classifier` on `openai/gpt-4o-mini` + `Summarizer` on `openai/gpt-4o` with `Feedback`/`FeedbackSummary` models) (03-docs.md:2390-2514); `private-flows` (`with cf.Flow() as private_flow:` + `@cf.flow(args_as_context=False)`) (03-docs.md:2516-2587); `tools` (flow-level `update_user`, agent-level `list_files`, task-level `read_file`) (03-docs.md:2589-2731). LLM-operation examples all follow `cf.run(..., result_type=<Pydantic|list>, context={...})`: anonymization (`AnonymizationResult`), code-explanation (`CodeExplanation`), generate-people (`list[UserProfile]`), headline-categorization (label list), NER (`List[str]` vs `Dict[str, List[str]]`), sentiment (`result_type=float, result_validator=between(0, 1)`), addresses (`List[StandardAddress]`), summarization (`Summary`), translation (`TranslationResult`) (03-docs.md:2733-2923, 03-docs.md:2925-3833). Agentic-flow examples: `agent-engineer` (Engineer agent with `filesystem.ALL_TOOLS, code.python, code.shell` and design/dir/implement tasks), `call-routing` (`while main_task.is_incomplete()` alternating customer/trainee `cf.run` with `main_task.get_success_tool()`), `language-tutor` (`@cf.flow(default_agent=tutor)` + `interactive=True` loop), `pineapple-pizza` debate + moderator `result_type=[optimist, pessimist]`, `rock-paper-scissors` (separate `with cf.Flow():` threads for fairness), `seinfeld-conversation` (five agents, `completion_agents=[jerry]`) (03-docs.md:1634-1762, 03-docs.md:1844-1960, 03-docs.md:2925-3462).

Glossary entries: `agentic-workflows` (iterative LLM invocation; autonomy, contextual understanding, decision-making, external-system interaction; flow-engineering vs prompt-engineering) (03-docs.md:3835-3853); `agents` (iteration, tool use, planning/workflow) (03-docs.md:3855-3869); `cf-agent`/`cf-flow`/`cf-task` (ControlFlow-specific definitions with `instructions`/`tools`/`models`, shared thread/history, objective/`result_type`/context/dependencies) (03-docs.md:3871-3914); `dependencies` (sequential, context, subtask) (03-docs.md:3916-3928); `flow-engineering` vs `prompt-engineering` (workflow structure vs single prompt) (03-docs.md:3944-4004); `llm`/`fine-tuning`/`tools`/`workflow`/`task-orchestration`/`flow-orchestration`/`glossary` welcome definitions (03-docs.md:3930-4042).

Contributor guides: `llm-guides/examples-guide.md` (122 lines) mandates frontmatter (`title`/`description`/`icon`), intro, `## Code`, `<CodeGroup>` usage, `## Key concepts`, `import controlflow as cf` copy-paste blocks, no extra agents/flows unless demonstrating them (03-docs.md:4511-4636); `llm-guides/llm-guide.md` (427 lines) summarizes Tasks/Agents/Flows/Tools plus structured results, multi-agent collaboration, dependencies, context sharing, flexible control, interactivity, nested/private flows, dynamic task generation, retries, LLM tuning, and parallel `run_async`/`asyncio.gather` (03-docs.md:4638-5041); `llm-guides/style-guide.md` (44 lines) requires "ControlFlow" naming, professional tone, `import controlflow as cf`, complete copy-paste examples, no closing best-practices lists, Mintlify frontmatter titles with sentence-case H2+ (03-docs.md:5044-5091).

Truncated in chunk: `docs/blog/agentic-loop.mdx` (03-docs.md:455-458 notes 1427 more characters), `docs/blog/tasks-and-agents.mdx` (03-docs.md:719-723 notes 4977 more characters), `docs/concepts/tasks.mdx` (03-docs.md:1630-1632 notes 2995 more characters), `docs/patterns/running-tasks.mdx` (03-docs.md:6228-6230 notes 12197 more characters), `docs/patterns/task-results.mdx` (03-docs.md:6823-6825 notes 1785 more characters), `docs/patterns/memory.mdx` (03-docs.md:5902-5904 notes 17 more characters), `docs/llm-guides/llm-guide.md` (03-docs.md:5040-5042 notes 2067 more characters); contents beyond those cut points are not claimed here.

**Covers:** `docs/` site in `chunks/03-docs.md` — `assets/code.css`, `blog/agentic-loop.mdx`, `blog/tasks-and-agents.mdx`, `concepts/agents.mdx`, `concepts/concepts.mdx`, `concepts/flows.mdx`, `concepts/tasks.mdx`, `examples/agent-engineer.mdx`, `examples/anonymization.mdx`, `examples/call-routing.mdx`, `examples/code-explanation.mdx`, `examples/features/dependent-tasks.mdx`, `examples/features/early-termination.mdx`, `examples/features/memory.mdx`, `examples/features/multi-llm.mdx`, `examples/features/private-flows.mdx`, `examples/features/tools.mdx`, `examples/generate-people.mdx`, `examples/headline-categorization.mdx`, `examples/language-tutor.mdx`, `examples/named-entity-recognition.mdx`, `examples/pineapple-pizza.mdx`, `examples/rock-paper-scissors.mdx`, `examples/seinfeld-conversation.mdx`, `examples/sentiment-classifier.mdx`, `examples/standardize-addresses.mdx`, `examples/summarization.mdx`, `examples/translation.mdx`, `glossary/` (15 entries), `guides/configure-llms.mdx`, `guides/default-agent.mdx`, `guides/default-memory.mdx`, `guides/settings.mdx`, `installation.mdx`, `llm-guides/examples-guide.md`, `llm-guides/llm-guide.md`, `llm-guides/style-guide.md`, `mint.json`, `patterns/dependencies.mdx`, `patterns/history.mdx`, `patterns/instructions.mdx`, `patterns/interactivity.mdx`, `patterns/memory.mdx`, `patterns/planning.mdx`, `patterns/running-tasks.mdx`, `patterns/streaming.mdx`, `patterns/task-results.mdx`, `patterns/tools.mdx`, `quickstart.mdx`, `script.js`, `snippets/version-badge.mdx`, `style.css`, `welcome.mdx`
