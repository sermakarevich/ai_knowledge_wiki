> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# examples
**In one sentence:** The `examples/` component is an archival collection of agent-workflow demos plus two runnable Python helpers, with most notebooks reduced to moved-file stubs and one self-contained Postgres recovery script.
## Key points
- `examples/` holds 35 source files and is retained purely for archival purposes and no longer updated, with new examples published in the consolidated LangChain docs (`04-examples.md:5-11`, `examples/README.md:1-12`).
- All but a few files are ~41-42-line notebook stubs whose only cells are a `[This file has been moved](...)` link and the archival notice (`04-examples.md:22-66`, `04-examples.md:322-366`, `04-examples.md:1600-1643`).
- `examples/chatbot-simulation-evaluation/simulation_utils.py` (204 lines) is the one fully preserved chatbot-evaluation helper, defining `SimulationState`, `create_simulated_user`, and `create_chat_simulator` (`04-examples.md:114-128`, `04-examples.md:183-240`).
- `examples/delta-channel-dump/` is the only maintained operational tool: a Postgres-only `dump.py` plus `README.md` that recovers DeltaChannel state for `langgraph >= 1.2` threads before rollback (`04-examples.md:460-478`, `04-examples.md:597-622`).
- `dump.py` decodes LangGraph msgpack EXT codes 0-7 including `EXT_DELTA_SNAPSHOT = 7`, walks `checkpoints` / `checkpoint_blobs` / `checkpoint_writes`, and emits oldest-to-newest `seed` + `writes` JSON without mutating the database (`04-examples.md:637-645`, `04-examples.md:879-929`, `04-examples.md:580-581`).
- `examples/rag/langgraph_agentic_rag.ipynb` preserves a visible agentic-RAG pattern (index 3 blog URLs, `create_retriever_tool`, `AgentState` with `add_messages`) before its truncation point (`04-examples.md:1448-1494`, `04-examples.md:1527-1530`).
- The chunk truncates `examples/delta-channel-dump/dump.py` at `parse_args` (`04-examples.md:985-987`) and truncates six RAG notebooks (`langgraph_adaptive_rag_cohere.ipynb`, `langgraph_adaptive_rag_local.ipynb`, `langgraph_agentic_rag.ipynb`, `langgraph_crag.ipynb`, `langgraph_self_rag.ipynb`, `langgraph_self_rag_pinecone_movies.ipynb`) (`04-examples.md:1329`, `04-examples.md:1349`, `04-examples.md:1537`, `04-examples.md:1557`, `04-examples.md:1577`, `04-examples.md:1597`); contents past those cut points are not claimed here.
---
## examples/README.md — archival notice
The whole directory is frozen; live guidance lives elsewhere (`examples/README.md:1-12`):

```
# LangGraph examples

This directory is retained purely for archival purposes and is no longer updated.

## 🤔 What is this?

The examples previously found here have been moved to the consolidated LangChain documentation. This directory remains available for historical reference, but new examples and usage guidance are published in the docs.
```
Current entry points named in the file (`04-examples.md:19-20`):
```
For up-to-date LangGraph examples, tutorials, and guides, see the [LangGraph Docs](https://docs.langchain.com/oss/python/langgraph/overview). Get started with the [LangGraph Quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart).
```

**Covers:** `examples/README.md`
## Archived notebook stubs — moved-file pointers
Every stub notebook has two markdown cells: a moved link and the archival notice (`04-examples.md:26-42`):

```
"[This file has been moved](https://github.com/langchain-ai/langgraph/blob/23961cff61a42b52525f3b20b4094d8d2fba1744/docs/docs/tutorials/chatbot-simulation-evaluation/agent-simulation-evaluation.ipynb)"
"This directory is retained purely for archival purposes and is no longer updated. The examples previously found here have been moved to the newly [consolidated LangChain documentation](https://docs.langchain.com/oss/python/langgraph/overview)."
```

