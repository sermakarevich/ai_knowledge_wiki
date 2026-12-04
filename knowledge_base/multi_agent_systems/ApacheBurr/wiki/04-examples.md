[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` tree is a library of runnable end-to-end Burr applications — each with `application.py`, `README.md`, `requirements.txt`, `notebook.ipynb`, and `statemachine.png` — demonstrating chatbots, RAG, multi-agent, streaming, deployment, and testing patterns.
## Key points
- Each example is standardized to a `README.md` explainer, an `application.py` with an `application` factory function plus a demo mainline, a `requirements.txt`, a `notebook.ipynb`, a `statemachine.png`, and an `__init__.py` for module import (06-examples.md:30-38).
- Examples run with `pip install -r examples/<example>/requirements.txt` followed by `python examples/<example>/application.py`, with extra non-conforming demos parked under `other-examples/` (06-examples.md:40-47).
- The index curates starter paths including `simple-chatbot-intro`, `conversational-rag`, `hello-world-counter`, `llm-adventure-game`, `ml-training`, `multi-agent-collaboration`, `multi-modal-chatbot`, `streaming-overview`, `integrations/bedrock`, `tracing-and-spans`, and `web-server` (06-examples.md:49-62).
- A repo-wide validator enforces the per-example contract (`notebook.ipynb`, `application.py`, `README.md`, `statemachine.png`, `__init__.py`) and dash-only directory names, with an explicit `FILTERLIST` skipping non-conforming trees (06-examples.md:25812-25909).
- RAG coverage spans simple state-memory chat, FalkorDB/UFC graph RAG, LanceDB hybrid search ingestion, and Adaptive-CRAG routing plus corrective self-grading over LanceDB tables, web search, and direct answer (06-examples.md:1237-1295) (06-examples.md:85-128).
- Multi-agent coverage provides two functionally equivalent implementations — Hamilton-based actions versus LangChain LCEL actions — over the same LangGraph-style collaboration task (06-examples.md:11816-11909).
- Serving coverage pairs Burr applications with FastAPI/Streamlit/AWS Lambda/Vercel front ends, SQLite persistence, trackers, and OpenTelemetry tracing/spans for UI visibility (06-examples.md:8615-8697) (06-examples.md:21047-21095) (06-examples.md:24035-24075).
---
## Example layout convention
Every example "contains: 1. A `README.md` file that explains the example (what its teaching/how it works) 2. A `application.py` file that contains the code for the example. This will have a function `application` that creates the example, and a mainline that demonstrates it. 3. A `requirements.txt` file that contains the dependencies for the example 4. A `notebook.ipynb` file that contains the example in a Jupyter notebook 5. A `statemachine.png` file that contains the graphical representation of the state machine 6. A `__init__.py` file that allows the example to be imported as a module" (06-examples.md:32-38).

Run pattern, verbatim (06-examples.md:40-45):
```python
pip install -r examples/<example>/requirements.txt # use your favorite package manager/venv tool
python examples/<example>/application.py
```

Index excerpt, verbatim (06-examples.md:49-62):
- `simple-chatbot-intro/` — starter chatbot following the original blog post
- `conversational-rag/` — state/prior-knowledge augmented LLM calls
- `hello-world-counter/` — simple state machine used in the docs
- `llm-adventure-game/` — hidden-state progression with reused components
- `ml-training/` — model-training tracking pipeline (noted as not complete)
- `multi-agent-collaboration/` — clone of the LangGraph multi-agent example
- `multi-modal-chatbot/` — conditional delegation to other models
- `streaming-overview/` — streaming API for quicker user-visible results
- `integrations/bedrock/` — minimal graphs using `BedrockAction` and `BedrockStreamingAction`
- `tracing-and-spans/` — chatbot with tracing visibility
- `web-server/` — Burr inside a web server

Validation contract, verbatim excerpt from `examples/validate_examples.py` (06-examples.md:25812-25909):
```python
REQUIRED_FILES = [
    "notebook.ipynb",
    "application.py",
    "README.md",
    "statemachine.png",
    "__init__.py",  # included as we want them all to be importable
]
FILTERLIST = [
    "openai-compatible-agent",
    "other-examples",
    "conversational-rag",
    "ml-training",
    "simulation",
    "multi-agent-collaboration",
    "web-server",
    "integrations",
    "templates",
    "deployment",
    "talks",
    "parallelism",
    "pytest",
]
```

| Config/flag | Meaning in examples |
|---|---|
| `REQUIRED_FILES` | Files every validated example directory must contain |
| `FILTERLIST` | Directories excluded from validation because they do not yet adhere to the format |
| `should_validate(directory)` | Returns `True` only for non-hidden directories not in `FILTERLIST` |
| `test_directory_name` | Fails when a directory contains `_` instead of dashes |
| `test_directory_contents` | Fails listing any of `REQUIRED_FILES` missing from the directory |

## Minimal state machine: hello-world-counter and simple-chatbot-intro
`examples/hello-world-counter/README.md` calls it "a simple state machine" with `application.py` (mainline plus export function), `requirements.txt` (Burr/Streamlit), `streamlit_app.py`, and `notebook.ipynb`, runnable via `python application.py` or `streamlit run streamlit_app.py` (06-examples.md:8539-8594).

Verbatim counter excerpt from `examples/hello-world-counter/application.py` (06-examples.md:8615-8697):
```python
@action(reads=["counter"], writes=["counter"])
def counter(state: State) -> State:
    result = {"counter": state["counter"] + 1}
    print(f"counted to {result['counter']}")
    return state.update(**result)


def application(
    count_up_to: int = 10,
    partition_key: str = "demo-user",
    app_id: Optional[str] = None,
    storage_dir: Optional[str] = "~/.burr",
    hooks: Optional[List[LifecycleAdapter]] = None,
) -> Application:
    persister = SQLLitePersister("demos.db", "counter", connect_kwargs={"check_same_thread": False})
    persister.initialize()
    return (
        burr.core.ApplicationBuilder()
        .with_actions(counter=counter, result=Result("counter"))
        .with_transitions(
            ("counter", "counter", expr(f"counter < {count_up_to}")),
            ("counter", "result", default),
        )
        .with_identifiers(partition_key=partition_key, app_id=app_id)
        .initialize_from(
            persister,
            resume_at_next_action=True,
            default_state={"counter": 0},
            default_entrypoint="counter",
        )
        .with_state_persister(persister)
        .with_tracker(project="demo_counter", params={"storage_dir": storage_dir})
        .with_hooks(*hooks if hooks else [])
        .build()
    )
```

| Exact parameter name | Role in counter factory |
|---|---|
| `count_up_to` | Loop bound interpolated into `expr(f"counter < {count_up_to}")` |
| `partition_key` | Persister/tracker namespace, default `"demo-user"` |
| `app_id` | Optional resume identifier passed to `.with_identifiers` |
| `storage_dir` | Tracker param, default `"~/.burr"` |
| `hooks` | Optional `List[LifecycleAdapter]` appended via `.with_hooks` |
| `Result("counter")` | Terminal action exposing the `counter` key |
| `default_state={"counter": 0}` | Initial state used by `.initialize_from` |
| `default_entrypoint="counter"` | Start node used by `.initialize_from` |

The class-based variant in `examples/hello-world-counter/application_classbased.py` defines `class Counter(Action)` with `reads`/`writes` properties, `run(self, state: State, increment_by: int, __context: ApplicationContext)`, `update`, and `inputs` returning `["increment_by", "__context"]`, executed with `app.run(halt_after=["result"], inputs={"increment_by": 1})` (06-examples.md:8697-8809).

`examples/simple-chatbot-intro/application.py` wires four actions — `human_input`, `safety_check`, `ai_response`, `unsafe_response` — with transitions `("human_input", "safety_check")`, `("safety_check", "unsafe_response", when(safe=False))`, `("safety_check", "ai_response", when(safe=True))`, and `(["unsafe_response", "ai_response"], "human_input")`, entrypoint `human_input`, initial state `chat_history=[]`, and tracker `project="demo_getting_started"` (06-examples.md:19496-19612). Exact `reads`/`writes` used: `human_input(reads=[], writes=["prompt", "chat_history"])` with runtime input `prompt: str`; `ai_response(reads=["chat_history"], writes=["response", "chat_history"])` calling `gpt-4o-mini`; `safety_check(reads=["prompt"], writes=["safe"])` checking `"unsafe" not in state["prompt"]` (06-examples.md:19496-19612).

## RAG family: conversational-rag, lancedb ingestion, adaptive-crag
`examples/conversational-rag/README.md` curates a `simple_example/` (conversational RAG with state-as-memory for tracking/management/introspection) and a `graph_db_example/` (UFC-stats Q&A over a FalkorDB knowledge graph) (06-examples.md:1237-1295). The graph example ingests via `python hamilton_ingest.py` (Hamilton `ingest_fighters`/`ingest_fights` pipelines), runs FalkorDB with `docker run -p 6379:6379 -p 3000:3000 -it --rm falkordb/falkordb:edge`, then runs the QA agent with `export OPENAI_API_KEY="YOUR_OPENAI_KEY"` plus `python application.py` or `notebook.ipynb`, viewed under Burr UI project `ufc-falkor` at `http://localhost:7241` (06-examples.md:1296-1445).

`examples/adaptive-crag/README.md` combines Adaptive-RAG route selection with Corrective-RAG self-grading: guaranteed routes are "names of all available `LanceDB` tables", `web_search`, `assistant`, and `terminate` (when `query` is in `["exit", "quit", "q"]`); `ask_assistant` merges `lancedb_results` and `exa_search_results` from state and resets them to `[]`, stopping after `ask_assistant` for the next `router` query (06-examples.md:85-128). Backends named are LanceDB as vector DB and Exa as web search (06-examples.md:85-128).

Verbatim constants from `examples/adaptive-crag/application.py` (06-examples.md:152-207):
```python
BURR_DOCS_DIR = Path("burr_docs")
DOC_THRESH = 512
LANCE_URI = "lance/rag"
EMS_MODEL = "BAAI/bge-small-en-v1.5"  # for the embeddings in LanceDB
DEVICE = "cuda"  # or "cpu"
DOCS_LIMIT = 5  # number of documents to retrieve from the database or search engine
ATTEMPTS = 3  # ask_gemini will try to call `create` this many times before giving up
```

| Exact name | Role in adaptive-crag |
|---|---|
| `router(state, query, attempts=ATTEMPTS)` | `@action(reads=["db", "chat_history"], writes=["query", "route"])`; `Literal` `response_model` over `(*table_names, "web_search", "assistant")` via `instructor.from_gemini(genai.GenerativeModel(model_name="gemini-1.5-flash-latest"))`, fallback `"assistant"` (06-examples.md:421-454) |
| `rewrite_query_for_lancedb` | `@action(reads=["query", "chat_history"], writes=["lancedb_query"])` returning `str(LanceDBQuery)` with `keywords: list[str]` (`min_length=1, max_length=10`) and `query: str` (`min_length=10, max_length=300`) (06-examples.md:312-341) (06-examples.md:457-480) |
| `search_lancedb` | `@action(reads=["db", "route", "lancedb_query", "docs_limit"], writes=["lancedb_results"])`; hybrid search `query_type="hybrid"` with `.limit(limit=state["docs_limit"])` (06-examples.md:483-497) |
| `ExaSearchKeywords` | `keywords: list[str]` (`min_length=2, max_length=5`) for web-search extraction (06-examples.md:344-394) |
| `load_burr_docs` / `merge_short_docs` / `add_table` | Merge `*.txt` splits on `\n\n` by `DOC_THRESH`, drop/recreate LanceDB table, `table.add(data=data)`, `table.create_fts_index(field_names="text")` for hybrid search (06-examples.md:224-283) |

## Multi-agent, tool-calling, and templates
`examples/multi-agent-collaboration/README.md` mirrors the LangGraph multi-agent-collaboration cookbook with two implementations: `hamilton/` (Hamilton inside actions) and `lcel/` (LangChain LCEL inside actions), described as "functionally equivalent, except that langchain uses deprecated openai function constructs underneath, while Hamilton uses the non-deprecated tool calling constructs"; prompts live in `hamilton/func_agent.py`, both apps carry lightweight `tracer` hooks for the Burr UI, and both require `OPENAI_API_KEY` plus `TAVILY_API_KEY` (06-examples.md:11816-11909). Run commands are `python hamilton/application.py` and `python lcel/application.py` (06-examples.md:11816-11909).

`examples/tool-calling/application.py` implements the select-tool → bind-tool → format pattern with tools `_weather_tool(latitude: float, longitude: float)`, `_text_wife_tool(message: str)`, `_order_coffee_tool(size: str, coffee_preparation: str, any_modifications: Optional[str])`, and `_fallback(response: str)`, an `OPENAI_TOOLS` schema list built by `inspect.signature` with `TYPE_MAP = {str: "string", int: "integer", float: "number", bool: "boolean"}`, then actions `process_input(reads=[], writes=["query"])`, `select_tool(reads=["query"], writes=["tool_parameters", "tool"])` (model `gpt-4o`), `call_tool(reads=["tool_parameters"], writes=["raw_response"])` bound per tool via `.bind(tool_function=...)`, and `format_results(reads=["query", "raw_response"], writes=["final_output"])` (06-examples.md:23473-23707). Transitions route `select_tool` to `query_weather`/`text_wife`/`order_coffee`/`fallback` via `when(tool=...)`, join them into `format_results`, and loop `format_results → process_input`; entrypoint is `process_input` with tracker `project="demo_tool_calling", use_otel_tracing=True` (06-examples.md:23473-23707). The README defers explanation to the tool-calling blog post (06-examples.md:23415-23452).

`examples/templates/` ships ready-made multi-agent shapes `agent_supervisor.py`, `hierarchical_agent_teams.py`, `multi_agent_collaboration.py`, and `multi_modal_agent.py` (06-examples.md:22172-22869).

## Streaming, tracing, and typed state
`examples/streaming-overview/README.md` frames streaming as "the same chatbot as the one in the `chatbot` example, but it is built slightly differently (for streaming purposes)", run with `streamlit run streamlit_app.py` plus the `burr` UI, with an async variant in `async_application.py` (06-examples.md:21047-21116). Its `application.py` defines `@streaming_action(reads=["prompt", "chat_history", "mode"], writes=["response"]) def chat_response(state, prepend_prompt: str, model: str = "gpt-4o-mini")` yielding per-chunk `{"response": {"content": chunk_str, "type": MODES[state["mode"]], "role": "assistant"}}` with `None` state until the final `yield result, state.update(**result).append(chat_history=result["response"])`, alongside mode routing `MODES = {"answer_question": "text", "generate_image": "image", "generate_code": "code", "unknown": "text"}` and `.bind(prepend_prompt=...)` variants for `generate_code`/`answer_question` (06-examples.md:21116-21324). Entry/action names used: `prompt=process_prompt`, `check_safety`, `unsafe_response`, `decide_mode=choose_mode`, `generate_image=image_response`, `generate_code`, `answer_question`, `prompt_for_more`, with `TERMINAL_ACTIONS = ["generate_image", "answer_question", "generate_code", "prompt_for_more", "unsafe_response"]` (06-examples.md:21116-21324).

`examples/tracing-and-spans/README.md` covers "tracing/span capabilities", noting it does "the same thing as the standard multi-modal example, but leverages traces" for the Burr UI (06-examples.md:24035-24075). Its `application.py` threads `__tracer: TracerFactory` through actions (e.g. `process_prompt`, `check_safety`, `choose_mode`, `chat_response`, `image_response`, `response`), using `with __tracer("name")`, `span_dependencies=[...]`, and `tracer.log_attributes(...)` for prompt/response/token counts, composed with `GraphBuilder` and run with tracker `project="demo_tracing"` (06-examples.md:24096-24336).

`examples/typed-state/application.py` uses `burr.integrations.pydantic.PydanticTypingSystem` with `class ApplicationState(BaseModel)` (`transcript: Optional[str]`, `post: Optional[SocialMediaPost]`), `SocialMediaPost` (`topic`, `hook`, `body`, `concepts: list[Concept]` max 3, `key_takeaways: list[str]` max 4, `youtube_url`), `@action.pydantic(reads=[], writes=["transcript"]) def get_youtube_transcript(state: ApplicationState, youtube_url: str)` via `YouTubeTranscriptApi`, `@action.pydantic(reads=["transcript"], writes=["post"]) def generate_post(state, llm_client)` via `instructor.from_openai(openai.OpenAI())` with `response_model=SocialMediaPost`, plus `@streaming_action.pydantic(... stream_type=SocialMediaPost)` sync/async variants using `create_partial(..., stream=True)`, built with `.with_typing(PydanticTypingSystem(ApplicationState))` and `.with_state(ApplicationState())` in `build_application` / `build_streaming_application` / `build_streaming_application_async` (06-examples.md:25162-25447).

## Serving and deployment: web-server, email-assistant, AWS/Vercel
`examples/web-server/README.md` teaches FastAPI + Pydantic exposure of the email-assistant with endpoints `POST /create`, `PUT /initialize_draft/{id}/`, `PUT /clarify_instructions/{id}`, `PUT /process_feedback/{id}`, and `GET /{id}/state`, using `functools.lru_cache(maxsize=128) def _get_application(app_id: str)`, a `EmailAssistantState` model with `next_step: Literal["process_input", "clarify_instructions", "process_feedback", None]`, and `_run_through` with `halt_before=["clarify_instructions", "process_feedback"]` / `halt_after=["final_result"]` (06-examples.md:25909-26157). Persistence is delegated to Burr plugins partitioned by `application_id`/`partition_key`; scaling notes cover DB/compute layers, locking versus sticky sessions/sharding, plus async (`arun`) and streaming-action/FastAPI-streaming options (06-examples.md:25909-26157).

`examples/email-assistant/README.md` describes a multi-shot email responder (email + response directions → clarifying questions → draft → feedback loop until empty feedback means done), run via `pip install -r requirements.txt` plus `jupyter lab`/`notebook.ipynb`, or `docker compose up --build` exposing Burr UI on `telemetry.localhost` (`localhost:7241`), API on `api.localhost` (`localhost:7242/docs`), with no persistent volume so "state is lost once the container goes down" (06-examples.md:7018-7103).

`examples/deployment/aws/lambda/` deploys the hello-world counter as a Lambda container (`FROM public.ecr.aws/lambda/python:3.11`, `CMD ["app.lambda_handler.lambda_handler"]`) with `docker build --platform linux/amd64 -t aws-lambda-burr .`, local test `curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" -d '{"body": {"number":3}}'`, and ECR/Lambda CLI steps (`aws ecr create-repository`, `aws lambda create-function --package-type Image`, `aws lambda invoke --payload '{"body": {"number": 5}}'`) (06-examples.md:5072-5346). `examples/deployment/vercel/` and `examples/deployment/aws/terraform/` provide the Vercel counter (`api/counter.py`, `app/counter_app.py`) and Terraform S3/SQS/IAM stacks with `dev.tfvars`/`prod.tfvars` and `tutorial.md` (06-examples.md:5386-6727).

## Testing, simulations, and integrations matrix
`examples/pytest/README.md` presents "A SDLC with Burr and pytest" for the TDD loop (create/run test case, create dataset, construct evaluation logic), covering micro (LLM calls/logic) through macro (whole agent) evaluation and `test_`-prefixed plus parameterized pytest tests (06-examples.md:16748-17015). Supporting files are `conftest.py`, `some_actions.py`, `test_some_actions.py`, `e2e_test_cases.json`, and `hypotheses_test_cases.json` (06-examples.md:17015-17417).

Other simulation/non-LLM entries present in the chunk: `examples/simulation/application.py` (forecasting-style simulation), `examples/ml-training/application.py` (explicitly "not complete" per the index), `examples/recursive/application.py`, `examples/ray/application.py` (Ray-distributed), `examples/parallelism/notebook.ipynb`, and `examples/llm-adventure-game/application.py` (06-examples.md:49-62) (06-examples.md:18361-19434) (06-examples.md:11188-11653) (06-examples.md:16432-16748) (06-examples.md:20021-20147).

Integration shims in the chunk include `integrations/bedrock/application.py` (`BedrockAction`, `BedrockStreamingAction`), `integrations/hamilton/image-telephone/application.py`, `integrations/langfuse/application.py`, `hamilton-integration/` (`actions/ask_question.py`, `actions/ingest_blog.py`), `haystack-integration/application.py`, `opentelemetry/application.py`, `openai-compatible-agent/` (`application.py`, `server.py`), `email-assistant/server.py`, `streaming-fastapi/` (`application.py`, `server.py`, `streamlit_app.py`), `multi-modal-chatbot/server.py` plus `streamlit_app.py`/`simple_streamlit_app.py`, and `custom-serde/` (`application.py`, `run.py`) (06-examples.md:49-62) (06-examples.md:8023-8539) (06-examples.md:10433-11129) (06-examples.md:14600-15058) (06-examples.md:20147-21047) (06-examples.md:3570-4223).

Truncated-file notice: the following chunk entries were cut with `(truncated, N more characters)` so their full bodies are not grounded here — `adaptive-crag/application.py` (06-examples.md:506), `adaptive-crag/notebook.ipynb` (06-examples.md:1205), `conversational-rag/graph_db_example/ingest_notebook.ipynb` (06-examples.md:2461), `conversational-rag/graph_db_example/notebook.ipynb` (06-examples.md:2767), `conversational-rag/simple_example/notebook.ipynb` (06-examples.md:3539), `custom-serde/notebook.ipynb` (06-examples.md:4138), `deep-researcher/notebook.ipynb` (06-examples.md:4809), `haystack-integration/notebook.ipynb` (06-examples.md:8536), `instructor-gemini-flash/application.py` (06-examples.md:10070), `instructor-gemini-flash/notebook.ipynb` (06-examples.md:10403), `multi-agent-collaboration/hamilton/application.py` (06-examples.md:12601), `multi-agent-collaboration/lcel/notebook.ipynb` (06-examples.md:13640), `multi-modal-chatbot/burr_demo.ipynb` (06-examples.md:14322), `opentelemetry/notebook.ipynb` (06-examples.md:15534), `other-examples/cowsay/notebook.ipynb` (06-examples.md:16017), `parallelism/notebook.ipynb` (06-examples.md:16745), `pytest/README.md` (06-examples.md:17012), `rag-lancedb-ingestion/notebook.ipynb` (06-examples.md:18260), `ray/notebook.ipynb` (06-examples.md:18807), `recursive/notebook.ipynb` (06-examples.md:19407), `simple-chatbot-intro/notebook.ipynb` (06-examples.md:19931), `streaming-fastapi/notebook.ipynb` (06-examples.md:20807), `streaming-overview/notebook.ipynb` (06-examples.md:21737), `talks/data_for_ai_oct_2024.ipynb` (06-examples.md:22169), `tool-calling/notebook.ipynb` (06-examples.md:24007), `tracing-and-spans/burr_otel_demo.ipynb` (06-examples.md:24613), `tracing-and-spans/notebook.ipynb` (06-examples.md:24826), `typed-state/README.md` (06-examples.md:25138), `typed-state/notebook.ipynb` (06-examples.md:25678), `youtube-to-social-media-post/notebook.ipynb` (06-examples.md:26646). No claims are made about the cut portions beyond what is visible.

**Covers:** `examples/README.md` index and per-example file contract (06-examples.md:6-62); `adaptive-crag/` router, LanceDB/Exa helpers, and Burr-docs fixtures (06-examples.md:85-1237); `conversational-rag/` simple and FalkorDB graph examples (06-examples.md:1237-2883); `hello-world-counter/` and `simple-chatbot-intro/` starters (06-examples.md:8539-8810) (06-examples.md:19434-19612); `multi-agent-collaboration/` Hamilton and LCEL variants (06-examples.md:11816-13698); `tool-calling/` and `templates/` agent patterns (06-examples.md:22172-24035); `streaming-overview/`, `tracing-and-spans/`, and `typed-state/` serving-visibility-typing patterns (06-examples.md:21047-21324) (06-examples.md:24035-24336) (06-examples.md:25162-25447); `deployment/aws/lambda`, `deployment/vercel`, `deployment/aws/terraform`, `web-server/`, and `email-assistant/` serving paths (06-examples.md:5072-5346) (06-examples.md:5386-6727) (06-examples.md:7018-7341) (06-examples.md:25909-26157); `pytest/` SDLC harness and `validate_examples.py` contract (06-examples.md:16748-17417) (06-examples.md:25812-25909)
