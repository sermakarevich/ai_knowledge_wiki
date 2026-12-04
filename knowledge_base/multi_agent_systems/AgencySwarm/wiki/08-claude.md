[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude/` directory is a phased, test-driven Claude Code sub-agent system that researches APIs, writes a PRD, builds agent scaffolding and instructions in parallel, implements tools (MCP-first), and QA-tests the agency with 5 queries until production-ready.
## Key points
- Defines 6 named sub-agents (`api-researcher`, `prd-creator`, `agent-creator`, `instructions-writer`, `tools-creator`, `qa-tester`) executed in a fixed Research → Design → Confirm → API Keys → Phase 1 → Phase 2 → Test → Iterate order (`.claude/README.md:6-24`).
- `api-researcher` prioritizes MCP servers over custom APIs, checks the official registry/`@modelcontextprotocol/*`/community servers, and writes `agency_name/api_docs.md` with install commands, tool lists, and API-key steps (`.claude/agents/api-researcher.md:9-60`).
- `prd-creator` enforces a strict 4–16 tools/agent rule, a minimize-agent-count strategy (1–2 agents default, 4–5 max), one entry-point agent, and saves a parallel-ready PRD to `agency_name/prd.txt` (`.claude/agents/prd-creator.md:20-32`, `.claude/agents/prd-creator.md:167-191`).
- `agent-creator` owns folder structure, `agent_name.py`, `__init__.py`, `agency.py` skeleton, `agency_manifesto.md`, `requirements.txt`, and `.env`, and must NOT touch `instructions.md` or `tools/` (`.claude/agents/agent-creator.md:115-132`).
- `instructions-writer` owns ALL `instructions.md` files, runs in parallel with `agent-creator` and before `tools-creator`, and follows a Role/Task/Context/Examples/Instructions template with tool-integrated numbered steps (`.claude/agents/instructions-writer.md:183-196`).
- `tools-creator` runs AFTER scaffolding exists, integrates MCP servers by editing agent `.py` files with `mcp_servers=[...]` (never a separate `mcp_config.py`), creates `BaseTool` custom tools only when no MCP exists, and must test every tool with real data before returning (`.claude/agents/tools-creator.md:21-56`, `.claude/agents/tools-creator.md:315-324`).
- `qa-tester` wires `agency.py` from the PRD communication flows, runs 5 diverse queries (basic, multi-step, edge, error, complex), and writes `agency_name/qa_test_results.md` with scores and targeted fixes for `instructions-writer`/`tools-creator` (`.claude/agents/qa-tester.md:22-56`).
- Strict file ownership plus shared-state (`self._shared_state`) and MCP-first best practices are enforced across all agents, with iteration delegated by the Claude orchestrator until all tests pass (`.claude/README.md:26-31`).
---
## Orchestration (README)
Phased execution workflow, verbatim (`.claude/README.md:14-24`):

```
1. **Research**: api-researcher finds APIs/MCPs, documents how to get API keys
2. **Design**: prd-creator drafts PRD (strict agent count, tool mapping)
3. **Confirm**: User must approve PRD before proceeding
4. **API Keys**: Collect all required API keys with instructions
5. **Phase 1**: agent-creator and instructions-writer run in parallel
6. **Phase 2**: tools-creator runs after agent files exist, implements and tests all tools
7. **Test**: qa-tester sends 5 diverse queries, reports results, suggests improvements
8. **Iterate**: Claude orchestrator delegates fixes to tools-creator or instructions-writer until all tests pass
```

Best practices: MCP servers added directly to agent files, custom tools use chain-of-thought/type validation/error hints/test cases, `self._shared_state` for tool data exchange, each agent only edits its own files (`.claude/README.md:26-31`).

Example usage flow (`.claude/README.md:34-43`):

```
User: "Create a customer support agency"
→ Claude researches APIs and MCPs
→ Claude creates PRD and gets user approval
→ Claude collects all API keys
→ Claude runs agent-creator + instructions-writer (Phase 1)
→ Claude runs tools-creator (Phase 2)
→ Claude tests with 5 queries, iterates until all pass
→ Result: working agency/
```

## api-researcher
Frontmatter (`.claude/agents/api-researcher.md:1-6`):

```
---
name: api-researcher
description: Research MCP servers and APIs, prioritize MCP over custom implementations
tools: WebSearch, WebFetch, Write, Read
color: purple
model: sonnet
---
```

Research priority is strictly ordered MCP-first (`.claude/agents/api-researcher.md:18-23`):

| Priority | Source |
|---|---|
| 1 | MCP Servers First: always check for existing MCP servers |
| 2 | Official MCP Registry: `https://github.com/modelcontextprotocol/servers` |
| 3 | NPM packages `@modelcontextprotocol/*` |
| 4 | Community MCP: GitHub `mcp-server-*` repos |
| 5 | Custom APIs last, only if no MCP server exists |

Checked servers include `@modelcontextprotocol/server-filesystem`, `server-github`, `server-gitlab`, `server-slack`, `server-postgres`, `server-sqlite`, `server-memory`, `server-puppeteer`, `server-brave-search`, `server-fetch` (`.claude/agents/api-researcher.md:25-36`). For each need it documents package name, install command, tool list, configuration, and API-key steps, saving to `agency_name/api_docs.md` with a mandatory `OPENAI_API_KEY` section (`.claude/agents/api-researcher.md:38-60`, `.claude/agents/api-researcher.md:117-126`).

## prd-creator
Frontmatter (`.claude/agents/prd-creator.md:1-6`):

```
---
name: prd-creator
description: Transform ideas into comprehensive PRDs optimized for parallel agent creation
tools: Write, Read
color: blue
model: sonnet
---
```

Key design principles: strict 4–16 tools/agent (count MCP tools individually), minimize agent count, single entry point (usually CEO), no responsibility overlap, MCP-first, parallel-ready for three downstream agents (`.claude/agents/prd-creator.md:20-32`). Communication patterns (`.claude/agents/prd-creator.md:34-57`):

| Pattern | Share | Use for |
|---|---|---|
| Orchestrator-Workers | 80% | Task delegation, reports, multi-step processes (`CEO → Worker1/2/3`) |
| Sequential Pipeline | 15% | ETL, document processing (`Collector → Processor → Publisher`, `SendMessageHandoff`) |
| Collaborative Network | 5% | Complex interdependent/creative work (`CEO ↔ Developer ↔ Designer`) |

Sizing rules: ≤8 tools → 1 agent; ≤16 → 2 agents (CEO + Worker); 17–32 → 3 agents; 33–48 → 4 agents; pack agents to 10–14 tools each with room for growth (`.claude/agents/prd-creator.md:167-183`). Output is saved to `agency_name/prd.txt` with agent-count justification and `communication_flows = [(ceo, specialist1), ...]` plus MCP/custom tool tables (`.claude/agents/prd-creator.md:108-114`, `.claude/agents/prd-creator.md:191`).

## agent-creator
Frontmatter (`.claude/agents/agent-creator.md:1-6`):

```
---
name: agent-creator
description: Create complete agent modules with folder structure per Agency Swarm v1.0.0 spec
tools: Write, Read, Bash, MultiEdit
color: green
model: sonnet
---
```

Exact folder structure (v1.0.0) (`.claude/agents/agent-creator.md:21-38`):

```
agency_name/
├── agent_name/
│   ├── __init__.py
│   ├── agent_name.py       # Agent instantiation
│   ├── instructions.md     # Placeholder for instructions-writer
│   └── tools/              # For tools-creator to populate
├── another_agent/
│   ├── __init__.py
│   ├── another_agent.py
│   ├── instructions.md
│   └── tools/
├── agency.py               # Main agency file
├── agency_manifesto.md     # Shared instructions
├── requirements.txt        # Dependencies
└── .env                   # API keys template
```

Agent module template — direct instantiation, not subclassing, `model="gpt-5.4"` (`.claude/agents/agent-creator.md:40-54`):

```python
from agents import ModelSettings
from agency_swarm import Agent

agent_name = Agent(
    name="AgentName",
    description="[Agent role from PRD]",
    instructions="./instructions.md",
    tools_folder="./tools",
    model="gpt-5.4",
    model_settings=ModelSettings(
        max_tokens=25000,
    ),
)
```

Naming: folders lowercase-with-underscores; instances `snake_case` (`ceo`); `Agent(name=...)` `PascalCase` (`"CEO"`); explicitly does NOT create `instructions.md` (`.claude/agents/agent-creator.md:115-127`). Base `requirements.txt` is `agency-swarm>=1.0.0`, `python-dotenv`, `openai>=1.0.0`, `pydantic>=2.0.0`; `.env` template holds only `OPENAI_API_KEY=` (`.claude/agents/agent-creator.md:100-113`).

## instructions-writer
Frontmatter (`.claude/agents/instructions-writer.md:1-6`):

```
---
name: instructions-writer
description: Write optimized agent instructions using prompt engineering best practices
tools: Write, Read, MultiEdit
color: yellow
model: sonnet
---
```

Has two input modes: Creation (parallel, from PRD + communication flow) and Refinement (from `agency_name/test_results.md` failures/metrics) (`.claude/agents/instructions-writer.md:23-35`). Seven prompt-engineering principles: start simple/verb-driven, be specific, provide examples, positive instructions, integrate tools into steps, use variables, test continuously (`.claude/agents/instructions-writer.md:13-21`).

Instructions template sections are `# Role / # Task / # Context / # Examples / # Instructions / # Additional Notes`, with numbered steps that name exact tools, parameters (`{param1: value}`, `{field1: type, field2: type}`), JSON response shape, 3-retry exponential backoff, and escalation to CEO (`.claude/agents/instructions-writer.md:36-101`). MCP tools are embedded directly, e.g. ``Use `Filesystem_Server.read_file`...`` and ``Use `GitHub_Server.create_issue`...`` (`.claude/agents/instructions-writer.md:103-108`).

## tools-creator
Frontmatter (`.claude/agents/tools-creator.md:1-6`):

```
---
name: tools-creator
description: Implement and test tools with MCP servers preferred, runs after agent files exist
tools: Write, Read, Grep, MultiEdit, Bash
color: orange
model: sonnet
---
```

MCP integration edits the agent `.py` directly (`.claude/agents/tools-creator.md:26-54`):

```python
from agency_swarm import Agent
from agency_swarm.tools.mcp import MCPServerStdio

# Define MCP server
filesystem_server = MCPServerStdio(
    name="Filesystem_Server",  # Tools accessed as Filesystem_Server.read_file
    params={
        "command": "npx",
        "args": ["-y", "@modelcontextprotocol/server-filesystem", "."],
    },
    cache_tools_list=True,
)

# Add to existing Agent instantiation
agent_name = Agent(
    name="AgentName",
    description="...",
    instructions="./instructions.md",
    tools_folder="./tools",
    mcp_servers=[filesystem_server],  # ADD THIS LINE
    model="gpt-5.4",
    model_settings=ModelSettings(
        max_tokens=25000,
    ),
)
```

`GITHUB_TOKEN`/`SLACK_TOKEN` variants pass secrets via `env: {VAR: os.getenv("VAR")}` with `cache_tools_list=True` (`.claude/agents/tools-creator.md:56-79`). Custom tools (only if no MCP) subclass `BaseTool` with `pydantic.Field`, `os.getenv` key check, try/except returning error strings, and an `if __name__ == "__main__":` real-data test (`.claude/agents/tools-creator.md:81-114`). Enforced practices: next-step hints via `ValueError`, `Literal`/`EmailStr` types, `self._shared_state.set/get` data passing and flow validation, multi-method decomposition, no `print()` in tools, no hardcoded secrets (`.claude/agents/tools-creator.md:118-133`, `.claude/agents/tools-creator.md:135-152`, `.claude/agents/tools-creator.md:157-228`, `.claude/agents/tools-creator.md:315-324`).

## qa-tester
Frontmatter (`.claude/agents/qa-tester.md:1-6`):

```
---
name: qa-tester
description: Wire agency and test with 5 example queries, provide improvement suggestions
tools: Write, Read, Bash, Edit, MultiEdit
color: red
model: sonnet
---
```

Prerequisites: `.env` keys collected, agent files/instructions/tools done, `agency_name/tool_test_results.md` available (`.claude/agents/qa-tester.md:13-18`). Wires `agency.py` from the PRD (`.claude/agents/qa-tester.md:22-44`):

```python
from dotenv import load_dotenv
from agency_swarm import Agency
from agent1_folder.agent1 import agent1
from agent2_folder.agent2 import agent2

load_dotenv()

agency = Agency(
    agent1,  # CEO/entry point from PRD
    communication_flows=[
        (agent1, agent2),
    ],
    shared_instructions="agency_manifesto.md",
)

if __name__ == "__main__":
    # Test with programmatic interface
    response = agency.get_response("test query")
    print(response)
```

Runs 5 queries — basic capability, multi-step workflow, edge case, error recovery, complex real-world scenario — via `agency.get_response(query)`, varying styles (direct commands, questions, complex, vague, follow-ups), and saves `agency_name/qa_test_results.md` with per-test Expected/Actual/Quality-Score/Status plus `For Instructions` / `For Tools` / `For Communication Flow` fixes and a production-readiness verdict (`.claude/agents/qa-tester.md:55-80`, `.claude/agents/qa-tester.md:83-152`, `.claude/agents/qa-tester.md:154-161`).

**Covers:** `.claude/README.md`, `.claude/agents/agent-creator.md`, `.claude/agents/api-researcher.md`, `.claude/agents/instructions-writer.md`, `.claude/agents/prd-creator.md`, `.claude/agents/qa-tester.md`, `.claude/agents/tools-creator.md`