| Stub notebook (`04-examples.md` lines) | Moved target recorded in cell 1 |
|---|---|
| `examples/chatbot-simulation-evaluation/agent-simulation-evaluation.ipynb` (`04-examples.md:22-66`) | `docs/docs/tutorials/chatbot-simulation-evaluation/agent-simulation-evaluation.ipynb` |
| `examples/chatbot-simulation-evaluation/langsmith-agent-simulation-evaluation.ipynb` (`04-examples.md:68-112`) | same directory, `langsmith-agent-simulation-evaluation.ipynb` |
| `examples/chatbots/information-gather-prompting.ipynb` (`04-examples.md:322-366`) | `docs/docs/tutorials/chatbots/information-gather-prompting.ipynb` |
| `examples/code_assistant/langgraph_code_assistant.ipynb` (`04-examples.md:368-412`) | `docs/docs/tutorials/code_assistant/langgraph_code_assistant.ipynb` |
| `examples/customer-support/customer-support.ipynb` (`04-examples.md:414-458`) | `docs/docs/tutorials/customer-support/customer-support.ipynb` |
| `examples/extraction/retries.ipynb` (`04-examples.md:990-1034`) | `docs/docs/tutorials/extraction/retries.ipynb` |
| `examples/human_in_the_loop/wait-user-input.ipynb` (`04-examples.md:1036-1080`) | `docs/docs/how-tos/human_in_the_loop/wait-user-input.ipynb` |
| `examples/lats/lats.ipynb` (`04-examples.md:1082-1126`) | `docs/docs/tutorials/lats/lats.ipynb` |
| `examples/llm-compiler/LLMCompiler.ipynb` (`04-examples.md:1128-1172`) | `docs/docs/tutorials/llm-compiler/LLMCompiler.ipynb` |
| `examples/multi_agent/hierarchical_agent_teams.ipynb`, `multi-agent-collaboration.ipynb` (`04-examples.md:1174-1264`) | `docs/docs/tutorials/multi_agent/...` |
| `examples/plan-and-execute/plan-and-execute.ipynb` (`04-examples.md:1266-1310`) | `docs/docs/tutorials/plan-and-execute/plan-and-execute.ipynb` |
| `examples/react-agent-from-scratch.ipynb`, `react-agent-structured-output.ipynb` (`04-examples.md:1600-1688`) | `docs/docs/how-tos/react-agent-from-scratch.ipynb`, `react-agent-structured-output.ipynb` |
| `examples/reflection/reflection.ipynb`, `examples/reflexion/reflexion.ipynb`, `examples/rewoo/rewoo.ipynb` (`04-examples.md:1690-1826`) | `docs/docs/tutorials/reflection/reflection.ipynb`, `reflexion/reflexion.ipynb`, `rewoo/rewoo.ipynb` |
| `examples/run-id-langsmith.ipynb`, `examples/subgraph.ipynb`, `examples/tool-calling.ipynb` (`04-examples.md:1828-2007`) | `docs/docs/how-tos/run-id-langsmith.md`, `subgraph.md`, `tool-calling.md` |
| `examples/tutorials/sql-agent.ipynb`, `tnt-llm/tnt-llm.ipynb`, `usaco/usaco.ipynb`, `web-navigation/web_voyager.ipynb` (`04-examples.md:2009-2191`) | `docs/docs/tutorials/sql/sql-agent.md`, `tnt-llm/tnt-llm.ipynb`, `usaco/usaco.ipynb`, `web-navigation/web_voyager.ipynb` |
| `examples/self-discover/self-discover.ipynb` (`04-examples.md:1873-1917`) | `docs/docs/tutorials/self-discover/self-discover.ipynb` |

**Covers:** `examples/chatbots/`, `examples/code_assistant/`, `examples/customer-support/`, `examples/extraction/`, `examples/human_in_the_loop/`, `examples/lats/`, `examples/llm-compiler/`, `examples/multi_agent/`, `examples/plan-and-execute/`, `examples/reflection/`, `examples/reflexion/`, `examples/rewoo/`, `examples/self-discover/`, `examples/tutorials/`, `examples/usaco/`, `examples/web-navigation/`, top-level `examples/*.ipynb`
## examples/chatbot-simulation-evaluation/simulation_utils.py — chat simulator
The only fully inlined evaluation helper; imports (`04-examples.md:117-128`):
```
from langchain_core.messages import AIMessage, AnyMessage, BaseMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import Runnable, RunnableLambda
from langchain_core.runnables import chain as as_runnable
from langchain_openai import ChatOpenAI
from langgraph.graph import END, StateGraph, START
```

