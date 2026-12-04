[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` tree is the Sphinx/Furo source collection backing the published Burr docs site, organized diataxis-style into getting-started, concepts, reference, examples, UI, and contributing sections.
## Key points
- Builds with Sphinx via `Makefile`/`make.bat` routing unknown targets to `sphinx-build -M $@ "$(SOURCEDIR)" "$(BUILDDIR)"` with `SOURCEDIR = .` and `BUILDDIR = _build` (05-docs.md:31-45).
- Configures Sphinx in `docs/conf.py` with `project = "Apache Burr"`, `html_theme = "furo"`, `templates_path = ["_templates"]`, and `extensions` for `autodoc`, `autosummary`, `myst_nb`, `sitemap`, and `collapse` (05-docs.md:3797-3815).
- Follows a diataxis layout per `README-internal.md`: tutorials in `getting_started`, how-to guides as repo examples, references in `reference`, explanations in `concepts` (05-docs.md:72-77).
- Roots navigation in `docs/index.rst` (includes `main.rst`) with hidden toctrees for `getting_started/index`, `ui/index`, `examples/index`, `concepts/index`, `reference/index`, `contributing/index`, `ecosystem`, plus `asf/index` and external RESOURCES links (05-docs.md:7926-7954).
- Documents install extras in `getting_started/install.rst`, recommending `pip install "apache-burr[start]"` for UI/tracking/server and enumerating `cli`, `developer`, `documentation`, `examples`, `graphviz`, `hamilton`, `haystack`, `learn`, `opentelemetry`, `postgresql`, `pydantic`, `redis`, `tracking`, `tracking-client`, `tracking-server`, `bedrock` and S3 variants (05-docs.md:7361-7525).
- Exposes API reference as `autoclass`/`automodule`/`autofunction` pages plus an integrations toctree (`hamilton`, `streamlit`, `opentelemetry`, `traceloop`, `langfuse`, `langchain`, `pydantic`, `haystack`, `ray`, `bedrock`) and a persister matrix over SQLite/PostgreSQL/Redis/MongoDB sync/async backends (05-docs.md:8421-8435) (05-docs.md:8656-8668) (05-docs.md:9166-9179).
- Covers the telemetry UI separately under `ui/` with a Projects > Applications > Steps data model, `pip install "apache-burr[start]"` + `burr` quickstart on port `7241`, `with_tracker` wiring, `mount_burr_ui(app, path="/burr")` embedding, and `%burr_ui` notebook magic (05-docs.md:9747-9759) (05-docs.md:9645-9673) (05-docs.md:9585-9595) (05-docs.md:9797-9822).
---
## Build config and site chrome
Sphinx build entry points (05-docs.md:31-45) (05-docs.md:8084-8105):
```makefile
SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = .
BUILDDIR      = _build
# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
```
`docs/conf.py` project/theme/static setup, verbatim (05-docs.md:3797-3848):
```python
project = "Apache Burr"
copyright = "The Apache Software Foundation, Licensed under the Apache License, Version 2.0."
author = "Apache Burr PMC"
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "myst_nb",
    "sphinx_sitemap",
    "sphinx_toolbox.collapse",
]
templates_path = ["_templates"]
html_theme = "furo"
html_static_path = ["_static"]
html_favicon = "_static/favicon.ico"
html_css_files = ["custom.css", "testimonials.css"]
html_title = "Apache Burr"
html_logo = "_static/burr_logo.svg"
nb_execution_mode = "off"
autodoc_typehints_format = "short"
python_maximum_signature_line_length = 100
python_use_unqualified_type_names = True
```
`html_theme_options` sets `source_repository`, `source_branch`, `source_directory`, announcement colors, and an Apache-incubator `footer_icons` footer (05-docs.md:3826-3846). The footer HTML itself is defined as `apache_footer` with `apache-incubator-logo`, `apache-notice`, and `apache-copyright` divs (05-docs.md:3785-3795). Sitemap base URL switches on branch, verbatim (05-docs.md:3857-3865):
```python
GIT_BRANCH_OUTPUT = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"])
current_branch = GIT_BRANCH_OUTPUT.decode().strip()
if current_branch == "main":
    html_baseurl = "https://burr.apache.org/docs/"
else:
    html_baseurl = "https://burr.staged.apache.org/docs/"
