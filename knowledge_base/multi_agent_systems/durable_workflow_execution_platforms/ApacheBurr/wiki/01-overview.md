[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Apache Burr is a Python state-machine framework for building decision-making applications (chatbots, agents, simulations) from simple building blocks, with a real-time telemetry UI and pluggable state persistence.
## Key points
- Expresses applications as a state machine (graph/flowchart) for managing state, complex decisions, human feedback, and idempotent, self-persisting workflows (01-overview.md:95-96).
- Provides a dependency-free, low-abstraction Python library that builds and manages state machines with simple Python functions (01-overview.md:132).
- Ships a UI for viewing execution telemetry for introspection and debugging, tracking/monitoring/tracing the system in real time (01-overview.md:45-46) (01-overview.md:133).
- Ships pluggable persisters for memory to save and load application state, plus integrations to persist state, connect telemetry, and integrate with other systems (01-overview.md:45-46) (01-overview.md:134).
- Is framework-agnostic and LLM-agnostic: works with any LLMs/frameworks/vendors via hooks and integrations, and does not dictate how models are built or APIs/data are managed (01-overview.md:45) (01-overview.md:154-159).
- Installs with `pip install "apache-burr[start]"` and starts with the `burr` UI server plus the `hello-world-counter` example, with CLI extras requiring Python 3.10+ while core usage remains Python 3.9 compatible (01-overview.md:57-64) (01-overview.md:70-84).
- Defines the hello-world pattern with `@action(reads=[...], writes=[...])` functions composed via `ApplicationBuilder.with_actions/with_transitions/with_state/with_entrypoint` and executed via `app.run(halt_after=[...], inputs={...})` (01-overview.md:101-127).
---
## Project definition
Apache Burr (incubating) "makes it easy to develop applications that make decisions (chatbots, agents, simulations, etc...) from simple python building blocks" (01-overview.md:43). It "works well for any application that uses LLMs, and can integrate with any of your favorite frameworks" (01-overview.md:45). It "includes a UI that can track/monitor/trace your system in real time, along with pluggable persisters (e.g. for memory) to save & load application state" (01-overview.md:45-46).

Apache Burr includes three parts (01-overview.md:130-134):
1. "A (dependency-free) low-abstraction python library that enables you to build and manage state machines with simple python functions" (01-overview.md:132).
2. "A UI you can use to view execution telemetry for introspection and debugging" (01-overview.md:133).
3. "A set of integrations to make it easier to persist state, connect to telemetry, and integrate with other systems" (01-overview.md:134).

Documentation entry points noted in the chunk are the docs site, `<3min` video intro, longer video walkthrough, blog post, and Discord help channel (01-overview.md:48-49).

## State-machine model and hello-world
With Apache Burr "you express your application as a state machine (i.e. a graph/flowchart)" (01-overview.md:95). The stated scope is: "You can (and should!) use it for anything in which you have to manage state, track complex decisions, add human feedback, or dictate an idempotent, self-persisting workflow" (01-overview.md:96).

Verbatim hello-world excerpt (01-overview.md:101-127):
```python
from burr.core import action, State, ApplicationBuilder

@action(reads=[], writes=["prompt", "chat_history"])
def human_input(state: State, prompt: str) -> State:
    # your code -- write what you want here, for example
    chat_item = {"role" : "user", "content" : prompt}
    return state.update(prompt=prompt).append(chat_history=chat_item)

@action(reads=["chat_history"], writes=["response", "chat_history"])
def ai_response(state: State) -> State:
    # query the LLM however you want (or don't use an LLM, up to you...)
    response = _query_llm(state["chat_history"]) # Burr doesn't care how you use LLMs!
    chat_item = {"role" : "system", "content" : response}
    return state.update(response=response).append(chat_history=chat_item)

app = (
    ApplicationBuilder()
    .with_actions(human_input, ai_response)
    .with_transitions(
        ("human_input", "ai_response"),
        ("ai_response", "human_input")
    ).with_state(chat_history=[])
    .with_entrypoint("human_input")
    .build()
)
*_, state = app.run(halt_after=["ai_response"], inputs={"prompt": "Who was Aaron Burr, sir?"})
print("answer:", app.state["response"])
```

Exact parameter/method names used (01-overview.md:103-127):
| Name | Role in excerpt |
|---|---|
| `reads` | Declares state keys an action reads, e.g. `reads=[]`, `reads=["chat_history"]` |
| `writes` | Declares state keys an action writes, e.g. `writes=["prompt", "chat_history"]` |
| `state: State` | Input application state |
| `prompt: str` | Runtime input bound through `inputs={"prompt": ...}` |
| `state.update(...)` / `state.append(...)` | State transition primitives (`update(prompt=...)`, `append(chat_history=...)`) |
| `.with_actions(human_input, ai_response)` | Registers actions |
| `.with_transitions(("human_input", "ai_response"), ("ai_response", "human_input"))` | Declares directed edges |
| `.with_state(chat_history=[])` | Sets initial state |
| `.with_entrypoint("human_input")` | Sets start node |
| `.build()` | Constructs the application |
| `app.run(halt_after=["ai_response"], inputs={"prompt": "Who was Aaron Burr, sir?"})` | Runs until `ai_response` with the given input |

## Install and quickstart
Install from `pypi` (01-overview.md:55-59):
```bash
pip install "apache-burr[start]"
```

Version note, verbatim: "In version 0.43.0, the optional CLI included with `[start]`, `[learn]`, and `[cli]` requires Python 3.10+. Core library usage remains compatible with Python 3.9." (01-overview.md:62-64).

Run the UI server (01-overview.md:70-72):
```bash
burr
```

This "will open up Burr's telemetry UI" and "comes loaded with some default data so you can click around" (01-overview.md:74). It has "a demo chat application" under the `Demos` sidebar `chatbot` entry; chatting "requires the `OPENAI_API_KEY` environment variable to be set, but you can still see how it works if you don't have an API key set" (01-overview.md:75-77).

Start coding / running examples (01-overview.md:81-84):
```bash
git clone https://github.com/apache/burr && cd burr/examples/hello-world-counter
python application.py
```

"You'll see the counter example running in the terminal, along with the trace being tracked in the UI" (01-overview.md:86). Further detail is delegated to the getting-started guide (01-overview.md:89) (01-overview.md:165).

## Capabilities, examples, and integrations
Apache Burr can power (01-overview.md:142-150):
1. "A simple gpt-like chatbot" (01-overview.md:143).
2. "A stateful RAG-based chatbot" (01-overview.md:144).
3. "An LLM-based adventure game" (01-overview.md:145).
4. "An interactive assistant for writing emails" (01-overview.md:146).
5. Non-LLM use-cases including "a time-series forecasting simulation, and hyperparameter tuning" (01-overview.md:149-150).

Integration model: "Using hooks and other integrations you can (a) integrate with any of your favorite vendors (LLM observability, storage, etc...), and (b) build custom actions that delegate to your favorite libraries (like Apache Hamilton)" (01-overview.md:154-155). Burr "will _not_ tell you how to build your models, how to query APIs, or how to manage your data" but helps "tie all these together in a way that scales with your needs and makes following the logic of your system easy" (01-overview.md:157-158). It "comes out of the box with a host of integrations including tooling to build a UI in streamlit and watch your state machine execute" (01-overview.md:158-159).

## Comparison, name origin, and roadmap
Comparison against common frameworks, verbatim table (01-overview.md:174-181):
| Criteria                                          | Apache Burr | Langgraph | temporal | Langchain | Superagent | Apache Hamilton |
| ------------------------------------------------- | :--: | :-------: | :------: | :-------: | :--------: | :------: |
| Explicitly models a state machine                 |  ✅  |    ✅     |    ❌    |    ❌     |     ❌     |    ❌    |
| Framework-agnostic                                |  ✅  |    ✅     |    ✅    |    ✅     |     ❌     |    ✅    |
| Asynchronous event-based orchestration            |  ❌  |    ❌     |    ✅    |    ❌     |     ❌     |    ❌    |
| Built for core web-service logic                  |  ✅  |    ✅     |    ❌    |    ✅     |     ✅     |    ✅    |
| Open-source user-interface for monitoring/tracing |  ✅  |    ❌     |    ❌    |    ❌     |     ❌     |    ✅    |
| Works with non-LLM use-cases                      |  ✅  |    ❌     |    ❌     |    ❌     |     ❌     |    ✅    |

Name origin: "Apache Burr is named after Aaron Burr, founding father, third VP of the United States, and murderer/arch-nemesis of Alexander Hamilton" (01-overview.md:187). It was "Originally ... built as a _harness_ to handle state between executions of Apache Hamilton DAGs (because DAGs don't have cycles), but realized that it has a wide array of applications and decided to release it more broadly" (01-overview.md:188-189).

Roadmap items listed as stable but with pending tools/features (01-overview.md:241-246): FastAPI integration plus hosted deployment, efficiency/usability improvements including first-class retries and exception management, more framework integrations (LCEL, LLamaIndex, Apache Hamilton), and capturing/surfacing extra metadata such as point-in-time annotations. Testimonials from downstream users are present but carry no structural claims (01-overview.md:193-235).

## Top-level layout
Macro components listed in the chunk (01-overview.md:248-259):
- `.github/` (01-overview.md:250)
- `burr/` (01-overview.md:251)
- `burr-redirect/` (01-overview.md:252)
- `docs/` (01-overview.md:253)
- `examples/` (01-overview.md:254)
- `scripts/` (01-overview.md:255)
- `telemetry/` (01-overview.md:256)
- `tests/` (01-overview.md:257)
- `website/` (01-overview.md:258)
- `top-level-files/` (01-overview.md:259)

No truncated-file notice is present in this chunk, so no cut files are reported.

**Covers:** README project definition and hello-world (01-overview.md:28-159); install/quickstart commands (01-overview.md:53-89); framework comparison, name origin, testimonials, roadmap (01-overview.md:170-246); top-level macro-component layout `.github/`, `burr/`, `burr-redirect/`, `docs/`, `examples/`, `scripts/`, `telemetry/`, `tests/`, `website/`, `top-level-files/` (01-overview.md:248-259)