State and reducer (`04-examples.md:172-193`):
```
Messages = Union[list[AnyMessage], AnyMessage]

def add_messages(left: Messages, right: Messages) -> Messages:
    if not isinstance(left, list):
        left = [left]
    if not isinstance(right, list):
        right = [right]
    return left + right

class SimulationState(TypedDict):
    messages: Annotated[List[AnyMessage], add_messages]
    inputs: Optional[dict[str, Any]]
```

Factories with exact parameter names (`04-examples.md:148-206`):
```
def create_simulated_user(
    system_prompt: str, llm: Runnable | None = None
) -> Runnable[Dict, AIMessage]:
```
defaults to `ChatOpenAI(model="gpt-3.5-turbo")` with `run_name="simulated_user"` (`04-examples.md:162-169`).
```
def create_chat_simulator(
    assistant: (
        Callable[[List[AnyMessage]], str | AIMessage]
        | Runnable[List[AnyMessage], str | AIMessage]
    ),
    simulated_user: Runnable[Dict, AIMessage],
    *,
    input_key: str,
    max_turns: int = 6,
    should_continue: Optional[Callable[[SimulationState], str]] = None,
):
```
Graph wiring (`04-examples.md:221-240`): nodes `"user"` (`_create_simulated_user_node`) and `"assistant"` (`_fetch_messages | assistant | _coerce_to_message`), edge `"assistant" -> "user"`, conditional edges from `"user"` via `should_continue or functools.partial(_should_continue, max_turns=max_turns)`, entry edge `START -> "assistant" if input_key is not None else "user"`, returned as `RunnableLambda(_prepare_example).bind(input_key=input_key) | graph_builder.compile()`.

Stop rule (`04-examples.md:311-319`):
```
def _should_continue(state: SimulationState, max_turns: int = 6):
    messages = state["messages"]
    # TODO support other stop criteria
    if len(messages) > max_turns:
        return END
    elif messages[-1].content.strip() == "FINISHED":
        return END
    else:
        return "assistant"
```
Role-swap detail: the simulated-user node runs `_swap_roles | RunnableLambda(_invoke_simulated_user).bind(simulated_user=simulated_user) | _convert_to_human_message`, converting `AIMessage -> HumanMessage` and back so the persona sees the transcript from the user side (`04-examples.md:272-301`).

**Covers:** `examples/chatbot-simulation-evaluation/simulation_utils.py`
## examples/delta-channel-dump — Postgres DeltaChannel recovery
Purpose stated in `README.md` (`04-examples.md:463-478`): recover `messages` (and other channels) from a Postgres-backed thread written by `langgraph >= 1.2` (DeltaChannel format) — including LangGraph Server / `langgraph-api`, `deepagents 0.6.x`, or any OSS app using `PostgresSaver` — before rolling back to `deepagents 0.5.x / langgraph < 1.2`, because old `add_messages` silently returns an empty list on `EXT_DELTA_SNAPSHOT`.

Install and run (`04-examples.md:480-497`):
```bash
pip install "psycopg[binary]" ormsgpack
export DATABASE_URI=postgres://user:pass@host:5432/dbname
python3 dump.py \
    --thread-id <uuid> \
    --channel messages \
    [--channel files ...] \
    [--checkpoint-id <uuid>] \
    [--checkpoint-ns ""] \
    --output recovery.json
```

| Flag (`04-examples.md:499-504`) | Required | Meaning |
|---|---|---|
| `--thread-id` | yes | Thread UUID |
| `--channel` (repeatable) | yes | Channel names to recover |
| `--checkpoint-id` | no | Target checkpoint; defaults to latest |
| `--checkpoint-ns` | no | Namespace; defaults to `""` |
| `--database-uri` | no | Postgres URI; defaults to `DATABASE_URI` env var |
| `--output` | no | Output file; defaults to stdout |

EXT codes decoded by `ext_hook` (`04-examples.md:637-645`):

