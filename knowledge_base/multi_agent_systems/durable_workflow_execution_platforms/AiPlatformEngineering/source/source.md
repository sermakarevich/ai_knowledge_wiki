PDF: https://github.com/caipe-io/ai-platform-engineering
# caipe-io/ai-platform-engineering
Source: https://github.com/caipe-io/ai-platform-engineering
Kind: repo
Fetched: 2026-10-08T11:49:29.152463+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# caipe-io/ai-platform-engineering

Commit: 632d82c5b40db84ddbc610e0c10346305114dc98

## README

# 🤖 CAIPE: An Opensource Platform for AI Platform Engineering

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green)](LICENSE)

🚀 [Getting Started](https://caipe.io/docs/getting-started/quick-start) | 🎥 [Meeting Recordings](https://caipe.io/docs/community/meeting-recordings) | 🏛️ [Governance](https://github.com/caipe-io/governance) | 🗺️ [Roadmap](https://caipe.io/roadmap)



## What is CAIPE?

**CAIPE** (pronounced like *cape* 🦸) is an open-source AI platform for building, deploying, governing, and operating AI agents and agentic workflows for platform engineering and beyond. It combines agent creation, runtime execution, workflow automation, skills and MCP integrations, enterprise knowledge, identity and authorization, observability, and multi-channel experiences.



### 🗓️ Weekly Meetings

* **Every Monday**
  * 🕕 19:00–20:00 CET | 🕔 18:00–19:00 GMT (London) | 🕘 10:00–11:00 PST
* 🔗 [Webex Meeting](https://go.webex.com/meet/cnoe) | 📅 [Google Calendar](https://calendar.google.com/calendar/u/0/embed?src=064a2adfce866ccb02e61663a09f99147f22f06374e7a8994066bdc81e066986@group.calendar.google.com&ctz=America/Los_Angeles) | 📥 [.ics Download](https://github.com/caipe-io/ai-platform-engineering/raw/main/docs/docs/community/caipe-community-meeting.ics)



### 💬 Slack

* Not in CNCF Slack? [Join here first](https://inviter.co/cncf)
* [Join the CAIPE community channel](https://cloud-native.slack.com/archives/C08N0AKR52S)

## pyproject.toml

```
[project]
name = "ai-platform-engineering"
version = "1.3.0-rc.6"
description = "Multi-Agent Collaboration & Workflow Automation - AI agents collaborating across tools and teams to deliver high quality results"
authors = [
  {name = "CAIPE Contributors"}
]
license = {text = "Apache-2.0"}
readme = "README.md"
requires-python = ">=3.14,<3.15"
dependencies = [
    "beautifulsoup4==4.15.0",
    # `cachetools.TTLCache` backs the Keycloak JWKS / userinfo cache and the
    # PDP decision cache used by `utils/auth/keycloak_authz.py`. Pinned to
    # match the version already locked across every agent sub-package in
    # `ai_platform_engineering/agents/*/uv.lock` so the platform image
    # cannot drift from sub-agents.
    "cachetools==7.1.7",
    "cryptography==50.0.1",
    "fastapi==0.141.1",
    "httpx==0.28.1",
    "langchain==1.4.1",
    "langchain-core==1.6.3",
    "langchain-mcp-adapters==0.3.2",
    "langfuse==3.15.0",
    "langgraph==1.2.11",
    "langmem==0.0.30",
    "prometheus-client==0.26.0",
    "pydantic==2.13.4",
    "pyjwt==2.15.1",
    "requests==2.34.2",
    # Dynamic agents are built on the upstream deepagents library.
    "deepagents==0.6.8",
    # MongoDB client for shared MongoDB collections (conversations, skills, audit)
    "pymongo==4.16.0",
    # MongoDB checkpoint saver for LangGraph persistence (dynamic agents)
    "langgraph-checkpoint-mongodb==0.4.0",
    # Async MongoDB driver for MongoDB store
    "motor==3.7.1",
    # S3-compatible object storage client for audit log backend
    "boto3==1.43.16",
    # Parquet writer for columnar audit log files (S3 backend)
    "pyarrow==23.0.1",
]

[tool.pytest.ini_options]
testpaths = ["ai_platform_engineering/utils"]
markers = [
  "integration: marks tests as integration tests requiring live services (deselect with '-m not integration')",
]

[tool.ruff]
# Allow lines to be as long as 300.
line-length = 300
# Number of spaces per indentation level
indent-width = 2

[tool.ruff.lint]
select = ["E", "F"]
ignore = ["F403"]

[tool.ruff.lint.per-file-ignores]
"ai_platform_engineering/knowledge_bases/rag/ingestors/src/ingestors/webloader/loader/scrapy_worker.py" = ["E402"]
"ai_platform_engineering/knowledge_bases/rag/ingestors/src/ingestors/webloader/loader/worker_pool.py" = ["E402"]

[tool.commitizen]
name = "cz_conventional_commits"
tag_format = "$version"
version_scheme = "semver"
version_provider = "uv"
update_changelog_on_bump = true
major_version_zero = true

[dependency-groups]
dev = [
    # Slack bot utils (e.g. tests importing ai.py) expect loguru at import time
    "loguru==0.7.3",
    "mongomock==4.3.0",
    "pytest==9.1.1",
    "ruff==0.16.4",
]
unittest = [
    "pytest-asyncio==1.4.0",
    "pytest-cov==7.1.0",
]

[[tool.uv.index]]
url = "https://pypi.org/simple/"

[tool.uv]
# cnoe-agent-utils 0.5.0 pins a vulnerable langchain-anthropic release.
override-dependencies = ["protobuf==6.33.5", "langchain-anthropic==1.4.6"]
constraint-dependencies = ["pypdf==6.16.2"]

```

## package.json

```
{
  "engines": {
    "node": ">=24.11.0 <25"
  },
  "dependencies": {
    "pnpm": "11.11.0"
  },
  "devDependencies": {
    "@types/node": "24.13.3",
    "mongodb": "7.6.0",
    "ts-node": "10.9.2",
    "typescript": "6.0.3"
  }
}

```

## Top-level layout

- .agents/ (dir, 0 files, ~0 lines)
- .claude/ (dir, 28 files, ~4781 lines)
- .coderabbit.yaml (~119 lines)
- .cursor/ (dir, 14 files, ~1751 lines)
- .cursorrules (~587 lines)
- .dockerignore (~173 lines)
- .env.example (~510 lines)
- .gitattributes (~8 lines)
- .github/ (dir, 89 files, ~16508 lines)
- .gitignore (~337 lines)
- .gitleaksignore (~12 lines)
- .opencode/ (dir, 1 files, ~115 lines)
- .specify/ (dir, 19 files, ~3182 lines)
- ADOPTERS.md (~9 lines)
- AGENTS.md (~142 lines)
- ai_platform_engineering/ (dir, 2292 files, ~281264 lines)
- build/ (dir, 13 files, ~909 lines)
- CHANGELOG.md (~6218 lines)
- charts/ (dir, 310 files, ~34866 lines)
- CLAUDE.md (~142 lines)
- CODE_OF_CONDUCT.md (~4 lines)
- config/ (dir, 3 files, ~256 lines)
- CONTRIBUTING.md (~130 lines)
- deploy/ (dir, 51 files, ~12902 lines)
- deploy.sh (~54 lines)
- docker-compose.dev.yaml (~2683 lines)
- docker-compose.yaml (~1681 lines)
- docs/ (dir, 811 files, ~180156 lines)
- LICENSE (~202 lines)
- MAINTAINERS.md (~14 lines)
- Makefile (~656 lines)
- NOTICE (~13 lines)
- package-lock.json (~419 lines)
- package.json (~14 lines)
- policy/ (dir, 1 files, ~0 lines)
- pyproject.toml (~93 lines)
- README.md (~61 lines)
- scripts/ (dir, 31 files, ~6921 lines)
- SECURITY.md (~24 lines)
- setup-caipe.sh (~9413 lines)
- tests/ (dir, 93 files, ~15537 lines)
- tsconfig.scripts.json (~11 lines)
- ui/ (dir, 1971 files, ~525126 lines)
- uv.lock (~2053 lines)
- yarn.lock (~209 lines)