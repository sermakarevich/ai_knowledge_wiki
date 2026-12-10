PDF: https://github.com/langchain-ai/langgraphjs (no local source.pdf; remote only)
# langchain-ai/langgraphjs
Source: https://github.com/langchain-ai/langgraphjs
Kind: repo
Fetched: 2026-10-08T09:37:17.245064+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# langchain-ai/langgraphjs

Commit: 37d863e7e9d7045ab11c3f4d0f0346956133eb61

## README

<div align="center">
  <a href="https://www.langchain.com/langgraph">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/langchain-ai/langgraphjs/HEAD/.github/images/logo-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/langchain-ai/langgraphjs/HEAD/.github/images/logo-light.svg">
      <img alt="LangGraph Logo" src="https://raw.githubusercontent.com/langchain-ai/langgraphjs/HEAD/.github/images/logo-dark.svg" width="50%">
    </picture>
  </a>
</div>

<div align="center">
  <h3>Low-level orchestration framework for building stateful agents.</h3>
</div>

<div align="center">
  <a href="https://docs.langchain.com/oss/javascript/langgraph/overview" target="_blank"><img src="https://img.shields.io/badge/docs-latest-blue" alt="Docs"></a>
  <a href="https://www.npmjs.com/package/@langchain/langgraph" target="_blank"><img src="https://img.shields.io/npm/v/@langchain/langgraph?logo=npm" alt="Version"></a>
  <a href="https://www.npmjs.com/package/@langchain/langgraph" target="_blank"><img src="https://img.shields.io/npm/dm/@langchain/langgraph" alt="npm - Downloads"></a>
  <a href="https://github.com/langchain-ai/langgraphjs/issues" target="_blank"><img src="https://img.shields.io/github/issues-raw/langchain-ai/langgraphjs" alt="Open Issues"></a>
</div>

LangGraph — used by Replit, Uber, LinkedIn, GitLab and more — is a low-level orchestration framework for building controllable agents. While langchain provides integrations and composable components to streamline LLM application development, the LangGraph library enables agent orchestration — offering customizable architectures, long-term memory, and human-in-the-loop to reliably handle complex tasks.

```bash
npm install @langchain/langgraph @langchain/core
```

> [!TIP]
> If you're looking to quickly build agents, check out **[Deep Agents](https://docs.langchain.com/oss/javascript/deepagents/overview)** — a higher-level package built on LangGraph for agents that can plan, use subagents, and leverage file systems for complex tasks.

