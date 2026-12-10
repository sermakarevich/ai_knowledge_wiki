PDF: https://github.com/langflow-ai/langflow
# langflow-ai/langflow
Source: https://github.com/langflow-ai/langflow
Kind: repo
Fetched: 2026-10-08T12:52:31.421030+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# langflow-ai/langflow

Commit: 504c02fc47e76087b82b0e7cbe4186e9cdd916d4

## README

<!-- markdownlint-disable MD030 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/static/img/langflow-logo-color-blue-bg.svg">
  <img src="./docs/static/img/langflow-logo-color-black-solid.svg" alt="Langflow logo">
</picture>

[![Release Notes](https://img.shields.io/github/release/langflow-ai/langflow?style=flat-square)](https://github.com/langflow-ai/langflow/releases)
[![PyPI - License](https://img.shields.io/badge/license-MIT-orange)](https://opensource.org/licenses/MIT)
[![PyPI - Downloads](https://img.shields.io/pypi/dm/langflow?style=flat-square)](https://pypistats.org/packages/langflow)
[![Twitter](https://img.shields.io/twitter/url/https/twitter.com/langflow-ai.svg?style=social&label=Follow%20%40Langflow)](https://twitter.com/langflow_ai)
[![YouTube Channel](https://img.shields.io/youtube/channel/subscribers/UCn2bInQrjdDYKEEmbpwblLQ?label=Subscribe)](https://www.youtube.com/@Langflow)
[![Discord Server](https://img.shields.io/discord/1116803230643527710?logo=discord&style=social&label=Join)](https://discord.gg/EqksyE2EX9)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/langflow-ai/langflow)

[Langflow](https://langflow.org) is a powerful platform for building and deploying AI-powered agents and workflows. It provides developers with both a visual authoring experience and built-in API and MCP servers that turn every workflow into a tool that can be integrated into applications built on any framework or stack. Langflow comes with batteries included and supports all major LLMs, vector databases and a growing library of AI tools.



## ✨ Highlight features

- **Visual builder interface** to quickly get started and iterate.
- **Source code access** lets you customize any component using Python.
- **Interactive playground** to immediately test and refine your flows with step-by-step control.
- **Multi-agent orchestration** with conversation management and retrieval.
- **Deploy as an API** or export as JSON for Python apps.
- **Deploy as an MCP server** and turn your flows into tools for MCP clients.
- **Observability** with LangSmith, LangFuse and other integrations.
- **Enterprise-ready** security and scalability.



## 🖥️  Langflow Desktop

Langflow Desktop is the easiest way to get started with Langflow. All dependencies are included, so you don't need to manage Python environments or install packages manually.
Available for Windows and macOS.

[📥 Download Langflow Desktop](https://www.langflow.org/desktop)



### Install locally (recommended)

Requires Python 3.10–3.14 and [uv](https://docs.astral.sh/uv/getting-started/installation/) (recommended package manager).

#### Install

From a fresh directory, run:
```shell
uv pip install langflow -U
```

The latest Langflow package is installed.
For more information, see [Install and run the Langflow OSS Python package](https://docs.langflow.org/get-started-installation#install-and-run-the-langflow-oss-python-package).

#### Run

To start Langflow, run:
```shell
uv run langflow run
```

Langflow starts at http://127.0.0.1:7860.

That's it! You're ready to build with Langflow! 🎉



### Run from source
If you've cloned this repository and want to contribute, run this command from the repository root:
```shell
make run_cli
```
For more information, see [DEVELOPMENT.md](./DEVELOPMENT.md).



### Docker
Start a Langflow container with default settings:
```shell
docker run -p 7860:7860 langflowai/langflow:latest
```
Langflow is available at http://localhost:7860/.
For configuration options, see the [Docker deployment guide](https://docs.langflow.org/deployment-docker).



## 🛡️ Security

For security information, see our [Security Policy](./SECURITY.md).



## 🚀 Deployment

Langflow is completely open source and you can deploy it to all major deployment clouds. To learn how to deploy Langflow, see our [Langflow deployment guides](https://docs.langflow.org/deployment-overview).



## 👋 Contribute

We welcome contributions from developers of all levels. If you'd like to contribute, please check our [contributing guidelines](./CONTRIBUTING.md) and help make Langflow more accessible.

---

[![Star History Chart](https://api.star-history.com/svg?repos=langflow-ai/langflow&type=Timeline)](https://star-history.com/#langflow-ai/langflow&Date)

## pyproject.toml

```
[project]
name = "langflow"
version = "1.12.5"
description = "A Python package with a built-in web application"
requires-python = ">=3.10,<3.15"
license = "MIT"
keywords = ["nlp", "langchain", "openai", "gpt", "gui"]
readme = "README.md"
maintainers = [
    { name = "Carlos Coelho", email = "carlos@langflow.org" },
    { name = "Cristhian Zanforlin", email = "cristhian.lousa@gmail.com" },
    { name = "Gabriel Almeida", email = "gabriel@langflow.org" },
    { name = "Lucas Eduoli", email = "lucaseduoli@gmail.com" },
    { name = "Otávio Anovazzi", email = "otavio2204@gmail.com" },
    { name = "Rodrigo Nader", email = "rodrigo@langflow.org" },
    { name = "Italo dos Anjos", email = "italojohnnydosanjos@gmail.com" },
]
# Define your main dependencies here
dependencies = [
    "langflow-base~=1.12.0",
    "oauthlib>=4.0.0,<5.0.0",  # CVE-2026-49264, CVE-2026-49265
    # langflow-extensions:bundle-deps-start
    # Release coordination: langflow declares BOUNDED ranges (>=A,<B) for every
    # curated lfx-* package, never exact pins -- exact pins in reusable library
    # metadata create resolver conflicts for downstreams that depend on a
    # different version. Exact pins for reproducibility live in uv.lock and the
    # release-build manifests. Partner bundles follow their own 0.1.x cadence
    # (bound <1.0.0). The lfx-bundles metapackage stays opt-in and is not a
    # default langflow dependency.
    # The cross-bundle CI matrix verifies these ranges resolve together across
    # the supported lfx axis.
    "lfx-ibm>=0.2.5,<1.0.0",
    "lfx-docling>=0.1.7,<1.0.0",
    "lfx-datastax>=0.1.9,<1.0.0",
    "lfx-toolguard>=0.1.2,<1.0.0",
    "lfx-openai>=0.1.5,<1.0.0",
    "lfx-anthropic>=0.1.7,<1.0.0",
    "lfx-azure>=0.1.0,<1.0.0",
    "lfx-ollama>=0.1.1,<1.0.0",
    "lfx-amazon>=0.1.7,<1.0.0",
    "lfx-cohere>=0.1.4,<1.0.0",
    "lfx-oracle>=0.1.4,<1.0.0",
    "lfx-vllm>=0.1.3,<1.0.0",
    "lfx-openai-compatible>=0.1.5,<1.0.0",
    "lfx-google>=0.2.5,<1.0.0",
    # langflow-extensions:bundle-deps-end
]


[dependency-groups]
dev = [
    "celery>=5.6,<5.7",
    "pytest-instafail>=0.5.0",
    "ipykernel>=6.29.0",
    "ruff~=0.13.1",
    "httpx>=0.28.1",
    "pytest>=9.0.3",
    "requests>=2.33.0",
    "pytest-cov>=5.0.0",
    "pytest-mock>=3.14.0",
    "pytest-xdist>=3.6.0",
    "pytest-sugar>=1.0.0",
    "respx>=0.21.1",
    "pytest-asyncio>=0.23.0",
    "pytest-profiling>=1.7.0",
    "pre-commit>=3.7.0",
    "vulture>=2.11",
    "dictdiffer>=0.9.0",
    "pytest-split>=0.9.0",
    "pytest-flakefinder>=1.1.0",
    "packaging>=24.1,<25.0",
    "asgi-lifespan>=2.1.0",
    "pytest-github-actions-annotate-failures>=0.2.0",
    "blockbuster>=1.5.20,<1.6",
    "types-aiofiles>=24.1.0.20240626",
    "codeflash>=0.8.4",
    "hypothesis>=6.123.17",
    "locust~=2.43.4",
    "pytest-rerunfailures>=15.0",
    "scrapegraph-py>=1.10.2",
    'elevenlabs==1.58.1; python_version == "3.12"',
    'elevenlabs>=1.52.0; python_version != "3.12"',
    "faker>=37.0.0",
    "pytest-timeout>=2.3.1",
    "pyyaml>=6.0.2",
    "pyleak>=0.1.14",
    "mcp-server-fetch>=2025.1.17",
    "onnxruntime>=1.20,<1.24; python_version<'3.14'", # >=1.24 does not support Python 3.10; <1.24 allows 1.23.x for agent-lifecycle-toolkit
    "onnxruntime>=1.26; python_version>='3.14'",
    "fakeredis>=2.0.0",
]

[[tool.uv.index]]
name = "pytorch-cpu"
url = "https://download.pytorch.org/whl/cpu"
explicit = true

[tool.uv.sources]
langflow-base = { workspace = true }
langflow = { workspace = true }
lfx = { workspace = true }
langflow-sdk = { workspace = true }
# langflow-extensions:bundle-sources-start
lfx-duckduckgo = { workspace = true }
lfx-arxiv = { workspace = true }
lfx-ibm = { workspace = true }
lfx-docling = { workspace = true }
lfx-bundles = { workspace = true }
lfx-datastax = { workspace = true }
lfx-toolguard = { workspace = true }
lfx-openai = { workspace = true }
lfx-anthropic = { workspace = true }
lfx-azure = { workspace = true }
lfx-ollama = { workspace = true }
lfx-amazon = { workspace = true }
lfx-cohere = { workspace = true }
lfx-oracle = { workspace = true }
lfx-firecrawl = { workspace = true }
lfx-nextplaid = { workspace = true }
lfx-paddle = { workspace = true }
lfx-vllm = { workspace = true }
lfx-empiriolabs = { workspace = true }
lfx-openai-compatible = { workspace = true }
lfx-exa = { workspace = true }
lfx-valkey = { workspace = true }
lfx-google = { workspace = true }
lfx-confluent = { workspace = true }
# langflow-extensions:bundle-sources-end
torch = { index = "pytorch-cpu" }
torchvision = { index = "pytorch-cpu" }

[tool.uv.workspace]
members = [
    "src/backend/base",
    ".",
    "src/lfx",
    "src/langflow-stepflow",
    "src/sdk",
    # langflow-extensions:bundle-members-start
    "src/bundles/duckduckgo",
    "src/bundles/arxiv",
    "src/bundles/ibm",
    "src/bundles/docling",
    "src/bundles/lfx-bundles",
    "src/bundles/datastax",
    "src/bundles/toolguard",
    "src/bundles/openai",
    "src/bundles/anthropic",
    "src/bundles/azure",
    "src/bundles/ollama",
    "src/bundles/amazon",
    "src/bundles/cohere",
    "src/bundles/oracle",
    "src/bundles/firecrawl",
    "src/bundles/nextplaid",
    "src/bundles/paddle",
    "src/bundles/vllm",
    "src/bundles/empiriolabs",
    "src/bundles/openai-compatible",
    "src/bundles/exa",
    "src/bundles/valkey",
    "src/bundles/google",
    "src/bundles/confluent",
    # langflow-extensions:bundle-members-end
]

[tool.hatch.build.targets.wheel]
packages = ["src/backend/langflow"]

[project.urls]
Repository = "https://github.com/langflow-ai/langflow"
Documentation = "https://docs.langflow.org"

[project.optional-dependencies]
bundles = [
    "lfx-bundles[all-no-torch]>=1.1.36,<2.0",
    "lfx-arxiv>=0.1.5,<1.0.0",
    "lfx-confluent>=0.1.0,<1.0.0",
    "lfx-duckduckgo>=0.1.5,<1.0.0",
    "lfx-empiriolabs>=0.1.3,<1.0.0",
    "lfx-exa>=0.1.3,<1.0.0",
    "lfx-firecrawl>=0.1.3,<1.0.0",
    "lfx-nextplaid>=0.1.6,<1.0.0",
    "lfx-paddle>=0.1.5,<1.0.0",
    "lfx-valkey>=0.1.5,<1.0.0",
]

docling = [
    "lfx-docling[local]>=0.1.7,<1.0.0",
]

docling-chunking = [
    "lfx-docling[chunking]>=0.1.7,<1.0.0",
]

docling-image-description = [
    "lfx-docling[image-description]>=0.1.7,<1.0.0",
]

audio = [
    "langflow-base[audio]~=1.12.0",
]

# Opt-in microVM sandbox backend for code-execution components
# (LANGFLOW_SANDBOX_BACKEND=exec-sandbox, issue #12029). Requires Python >= 3.12
# and QEMU 8+ on the host; on older Pythons the extra installs nothing and the
# backend fails closed at use time.
sandbox = [
    "langflow-base[sandbox]~=1.12.0",
]


couchbase = [
    "couchbase>=4.2.1"
]
cassio = [
    "cassio>=0.1.7"
]
local = [
    "sentence-transformers>=2.3.1",
    "ctransformers>=0.2.10"
]
clickhouse-connect = [
    "clickhouse-connect==0.7.19"
]

nv-ingest = [
    "nv-ingest-api>=26.1.0,<27.0.0 ; python_version >= '3.12'",
    "nv-ingest-client>=26.1.0,<26.3.0 ; python_version >= '3.12'",
]

postgresql = [
    "langflow-base[postgresql]~=1.12.0",
]

pgvector = [
    "langflow-base[pgvector]~=1.12.0",
]

opensearch = [
    "langflow-base[opensearch]~=1.12.0",
]

[tool.uv]
constraint-dependencies = [
    # Security floors for every workspace dependency path, including optional bundles.
    "oauthlib>=4.0.0,<5.0.0",  # CVE-2026-49264, CVE-2026-49265
    "pymongo>=4.18.2,<5.0.0",  # CVE-2026-88029, CVE-2026-96747, CVE-2026-96748, CVE-2026-96749
    "tornado>=6.5.10,<7.0.0",  # 6.5.8/6.5.9 security fixes plus Jupyter compatibility fix
]
override-dependencies = [
    # temporary force a newer python-pptx
    "python-pptx>=1.0.2",
    # z3-solver 4.15.7 dropped Linux wheels, pin until codeflash is removed
    "z3-solver<4.15.7",
    # Security: Force upgraded versions to prevent transitive deps from pulling older vulnerable versions
    "orjson>=3.11.6",
    "gunicorn>=25.3.0",
    "pypdf>=6.16.1,<7.0.0",  # Force a patched pypdf 6.x release
    "cryptography>=50.0.0",  # GHSA-g6cj-pr64-35w5 is fixed in 50.0.0
    "nltk>=

... (truncated, 14621 more characters)
```

## package.json

```
{
  "devDependencies": {
    "@types/node": "^25.5.0"
  }
}

```

## Top-level layout

- .agents/ (dir, 37 files, ~10341 lines)
- .coderabbit.yaml (~206 lines)
- .composio.lock (~1 lines)
- .cursor/ (dir, 2 files, ~253 lines)
- .devcontainer/ (dir, 3 files, ~175 lines)
- .dockerignore (~12 lines)
- .env.example (~220 lines)
- .eslintrc.json (~91 lines)
- .gitattributes (~36 lines)
- .github/ (dir, 65 files, ~13467 lines)
- .gitignore (~317 lines)
- .pre-commit-config.yaml (~125 lines)
- .release-artifacts/ (dir, 1 files, ~4 lines)
- .secrets.baseline (~7387 lines)
- .vscode/ (dir, 2 files, ~148 lines)
- .whitesource (~12 lines)
- AGENTS-example.md (~492 lines)
- AGENTS.md (~243 lines)
- BUNDLE_API.md (~568 lines)
- ci-skip-analysis.md (~381 lines)
- CLAUDE.md (~6 lines)
- CODE_OF_CONDUCT.md (~128 lines)
- codecov.yml (~114 lines)
- CONTRIBUTING.md (~33 lines)
- deploy/ (dir, 13 files, ~773 lines)
- DESIGN.md (~752 lines)
- DEVELOPMENT.md (~278 lines)
- docker/ (dir, 17 files, ~954 lines)
- docker_example/ (dir, 5 files, ~169 lines)
- docs/ (dir, 3113 files, ~288405 lines)
- LICENSE (~21 lines)
- Makefile (~1135 lines)
- Makefile.frontend (~303 lines)
- package-lock.json (~29 lines)
- package.json (~5 lines)
- pyproject.toml (~628 lines)
- README.md (~104 lines)
- regressions/ (dir, 5 files, ~174 lines)
- RELEASE.md (~192 lines)
- render.yaml (~24 lines)
- scripts/ (dir, 107 files, ~24709 lines)
- SECURITY.md (~15 lines)
- src/ (dir, 5001 files, ~1046573 lines)
- uv.lock (~20958 lines)
- wss-generated.config (~19 lines)

