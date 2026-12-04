PDF: https://github.com/apache/burr (repo source; no PDF snapshot copied)

# apache/burr
Source: https://github.com/apache/burr
Kind: repo
Fetched: 2026-10-08T10:35:11.370645+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# apache/burr

Commit: 8161159148e9b9c795f683625d6721f2c955f9d8

## README

<!--
Licensed to the Apache Software Foundation (ASF) under one
or more contributor license agreements.  See the NOTICE file
distributed with this work for additional information
regarding copyright ownership.  The ASF licenses this file
to you under the Apache License, Version 2.0 (the
"License"); you may not use this file except in compliance
with the License.  You may obtain a copy of the License at

  http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing,
software distributed under the License is distributed on an
"AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
KIND, either express or implied.  See the License for the
specific language governing permissions and limitations
under the License.
-->



# <img src="https://github.com/user-attachments/assets/2ab9b499-7ca2-4ae9-af72-ccc775f30b4e" width=25 height=25/> Apache Burr (incubating)

<div>

[![Discord](https://img.shields.io/badge/Join-Burr_Discord-7289DA?logo=discord)](https://discord.gg/6Zy2DwP4f3)
[![Downloads](https://static.pepy.tech/badge/burr/month)](https://pepy.tech/project/burr)
![PyPI Downloads](https://static.pepy.tech/badge/burr)
[![GitHub Last Commit](https://img.shields.io/github/last-commit/apache/burr)](https://github.com/apache/burr/pulse)
[![X](https://img.shields.io/badge/follow-%40burr_framework-1DA1F2?logo=x&style=social)](https://twitter.com/burr_framework)
<a href="https://twitter.com/burr_framework" target="_blank">
  <img src="https://img.shields.io/badge/burr_framework-Follow-purple.svg?logo=X"/>
</a>

</div>

Apache Burr (incubating) makes it easy to develop applications that make decisions (chatbots, agents, simulations, etc...) from simple python building blocks.

Apache Burr works well for any application that uses LLMs, and can integrate with any of your favorite frameworks. Burr includes a UI that can track/monitor/trace your system in real time, along with
pluggable persisters (e.g. for memory) to save & load application state.

Link to [documentation](https://burr.apache.org/). Quick (<3min) video intro [here](https://www.loom.com/share/a10f163428b942fea55db1a84b1140d8?sid=1512863b-f533-4a42-a2f3-95b13deb07c9).
Longer [video intro & walkthrough](https://www.youtube.com/watch?v=rEZ4oDN0GdU). Blog post [here](https://blog.dagworks.io/p/burr-develop-stateful-ai-applications). Join discord for help/questions [here](https://discord.gg/6Zy2DwP4f3).



## Quick start

Install from `pypi`:

```bash
pip install "apache-burr[start]"
```

> [!NOTE]
> In version 0.43.0, the optional CLI included with `[start]`, `[learn]`, and
> `[cli]` requires Python 3.10+. Core library usage remains compatible with
> Python 3.9.

(see [the docs](https://burr.apache.org/getting_started/install/) if you're using poetry)

Then run the UI server:

```bash
burr
```

This will open up Burr's telemetry UI. It comes loaded with some default data so you can click around.
It also has a demo chat application to help demonstrate what the UI captures, enabling you to see things changing in
real-time. Hit the "Demos" side bar on the left and select `chatbot`. To chat it requires the `OPENAI_API_KEY`
environment variable to be set, but you can still see how it works if you don't have an API key set.

Next, start coding / running examples:

```bash
git clone https://github.com/apache/burr && cd burr/examples/hello-world-counter
python application.py
```

You'll see the counter example running in the terminal, along with the trace being tracked in the UI.
See if you can find it.

For more details see the [getting started guide](https://burr.apache.org/getting_started/simple-example/).



## How does Apache Burr work?

With Apache Burr you express your application as a state machine (i.e. a graph/flowchart).
You can (and should!) use it for anything in which you have to manage state, track complex decisions, add human feedback, or dictate an idempotent, self-persisting workflow.

The core API is simple -- the Burr hello-world looks like this (plug in your own LLM, or copy from [the docs](https://burr.apache.org/getting_started/simple-example/#build-a-simple-chatbot>) for _gpt-X_)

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

Apache Burr includes:

1. A (dependency-free) low-abstraction python library that enables you to build and manage state machines with simple python functions
2. A UI you can use to view execution telemetry for introspection and debugging
3. A set of integrations to make it easier to persist state, connect to telemetry, and integrate with other systems

![Burr at work](https://github.com/apache/burr/blob/main/chatbot.gif)



## What can you do with Apache Burr?

Apache Burr can be used to power a variety of applications, including:

1. [A simple gpt-like chatbot](https://github.com/apache/burr/tree/main/examples/multi-modal-chatbot)
2. [A stateful RAG-based chatbot](https://github.com/apache/burr/tree/main/examples/conversational-rag/simple_example)
3. [An LLM-based adventure game](https://github.com/apache/burr/tree/main/examples/llm-adventure-game)
4. [An interactive assistant for writing emails](https://github.com/apache/burr/tree/main/examples/email-assistant)

As well as a variety of (non-LLM) use-cases, including a time-series forecasting [simulation](https://github.com/apache/burr/tree/main/examples/simulation),
and [hyperparameter tuning](https://github.com/apache/burr/tree/main/examples/ml-training).

And a lot more!

Using hooks and other integrations you can (a) integrate with any of your favorite vendors (LLM observability, storage, etc...), and
(b) build custom actions that delegate to your favorite libraries (like [Apache Hamilton](https://github.com/apache/hamilton)).

Apache Burr will _not_ tell you how to build your models, how to query APIs, or how to manage your data. It will help you tie all these together
in a way that scales with your needs and makes following the logic of your system easy. Burr comes out of the box with a host of integrations
including tooling to build a UI in streamlit and watch your state machine execute.



## Start building

See the documentation for [getting started](https://burr.apache.org/getting_started/simple-example), and follow the example.
Then read through some of the concepts and write your own application!



## Comparison against common frameworks

While Apache Burr is attempting something (somewhat) unique, there are a variety of tools that occupy similar spaces:

| Criteria                                          | Apache Burr | Langgraph | temporal | Langchain | Superagent | Apache Hamilton |
| ------------------------------------------------- | :--: | :-------: | :------: | :-------: | :--------: | :------: |
| Explicitly models a state machine                 |  ✅  |    ✅     |    ❌    |    ❌     |     ❌     |    ❌    |
| Framework-agnostic                                |  ✅  |    ✅     |    ✅    |    ✅     |     ❌     |    ✅    |
| Asynchronous event-based orchestration            |  ❌  |    ❌     |    ✅    |    ❌     |     ❌     |    ❌    |
| Built for core web-service logic                  |  ✅  |    ✅     |    ❌    |    ✅     |     ✅     |    ✅    |
| Open-source user-interface for monitoring/tracing |  ✅  |    ❌     |    ❌    |    ❌     |     ❌     |    ✅    |
| Works with non-LLM use-cases                      |  ✅  |    ❌     |    ❌    |    ❌     |     ❌     |    ✅    |



## Why the name Burr?

Apache Burr is named after [Aaron Burr](https://en.wikipedia.org/wiki/Aaron_Burr), founding father, third VP of the United States, and murderer/arch-nemesis of [Alexander Hamilton](https://en.wikipedia.org/wiki/Alexander_Hamilton).
What's the connection with (Apache) Hamilton? We imagine a world in which Burr and Hamilton lived in harmony and saw through their differences to better the union. Originally Apache Burr was built as a _harness_ to handle state between executions of Apache Hamilton DAGs (because DAGs don't have cycles),
but realized that it has a wide array of applications and decided to release it more broadly.



# Testimonials

> "After evaluating several other obfuscating LLM frameworks, their elegant yet comprehensive state management solution proved to be the powerful answer to rolling out robots driven by AI decision-making."

**Ashish Ghosh**
*CTO, Peanut Robotics*


> "Of course, you can use it [LangChain], but whether it's really production-ready and improves the time from 'code-to-prod' [...], we've been doing LLM apps for two years, and the answer is no [...] All these 'all-in-one' libs suffer from this [...]. Honestly, take a look at Burr. Thank me later."

**Reddit user cyan2k**
*LocalLlama, Subreddit*


> "Using Burr is a no-brainer if you want to build a modular AI application. It is so easy to build with, and I especially love their UI which makes debugging a piece of cake. And the always-ready-to-help team is the cherry on top."

**Ishita**
*Founder, Watto.ai*


> "I just came across Burr and I'm like WOW, this seems like you guys predicted this exact need when building this. No weird esoteric concepts just because it's AI."

**Matthew Rideout**
*Staff Software Engineer, Paxton AI*


> "Burr's state management part is really helpful for creating state snapshots and building debugging, replaying, and even evaluation cases around that."

**Rinat Gareev**
*Senior Solutions Architect, Provectus*

> "I have been using Burr over the past few months, and compared to many agentic LLM platforms out there (e.g. LangChain, CrewAi, AutoGen, Agency Swarm, etc), Burr provides a more robust framework for designing complex behaviors."

**Hadi Nayebi**
*Co-founder, CognitiveGraphs*

> "Moving from LangChain to Burr was a game-changer!
> - **Time-Saving**: It took me just a few hours to get started with Burr, compared to the days and weeks I spent trying to navigate LangChain.
> - **Cleaner Implementation**: With Burr, I could finally have a cleaner, more sophisticated, and stable implementation. No more wrestling with complex codebases.
> - **Team Adoption**: I pitched Burr to my teammates, and we pivoted our entire codebase to it. It's been a smooth ride ever since."

**Aditya K.**
*DS Architect, TaskHuman*



## Roadmap

While Apache Burr is stable and well-tested, we have quite a few tools/features on our roadmap!
1. FastAPI integration + hosted deployment -- make it really easy to get Apache Burr in an app in production without thinking about REST APIs
2. Various efficiency/usability improvements for the core library (see [planned capabilities](https://burr.apache.org/concepts/planned-capabilities/) for more details). This includes:
   1. First-class support for retries + exception management
   2. More integration with popular frameworks (LCEL, LLamaIndex, Apache Hamilton, etc...)
   3. Capturing & surfacing extra metadata, e.g. annotations for particular point in time, that you can then pull out

... (truncated, 2231 more characters)

## pyproject.toml

```
# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

[build-system]
requires = ["flit_core >=3.2,<4"]
build-backend = "flit_core.buildapi"

[project]
name = "apache-burr"
version = "0.43.0"
dependencies = [] # yes, there are none
requires-python = ">=3.9"
authors = [
  {name = "Elijah ben Izzy", email = "elijah@apache.org"},
  {name = "Stefan Krawczyk", email = "stefan@apache.org"},
]
maintainers = [
  {name = "Elijah ben Izzy", email = "elijah@apache.org"},
  {name = "Stefan Krawczyk", email = "stefan@apache.org"},
  {name = "Jernej Frank", email = "jernejfrank@apache.org"},
  {name = "André Ahlert", email = "andre@aex.partners"},
]
description = "Apache Burr (incubating) makes it easy to develop applications that make decisions (chatbots, agents, simulations, etc...) from simple python building blocks."
readme = "README.md"
license-files = ["LICENSE-wheel", "NOTICE", "DISCLAIMER"]
keywords = ["mlops", "data", "state-machine", "llmops"]
classifiers = [
  "Development Status :: 4 - Beta",
  "Programming Language :: Python"
]

[project.optional-dependencies]
streamlit = [
  "streamlit",
  "graphviz",
  "matplotlib",
  "sf-hamilton",
]

hamilton = [
  "sf-hamilton"
]

graphviz = [
  "graphviz"
]

aiosqlite = [
  "aiosqlite"
]

asyncpg = [
  "asyncpg"
]

postgresql = [
  "psycopg2-binary"
] # leaving it here for backwards compatibility

psycopg2 = [
  "psycopg2-binary"
]

pymongo = [
  "pymongo"
]

redis = [
  "redis"
]

release = [
  "jinja2",
]

tests = [
  "pytest",
  "pytest-asyncio",
  "apache-burr[graphviz]",
  "apache-burr[hamilton]",
  "langchain_core",
  "langchain_community",
  "pandas",
  "pydantic[email]>=2.0",
  "pyarrow",
  "apache-burr[aiosqlite]",
  "apache-burr[asyncpg]",
  "apache-burr[psycopg2]",
  "apache-burr[pymongo]",
  "apache-burr[redis]",
  "apache-burr[opentelemetry]",
  "apache-burr[langfuse]",
  "apache-burr[haystack]",
  "apache-burr[ray]"
]

documentation = [
  "apache-burr[tests]",
  "apache-burr[bedrock]",
  "sphinx<9",
  "sphinx-autobuild",
  "myst-nb",
  "furo",
  "sphinx-sitemap",
  "sphinx-toolbox",
  "apache-burr[aiosqlite]",
  "apache-burr[asyncpg]",
  "apache-burr[psycopg2]",
  "apache-burr[pymongo]",
  "apache-burr[redis]",
  "apache-burr[ray]",
  "apache-burr[streamlit]",
  "sphinxcontrib-googleanalytics"
]

tracking-client = [
  "pydantic>=2.0"
]

tracking-client-s3 = [
  "apache-burr[tracking-client]",
  "boto3"
]

bedrock = [
  "boto3"
]

tracking-server-s3 = [
  "aerich",
  "aiobotocore",
  "fastapi",
  "tortoise-orm[accel, asyncmy]",
  "apache-burr[tracking-server]",
  "typing-inspect"
]

tracking-server = [
  "click",
  "fastapi",
  "uvicorn",
  "pydantic>=2.0",
  "pydantic-settings",
  "fastapi-pagination",
  "fastapi-utils",
  "aiofiles",
  "requests",
  "jinja2",
  "openai", # temporary for the demo, we will likely remove
  "typing-inspect",
]

pydantic = [
  "pydantic>=2.0"
]

haystack = [
  "haystack-ai"
]

cli = [
  "loguru",
  "click",
  "requests"
]

tracking = [
  "apache-burr[tracking-client]",
  "apache-burr[tracking-server]",
]

learn = [
  "apache-burr[tracking,streamlit,graphviz,hamilton,cli,inappexamples]"
]

start = [
  "apache-burr[learn]"
]
inappexamples  = [
  "opentelemetry-api",
  "opentelemetry-sdk",
  'opentelemetry-instrumentation-openai',
  'tavily-python',
]

# All the bloatware from various LLM demos
# In the future most people will be relying on simple APIs, not this
# But its good for demos!
# TODO -- fill this up with whatever is needed for the demos, it's not complete
examples = [
  "langchain",
  "langchain-community",
  "langchain-openai",
  "apache-burr[inappexamples]"
]

# just install everything for developers
developer = [
  "apache-burr[streamlit]",
  "apache-burr[graphviz]",
  "apache-burr[tracking]",
  "apache-burr[tests]",
  "apache-burr[documentation]",
  "apache-burr[examples]",
  "build",
  "twine",
  "pre-commit",
  "tomli; python_version < '3.11'",
]

opentelemetry = [
  "opentelemetry-api",
  "opentelemetry-sdk",
]

langfuse = [
  "langfuse>=3.0.0",
  "apache-burr[opentelemetry]",
]

ray = [
  "ray[default]"
]

[tool.aerich]
tortoise_orm = "burr.tracking.server.s3.settings.TORTOISE_ORM"
location = "./burr/tracking/server/s3/migrations"
src_folder = "./."
[project.urls]
Homepage = "https://github.com/apache/burr"
Documentation = "https://github.com/apache/burr"
Repository = "https://github.com/apache/burr"
"Bug Tracker" = "https://github.com/apache/burr"

[project.scripts]
burr = "burr.cli.__main__:cli_run_server"
burr-demo = "burr.cli.__main__:cli_demo_server"
burr-admin-server = "burr.cli.__main__:cli_run_server"
burr-admin-publish = "burr.cli.__main__:cli_build_and_publish"
burr-admin-build-ui = "burr.cli.__main__:cli_build_ui"
burr-admin-generate-demo-data = "burr.cli.__main__:cli_generate_demo_data"
burr-test-case = "burr.cli.__main__:cli_test_case"

[dependency-groups]
dev = [
  "apache-burr[cli]",
  "flit",
]

[tool.flit.module]
name = "burr"


[tool.flit.sdist]
include = [
  "LICENSE",
  "NOTICE",
  "DISCLAIMER",
  "LICENSE-wheel",
  "scripts/**",
  "telemetry/ui/**",
  "examples/__init__.py",
  "examples/email-assistant/**",
  "examples/multi-modal-chatbot/**",
  "examples/streaming-fastapi/**",
  "examples/deep-researcher/**",
  "examples/hello-world-counter/**",
]
exclude = [
  # burr-redirect: non-ASF PyPI redirect package, not part of the ASF source release.
  "burr-redirect/**",
  "telemetry/ui/node_modules/**",
  "telemetry/ui/build/**",
  "telemetry/ui/dist/**",
  "telemetry/ui/.cache/**",
  "telemetry/ui/.next/**",
  "**/__pycache__/**",
  "**/*.pyc",
  ".git/**",
  ".github/**",
  "docs/**",
  "website/**",
  # Exclude VCS and system files
  ".gitignore",
  ".gitmodules",
  "**/.gitignore",
  "**/.DS_Store",
  # Exclude unwanted examples - flit auto-includes examples/ as a package because of __init__.py,
  # and exclude patterns take precedence over include patterns. We must explicitly exclude each
  # unwanted example directory. Only email-assistant, multi-modal-chatbot, streaming-fastapi,
  # and deep-researcher should be included (see include list above).
  # NOTE: If you add/remove examples, update this list AND tests/test_release_config.py
  "examples/README.md",
  "examples/validate_examples.py",
  "examples/fastapi_mount_example.py",
  "examples/adaptive-crag/**",
  "examples/conversational-rag/**",
  "examples/custom-serde/**",
  "examples/deployment/**",
  "examples/hamilton-integration/**",
  "examples/haystack-integration/**",
  "examples/image-telephone/**",
  "examples/instructor-gemini-flash/**",
  "examples/integrations/**",
  "examples/llm-adventure-game/**",
  "examples/ml-training/**",
  "examples/multi-agent-collaboration/**",
  "examples/openai-compatible-agent/**",
  "examples/opentelemetry/**",
  "examples/other-examples/**",
  "examples/parallelism/**",
  "examples/pytest/**",
  "examples/rag-lancedb-ingestion/**",
  "examples/ray/**",
  "examples/recursive/**",
  "examples/simple-chatbot-intro/**",
  "examples/simulation/**",
  "examples/streaming-overview/**",
  "examples/talks/**",
  "examples/templates/**",
  "examples/test-case-creation/**",
  "examples/tool-calling/**",
  "examples/tracing-and-spans/**",
  "examples/typed-state/**",
  "examples/web-server/**",
  "examples/youtube-to-social-medi

... (truncated, 14 more characters)
```

## setup.cfg

```
# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

[flake8]
max-line-length = 100
exclude = build/,.git/,venv/
ignore =
    # whitespace before ':'
    E203,
    # module level import not at top of file
    E402,
    # line too long
    E501,
    # line break before binary operator
    W503,
    # invalid escape sequence
    W605

[isort]
known_first_party=hamilton
known_local_folder=tests

```

## Top-level layout

- .asf.yaml (~92 lines)
- .github/ (dir, 16 files, ~1833 lines)
- .gitignore (~207 lines)
- .htaccess (~36 lines)
- .pre-commit-config.yaml (~89 lines)
- .rat-excludes (~96 lines)
- .style.yapf (~40 lines)
- burr/ (dir, 153 files, ~24087 lines)
- burr-redirect/ (dir, 5 files, ~310 lines)
- burr_logo.png (~0 lines)
- burr_logo.svg (~102 lines)
- chatbot.gif (~0 lines)
- CONTRIBUTING.rst (~108 lines)
- DISCLAIMER (~10 lines)
- docs/ (dir, 114 files, ~11588 lines)
- examples/ (dir, 306 files, ~48666 lines)
- LICENSE (~282 lines)
- LICENSE-sdist (~228 lines)
- LICENSE-wheel (~1019 lines)
- NOTICE (~5 lines)
- pyproject.toml (~341 lines)
- README.md (~265 lines)
- scripts/ (dir, 11 files, ~4590 lines)
- setup.cfg (~35 lines)
- telemetry/ (dir, 116 files, ~39524 lines)
- tests/ (dir, 46 files, ~15737 lines)
- website/ (dir, 38 files, ~14872 lines)

