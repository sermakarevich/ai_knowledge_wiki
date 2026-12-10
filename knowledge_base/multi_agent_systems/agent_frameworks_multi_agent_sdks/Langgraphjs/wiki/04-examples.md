[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** `examples/` is the runnable-demo layer of langgraphjs, with notebooks, standalone agents, streaming harnesses, and framework UI frontends wired to local graphs via `langgraph.json`.
## Key points
- The chunk covers 372 source files under `examples/` (07-examples.md:5).
- Notebook starters build tool-calling agent executors from scratch with `Annotation.Root`, `ToolNode`, `ChatAnthropic.bindTools(tools)`, `shouldContinue`, and `StateGraph` cycling `callModel` ↔ `executeTools` (07-examples.md:13, 07-examples.md:94, 07-examples.md:123, 07-examples.md:174, 07-examples.md:177, 07-examples.md:218).
- The `how-tos/` set is the largest notebook group, with per-topic notebooks for persistence, streaming, subgraphs, human-in-the-loop, and multi-agent patterns plus a shared `@examples/how-tos` package (07-examples.md:13243, 07-examples.md:14384, 07-examples.md:17943, 07-examples.md:20683, 07-examples.md:15052).
- `sql-agent/sql_agent.ts` builds a ReAct-style SQL agent with dedicated `sql_db_list_tables` / `sql_db_schema` / `sql_db_query` tools, `ToolNode` nodes, and human-in-the-loop review over a downloaded Chinook.db (07-examples.md:25764, 07-examples.md:25860).
- `streaming/` demonstrates `graph.streamEvents(..., { version: "v3" })` in-process and remote `ThreadStream`/`subscribe` pairs, with `GraphRunStream` projections `messages`, `subgraphs`, `values`, `extensions`, and interrupt/resume via `Command({ resume })` (07-examples.md:26168, 07-examples.md:30624, 07-examples.md:30664).
- UI examples serve local graphs through `langgraph.json` (`node_version: 22`, `graphs`, `env: .env`) and render them with `@langchain/react`/`vue` `useStream`, AI Elements, or assistant-ui bridges (07-examples.md:899, 07-examples.md:5463, 07-examples.md:36264, 07-examples.md:5364).
- `ui-multimodal/src/agent.ts` replaces a `createDeepAgent` coordinator with a `StateGraph` (`storyteller` → six parallel `visualizer_*`/`narrator_*` workers) using per-node checkpoint namespaces for per-page media slots (07-examples.md:34669).
---
## Notebook starters: agent executor, quickstart, chatbots, RAG, planning
Covers `examples/agent_executor/`, `examples/chat_agent_executor_with_function_calling/`, `examples/quickstart/`, `examples/chatbots/`, `examples/rag/`, `examples/plan-and-execute/`, `examples/reflection/`, `examples/rewoo/`, `examples/multi_agent/`, `examples/chatbot-simulation-evaluation/` (07-examples.md:13, 07-examples.md:6514, 07-examples.md:24392, 07-examples.md:7281, 07-examples.md:24598, 07-examples.md:24030, 07-examples.md:24851, 07-examples.md:25369, 07-examples.md:22916, 07-examples.md:6885).

The from-scratch agent executor defines state as (07-examples.md:94):

```ts
const AgentState = Annotation.Root({
  messages: Annotation<BaseMessage[]>({
    reducer: (x, y) => x.concat(y),
  }),
});
```

Tools and routing use exact names (07-examples.md:123, 07-examples.md:174, 07-examples.md:177):

```ts
const tools = [new TavilySearch({ maxResults: 1 })];
const toolNode = new ToolNode<typeof AgentState.State>(tools);
const llm = new ChatAnthropic({
  model: "claude-3-5-sonnet-20240620",
  temperature: 0,
}).bindTools(tools);
const shouldContinue = (data: typeof AgentState.State): "executeTools" | typeof END => {
```

The graph cycles two nodes (07-examples.md:218):

```ts
const workflow = new StateGraph(AgentState)
  .addNode("callModel", callModel)
  .addNode("executeTools", toolNode)
  .addEdge(START, "callModel")
  .addConditionalEdges("callModel", shouldContinue)
  .addEdge("executeTools", "callModel");
```

Other notebook groups present in the chunk headers (contents truncated, see note below):

| Group | Files in chunk |
|---|---|
| `quickstart/` | `quickstart.ipynb` (ReAct + Tavily), `package.json`, `tsconfig.json` (07-examples.md:24392) |
| `multi_agent/` | `agent_supervisor.ipynb`, `hierarchical_agent_teams.ipynb`, `multi_agent_collaboration.ipynb`, `package.json`, `tsconfig.json` (07-examples.md:22916) |
| `plan-and-execute/` | `plan-and-execute.ipynb`, `package.json`, `tsconfig.json` (07-examples.md:24030) |
| `rag/` | `langgraph_adaptive_rag_local.ipynb`, `langgraph_agentic_rag.ipynb`, `package.json`, `tsconfig.json` (07-examples.md:24598) |
| `reflection/` | `reflection.ipynb`, `package.json`, `tsconfig.json` (07-examples.md:24851) |
| `rewoo/` | `rewoo.ipynb`, `package.json`, `tsconfig.json` (07-examples.md:25369) |
| `chatbots/`, `chatbot-simulation-evaluation/` | `customer_support_small_model.ipynb`; `agent-simulation-evaluation.ipynb` + `package.json`/`tsconfig.json` each (07-examples.md:7281, 07-examples.md:6885) |

Notebook `package.json` files pin `workspace:*` for `@langchain/langgraph` plus `tslab`, e.g. `@examples/how-tos` devDeps include `@langchain/anthropic`, `@langchain/openai`, `@langchain/tavily`, `langchain`, `tslab`, `zod` (07-examples.md:13243).

## How-tos
Covers `examples/how-tos/` notebooks plus `package.json`/`tsconfig.json` (07-examples.md:7625, 07-examples.md:13243, 07-examples.md:21872).

Notebook topics enumerated in chunk headers:

| Topic | Notebook |
|---|---|
| State, branching, commands | `define-state.ipynb`, `branching.ipynb`, `command.ipynb`, `pass_private_state.ipynb`, `input_output_schema.ipynb` (07-examples.md:9515, 07-examples.md:7910, 07-examples.md:8047, 07-examples.md:13556, 07-examples.md:10991) |
| Persistence / time travel | `persistence.ipynb`, `persistence-functional.ipynb`, `persistence-postgres.ipynb`, `cross-thread-persistence.ipynb`, `subgraph-persistence.ipynb`, `time-travel.ipynb` (07-examples.md:14384, 07-examples.md:13693, 07-examples.md:14051, 07-examples.md:9100, 07-examples.md:20006, 07-examples.md:21044) |
| Streaming | `stream-values.ipynb`, `stream-updates.ipynb`, `stream-tokens.ipynb`, `stream-multiple.ipynb`, `streaming-content.ipynb`, `streaming-from-final-node.ipynb`, `streaming-tokens-without-langchain.ipynb` (07-examples.md:18590, 07-examples.md:18229, 07-examples.md:17943, 07-examples.md:17626, 07-examples.md:18947, 07-examples.md:19589, 07-examples.md:19748) |
| Tools / tool calling | `tool-calling.ipynb`, `tool-calling-errors.ipynb`, `review-tool-calls.ipynb`, `force-calling-a-tool-first.ipynb`, `dynamically-returning-directly.ipynb`, `pass-run-time-values-to-tools.ipynb`, `update-state-from-tools.ipynb` (07-examples.md:21512, 07-examples.md:21390, 07-examples.md:17028, 07-examples.md:10608, 07-examples.md:10275, 07-examples.md:13276, 07-examples.md:21892) |
| Human-in-the-loop / interrupts | `breakpoints.ipynb`, `dynamic_breakpoints.ipynb`, `react-human-in-the-loop.ipynb`, `wait-user-input-functional.ipynb`, `review-tool-calls-functional.ipynb` (07-examples.md:8035, 07-examples.md:10170, 07-examples.md:15052, 07-examples.md:22551, 07-examples.md:16703) |
| Subgraphs / multi-agent / map-reduce | `subgraph.ipynb`, `subgraphs-manage-state.ipynb`, `subgraph-transform-state.ipynb`, `multi-agent-network.ipynb`, `multi-agent-multi-turn-convo.ipynb`, `map-reduce.ipynb` (07-examples.md:20671, 07-examples.md:20683, 07-examples.md:20387, 07-examples.md:12709, 07-examples.md:12117, 07-examples.md:11828) |
| Memory / config / misc | `react-memory.ipynb`, `add-summary-conversation-history.ipynb`, `manage-conversation-history.ipynb`, `delete-messages.ipynb`, `configuration.ipynb`, `recursion-limit.ipynb`, `node-retry-policies.ipynb`, `node-caching.ipynb`, `semantic-search.ipynb`, `defer-node-execution.ipynb`, `managing-agent-steps.ipynb`, `use-in-web-environments.ipynb`, `manage-ecosystem-dependencies.ipynb` (07-examples.md:15405, 07-examples.md:7625, 07-examples.md:11082, 07-examples.md:9802, 07-examples.md:8253, 07-examples.md:16181, 07-examples.md:13137, 07-examples.md:12950, 07-examples.md:17282, 07-examples.md:9416, 07-examples.md:11501, 07-examples.md:22235, 07-examples.md:11367) |

## SQL agent
Covers `examples/sql-agent/sql_agent.ts`, `package.json`, `tsconfig.json` (07-examples.md:25764, 07-examples.md:25738, 07-examples.md:26141).

Header comment states the pattern (07-examples.md:25764):

> Dedicated nodes for specific tool-calls (list tables, get schema, run query); custom prompts for each step (query generation, query checking); enforced workflow with conditional edges; human-in-the-loop review before executing queries. ReAct steps: list tables → schema → generate SQL → check → execute (optional human review) → return results.

Exact tool names and params (07-examples.md:25860):

| Tool `name` | Input schema field | Description verbatim fragment |
|---|---|---|
| `sql_db_list_tables` | `{}` (empty) | "Input is an empty string, output is a comma-separated list of tables" |
| `sql_db_schema` | `table_names: z.string()` | "comma-separated list of tables, output is the schema and sample rows" |
| `sql_db_query` | `query: z.string()` | "detailed and correct SQL query, output is a result from the database" |

```ts
const getSchemaNode = new ToolNode([getSchemaTool]);
const runQueryNode = new ToolNode([queryTool]);
```

Setup downloads `https://storage.googleapis.com/benchmarks-artifacts/chinook/Chinook.db` to `Chinook.db`, opens it with typeorm `better-sqlite3`, and constructs the LLM as `new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 })` (07-examples.md:25764).

## Streaming harness
Covers `examples/streaming/README.md`, `langgraph.json`, `package.json`, `src/agents/`, `src/api/`, `src/basic/`, `src/messages/`, `src/parallel/`, `src/subgraphs/`, `src/subagents/`, `src/subagent-status/`, `src/human-in-the-loop/`, `src/custom-transformer/`, `src/shared/`, `src/a2a/` (07-examples.md:26168, 07-examples.md:26353, 07-examples.md:26370, 07-examples.md:26534, 07-examples.md:27163, 07-examples.md:30624, 07-examples.md:31205, 07-examples.md:31335, 07-examples.md:29714, 07-examples.md:32090, 07-examples.md:31894, 07-examples.md:30933, 07-examples.md:30729, 07-examples.md:31514, 07-examples.md:26434).

In-process usage (07-examples.md:30624):

```ts
const run = await graph.streamEvents(
  { messages: [{ role: "user", content: "What is 42 * 17?" }] },
  { version: "v3" }
);
for await (const event of run) { /* event.method, event.params.namespace, event.params.data */ }
const finalState = await run.output;
```

Remote usage spawns a dev server, opens `client.threads.stream({ assistantId: "simple-tool-graph" })`, subscribes with `channels: ["messages", "tools", "values", "lifecycle"]`, then `thread.run.start({ input })` and iterates events until run end (07-examples.md:30664).

`GraphRunStream` API surface from README (07-examples.md:26168):

```ts
for await (const event of run) { ... }
for await (const msg of run.messages) {
  for await (const token of msg.text) { process.stdout.write(token); }
  const fullText = await msg.text;
  const usage = await msg.usage;
}
for await (const sub of run.subgraphs) { console.log(sub.name, sub.path); }
const state = await run.output;
for await (const snapshot of run.values) { ... }
for await (const msg of run.messagesFrom("agent")) { ... }
const run2 = await graph.streamEvents(input, { version: "v3", transformers: [myTransformer] });
const custom = await run2.extensions.myProjection;
```

Interrupt/resume lifecycle uses `run.interrupted`, `run.interrupts`, and `new Command({ resume: userDecision })` in a second `streamEvents` turn (07-examples.md:26168).

Deployed graphs table in `langgraph.json` (07-examples.md:26353):

| Key | Module export |
|---|---|
| `simple-tool-graph` | `./src/agents/simple-tool-graph.ts:graph` |
| `simple-tool-with-metrics` | `./src/agents/simple-tool-with-metrics.ts:graph` |
| `research-pipeline` | `./src/agents/research-pipeline.ts:graph` |
| `human-in-the-loop` | `./src/agents/hitl-agent.ts:agent` |
| `deep-agent` | `./src/agents/deep-agent.ts:agent` |
| `a2a-research` | `./src/agents/a2a-research.ts:graph` |

Setup is `pnpm install` from the monorepo root plus `export ANTHROPIC_API_KEY=sk-...`, and each script runs with `npx tsx` (07-examples.md:26168).

## Chat UI examples: ai-elements, assistant-ui-claude
Covers `examples/ai-elements/` (README, `agent.ts`, `langgraph.json`, `package.json`, `vite.config.ts`, `src/app.tsx`, `src/components/`, `src/lib/`) and `examples/assistant-ui-claude/` (README, `agent.ts`, `langgraph.json`, `package.json`, `src/`) (07-examples.md:696, 07-examples.md:769, 07-examples.md:899, 07-examples.md:911, 07-examples.md:4975, 07-examples.md:977, 07-examples.md:5364, 07-examples.md:5412, 07-examples.md:5463, 07-examples.md:5475).

AI Elements demo claims (07-examples.md:696): `Tool` + `ToolHeader` + `ToolContent` + `ToolInput` + `ToolOutput` render live tool input/result; collapsible `Reasoning` block auto-opens while streaming; `Message` + `MessageContent` + `MessageResponse` renders streaming markdown via Streamdown (GFM); `Shimmer` placeholder between user message and first assistant token; `Conversation` + `ConversationContent` + `ConversationScrollButton` auto-scroll; `MessageActions` + copy button below last assistant message; `PromptInput*` input bar; `Suggestions` preset prompts.

Backing agent wiring (07-examples.md:769):

```ts
const model = new ChatOpenAI({
  model: process.env.OPENAI_MODEL ?? "gpt-5-mini",
  reasoning: { effort: "low", summary: "auto" },
});
export const agent = createAgent({
  model,
  tools: [weatherTool, searchWebTool],
  checkpointer: new MemorySaver(),
  systemPrompt: `You are a helpful assistant that can check the weather and search the web. ...`,
});
```

Tool names: `get_weather` (schema `{ city: z.string() }`), `search_web` (schema `{ query: z.string() }`) (07-examples.md:769). `langgraph.json` maps `"ai_elements": "./agent.ts:agent"` with `"node_version": "22"`, `"env": ".env"` (07-examples.md:899). The Vite alias maps bare `src/` imports: `src: path.resolve(import.meta.dirname, "./src")` (07-examples.md:4975). App streams via `useStream<typeof agent>({ apiUrl: LANGGRAPH_API_URL, assistantId: LANGGRAPH_ASSISTANT_ID, onThreadId, threadId })` and submits `stream.submit({ messages: [new HumanMessage(...)] })` (07-examples.md:977).

Assistant-ui-claude claims (07-examples.md:5364): `@assistant-ui/react` Claude-style surface + `@langchain/react` streaming + `langchain` backend agent, bridged with `useExternalStoreRuntime`. Backend is `createAgent({ model, tools: [], checkpointer: new MemorySaver(), systemPrompt })` with `new ChatOpenAI({ model: process.env.OPENAI_MODEL ?? "gpt-5-nano" })` (07-examples.md:5412). Env/run table:

| Variable / command | Value in chunk |
|---|---|
| `OPENAI_API_KEY` | `your_openai_api_key` (07-examples.md:5364) |
| `OPENAI_MODEL` | `gpt-4.1-mini` (07-examples.md:5364) |
| `LANGGRAPH_API_URL` / `VITE_LANGGRAPH_API_URL` | `http://localhost:2024` (07-examples.md:5364) |
| `VITE_LANGGRAPH_ASSISTANT_ID` | `assistant-ui-claude` (07-examples.md:5364) |
| Run | `pnpm --filter @examples/assistant-ui-claude dev`, open Vite URL (usually `http://localhost:5173`) (07-examples.md:5364) |
| `langgraph.json` | `"assistant-ui-claude": "./agent.ts:agent"` (07-examples.md:5463) |

## `useStream` showcase apps: ui-react, ui-multimodal, ui-react-transport, angular/svelte/vue
Covers `examples/ui-react/`, `examples/ui-multimodal/`, `examples/ui-react-transport/`, `examples/ui-angular/`, `examples/ui-svelte/`, `examples/ui-vue/` (07-examples.md:35925, 07-examples.md:33441, 07-examples.md:43560, 07-examples.md:32387, 07-examples.md:45340, 07-examples.md:45975).

`ui-react/langgraph.json` registers eleven assistants (07-examples.md:36264): `branching-chat`, `nested-stategraph`, `react-agent`, `deep-agent`, `human-in-the-loop`, `headless-tools`, `summarization-agent`, `reasoning-agent`, `tool-streaming`, `fan-out`, `research-timeline` (each `./src/agents/<name>.ts:agent`). `src/App.tsx` selects examples via `?agent=` + `?transport=` URL params, defaults `transport: "sse"`, and syncs `window.history.replaceState` on change (07-examples.md:36328).

Minimal cross-framework agent is identical in Angular/Svelte/Vue (07-examples.md:32826, 07-examples.md:45806, 07-examples.md:46447):

```ts
const llm = new ChatOpenAI({ model: "gpt-4o-mini" });
const schema = z.object({
  messages: z.custom<BaseMessage[]>().register(registry, MessagesZodMeta),
});
export const graph = new StateGraph(schema)
  .addNode("agent", async ({ messages }) => ({
    messages: await llm.invoke(messages),
  }))
  .addEdge(START, "agent")
  .compile();
```

Vue frontend uses `useStream({ assistantId: "agent", apiUrl: "http://localhost:2024" })` from `@langchain/vue` (07-examples.md:46047). The multimodal `src/agent.ts` fans out from `storyteller` (`gpt-5-mini`, exactly three paragraphs) to `visualizer_0..2` + `narrator_0..2` in one superstep, with per-node checkpoint namespaces (`<node_name>:<uuid>`) scoped by `useImages`/`useAudio`/`useMessages` (07-examples.md:34669).

## Truncated files note
The chunk truncates long file bodies with `... (truncated, N more characters)` markers instead of full text; claims above use only the visible excerpts. Cut files include at minimum: `agent_executor/base.ipynb` (07-examples.md:321), `ai-elements/CHANGELOG.md` (07-examples.md:693), `ai-elements/src/components/ai-elements/code-block.tsx` and `prompt-input.tsx` (07-examples.md:1571, 07-examples.md:2565), `assistant-ui-claude/CHANGELOG.md` and `src/components/claude.tsx` (07-examples.md:5361, 07-examples.md:5796), `chat_agent_executor_with_function_calling/base.ipynb` (07-examples.md:6842), `chatbot-simulation-evaluation/agent-simulation-evaluation.ipynb` (07-examples.md:7226), `chatbots/customer_support_small_model.ipynb` (07-examples.md:7569), most `how-tos/*.ipynb` bodies (e.g. 07-examples.md:7907, 07-examples.md:8032, 07-examples.md:8044, 07-examples.md:10605, 07-examples.md:11837, 07-examples.md:12947), and `ui-react/src/styles.css` (07-examples.md:39896). No contents beyond the visible excerpts are asserted.

**Covers:** `examples/` runnable demos and agent workflow patterns: notebook starters (`agent_executor`, `quickstart`, `chatbots`, `rag`, `plan-and-execute`, `reflection`, `rewoo`, `multi_agent`); `how-tos/` topic notebooks; `sql-agent/sql_agent.ts`; `streaming/` in-process/remote harness (`README`, `langgraph.json`, `src/agents`, `src/api`, `src/basic`, `src/messages`, `src/a2a`); chat UIs (`ai-elements`, `assistant-ui-claude`); `useStream` showcase apps (`ui-react`, `ui-multimodal`, `ui-react-transport`, `ui-angular`, `ui-svelte`, `ui-vue`)