For an equivalent Python library, check out [LangGraph](https://github.com/langchain-ai/langgraph) and the [Python docs](https://docs.langchain.com/oss/python/langgraph/overview).



## Why use LangGraph?

LangGraph provides low-level supporting infrastructure for *any* long-running, stateful workflow or agent:

- **[Durable execution](https://docs.langchain.com/oss/javascript/langgraph/durable-execution)** — Build agents that persist through failures and can run for extended periods, automatically resuming from exactly where they left off.
- **[Human-in-the-loop](https://docs.langchain.com/oss/javascript/langgraph/interrupts)** — Seamlessly incorporate human oversight by inspecting and modifying agent state at any point during execution.
- **[Comprehensive memory](https://docs.langchain.com/oss/javascript/langgraph/memory)** — Create truly stateful agents with both short-term working memory for ongoing reasoning and long-term persistent memory across sessions.
- **[Debugging with LangSmith](https://www.langchain.com/langsmith)** — Gain deep visibility into complex agent behavior with visualization tools that trace execution paths, capture state transitions, and provide detailed runtime metrics.
- **[Production-ready deployment](https://docs.langchain.com/langsmith/deployments)** — Deploy sophisticated agent systems confidently with scalable infrastructure designed to handle the unique challenges of stateful, long-running workflows.

> [!TIP]
> For developing, debugging, and deploying AI agents and LLM applications, see [LangSmith](https://docs.langchain.com/langsmith/home).



## LangGraph’s ecosystem

While LangGraph can be used standalone, it also integrates seamlessly with any LangChain product, giving developers a full suite of tools for building agents. To improve your LLM application development, pair LangGraph with:

- [Deep Agents (JS)](https://docs.langchain.com/oss/javascript/deepagents/overview) — Build agents that can plan, use subagents, and leverage file systems for complex tasks. A higher-level package built on top of LangGraph.
- [LangChain](https://docs.langchain.com/oss/javascript/langchain/overview) – Provides integrations and composable components to streamline LLM application development.
- [LangSmith](http://www.langchain.com/langsmith) — Helpful for agent evals and observability. Debug poor-performing LLM app runs, evaluate agent trajectories, gain visibility in production, and improve performance over time.



## Additional resources

- [LangChain Forum](https://forum.langchain.com/): Connect with the community and share all of your technical questions, ideas, and feedback.
- [LangChain Academy](https://academy.langchain.com/courses/intro-to-langgraph): Learn the basics of LangGraph in our free, structured course.
- [Streaming Cookbook](https://github.com/langchain-ai/streaming-cookbook): Documentation and examples around LangGraphs's streaming capabilities.
- [API Reference](https://reference.langchain.com/javascript/langchain-langgraph): Detailed reference on core classes, methods, how to use the graph and checkpointing APIs, and higher-level prebuilt components.
- [Built with LangGraph](https://www.langchain.com/built-with-langgraph): Hear how industry leaders use LangGraph to ship powerful, production-ready AI applications.

## package.json

```
{
  "private": true,
  "packageManager": "pnpm@10.27.0",
  "engines": {
    "node": "^22.11 || ^24 || >=26"
  },
  "repository": {
    "type": "git",
    "url": "git@github.com:langchain-ai/langgraphjs.git"
  },
  "scripts": {
    "build": "turbo run build:internal",
    "changeset": "changeset",
    "lint": "oxlint",
    "lint:fix": "oxlint --fix",
    "clean": "turbo run clean",
    "test": "turbo run test",
    "test:int": "pnpm test:int:deps && turbo run test:int ; pnpm test:int:deps:down",
    "test:int:deps": "docker compose -f int-test-deps-docker-compose.yml up -d",
    "test:int:deps:down": "docker compose -f int-test-deps-docker-compose.yml down",
    "test:exports:docker": "docker compose -f internal/environment_tests/docker-compose.yml up --force-recreate",
    "format": "oxfmt",
    "format:check": "oxfmt --check",
    "release": "changeset publish"
  },
  "lint-staged": {
    "*.{js,jsx,ts,tsx,mjs,cjs}": "pnpm run lint",
    "*": "pnpm run format --no-error-on-unmatched-pattern"
  },
  "devDependencies": {
    "@changesets/changelog-github": "^1.0.1",
    "@changesets/cli": "^3.0.2",
    "@swc/core": "^1.3.90",
    "@tsconfig/recommended": "^1.0.3",
    "@types/d3": "^7",
    "@types/semver": "^7",
    "cheerio": "^1.0.0-rc.12",
    "cheminfo-types": "^1.4.0",
    "d3": "^7.9.0",
    "eslint-plugin-no-instanceof": "^1.0.1",
    "lint-staged": "^16.4.0",
    "oxfmt": "^0.42.0",
    "oxlint": "^1.55.0",
    "readline": "^1.3.0",
    "semver": "^7.6.3",
    "tslab": "^1.0.21",
    "tsx": "^4.19.3",
    "turbo": "^2.10.8",
    "typescript": "^4.9.5 || ^5.4.5"
  },
  "pnpm": {
    "overrides": {
      "@langchain/core": "^1.2.9",
      "@langchain/langgraph-sdk": "workspace:*",
      "@langchain/langgraph-checkpoint": "workspace:*",
      "cheerio": "^1.0.0-rc.12",
      "semver": "^7.0.0",
      "zod": "^4.3.5",
      "@vitest/browser": ">=4.1.11 <5",
      "@ai-sdk/provider-utils@>=4 <4.0.33": ">=4.0.33 <5",
      "axios": ">=1.18.0 <2",
      "@babel/core": ">=7.29.6 <8",
      "@grpc/grpc-js": ">=1.14.4 <2",
      "qs": ">=6.16.0 <7",
      "fflate": ">=0.8.3 <1",
      "fast-uri": ">=3.1.6 <4",
      "postcss-selector-parser": ">=7.1.3 <8",
      "dompurify": ">=3.4.13 <4",
      "follow-redirects": ">=1.16.0",
      "form-data": ">=4.0.6 <5",
      "langsmith@<0.5.19": ">=0.5.19 <1",
      "minimatch@<4": ">=3.1.4 <4",
      "minimatch@>=5 <6": ">=5.1.8 <6",
      "minimatch@>=9": ">=9.0.7",
      "postcss@<=8.5.22": ">=8.5.23 <9",
      "rollup@2": ">=4.59.0",
      "handlebars": ">=4.7.9",
      "js-yaml@<5": ">=4.3.1 <5",
      "js-yaml@>=5": ">=5.2.2 <6",
      "mermaid": ">=11.16.1 <12",
      "path-to-regexp@>=8": ">=8.4.0",
      "picomatch@<3": ">=2.3.2 <3",
      "picomatch@>=4": ">=4.0.4",
      "undici@<7": ">=6.28.0 <7",
      "undici@>=7": ">=7.29.0 <8",
      "fast-xml-parser": ">=5.10.1 <6",
      "lodash": ">=4.18.0",
      "lodash-es": ">=4.18.0",
      "brace-expansion": ">=5.0.9",
      "yaml@>=2 <2.8.3": ">=2.8.3",
      "protobufjs@<8": ">=7.6.3 <8",
      "basic-ftp@>=5 <6": ">=5.3.0 <6",
      "esbuild@>=0.27.3 <0.28.1": ">=0.28.1 <0.29",
      "vite@>=7 <8": ">=7.3.2",
      "defu@>=6 <7": ">=6.1.5 <7",
      "shell-quote": ">=1.8.4 <2",
      "tmp@>=0.2.0 <0.2.6": ">=0.2.6 <0.3",
      "uuid@>=10 <11.1.1": ">=11.1.1 <12",
      "ws@>=8 <8.21.0": ">=8.21.0 <9",
      "sharp@<0.35.4": ">=0.35.4 <0.36",
      "es-define-property": "npm:@socketregistry/es-define-property@^1",
      "es-set-tostringtag": "npm:@socketregistry/es-set-tostringtag@^1",
      "function-bind": "npm:@socketregistry/function-bind@^1",
      "gopd": "npm:@socketregistry/gopd@^1",
      "has-property-descriptors": "npm:@socketregistry/has-property-descriptors@^1",
      "has-symbols": "npm:@socketregistry/has-symbols@^1",
      "has-tostringtag": "npm:@socketregistry/has-tostringtag@^1",
      "hasown": "npm:@socketregistry/hasown@^1",
      "indent-string": "npm:@socketregistry/indent-string@^1",
      "is-unicode-supported": "npm:@socketregistry/is-unicode-supported@^1",
      "isarray": "npm:@socketregistry/isarray@^1",
      "object-keys": "npm:@socketregistry/object-keys@^1",
      "querystringify": "npm:@socketregistry/querystringify@^1",
      "safe-buffer": "npm:@socketregistry/safe-buffer@^1",
      "set-function-length": "npm:@socketregistry/set-function-length@^1",
      "side-channel": "npm:@socketregistry/side-channel@^1",
      "better-sqlite3": "^12.10.0"
    },
    "onlyBuiltDependencies": [
      "@swc/core",
      "better-sqlite3",
      "cpu-features",
      "esbuild",
      "msw",
      "protobufjs",
      "sharp",
      "ssh2",
      "zeromq"
    ]
  }
}

```

## Top-level layout

- .changeset/ (dir, 2 files, ~39 lines)
- .devcontainer/ (dir, 1 files, ~29 lines)
- .github/ (dir, 15 files, ~1231 lines)
- .gitignore (~46 lines)
- .oxfmtrc.jsonc (~45 lines)
- .oxlintrc.jsonc (~146 lines)
- .vscode/ (dir, 1 files, ~15 lines)
- .yarn/ (dir, 1 files, ~119 lines)
- AGENTS.md (~9 lines)
- CONTRIBUTING.md (~368 lines)
- deno.json (~23 lines)
- docs/ (dir, 176 files, ~14044 lines)
- examples/ (dir, 389 files, ~69825 lines)
- int-test-deps-docker-compose.yml (~18 lines)
- internal/ (dir, 81 files, ~3304 lines)
- libs/ (dir, 1296 files, ~291981 lines)
- LICENSE (~21 lines)
- package.json (~131 lines)
- pnpm-lock.yaml (~24575 lines)
- pnpm-workspace.yaml (~5 lines)
- README.md (~64 lines)
- scripts/ (dir, 2 files, ~221 lines)
- socket.yml (~30 lines)
- tsconfig.json (~24 lines)
- turbo.json (~34 lines)