html_extra_path = ["robots.txt"]
```
`docs/robots.txt`, verbatim (05-docs.md:9545-9547):
```text
User-agent: *
Sitemap: https://burr.apache.org/en/latest/sitemap.xml
```
`docs/_templates/page.html` extends `!page.html`, injects Matomo (`setDoNotTrack`, `disableCookies`, `trackPageView`, `enableLinkTracking`, tracker `https://analytics.apache.org/`, `setSiteId '86'`) and rewrites `.sidebar-brand` href to `/` on `DOMContentLoaded` (05-docs.md:286-314). `docs/_static/custom.css` enables `.highlight pre` wrapping, styles `.apache-footer`, `.sidebar-brand`, and light/dark `.apache-incubator-logo` filters (05-docs.md:107-189). `docs/_static/testimonials.css` defines `.testimonial-container` / `.testimonial-card` / `.testimonial-photo` / `.testimonial-content` layout (05-docs.md:214-261).

## Root navigation and ecosystem
`docs/index.rst` includes `main.rst`, then hidden toctrees for `getting_started/index`, `ui/index`, `examples/index`, `concepts/index`, `reference/index`, `contributing/index`, `ecosystem`, plus `asf/index` and RESOURCES (Blog, Discord, GitHub, Twitter) links (05-docs.md:7926-7954). `docs/main.rst` welcomes readers to "Apache Burr (Incubating)'s documentation" and splits it into three paths: `:ref:`getting started <gettingstarted>`, `:ref:`concepts <concepts>`, `:ref:`reference <reference>`, plus bug-report/star requests and a raw-HTML testimonials block (05-docs.md:7983-8012). `docs/ecosystem.rst` tabulates integrations by group — LLM/AI frameworks, orchestration/dataflows, distributed computing, state persistence, vector stores, observability, data validation/serialization, web/API — with Description and Documentation columns (05-docs.md:4309-4487). `docs/asf/index.rst` lists Foundation, License, Events, Privacy, Security, Sponsorship, Thanks, and Code of Conduct links (05-docs.md:346-368).

## Getting started
`docs/getting_started/index.rst` toctree is `why-burr`, `install`, `simple-example`, `up-next` (05-docs.md:7326-7332). `install.rst` states "Burr itself requires no dependencies. Every *extra*/*plugin* is an additional install target" and recommends `pip install "apache-burr[start]"` for "tools to visualize, track, and interact with the UI", runnable via `burr` (05-docs.md:7361-7371). It notes "In version 0.43.0, the optional CLI requires Python 3.10 or newer. The core Burr library remains compatible with Python 3.9" (05-docs.md:7373-7376), and gives a poetry workaround installing `loguru "apache-burr[tracking-client,tracking-server,streamlit,graphviz,hamilton]"` (05-docs.md:7378-7384).

| Extra | Purpose stated in `install.rst` |
|---|---|
| `apache-burr` (bare) | Framework only, zero other dependencies (05-docs.md:7392-7398) |
| `[cli]` | Run the `burr --help` CLI (05-docs.md:7400-7404) |
| `[developer]` | Local development dependencies (05-docs.md:7406-7410) |
| `[documentation]` | Build the documentation (05-docs.md:7412-7416) |
| `[examples]` | Example dependencies (05-docs.md:7418-7422) |
| `[graphviz]` | Visualize the graph (05-docs.md:7425-7429) |
| `[hamilton]` / `[haystack]` | Hamilton / Haystack integrations (05-docs.md:7431-7441) |
| `[learn]` / `[start]` | UI + CLI + demos; equivalent to each other (05-docs.md:7443-7477) |
| `[opentelemetry]` / `[postgresql]` / `[pydantic]` / `[redis]` | OpenTelemetry / PostgreSQL / Pydantic / Redis support (05-docs.md:7449-7471) |
| `[streamlit]` / `[tests]` | Streamlit / unit-test dependencies (05-docs.md:7479-7489) |
| `[tracking]`, `[tracking-client]`, `[tracking-client-s3]`, `[tracking-server]`, `[tracking-server-s3]` | Filesystem vs S3 tracking client/server splits (05-docs.md:7491-7519) |
| `[bedrock]` | Pulls `boto3` for `BedrockAction` / `BedrockStreamingAction` (05-docs.md:7521-7525) |

`simple-example.rst` builds a two-action chatbot with `@action(reads=[], writes=["prompt", "chat_history"]) def human_input(state: State, prompt: str)` and `@action(reads=["chat_history"], writes=["response", "chat_history"]) def ai_response(state: State)`, wired via `ApplicationBuilder().with_actions(...).with_transitions(("human_input", "ai_response"), ("ai_response", "human_input")).with_state(chat_history=[]).with_entrypoint("human_input")` and run with `app.run(halt_after=["ai_response"], inputs={"prompt": "Who was Aaron Burr?"})`, visualized with `app.visualize("./graph", format="png")` (05-docs.md:7601-7677).

## Concepts
`docs/concepts/index.rst` toctree, verbatim order (05-docs.md:1412-1433): `overview`, `sdlc`, `actions`, `state`, `state-machine`, `human-in-the-loop`, `transitions`, `tracking`, `s3-tracking-aws`, `state-persistence`, `serde`, `streaming-actions`, `state-typing`, `hooks`, `additional-visibility`, `parallelism`, `recursion`, `sync-vs-async`, `planned-capabilities`. `overview.rst` ("Cheat Sheet") defines Application (control flow, persistence, telemetry, plugins), actions + transitions, immutable `State` (`state.update(key=value)`), and lifecycle `hooks` (05-docs.md:1462-1467). `actions.rst` documents function (`@action(reads=[...], writes=[...])`, `.bind(...)`, `__context: ApplicationContext` with `app_id`/`partition_key`/`sequence_id`/`action_name`) vs class (`reads`, `run`, `writes`, `update`, `inputs`) APIs plus `halt_before`/`halt_after` inputs and action tags (05-docs.md:401-465) (05-docs.md:521-534) (05-docs.md:545-650) (05-docs.md:659-706). `human-in-the-loop.rst` states "The person stays outside the graph", stopping with `run(halt_before=["human_step"])` and resuming with `inputs`, with `halt_before` winning over `halt_after` and `run` executing at least one action (05-docs.md:1127-1165). `hooks.rst` documents subclassing lifecycle hooks and passing them via `ApplicationBuilder.with_hooks(PrintLnHook())`, with `PreRunStepHook`/`PostRunStepHook` (`pre_run_step(*, state, action)`, `post_run_step(*, state, action, result, sequence_id, exception)`) (05-docs.md:1036-1081). `additional-visibility.rst` documents `__tracer: TracerFactory` spans (`with __tracer('create_prompt')`), `log_attributes`/`log_attributes`, `@trace` decorator, and `with_tracker(tracker, use_otel_tracing=True)` with `OpenAIInstrumentor().instrument()` quickstart (05-docs.md:746-779) (05-docs.md:790-832) (05-docs.md:879-911) (05-docs.md:951-994).

## Reference (incl. integrations)
`docs/reference/index.rst` toctree: `application`, `actions`, `state`, `serde`, `persister`, `conditions`, `tracking`, `visibility`, `lifecycle`, `parallelism`, `typing`, `integrations/index`, and declares "Anything in here is part of the public (semantically versioned) API, unless marked otherwise" (05-docs.md:8417-8435). `integrations/index.rst` toctree: `hamilton`, `streamlit`, `opentelemetry`, `traceloop`, `langfuse`, `langchain`, `pydantic`, `haystack`, `ray`, `bedrock` (05-docs.md:8656-8668). Notable integration parameters, verbatim: `BedrockAction`/`BedrockStreamingAction` accept `model_id`, `input_mapper`, `reads`/`writes`, `region`, `max_retries`, `client`, `guardrail_id` + required `guardrail_version`, `inference_config`, requiring `bedrock:InvokeModel` (+ `bedrock:InvokeModelWithResponseStream` for streaming) and `pip install "apache-burr[bedrock]"` (05-docs.md:8469-8518); `LangfuseBridge()` is added via `.with_hooks(LangfuseBridge())` with `LANGFUSE_PUBLIC_KEY`/`LANGFUSE_SECRET_KEY`/`LANGFUSE_HOST` and `pip install "apache-burr[langfuse]"` (05-docs.md:8746-8768); Hamilton exposes `Hamilton`, `from_state`, `from_value`, `update_state`, `append_state` (05-docs.md:8582-8592); Streamlit exposes `AppState`, `load_state_from_log_file`, `get_state`, `update_state`, `render_state_machine`, `render_action`, `render_state_results`, `set_slider_to_current`, `render_explorer` (05-docs.md:8939-8956).

| Persister table in `reference/persister.rst` (05-docs.md:9166-9179) | Sync lib | Async lib |
|---|---|---|
| SQLite (`SQLitePersister` / `AsyncSQLitePersister`) | `sqlite3` | `aiosqlite` |
| PostgreSQL (`PostgreSQLPersister` / `AsyncPostgreSQLPersister`) | `psycopg2` | `asyncpg` |
| Redis (`RedisBasePersister` / `AsyncRedisBasePersister`) | `redis` | `redis.asyncio` |
| MongoDB (`MongoDBBasePersister`, no async) | `pymongo` | ❌ |

Custom persisters implement `BaseStatePersister`/`AsyncBaseStatePersister` (combining `BaseStateLoader` + `BaseStateSaver`); serde uses `serialize` (singledispatch) + `deserialize` keyed by `burr.core.serde.KEY`, with LangChain/pandas/pickle/pydantic out-of-box modules (05-docs.md:9185-9230) (05-docs.md:9332-9372).

## Examples, UI, and contributing
`docs/examples/index.rst` ("Cookbook") defers to the GitHub `examples` directory and toctrees `simple/index`, `chatbots/index`, `agents/index`, `deployment/index`, `guardrails/index`, `data-science/index` (05-docs.md:6485-6498). In-chunk example docs include agent-pattern templates (`multi_modal_agent.py`), chatbot/deployment/guardrails/data-science index stubs, and executed notebooks (`basic-chatbot.ipynb`, `gpt-like-chatbot.ipynb`, `rag-chatbot-hamilton.ipynb`, `choose-your-own-adventure.ipynb`, `counter.ipynb`, `cowsay.ipynb`) plus `ml_training.md`/`simulation.md` (05-docs.md:4519-4630) (05-docs.md:5198-5232) (05-docs.md:5608-6042) (05-docs.md:6152-6456). `ui/index.rst` ("Burr UI") defines Projects (`project` arg to `with_tracker`) > Applications (`app_id` runs/traces) > Steps (state/inputs/results per action) and toctrees `getting-started`, `notebook`, `deployment` (05-docs.md:9747-9759). `ui/deployment.rst` embeds via `mount_burr_ui(app, path="/burr")` from `burr.tracking.server.run` and offers local-filesystem vs S3 backends (05-docs.md:9585-9607); `ui/notebook.rst` launches via `%load_ext burr.integrations.notebook` + `%burr_ui` (port `7241`), with `output.serve_kernel_port_as_window/iframe(7241)` on Colab (05-docs.md:9797-9822). `contributing/index.rst` toctrees `setup`, `iterating`, `architecture`, `contributing` (05-docs.md:4072-4078); `iterating.rst` gives `python -m pytest tests/`, `BURR_SERVE_STATIC=false burr-admin-server --no-open --dev-mode` / `uvicorn burr.tracking.server.run:app --port 7241 --reload`, `npm install`/`npm run start` in `telemetry/ui`, `burr-admin-build-ui`, and `sphinx-autobuild -b dirhtml -W -E -T --watch docs/ -a docs /tmp/mydocs` (05-docs.md:4111-4178). `make_testimonials.py` defines `card_template` with `{user_quote}`/`{user_name}`/`{user_title}, {user_company}` and a `testimonials` list printed via `card_template.format(**testimonial)` (05-docs.md:8135-8210).

Truncated in-chunk sources (contents beyond the shown excerpt were not used): `docs/concepts/actions.rst` (05-docs.md:707), `docs/concepts/additional-visibility.rst` (05-docs.md:1001), `docs/concepts/parallelism.rst` (05-docs.md:1724), `docs/concepts/state-persistence.rst` (05-docs.md:2853), `docs/examples/chatbots/basic-chatbot.ipynb` (05-docs.md:4945), `docs/examples/chatbots/gpt-like-chatbot.ipynb` (05-docs.md:5195), `docs/examples/chatbots/rag-chatbot-hamilton.ipynb` (05-docs.md:5605), `docs/examples/simple/choose-your-own-adventure.ipynb` (05-docs.md:6737), `docs/examples/simple/cowsay.ipynb` (05-docs.md:7257).

**Covers:** `docs/Makefile`, `docs/make.bat`, `docs/conf.py`, `docs/_templates/page.html`, `docs/_static/custom.css`, `docs/_static/testimonials.css`, `docs/robots.txt`, `docs/README-internal.md`, `docs/index.rst`, `docs/main.rst`, `docs/ecosystem.rst`, `docs/asf/index.rst` (05-docs.md:6-368) (05-docs.md:3756-3866) (05-docs.md:7904-8073); `docs/getting_started/index.rst`, `install.rst`, `simple-example.rst`, `up-next.rst`, `why-burr.rst` (05-docs.md:7296-7903); `docs/concepts/` (`index`, `overview`, `actions`, `additional-visibility`, `hooks`, `human-in-the-loop`, `parallelism`, `planned-capabilities`, plus `recursion`/`s3-tracking-aws`/`sdlc`/`serde`/`state-machine`/`state-persistence`/`state-typing`/`state`/`streaming-actions`/`sync-vs-async`/`tracking`/`transitions` stubs in toctree) (05-docs.md:371-3754); `docs/reference/` + `integrations/` (05-docs.md:8213-9540); `docs/examples/` (05-docs.md:4490-7294); `docs/ui/` (05-docs.md:9550-9823); `docs/contributing/` + `make_testimonials.py` (05-docs.md:3868-4276) (05-docs.md:8115-8211)
