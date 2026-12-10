[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` directory is a collection of 28 runnable scripts demonstrating canonical `cf.run`, `Agent`, `Task`, `Memory`, and `Flow` usage patterns.
## Key points
- Simple helpers wrap one `cf.run(...)` call with a Pydantic `result_type` and a `context` dict to do structured tasks like anonymization, code explanation, translation, and summarization (examples/anonymization.py:22-27, examples/translation.py:1504-1509, examples/summarization.py:1459-1464).
- Classification/extraction examples constrain `result_type` to a literal list, `float` with a validator, or `Dict[str, List[str]]`, e.g. headline categories, sentiment `between(0, 1)`, and categorized NER keys (examples/headline_categorization.py:316-322, examples/sentiment_classifier.py:899-906, examples/named_entity_recognition.py:481-496).
- Interactive multi-turn flows pass `interactive=True` and loop on `cf.run(..., result_type=bool)` to ask the user whether to continue, used by the language tutor and rock-paper-scissors games (examples/language_tutor.py:369-397, examples/rock_paper_scissors.py:773-792).
- Multi-agent dialogue examples assign per-agent `instructions` and `agents=[...]`, including an optimist/pessimist debate judged by a moderator and a five-agent Seinfeld discussion with `completion_agents=[jerry]` (examples/pineapple_pizza.py:579-594, examples/seinfeld.py:867-877).
- Memory examples attach `cf.Memory(key="user_preferences", ...)` (or Postgres-backed providers) to `cf.Agent(memories=[...])` and split remember/recall into two `@cf.flow` functions (examples/memory.py:423-447, examples/pg-memory.py:518-551, examples/asyncpg-memory.py:50-84).
- Orchestration-control examples show `run_until=AnyComplete(min_complete=2) | MaxLLMCalls(15)` with `cf.run_tasks`, private `with cf.Flow():` / `cf.Flow(args_as_context=False)` isolation, and the customer/trainee routing loop using `main_task.get_success_tool()` (examples/early_termination.py:244-253, examples/private_flows.py:607-628, examples/call_routing.py:140-169).
- A reasoning-loop example iterates single `ReasoningStep` objects (`explanation`, `reasoning`, `found_validated_solution`) with `model_kwargs=dict(tool_choice="required")` plus a boolean self-check before returning the final answer (examples/reasoning.py:655-724).
- The `slackbot/` sub-app wires FastAPI + Prefect + ControlFlow together with a Bouncer → Explorer → Auditor → liaison (`Marvin`) agent pipeline, `Memory(key=slack_user_id)`, and `marvin.cast` moderation emitting `slackbot.event.moderated` (examples/slackbot/agents.py:1042-1103, examples/slackbot/main.py:1186-1222, examples/slackbot/moderation.py:1280-1303).
---
## Single-call structured-output helpers
The smallest examples define one Pydantic model and one function that calls `cf.run` with `result_type=<model>` and `context={...}`:

```python
class AnonymizationResult(BaseModel):
    original: str
    anonymized: str
    replacements: dict[str, str] = Field(
        description=r"The replacements made during anonymization, {original} -> {placeholder}"
    )


def anonymize_text(text: str) -> AnonymizationResult:
    return cf.run(
        "Anonymize the given text by replacing personal information with generic placeholders",
        result_type=AnonymizationResult,
        context={"text": text},
    )
```
(examples/anonymization.py:14-27)

Same shape recurs across helpers:

| Example file | `result_type` | `context` keys | Objective string |
|---|---|---|---|
| `examples/code_explanation.py:198-203` | `CodeExplanation` (`code`, `explanation`, `language`) | `code`, `language` | `"Explain the following code snippet"` |
| `examples/translation.py:1504-1509` | `TranslationResult` (`translated`, `target_language`) | `text`, `target_language` | `f"Translate the given text to {target_language}"` |
| `examples/summarization.py:1459-1464` | `Summary` (`summary`, `key_points`) | `text` | `f"Summarize the given text in no more than {max_words} words and list key points"` |
| `examples/generate_people.py:292-297` | `list[UserProfile]` (`name`, `age`, `occupation`, `hobby`) | `count` | `f"Generate {count} user profiles"` |
| `examples/standardize_addresses.py:1419-1424` | `List[StandardAddress]` (`city`, `state`, `country = "USA"`) | `place_names` | `"Standardize the given place names into consistent postal addresses"` |

## Classification and extraction
Headline classification pins the model and the label set explicitly:

```python
classifier = cf.Agent(model="openai/gpt-4o-mini")


def classify_news(headline: str) -> str:
    return cf.run(
        "Classify the news headline into the most appropriate category",
        agents=[classifier],
        result_type=["Politics", "Technology", "Sports", "Entertainment", "Science"],
        context={"headline": headline},
    )
```
(examples/headline_categorization.py:313-322)

Sentiment classification returns a validated float:

```python
def sentiment(text: str) -> float:
    return cf.run(
        "Classify the sentiment of the text as a value between 0 and 1",
        agents=[optimist],
        result_type=float,
        result_validator=between(0, 1),
        context={"text": text},
    )
```
(examples/sentiment_classifier.py:899-906)

Named-entity extraction shows both plain (`result_type=List[str]`) and categorized (`result_type=Dict[str, List[str]]`) variants, the latter with an `instructions` block listing the expected keys `persons`, `organizations`, `locations`, `dates`, `events` (examples/named_entity_recognition.py:472-496).

## Interactive flows and multi-agent dialogue
The language tutor builds a `Tutor` agent, sets it as `@cf.flow(default_agent=tutor)`, then chains `interactive=True` runs for the user name, per-exercise work, and a `result_type=bool` continue check:

```python
user_name = cf.run(
    f"Greet the user, learn their name, and introduce the {language} learning session",
    interactive=True,
    result_type=str,
)
# ...
continue_learning = cf.run(
    "Check if the user wants to continue learning",
    result_type=bool,
    interactive=True,
)
```
(examples/language_tutor.py:367-399)

Rock-paper-scissors isolates each side with `with cf.Flow():` private threads, then reports the score with `context={"user_choice": user_choice, "ai_choice": ai_choice}` and `result_type=bool` for `play_again` (examples/rock_paper_scissors.py:772-792).

Debate/judging pattern (`pineapple_pizza.py:568-594`):

```python
optimist = cf.Agent(name="Half-full", instructions="You are an eternal optimist.")
pessimist = cf.Agent(name="Half-empty", instructions="You are an eternal pessimist.")
moderator = cf.Agent(name="Moderator")

@cf.flow
def demo(topic: str):
    cf.run(
        "Have a debate about the topic.",
        instructions="Each agent should take at least two turns.",
        agents=[optimist, pessimist],
        context={"topic": topic},
    )
    winner: cf.Agent = cf.run(
        "Whose argument do you find more compelling?",
        agents=[moderator],
        result_type=[optimist, pessimist],
    )
```

Call-routing trains a `Trainee` agent against a `Customer` agent: a `cf.Task(..., result_type=DEPARTMENTS)` main task loops `while main_task.is_incomplete()`, alternating `cf.run("Talk to the trainee.", agents=[customer], ...)` and `cf.run("Talk to the customer.", agents=[trainee], tools=[main_task.get_success_tool()])` (examples/call_routing.py:140-169). The Seinfeld variant puts five agents (`jerry`, `george`, `elaine`, `kramer`, `newman`) on one `Task("Discuss a topic", ..., completion_agents=[jerry], result_type=None, context=dict(topic=topic))` with `instructions="Every agent should speak at least once. only one agent per turn. Keep responses 1-2 paragraphs max."` (examples/seinfeld.py:867-877).

## Memory flows
Basic pattern (`examples/memory.py:423-447`):

```python
user_preferences = cf.Memory(
    key="user_preferences", instructions="Store and retrieve user preferences."
)
agent = cf.Agent(memories=[user_preferences])

@cf.flow
def remember_color():
    return cf.run(
        "Ask the user for their favorite color and store it in memory",
        agents=[agent],
        interactive=True,
    )

@cf.flow
def recall_color():
    return cf.run(
        "What is the user's favorite color?",
        agents=[agent],
    )
```

| Variant | Provider / memory class | Table / key |
|---|---|---|
| `examples/pg-memory.py:518-529` | `PostgresMemory(database_url="postgresql://postgres:postgres@localhost:5432/database", table_name="vector_db")` + `cf.Memory(..., provider=provider)` | `vector_db` / `user_preferences` |
| `examples/asyncpg-memory.py:50-75` | `AsyncPostgresMemory(database_url="postgresql+psycopg://postgres:postgres@localhost:5432/database", table_name="vector_db_async")` + `AsyncMemory(...)` with `cf.run_async(..., interactive=True)` | `vector_db_async` / `user_preferences` |

## Orchestration controls: early termination and private flows
Research workflow stops on either of two conditions (`examples/early_termination.py:239-253`):

```python
research_tasks = [
    cf.Task(f"Research {topic}", result_type=ResearchPoint) for topic in topics
]
results = cf.run_tasks(
    research_tasks,
    instructions="Research only one topic at a time.",
    run_until=(
        AnyComplete(min_complete=2)
        | MaxLLMCalls(15)
    ),
)
```

Private-context pattern (`examples/private_flows.py:607-628`):

```python
@cf.flow(args_as_context=False)
def process_user_data(user_name: str, sensitive_info: str):
    with cf.Flow() as private_flow:
        masked_info = cf.run(
            "Mask the sensitive information",
            context={"sensitive_info": sensitive_info},
            result_type=str,
        )
    summary = cf.run(
        "Summarize the data processing result",
        context={"user_name": user_name, "masked_info": masked_info},
        result_type=str,
    )
```

## Stepwise reasoning loop
`ReasoningStep` forces one short step at a time plus a validated-solution flag (`examples/reasoning.py:655-665`):

```python
class ReasoningStep(BaseModel):
    explanation: str = Field(description="""A brief (<5 words) description ...""")
    reasoning: str = Field(description="A single step of reasoning, not more than 1 or 2 sentences.")
    found_validated_solution: bool
```

The `solve_with_reasoning(goal: str, agent: cf.Agent)` loop calls `cf.run(objective=..., instructions=REASONING_INSTRUCTIONS, result_type=ReasoningStep, agents=[agent], context=dict(goal=goal), model_kwargs=dict(tool_choice="required"))`, then a `result_type=bool` self-check (`"Check your solution to be absolutely sure..."`) before breaking and returning `cf.run(objective=goal, agents=[agent])` (examples/reasoning.py:698-724). Default goal is the four-9s-make-24 puzzle, overridable via `--goal` argparse (examples/reasoning.py:727-754).

## Slackbot sub-application
`examples/slackbot/` (8 files) is a FastAPI service (`POST /slack/events`, `url_verification` / `event_callback` branches) that runs a per-user `cf_flow(thread_id=slack_user_id)` pipeline with per-user `Memory(key=slack_user_id, ...)` and posts the answer back via `chat.postMessage` (examples/slackbot/main.py:1186-1222, examples/slackbot/tools.py:1359-1382).

Agent chain (`examples/slackbot/agents.py:998-1103`):

| Agent | Role | Tools / output |
|---|---|---|
| `bouncer` | Gatekeeper: serious Prefect question or not | `result_type=bool` via `cf.run_async` |
| `explorer` | Thorough researcher over knowledge base + internet | `tools=[search_knowledge_base, search_internet]`, `result_type=ExplorerFindings` (`search_query`, `results: list[SearchResult]`, `total_results`) |
| `auditor` | Critical evaluator of `findings` vs `user_question` | `result_type=Annotated[bool, Field(description="Whether the search results are insufficient...")]` in a `while supporting_context_is_insufficient` retry loop |
| `liaison` (`Marvin`) | Final answer in support-agent + Marvin-the-Paranoid-Android tone, with links | `result_type=str`, `context={user_question, findings|just_riffing}` |

Supporting files: `custom_types.py` defines `SlackPayload` / `SlackEvent` / `EventBlock` request models (examples/slackbot/custom_types.py:1112-1163); `moderation.py` uses `marvin.cast(..., ViolationActivation)` with activations `extreme_profanity`, `sexually_explicit`, `hate_speech`, `harassment`, `self_harm`, `dangerous_content`, plus a test flag `makes_any_reference_to_bears_in_central_park`, emits `slackbot.event.moderated`, and raises `ModerationException` on `extreme_profanity > 0.9` (examples/slackbot/moderation.py:1244-1303); `tools.py` provides `search_internet` (`GoogleSearchAPIWrapper`) and `search_knowledge_base(query, domain: Literal["docs"])` (`query_collection(..., collection_name=domain)`) plus `convert_md_links_to_slack` (examples/slackbot/tools.py:1386-1401); `settings.py` requires `slack_api_token`, `google_api_key`, `google_cse_id` (`SecretStr`) with `chroma_client_type: ChromaClientType = "cloud"` (examples/slackbot/settings.py:1323-1332); `Dockerfile` builds on `python:3.12-slim` and runs `uvicorn main:app --host 0.0.0.0 --port 8000` (examples/slackbot/Dockerfile:927-942); `requirements.txt` pins `controlflow.git@main`, `raggy`, `marvin`, `neo4j` (examples/slackbot/requirements.txt:1309-1313). A `SUDO_PREFIX` (`___` default) test-mode bypass in `search_knowledgebase_and_refine_context` answers directly via the liaison agent (examples/slackbot/agents.py:1046-1058).

**Covers:** `examples/anonymization.py`, `examples/asyncpg-memory.py`, `examples/call_routing.py`, `examples/code_explanation.py`, `examples/early_termination.py`, `examples/generate_people.py`, `examples/headline_categorization.py`, `examples/language_tutor.py`, `examples/memory.py`, `examples/named_entity_recognition.py`, `examples/pg-memory.py`, `examples/pineapple_pizza.py`, `examples/private_flows.py`, `examples/reasoning.py`, `examples/rock_paper_scissors.py`, `examples/seinfeld.py`, `examples/sentiment_classifier.py`, `examples/slackbot/Dockerfile`, `examples/slackbot/agents.py`, `examples/slackbot/custom_types.py`, `examples/slackbot/main.py`, `examples/slackbot/moderation.py`, `examples/slackbot/requirements.txt`, `examples/slackbot/settings.py`, `examples/slackbot/tools.py`, `examples/standardize_addresses.py`, `examples/summarization.py`, `examples/translation.py`
