> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Conductor is an open-source durable execution platform for microservices, AI agents, and adaptive workflow graphs that turns runtime choices into durable, inspectable execution (README.md:28).
## Key points
- Conductor is a durable execution platform for microservices, AI agents, and adaptive workflow graphs, turning loops, branching, fan-out, tool calls, approvals, retries, and cancellation into durable, inspectable execution (README.md:28).
- It originated at Netflix and is actively maintained by Orkes and the community, and is self-hosted under Apache 2.0 with no lock-in (README.md:28, README.md:100).
- Every step is persisted with configurable retries and timeouts to survive crashes, restarts, and network failures, with inspect-then-restart, rerun, retry, pause, resume, or terminate recovery (README.md:92, README.md:97).
- Orchestration is kept as a versioned, inspectable graph while workers are plain polyglot code — Java, Python, Go, JavaScript, C#, Ruby, or Rust — that poll, execute, and report from anywhere; the engine is deterministic so code does not have to be (README.md:93, README.md:99, README.md:106, README.md:180).
- AI orchestration is native — LLM tasks, MCP tool calling, human approval, and vector workflows for RAG — via governed durable adaptive graphs with bounded fan-out, validation, evaluation, and cancellation (README.md:94, README.md:95, README.md:108).
- Scale and control come from independently scalable servers and workers plus task domains, rate limits, concurrency limits, and metrics, with 5 persistence backends and 6 message brokers that run anywhere Docker or a JVM runs (README.md:98, README.md:100).
- Distribution is via CLI quickstart, Docker image, 7-language SDKs, Conductor Skills for AI coding assistants, and a 6-row backend configuration matrix with from-source build instructions (README.md:40-43, README.md:78, README.md:190, README.md:233-241, README.md:258-266, README.md:281-290).
---
## Purpose and origin
Conductor is described as `Conductor - Durable Execution for Workflows and Agents` with the tagline `Build agents that adapt. Run graphs that endure.` (README.md:15-16, README.md:26). It `turns runtime choices—loops, branching, fan-out, tool calls, approvals, retries, and cancellation—into durable, inspectable execution` (README.md:28). It `originated at [Netflix](https://netflixtechblog.com/netflix-conductor-a-microservices-orchestrator-2e8d4771bf40) and is actively maintained by [Orkes](https://orkes.io) and the [community](https://join.slack.com/t/orkes-conductor/shared_invite/zt-3dpcskdyd-W895bJDm8psAV7viYG3jFA)` (README.md:28).
## Get running in 60 seconds
**Prerequisites:** `[Node.js](https://nodejs.org/) v16+ and Java 21+ must be installed.` (README.md:38). Verbatim start sequence (README.md:40-43):
```shell
npm install -g @conductor-oss/conductor-cli
conductor server start
```
`Open [http://localhost:8080](http://localhost:8080) — your server is running with the built-in ui-next UI.` (README.md:45). Upgrading uses the CLI cache at `~/.conductor-cli/` (README.md:47):
```shell
conductor server start latest
# or delete the cache manually
rm ~/.conductor-cli/conductor-server-latest.jar && conductor server start
```
First workflow, verbatim (README.md:60-61, README.md:67):
```shell
# Create a workflow that calls an API and parses the response — no workers needed
curl -s https://raw.githubusercontent.com/conductor-oss/conductor/main/docs/quickstart/workflow.json -o workflow.json
conductor workflow create workflow.json
```
```shell
conductor workflow start -w hello_workflow --sync
```
`Running this command twice will return an error on the second call — the workflow already exists.` is expected; `Use conductor workflow update to modify an existing workflow.` (README.md:64). Docker alternative, verbatim (README.md:77-79):
```shell
# UI at http://localhost:5000  |  API at http://localhost:8080
docker run -p 5000:5000 -p 8080:8080 conductoross/conductor:next
```
`All CLI commands have equivalent cURL/API calls.` (README.md:81).
## Why Conductor
Verbatim capability table (README.md:90-100):
| | |
|---|---|
| **Durable execution** | Every step is persisted. Survives crashes, restarts, and network failures with configurable retries and timeouts. |
| **Explicit orchestration** | Keep orchestration as a versioned, inspectable graph while workers and built-in tasks perform business logic and side effects. |
| **AI agent orchestration** | Native LLM tasks, MCP tool calling, human approval, and vector workflows for RAG. |
| **Durable adaptive graphs** | Govern runtime-selected paths, bounded fan-out, tool calls, approvals, retries, cancellation, and recovery. |
| **Dynamic at runtime** | Dynamic forks, tasks, and sub-workflows can be resolved at runtime. Validate generated workflow definitions before starting them. |
| **Execution recovery** | Inspect an execution, then restart, rerun, retry, pause, resume, or terminate it according to the workflow's policy. |
| **Operate at your scale** | Scale servers and workers independently, then use task domains, rate limits, concurrency limits, and metrics for control. |
| **Polyglot workers** | Workers in Java, Python, Go, JavaScript, C#, Ruby, or Rust. Workers poll, execute, and report — run them anywhere. |
| **Self-hosted, no lock-in** | Apache 2.0. 5 persistence backends, 6 message brokers. Runs anywhere Docker or a JVM runs. |
## Durable adaptive graphs and agent example
`Conductor workers are plain code — any language, any library, any I/O. The orchestration layer is declarative and machine-readable, so developers can keep their preferred SDK or framework while operators retain durable state, policy boundaries, replay, versioning, and auditability.` (README.md:106). Governed pattern is `plan → validate approved capabilities → bounded fan-out or human approval → evaluate → continue or finish` (README.md:108). `An autonomous think-act agent in Conductor: discover tools via MCP, reason with an LLM, call the chosen tool, repeat until done.` (README.md:110). Verbatim workflow definition excerpt with exact parameter names `name`, `taskReferenceName`, `type`, `inputParameters`, `mcpServer`, `loopCondition`, `loopOver`, `llmProvider`, `model`, `messages`, `jsonOutput`, `evaluatorType`, `expression`, `decisionCases` (README.md:112-178):
```json
{
  "name": "autonomous_agent",
  "description": "Agent that loops until the task is complete",
  "version": 1,
  "tasks": [
    {
      "name": "discover_tools",
      "taskReferenceName": "discover",
      "type": "LIST_MCP_TOOLS",
      "inputParameters": {
        "mcpServer": "${workflow.input.mcpServerUrl}"
      }
    },
    {
      "name": "agent_loop",
      "taskReferenceName": "loop",
      "type": "DO_WHILE",
      "loopCondition": "$.think['done'] != true && $.loop['iteration'] < 10",
      "loopOver": [
        {
          "name": "think",
          "taskReferenceName": "think",
          "type": "LLM_CHAT_COMPLETE",
          "inputParameters": {
            "llmProvider": "openai",
            "model": "gpt-4o-mini",
            "messages": [
              {
                "role": "system",
                "message": "You are an autonomous agent. Available tools: ${discover.output.tools}. Previous results: ${loop.output.results}. Respond with JSON: {\"action\": \"tool_name\", \"arguments\": {}, \"done\": false} or {\"answer\": \"final answer\", \"done\": true}."
              },
              { "role": "user", "message": "${workflow.input.task}" }
            ],
            "jsonOutput": true
          }
        },
        {
          "name": "act",
          "taskReferenceName": "act",
          "type": "SWITCH",
          "evaluatorType": "value-param",
          "expression": "route",
          "inputParameters": {
            "route": "${think.output.result.done}"
          },
          "decisionCases": {
            "false": [
              {
                "name": "execute_tool",
                "taskReferenceName": "tool_call",
                "type": "CALL_MCP_TOOL",
                "inputParameters": {
                  "mcpServer": "${workflow.input.mcpServerUrl}",
                  "method": "${think.output.result.action}",
                  "arguments": "${think.output.result.arguments}"
                }
              }
            ],
            "true": []
          }
        }
      ]
    }
  ]
}
```
`Every step is durably persisted — no framework, no SDK lock-in. Code-first engines force your code to be deterministic so the framework can replay it. Conductor makes the engine deterministic — so your code doesn't have to be.` (README.md:180).
## Skills, SDKs, and community
`[Conductor Skills](https://github.com/conductor-oss/conductor-skills) let AI coding assistants (Claude Code, Gemini CLI, and others) create, manage, and deploy Conductor workflows directly from your terminal.` (README.md:190). Claude install, verbatim (README.md:195-201):
```shell
# Install Skills for Claude Code
/plugin marketplace add conductor-oss/conductor-skills
/plugin install conductor@conductor-skills
```
Install for all detected agents, verbatim (README.md:209-224):
```bash
curl -sSL https://conductor-oss.github.io/conductor-skills/install.sh | bash -s -- --all
```
```powershell
# powershell
irm https://conductor-oss.github.io/conductor-skills/install.ps1 -OutFile install.ps1; .\install.ps1 -All


# cmd
powershell -c "irm https://conductor-oss.github.io/conductor-skills/install.ps1 -OutFile install.ps1; .\install.ps1 -All"
```
Verbatim SDK table (README.md:233-241):
| Language | Repository | Install |
|----------|------------|---------|
| ☕ Java | [conductor-oss/java-sdk](https://github.com/conductor-oss/java-sdk) | [Maven Central](https://mvnrepository.com/artifact/org.conductoross/conductor-client) |
| 🐍 Python | [conductor-oss/python-sdk](https://github.com/conductor-oss/python-sdk) | `pip install conductor-python` |
| 🟨 JavaScript | [conductor-oss/javascript-sdk](https://github.com/conductor-oss/javascript-sdk) | `npm install @io-orkes/conductor-javascript` |
| 🐹 Go | [conductor-oss/go-sdk](https://github.com/conductor-oss/go-sdk) | `go get github.com/conductor-sdk/conductor-go` |
| 🟣 C# | [conductor-oss/csharp-sdk](https://github.com/conductor-oss/csharp-sdk) | `dotnet add package conductor-csharp` |
| 💎 Ruby | [conductor-oss/ruby-sdk](https://github.com/conductor-oss/ruby-sdk) | *(incubating)* |
| 🦀 Rust | [conductor-oss/rust-sdk](https://github.com/conductor-oss/rust-sdk) | *(incubating)* |
Community links given are `[Documentation](https://conductor-oss.org)`, `[Slack](https://join.slack.com/t/orkes-conductor/shared_invite/zt-3dpcskdyd-W895bJDm8psAV7viYG3jFA)`, and `[Community Forum](https://community.orkes.io/)` (README.md:249-251).
## Backend configuration
Verbatim backend table (README.md:258-266):
| Backend | Configuration |
|---------|---------------|
| Redis + ES7 (default) | [config-redis.properties](docker/server/config/config-redis.properties) |
| Redis + ES8 | [config-redis-es8.properties](docker/server/config/config-redis-es8.properties) |
| Redis + OpenSearch | [config-redis-os.properties](docker/server/config/config-redis-os.properties) |
| Postgres | [config-postgres.properties](docker/server/config/config-postgres.properties) |
| Postgres + ES7 | [config-postgres-es7.properties](docker/server/config/config-postgres-es7.properties) |
| MySQL + ES7 | [config-mysql.properties](docker/server/config/config-mysql.properties) |
## Build from source
**Requirements:** `Docker Desktop, Java (JDK) 21+, Node.js 18+ and pnpm (for UI)` (README.md:278). Verbatim build and run sequence (README.md:281-290):
```shell
git clone https://github.com/conductor-oss/conductor
cd conductor
./gradlew build



# Start local server
cd server
../gradlew bootRun
```
UI dev mode `Requires a running Conductor server on http://localhost:8080` and `Enable corepack once if you haven't already` (README.md:294). Verbatim (README.md:296-305):
```shell
corepack enable
```
```shell
cd ui-next
pnpm install
pnpm dev
```
The chunk truncates the UI dev-mode URL line at `Open [http://localhost:1234](http://localhost:` and then lists macro components, so no further build-from-source claims are made (01-overview.md:308-310).
**Covers:** README, `docs/quickstart/workflow.json`, `docker/server/config/`, `server/`, `ui-next/` (README.md:60, README.md:258-266, README.md:281-305)
