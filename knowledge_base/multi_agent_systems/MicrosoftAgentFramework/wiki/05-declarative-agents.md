[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# declarative-agents
**In one sentence:** `declarative-agents/` defines prompt agents and multi-agent workflows entirely in YAML (`kind: Prompt` / `kind: Workflow`) so they can be run without code changes via the declarative agent/workflow builders.
## Key points
- Agent definitions are single YAML files with top-level `kind: Prompt`, `name`, `description`, `instructions`, plus `model`, `outputSchema`, and `tools` sections (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:1`, `declarative-agents/agent-samples/chatclient/GetWeather.yaml:1`, `declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:1`).
- The `model` block selects the backend with `id`, `provider` (`AzureOpenAI`/`OpenAI`), `apiType` (`Chat`/`Assistants`/`Responses`), `options` (`temperature: 0.9`, `topP: 0.95`), and `connection` (`kind`, `endpoint`/`key`/`apiKey`) with `=Env.*` references (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:6`, `declarative-agents/agent-samples/openai/OpenAI.yaml:6`, `declarative-agents/agent-samples/foundry/FoundryAgent.yaml:6`).
- Structured output is declared via `outputSchema.properties` with per-field `kind`/`type`, `required`, and `description` (e.g. `language`, `answer`, `type`) (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:13`, `declarative-agents/agent-samples/chatclient/Assistant.yaml:10`).
- Tools are declared inline: `kind: function` with `name`, `description`, `bindings` (`get_weather: get_weather`), and JSON-schema `parameters` (`location`, `unit` with `enum: [celsius, fahrenheit]`), or `kind: mcp` with `url`, `approvalMode`, and `allowedTools` (`declarative-agents/agent-samples/chatclient/GetWeather.yaml:12`, `declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:12`).
- Workflows are single YAML files with `kind: Workflow` and a `trigger` of `kind: OnConversationStart`, executed in code only by loading the file (`Workflow workflow = DeclarativeWorkflowBuilder.Build("Marketing.yaml", options);`) (`declarative-agents/workflow-samples/Marketing.yaml:8`, `declarative-agents/workflow-samples/README.md:9`).
- Workflow bodies are action lists using `InvokeAzureAgent` (`agent.name`, `conversationId`, `input`, `output`), `ConditionGroup`/`condition`, `GotoAction`/`actionId`, `SetVariable`/`SetTextVariable`, `SendActivity`, `CreateConversation`, and `EndWorkflow`/`EndConversation` (`declarative-agents/workflow-samples/CustomerSupport.yaml:9`, `declarative-agents/workflow-samples/MathChat.yaml:12`, `declarative-agents/workflow-samples/DeepResearch.yaml:30`).
- The samples cover three backends (Azure, Foundry remote, OpenAI key) and five workflow patterns: customer-support escalation, Magentic-style deep research, sequential marketing copy, student/teacher math chat, and agent-level MCP docs research (`declarative-agents/agent-samples/README.md:3`, `declarative-agents/workflow-samples/McpDocsResearch.yaml:2`, `declarative-agents/workflow-samples/DeepResearch.yaml:2`).
---
## Agent samples overview
Sample agent definitions live under `agent-samples/` and "can be run using the declarative agent support, for python see the [declarative agent python sample folder](../../python/samples/02-agents/declarative/)" (`declarative-agents/agent-samples/README.md:3`).

Top-level agent keys observed verbatim across samples (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:1`):

| Key | Purpose | Example |
|---|---|---|
| `kind` | Always `Prompt` in these samples | `kind: Prompt` (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:1`) |
| `name` | Agent name | `name: Assistant`, `name: MicrosoftLearnAgent` (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:2`, `declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:2`) |
| `description` | Short description | `description: Helpful assistant` (`declarative-agents/agent-samples/chatclient/Assistant.yaml:3`) |
| `instructions` | System prompt | `instructions: You are a helpful assistant. You answer questions using the tools provided.` (`declarative-agents/agent-samples/chatclient/GetWeather.yaml:4`) |
| `model` | Backend selection + options + connection | see backend tables below |
| `outputSchema` | Structured-output fields | `outputSchema:` + `properties:` (`declarative-agents/agent-samples/openai/OpenAI.yaml:14`) |
| `tools` | Function or MCP tool list | `tools:` + `- kind: function` / `- kind: mcp` (`declarative-agents/agent-samples/chatclient/GetWeather.yaml:12`, `declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:12`) |

## Azure agent samples
Four variants under `agent-samples/azure/` share `provider: AzureOpenAI` (except the env-driven one) and differ by `apiType` and `model.id` (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:6`, `declarative-agents/agent-samples/azure/AzureOpenAIAssistants.yaml:6`):

| File | `model.id` | `apiType` | Notes |
|---|---|---|---|
| `azure/AzureOpenAI.yaml` | `=Env.AZURE_OPENAI_DEPLOYMENT_NAME` | `Chat` (implied by sample; `provider: AzureOpenAI`, `apiType: Chat` pattern) | Response `type` must be `Chat` (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:1`) |
| `azure/AzureOpenAIAssistants.yaml` | `gpt-4o-mini` | `Assistants` | Response `type` must be `Assistants` (`declarative-agents/agent-samples/azure/AzureOpenAIAssistants.yaml:1`) |
| `azure/AzureOpenAIChat.yaml` | `gpt-4o-mini` | `Chat` | Response `type` must be `Chat` (`declarative-agents/agent-samples/azure/AzureOpenAIChat.yaml:1`) |
| `azure/AzureOpenAIResponses.yaml` | `gpt-4o-mini` | `Responses` | Response `type` must be `Responses` (`declarative-agents/agent-samples/azure/AzureOpenAIResponses.yaml:1`) |

Verbatim model block (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:6`):

```
model:
    id: =Env.AZURE_OPENAI_DEPLOYMENT_NAME
    provider: AzureOpenAI
    apiType: Chat
    options:
        temperature: 0.9
        topP: 0.95
```

Verbatim output schema (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:13`):

```
outputSchema:
    properties:
        language:
            kind: string
            required: true
            description: The language of the answer.
        answer:
            kind: string
            required: true
            description: The answer text.
        type:
            kind: string
            required: true
            description: The type of the response.
```

Note: the Azure samples use `kind: string` for schema property types while the Assistants/Chat/Responses variants use `type: string` (`declarative-agents/agent-samples/azure/AzureOpenAI.yaml:15`, `declarative-agents/agent-samples/azure/AzureOpenAIChat.yaml:15`).

## ChatClient agent samples
`agent-samples/chatclient/` omits `model.id`/`provider`/`connection` and sets only `model.options` (`declarative-agents/agent-samples/chatclient/Assistant.yaml:5`):

```
model:
    options:
        temperature: 0.9
        topP: 0.95
```

`Assistant.yaml` pairs that with a plain `outputSchema` (`language`, `answer`) and no `tools` (`declarative-agents/agent-samples/chatclient/Assistant.yaml:10`).

`GetWeather.yaml` adds tool-calling options and one function tool (`declarative-agents/agent-samples/chatclient/GetWeather.yaml:5`):

```
model:
    options:
        temperature: 0.9
        topP: 0.95
        allowMultipleToolCalls: true
        chatToolMode: auto
tools:
  - kind: function
    name: GetWeather
    description: Get the weather for a given location.
    bindings:
      get_weather: get_weather
    parameters:
      properties:
        location:
          kind: string
          description: The city and state, e.g. San Francisco, CA
          required: true
        unit:
          kind: string
          description: The unit of temperature. Possible values are 'celsius' and 'fahrenheit'.
          required: false
          enum:
            - celsius
            - fahrenheit
```

## Foundry agent samples
Three variants use a `connection` of `kind: Remote`/`remote` with an `=Env.*` endpoint (`declarative-agents/agent-samples/foundry/FoundryAgent.yaml:6`, `declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:6`):

| File | `model.id` | `connection` |
|---|---|---|
| `foundry/FoundryAgent.yaml` | `gpt-4.1-mini` | `kind: Remote`, `endpoint: =Env.AZURE_FOUNDRY_PROJECT_ENDPOINT` (`declarative-agents/agent-samples/foundry/FoundryAgent.yaml:6`) |
| `foundry/MicrosoftLearnAgent.yaml` | `=Env.FOUNDRY_MODEL` | `kind: remote`, `endpoint: =Env.FOUNDRY_PROJECT_ENDPOINT` (`declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:6`) |
| `foundry/PersistentAgent.yaml` | `=Env.AZURE_FOUNDRY_PROJECT_MODEL_ID` | `kind: remote`, `endpoint: =Env.AZURE_FOUNDRY_PROJECT_ENDPOINT` (`declarative-agents/agent-samples/foundry/PersistentAgent.yaml:6`) |

`MicrosoftLearnAgent.yaml` is the MCP-tool example (`declarative-agents/agent-samples/foundry/MicrosoftLearnAgent.yaml:12`):

```
tools:
  - kind: mcp
    name: microsoft_learn
    description: Get information from Microsoft Learn.
    url: https://learn.microsoft.com/api/mcp
    approvalMode:
      kind: never
    allowedTools:
      - microsoft_docs_search
```

## OpenAI agent samples
Four variants share `provider: OpenAI` with `id: =Env.OPENAI_MODEL` or `id: gpt-4.1-mini`, and differ by `apiType` and connection spelling (`declarative-agents/agent-samples/openai/OpenAI.yaml:6`, `declarative-agents/agent-samples/openai/OpenAIResponses.yaml:6`):

| File | `model.id` | `apiType` | `connection` |
|---|---|---|---|
| `openai/OpenAI.yaml` | `=Env.OPENAI_MODEL` | `Chat` | `kind: key`, `key: =Env.OPENAI_API_KEY` (`declarative-agents/agent-samples/openai/OpenAI.yaml:6`) |
| `openai/OpenAIAssistants.yaml` | `gpt-4.1-mini` | `Assistants` | `kind: ApiKey`, `key: =Env.OPENAI_API_KEY` (`declarative-agents/agent-samples/openai/OpenAIAssistants.yaml:6`) |
| `openai/OpenAIChat.yaml` | `gpt-4.1-mini` | `Chat` | `kind: ApiKey`, `key: =Env.OPENAI_API_KEY` (`declarative-agents/agent-samples/openai/OpenAIChat.yaml:6`) |
| `openai/OpenAIResponses.yaml` | `gpt-4.1-mini` | `Responses` | `kind: key`, `apiKey: =Env.OPENAI_API_KEY` (`declarative-agents/agent-samples/openai/OpenAIResponses.yaml:6`) |

Verbatim (`declarative-agents/agent-samples/openai/OpenAI.yaml:6`):

```
model:
    id: =Env.OPENAI_MODEL
    provider: OpenAI
    apiType: Chat
    options:
        temperature: 0.9
        topP: 0.95
    connection:
        kind: key
        key: =Env.OPENAI_API_KEY
```

## Workflow samples overview
"A _Declarative Workflow_ is defined as a single YAML file and may be executed locally no different from any regular `Workflow` that is defined by code. The difference is that the workflow definition is loaded from a YAML file instead of being defined in code" (`declarative-agents/workflow-samples/README.md:3`):

```c#
Workflow workflow = DeclarativeWorkflowBuilder.Build("Marketing.yaml", options);
```

"These example workflows may be executed by the workflow [Samples](../../dotnet/samples/03-workflows/Declarative)" (`declarative-agents/workflow-samples/README.md:11`).

Common workflow envelope verbatim (`declarative-agents/workflow-samples/Marketing.yaml:8`, `declarative-agents/workflow-samples/MathChat.yaml:7`):

```
kind: Workflow
trigger:

  kind: OnConversationStart
  id: workflow_demo
  actions:
```

`DeepResearch.yaml` additionally sets `maxTurns: 500` and uses `id: workflow_demo` under the same trigger kind (`declarative-agents/workflow-samples/DeepResearch.yaml:22`); `McpDocsResearch.yaml` uses `id: workflow_mcp_docs_research` (`declarative-agents/workflow-samples/McpDocsResearch.yaml:21`).

## CustomerSupport workflow
Demonstrates "using multiple agents to provide automated troubleshooting steps to resolve common issues with escalation options" with example input `My PC keeps rebooting and I can't use it.` (`declarative-agents/workflow-samples/CustomerSupport.yaml:1`).

Action sequence with exact `kind`/`id` names (`declarative-agents/workflow-samples/CustomerSupport.yaml:9`):

- `InvokeAzureAgent` `service_agent` loops `when: |- =Not(Local.ServiceParameters.IsResolved) And Not(Local.ServiceParameters.NeedsTicket)` and outputs `responseObject: Local.ServiceParameters` (`declarative-agents/workflow-samples/CustomerSupport.yaml:17`).
- `ConditionGroup` `check_if_resolved` tests `=Local.ServiceParameters.IsResolved` then `GotoAction` `actionId: all_done` (`declarative-agents/workflow-samples/CustomerSupport.yaml:32`).
- `InvokeAzureAgent` `ticket_agent` (`TicketingAgent`) maps `IssueDescription`/`AttemptedResolutionSteps` to `Local.TicketParameters`; `SetVariable` captures `Local.ResolutionSteps`; `SendActivity` logs `"Created ticket #{Local.TicketParameters.TicketId}"` (`declarative-agents/workflow-samples/CustomerSupport.yaml:44`).
- `InvokeAzureAgent` `routing_agent` (`TicketRoutingAgent`) sends `messages: =UserMessage(Local.ServiceParameters.IssueDescription)` to `Local.RoutingParameters`; `SendActivity` reports `Routing to {Local.RoutingParameters.TeamName}` (`declarative-agents/workflow-samples/CustomerSupport.yaml:67`).
- Windows-Support branch: `CreateConversation` `conversation_support`, `InvokeAzureAgent` `support_agent` (`WindowsSupportAgent`) with `externalLoop` on `Not(IsResolved) And Not(NeedsEscalation)` and `output: autoSend: true, responseObject: Local.SupportParameters`; resolved path invokes `TicketResolutionAgent` then `GotoAction` to `all_done` (`declarative-agents/workflow-samples/CustomerSupport.yaml:86`).
- Escalation path: `CreateConversation` `conversation_escalate`, `InvokeAzureAgent` `escalate_agent` (`TicketEscalationAgent`) looping `when: =Not(Local.EscalationParameters.IsComplete)`, ending in `EndWorkflow` `all_done` (`declarative-agents/workflow-samples/CustomerSupport.yaml:142`).

## DeepResearch workflow
"Coordinates multiple agents in order to address complex user requests according to the 'Magentic' orchestration pattern introduced by AutoGen", with Research/Planner/Manager/Summary overseers and Knowledge/Coder/Weather capability agents, e.g. finding Seattle vs San Francisco temperatures and packing advice (`declarative-agents/workflow-samples/DeepResearch.yaml:1`).

Grounded head sequence (`declarative-agents/workflow-samples/DeepResearch.yaml:30`): `SetVariable` registers `Local.AvailableAgents` (WeatherAgent/CoderAgent/KnowledgeAgent), builds `Local.TeamDescription` via `=Concat(ForAll(...))`, sets `Local.InputTask`/`Local.SeedTask`, `SendActivity: Analyzing facts...`, two `CreateConversation` calls (`Local.StatusConversationId`, `Local.TaskConversationId`), `InvokeAzureAgent` `ResearchAgent` to `Local.TaskFacts`, `InvokeAzureAgent` `PlannerAgent` (argument `team: =Local.TeamDescription`) to `Local.Plan`, `SetTextVariable` `Local.TaskInstructions` (`# TASK / # TEAM / # FACTS / # PLAN`), then `InvokeAzureAgent` `ManagerAgent` to `Local.ProgressLedger` with a `ConditionGroup` handling done (`is_request_satisfied`), stalling (`is_in_loop`, `is_progress_being_made`, `StallCount > 2`, `RestartCount > 2`), and `elseActions` announcing `next_speaker`/`instruction_or_question` (`declarative-agents/workflow-samples/DeepResearch.yaml:108`).

Truncated file: the chunk body for `declarative-agents/workflow-samples/DeepResearch.yaml` ends at chunk line 911 with "... (truncated, 1578 more characters)"; contents past `Local.NextSpeaker` (`=Search(Local.AvailableAgents, Local.ProgressLedger.next_speaker.answer, name)`) are not claimed here (`declarative-agents/workflow-samples/DeepResearch.yaml:334`).

## Marketing, MathChat, and McpDocsResearch workflows
Marketing "demonstrates sequential agent interaction to develop product marketing copy", e.g. "An eco-friendly stainless steel water bottle that keeps drinks cold for 24 hours", as three sequential `InvokeAzureAgent` calls (`AnalystAgent` → `WriterAgent` → `EditorAgent`) on `=System.ConversationId` (`declarative-agents/workflow-samples/Marketing.yaml:1`):

```
    - kind: InvokeAzureAgent
      id: invoke_analyst
      conversationId: =System.ConversationId
      agent:
        name: AnalystAgent
```

MathChat demonstrates "conversation between two agents: a student and a teacher", e.g. "How would you compute the value of PI?", via `question_student` (`StudentAgent`) then `question_teacher` (`TeacherAgent`, output `messages: Local.TeacherResponse`), `SetVariable Local.TurnCount =Local.TurnCount + 1`, and a `ConditionGroup check_completion` that sends `GOLD STAR!` when `=!IsBlank(Find("CONGRATULATIONS", Upper(MessageText(Local.TeacherResponse))))`, loops with `GotoAction actionId: question_student` while `=Local.TurnCount < 4`, else sends `Let's try again later...` (`declarative-agents/workflow-samples/MathChat.yaml:1`).

McpDocsResearch demonstrates the "*agent-level* MCP pattern, where an MCP-backed agent reasons over MCP tools as part of its own turn, instead of the workflow invoking MCP directly", contrasting with a workflow-level `InvokeMcpTool` pattern (`declarative-agents/workflow-samples/McpDocsResearch.yaml:2`). Its pipeline is `QueryPlannerAgent` (rewrites input to a Learn query, `messages: =UserMessage(System.LastMessage.Text)` → `Local.PlannedQuery`) → `MicrosoftLearnAgent` (searches via `https://learn.microsoft.com/api/mcp`, configured as in `agent-samples/foundry/MicrosoftLearnAgent.yaml`) → `CitationReviewerAgent` (verifies Learn URL citations, `output: autoSend: true`); agents must be "register[ed] ... with your runtime by name before executing" (`declarative-agents/workflow-samples/McpDocsResearch.yaml:12`).

**Covers:** `declarative-agents/agent-samples/README.md`, `declarative-agents/agent-samples/azure/` (AzureOpenAI, AzureOpenAIAssistants, AzureOpenAIChat, AzureOpenAIResponses), `declarative-agents/agent-samples/chatclient/` (Assistant, GetWeather), `declarative-agents/agent-samples/foundry/` (FoundryAgent, MicrosoftLearnAgent, PersistentAgent), `declarative-agents/agent-samples/openai/` (OpenAI, OpenAIAssistants, OpenAIChat, OpenAIResponses), `declarative-agents/workflow-samples/` (CustomerSupport, DeepResearch — truncated per chunk, Marketing, MathChat, McpDocsResearch, README)