| Constant | Code | Handling (`04-examples.md:650-711`) |
|---|---|---|
| `EXT_CONSTRUCTOR_SINGLE_ARG` | `0` | Unpacks tuple; formats `uuid/UUID` hex to dashed UUID, else returns payload |
| `EXT_CONSTRUCTOR_POS_ARGS` | `1` | Maps `langgraph.types/Send` to `{"__send__": {...}}` |
| `EXT_CONSTRUCTOR_KW_ARGS` | `2` | Returns payload args |
| `EXT_METHOD_SINGLE_ARG` | `3` | Returns payload args |
| `EXT_PYDANTIC_V1` | `4` | Returns payload |
| `EXT_PYDANTIC_V2` | `5` | Returns payload |
| `EXT_NUMPY_ARRAY` | `6` | Returns `{"__numpy_array__": {dtype, shape, order, data_b64}}` |
| `EXT_DELTA_SNAPSHOT` | `7` | Returns `{"__delta_snapshot__": inner}` |

`delta_kind` values (`04-examples.md:533-537`): `snapshot` (DeltaChannel snapshot blob, `channel_values[ch] == true`), `legacy_plain` (pre-DeltaChannel inline or blob value), `no_seed` (walked to root without finding a populated ancestor); `writes` are ordered oldest-to-newest for reducer replay (`04-examples.md:539`).
Output envelope (`04-examples.md:506-531`): `thread_id`, `checkpoint_ns`, `target_checkpoint_id`, `parent_checkpoint_id`, `channels.{name}.{delta_kind, seed_checkpoint_id, seed_version, seed, writes[{checkpoint_id, task_id, idx, value}]}`.
Walk logic (`04-examples.md:879-929`): `walk_channel` extends newest-first writes per checkpoint (`ORDER BY task_id DESC, idx DESC` in `_load_writes_for_checkpoint`, `04-examples.md:858-876`), then reverses to oldest-first; `walk_parent_chain` starts from `target.parent` (`04-examples.md:932-965`). Non-goals are Postgres-only, no AES/custom-encryption decryption, no reducer application, no automatic `update_state` — the operator reviews JSON and re-applies manually via `client.threads.update_state` or `graph.update_state` (`04-examples.md:583-589`, `04-examples.md:568-581`); `dump.py` is self-contained with only `psycopg[binary]` and `ormsgpack` at runtime and no langgraph imports (`04-examples.md:591-594`).

**Covers:** `examples/delta-channel-dump/README.md`, `examples/delta-channel-dump/dump.py`
## examples/rag — agentic-RAG pattern (partially visible)
Visible setup in `langgraph_agentic_rag.ipynb` before truncation (`04-examples.md:1437-1494`):
```
urls = [
    "https://lilianweng.github.io/posts/2023-06-23-agent/",
    "https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/",
    "https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/",
]
text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
    chunk_size=100, chunk_overlap=50
)
vectorstore = Chroma.from_documents(
    documents=doc_splits,
    collection_name="rag-chroma",
    embedding=OpenAIEmbeddings(),
)
retriever = vectorstore.as_retriever()
retriever_tool = create_retriever_tool(
    retriever,
    "retrieve_blog_posts",
    "Search and return information about Lilian Weng blog posts on LLM agents, prompt engineering, and adversarial attacks on LLMs.",
)
tools = [retriever_tool]
```
Agent state (`04-examples.md:1527-1530`):
```
class AgentState(TypedDict):
    # The add_messages function defines how an update should be processed
    # Default is to replace. add_messages says "append"
    messages: Annotated[Sequence[BaseMessage], add_messages]
```
The remaining RAG notebooks (`langgraph_adaptive_rag_cohere.ipynb`, `langgraph_adaptive_rag_local.ipynb`, `langgraph_crag.ipynb`, `langgraph_self_rag.ipynb`, `langgraph_self_rag_pinecone_movies.ipynb`) show only the archival banner cell plus a truncated base64 image attachment before their cut points (`04-examples.md:1312-1329`, `04-examples.md:1332-1349`, `04-examples.md:1540-1557`, `04-examples.md:1560-1577`, `04-examples.md:1580-1597`); their code cells past the cut are not described here.

**Covers:** `examples/rag/langgraph_agentic_rag.ipynb`, `examples/rag/langgraph_adaptive_rag_cohere.ipynb`, `examples/rag/langgraph_adaptive_rag_local.ipynb`, `examples/rag/langgraph_crag.ipynb`, `examples/rag/langgraph_self_rag.ipynb`, `examples/rag/langgraph_self_rag_pinecone_movies.ipynb`

**Covers:** `examples/` usage patterns and agent workflow demos
