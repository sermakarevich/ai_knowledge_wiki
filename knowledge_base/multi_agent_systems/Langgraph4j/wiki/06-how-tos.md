[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# how-tos
**In one sentence:** The `how-tos` component is a runnable Java-notebook and JUnit companion library that demonstrates LangGraph4j graph patterns end to end, from RAG and agent executors to persistence, streaming, subgraphs, and issue reproductions.
## Key points
- How-tos are written as Java-based notebooks, and the current choice is `rapaio-jupyter-kernel` after evaluating `cyrilou242/jnotebook`, `JBang`, and `rapaio-jupyter-kernel` (`how-tos/README.md:9-21`).
- The Maven module is `org.bsc.langgraph4j:langgraph4j-howtos` (`langgraph4j-how-tos`, parent `langgraph4j-parent:1.9.3`, Java 17) depending on `langgraph4j-core`, `langgraph4j-langchain4j`, and `langgraph4j-agent-executor` plus LangChain4j `langchain4j`, `langchain4j-mcp`, `langchain4j-open-ai`, `langchain4j-ollama`, and `langchain4j-web-search-engine-tavily` (`how-tos/pom.xml:75-41`).
- The build excludes `**/*ITest.java` from surefire and sets `maven-deploy-plugin` `<skip>true</skip>` (`how-tos/pom.xml:63-79`).
- Notebook-to-docs conversion is `jupyter nbconvert --to markdown $NB --output-dir=src/site/markdown` with `NB="${1:-*.ipynb}"` after `source .venv/bin/activate` (`how-tos/convertnb.sh:1-12`).
- The RAG track ports LangGraph tutorials to Java: Adaptive RAG grades answers with an `AnswerGrader` (`gpt-4o-mini`), Agentic RAG decides when to search a vector store versus answering directly, and Corrective RAG (CRAG) grades retrieved documents and falls back to rewritten-query web search (`how-tos/adaptiverag.ipynb:99-126`, `how-tos/agentic-rag.ipynb:1-7`, `how-tos/corrective-rag.ipynb:1-7`).
- The agent-pattern track covers `Agent Executor`, `Agent Executor + MCP`, ReACT function-calling, multi-agent supervisor delegation, plan-and-execute (`planner → agent → replan`), basic reflection (`generate ⇄ reflect`), and prompt chaining (joke → punchline check → improve) (`how-tos/agentexecutor.ipynb:1`, `how-tos/agentexecutor-mcp.ipynb:1-7`, `how-tos/react-demo.ipynb:1-5`, `how-tos/multi-agent-supervisor.ipynb:1-7`, `how-tos/plan-and-execute.ipynb:1-12`, `how-tos/basic-reflection.ipynb:1-16`, `how-tos/prompt-chaining.ipynb:1-5`).
- Graph-mechanics notebooks cover persistence via `Checkpointer`/`MemorySaver`, time-travel get/update of past state, wait-for-user-input interrupts, parallel-branch fork-join execution, streaming from parallel branches, three subgraph compositions, PlantUML rendering via `GraphRepresentation`, hooks via `NodeHook.WrapCall`, and LLM streaming (`how-tos/persistence.ipynb:1-9`, `how-tos/time-travel.ipynb:1-10`, `how-tos/wait-user-input.ipynb:1`, `how-tos/parallel-branch.ipynb:1-12`, `how-tos/streaming-parallel-branch.ipynb:1-5`, `how-tos/plantuml.ipynb:1`, `how-tos/hooks.ipynb:1`).
- CI-friendly `src/test/java/org/bsc/langgraph4j` mirrors the notebooks with `*StubTest` (deterministic, no API key) versus `*ITest` (live model/network, excluded from surefire), plus `DotEnvConfig` `.env` loading and `Hooks.LoggingNodeHook` diagnostics (`how-tos/src/test/java/org/bsc/langgraph4j/AgenticRagStubTest.java:31-36`, `how-tos/src/test/java/org/bsc/langgraph4j/DotEnvConfig.java:12-40`, `how-tos/src/test/java/org/bsc/langgraph4j/Hooks.java:28-40`).
---
## Notebook infrastructure — README, convertnb.sh, pom.xml, logging
How Java notebooks are authored, converted, built, and logged (`how-tos/README.md:9-21`):
```markdown
## JAVA NOTEBOOKS
Idea is to write how-tos using Java Based Notebooks.
```
Evaluated kernels (`how-tos/README.md:11-19`):

| Candidate | Chunk description |
|---|---|
| `cyrilou242/jnotebook` | interprets Java JShell files and render them as notebook |
| `JBang` | Lets create, edit and run self-contained source-only Java programs with unprecedented ease |
| `rapaio-jupyter-kernel` | Jupyter kernel for Java language based on JShell. It implements Jupyter message specification version 5.4, and it requires Java 22 |

Current choice (`how-tos/README.md:21`): `rapaio-jupyter-kernel`.

Conversion script (`how-tos/convertnb.sh:1-12`):
```bash
source .venv/bin/activate
NB="${1:-*.ipynb}"
jupyter nbconvert --to markdown $NB --output-dir=src/site/markdown
echo "Conversion complete!"
```

Build coordinates (`how-tos/pom.xml:72-91`):
```xml
<parent>
    <groupId>org.bsc.langgraph4j</groupId>
    <artifactId>langgraph4j-parent</artifactId>
    <version>1.9.3</version>
</parent>
<artifactId>langgraph4j-howtos</artifactId>
<name>langgraph4j::how-tos</name>
<description>Langgraph4j HOW-TOS</description>
<properties>
    <maven.compiler.source>17</maven.compiler.source>
    <maven.compiler.target>17</maven.compiler.target>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
</properties>
```

Dependency table (`how-tos/pom.xml:93-57`):

| groupId | artifactId | version |
|---|---|---|
| `org.bsc.langgraph4j` | `langgraph4j-core` | `${project.version}` |
| `org.bsc.langgraph4j` | `langgraph4j-langchain4j` | `${project.version}` |
| `org.bsc.langgraph4j` | `langgraph4j-agent-executor` | `${project.version}` |
| `dev.langchain4j` | `langchain4j` | `${langchain4j.version}` |
| `dev.langchain4j` | `langchain4j-mcp` | `${langchain4j.beta}` |
| `dev.langchain4j` | `langchain4j-open-ai` | `${langchain4j.version}` |
| `dev.langchain4j` | `langchain4j-ollama` | `${langchain4j.version}` |
| `dev.langchain4j` | `langchain4j-web-search-engine-tavily` | `${langchain4j.beta}` |
| `org.slf4j` | `slf4j-api` / `slf4j-jdk14` | inherited |
| `org.junit.jupiter` | `junit-jupiter` | `test` scope |

Surefire/deploy flags (`how-tos/pom.xml:61-79`):
```xml
<excludes><exclude>**/*ITest.java</exclude></excludes>
...
<artifactId>maven-deploy-plugin</artifactId>
<configuration><skip>true</skip></configuration>
```

Logging (`how-tos/logging.properties:1-48`, `how-tos/logging.ipynb:1-10`):
```properties
.level = SEVERE
handlers = java.util.logging.ConsoleHandler
java.util.logging.ConsoleHandler.level = ALL
java.util.logging.ConsoleHandler.formatter = java.util.logging.SimpleFormatter
java.util.logging.SimpleFormatter.format=%5$s %6$s%n
org.bsc.langgraph4j.level = FINEST
org.bsc.langgraph4j.langchain4j.generators.level = INFO
org.bsc.langgraph4j.serializer.std.ObjectOutputWithMapper.level = INFO
LG4J.level = INFO
AdaptiveRag.level = FINEST
AgentExecutor.level = FINEST
time-travel.level = FINEST
```
Notebooks load it verbatim (`how-tos/adaptiverag.ipynb:110-116`, `how-tos/agentic-rag.ipynb:66-74`):
```java
try( var file = new java.io.FileInputStream("./logging.properties")) {
    java.util.logging.LogManager.getLogManager().readConfiguration( file );
}
var log = org.slf4j.LoggerFactory.getLogger("AdaptiveRag");
```

## RAG how-tos — adaptiverag, agentic-rag, corrective-rag
Three ports of LangGraph RAG tutorials, all using the `%dependency /add-repo local`, `%dependency /add`, `%dependency /resolve` notebook preamble with `langchain4jVersion` / `langgraph4jVersion` variables (`how-tos/adaptiverag.ipynb:42-47`, `how-tos/agentic-rag.ipynb:17-24`).

### adaptiverag.ipynb — `AnswerGrader` binary grader
Tests issue `#32` on the `AdaptiveRag` implementation's `AnswerGrader` task (`how-tos/adaptiverag.ipynb:119-126`):
```java
public class AnswerGrader implements Function<AnswerGrader.Arguments,AnswerGrader.Score> {
    static final String MODELS[] =  { "gpt-3.5-turbo-0125", "gpt-4o-mini" };
    public static class Score {
        @Description("Answer addresses the question, 'yes' or 'no'")
        public String binaryScore;
    }
    @StructuredPrompt("""
User question:
{{question}}
LLM generation:
{{generation}}
""")
    record Arguments(String question, String generation) {}
    interface Service {
        @SystemMessage("""
You are a grader assessing whether an answer addresses and/or resolves a question.
Give a binary score 'yes' or 'no'. Yes, means that the answer resolves the question otherwise return 'no'
        """)
        Score invoke(String userMessage);
    }
```
Runtime: `OpenAiChatModel.builder().apiKey(System.getenv("OPENAI_API_KEY")).modelName(MODELS[1]).timeout(Duration.ofMinutes(2)).logRequests(true).logResponses(true).maxRetries(2).temperature(0.0).maxTokens(2000).build()`, then `AiServices.create(Service.class, chatLanguageModel)` and `StructuredPromptProcessor.toPrompt(args)` (`how-tos/adaptiverag.ipynb:185-211`). Observed outputs are `Score: no` for `("What are the four operations ? ", "LLM means Large Language Model")` and `Score: yes` for the addition/subtraction/multiplication/division answer (`how-tos/adaptiverag.ipynb:217-285`).

### agentic-rag.ipynb — retrieval agent that decides when to search
Port of LangGraph Agentic RAG: LangChain4j provides model, retrieval, embedding, vector-store, and tool APIs; LangGraph4j provides graph orchestration (`how-tos/agentic-rag.ipynb:1-7`). Preprocessing fetches three Lilian Weng posts via `UrlDocumentLoader.load(url, new TextDocumentParser())` (`how-tos/agentic-rag.ipynb:86-113`):
```java
var urls = List.of(
        "https://lilianweng.github.io/posts/2024-11-28-reward-hacking/",
        "https://lilianweng.github.io/posts/2024-07-07-hallucination/",
        "https://lilianweng.github.io/posts/2024-04-12-diffusion-video/"
);
var docs = urls.stream()
        .map(url -> UrlDocumentLoader.load(url, new TextDocumentParser()))
        .toList();
```
Split with `DocumentSplitters.recursive(100, 50)` (`how-tos/agentic-rag.ipynb:115-125`); embed with `OpenAiEmbeddingModel.builder().apiKey(System.getenv("OPENAI_API_KEY")).modelName("text-embedding-3-small").build()` into `InMemoryEmbeddingStore<TextSegment>` via `EmbeddingStoreIngestor.builder().documentSplitter(textSplitter).embeddingModel(embeddingModel).embeddingStore(embeddingStore).build()` then `ingestor.ingest(docs)`, retrieved with `EmbeddingStoreContentRetriever.builder().embeddingStore(embeddingStore).embeddingModel(embeddingModel).maxResults(3).build()` (`how-tos/agentic-rag.ipynb:135-168`). Tool surface (`how-tos/agentic-rag.ipynb:170-202`):
```java
class BlogTools {
    @Tool("Search and return information about Lilian Weng blog posts.")
    String retrieveBlogPosts(@P("search query") String query) {
        return retriever.retrieve(new Query(query)).stream()
                .map(content -> content.textSegment().text())
                .collect(Collectors.joining("\n\n"));
    }
}
var toolService = LC4jToolService.builder()
        .toolsFromObject(new BlogTools(retriever))
        .build();
```
Response model is `OpenAiChatModel.builder().apiKey(System.getenv("OPENAI_API_KEY")).modelName("gpt-5.4-mini").temperature(0.0).build()` with `NodeAction`, `LC4jStateSerializer`, and `MessagesState` (`how-tos/agentic-rag.ipynb:212-234`).

### corrective-rag.ipynb — CRAG
Ports the historical LangGraph Corrective RAG tutorial: grade every retrieved document, keep relevant local documents, and use a rewritten query plus web search when retrieval is empty or any document is irrelevant (`how-tos/corrective-rag.ipynb:1-10`). Declared flow: `START -> retrieve -> grade_documents -> generate -> END` (with web-search fallback on irrelevant/empty retrieval) (`how-tos/corrective-rag.ipynb:4-10`).

## Agent patterns — executor, ReACT, supervisor, plan-and-execute, reflection, prompt chaining
### agentexecutor.ipynb / agentexecutor-mcp.ipynb — `langgraph4j-agent-executor`
`# Agent Executor` and `# Agent Executor + [MCP]` showing MCP use in the agent executor (`how-tos/agentexecutor.ipynb:1`, `how-tos/agentexecutor-mcp.ipynb:1-7`). Both clear the Jupyter kernel cache with `rm -rf \{userHomeDir}/Library/Jupyter/kernels/rapaio-jupyter-kernel/mima_cache/org/bsc/langgraph4j` then add the local Maven repo (`how-tos/agentexecutor.ipynb:11-24`, `how-tos/agentexecutor-mcp.ipynb:12-24`); the MCP variant additionally adds `langgraph4j-agent-executor` and `langchain4j-mcp` dependencies (`how-tos/agentexecutor-mcp.ipynb:25-40`).

### react-demo.ipynb — function calling
`# Agent Demo`: simple function calling using the langchain4j framework, illustrated with `src/site/resources/ReACT.jpg` (`how-tos/react-demo.ipynb:1-5`).

### multi-agent-supervisor.ipynb — LLM supervisor delegation
`# Multi-agent supervisor`: uses an LLM to orchestrate different agents by creating an agent group with a supervisor to delegate tasks (`how-tos/multi-agent-supervisor.ipynb:1-7`).

### plan-and-execute.ipynb — planner/agent/replan loop
Port of LangGraph Plan-and-Execute, related to issue `#8` (`how-tos/plan-and-execute.ipynb:1-8`):
```
START → planner → agent → replan ──► (continue) → agent
                      ↑               │
                      └───────────────┘
```

### basic-reflection.ipynb — generate/reflect loop
Port of LangGraph Reflection, related to issue `#8`, with nodes `generate` (produce or revise a draft) and `reflect` (critique and suggest improvements), stopping after `MAX_ROUNDS` (`how-tos/basic-reflection.ipynb:1-16`):
```
START → generate → reflect ──► (continue) → generate
              ↑                 │
              └─────────────────┘
                                └──► END
```
Modes: `Stub` (deterministic draft/critique, no API key) and `LLM` (LangChain4j `AiServices` writer + critic, `OPENAI_API_KEY`) (`how-tos/basic-reflection.ipynb:10-16`).

### prompt-chaining.ipynb — joke pipeline
Original tutorial Prompt chaining: runs a sequence of LLM calls where each step uses the previous result; generates a joke, checks for a punchline, and improves only when needed; setup requires `OPENAI_API_KEY` (`how-tos/prompt-chaining.ipynb:1-12`).

## Graph mechanics — persistence, time-travel, input, parallelism, subgraphs, diagrams, hooks, streaming
### persistence.ipynb / time-travel.ipynb / wait-user-input.ipynb
Persistence: many AI applications need memory across interactions; in LangGraph4j memory comes from `Checkpointer`s such as `MemorySaver` passed in configuration when compiling the `StateGraph` (`how-tos/persistence.ipynb:1-9`). Time-travel: once checkpointing is on, get or update agent state at any point to surface interrupts for approval, rewind to reproduce/avoid issues, or embed the agent in a larger system (`how-tos/time-travel.ipynb:1-10`). Wait-for-input is `# Wait for User Input` (`how-tos/wait-user-input.ipynb:1`).

### parallel-branch.ipynb / streaming-parallel-branch.ipynb
`# How to create branches for parallel node execution`: only the Fork-Join model is supported (`how-tos/parallel-branch.ipynb:1-12`). Streaming variant runs three independent data sources in parallel where each branch returns an `AsyncGenerator`, reports progress as chunks, finishes with `Data.done(...)`, and merges into one shared list with `Channels.appender(ArrayList::new)`; deterministic, no API key or network (`how-tos/streaming-parallel-branch.ipynb:1-5`).

### Subgraphs — compiledgraph, nodeaction, stategraph
Three samples: `# Subgraph as compiled graph sample`, `# Subgraph as node action sample`, `# Subgraph as state graph sample` (`how-tos/subgraph-as-compiledgraph.ipynb:1`, `how-tos/subgraph-as-nodeaction.ipynb:1`, `how-tos/subgraph-as-stategraph.ipynb:1`).

### plantuml.ipynb — `GraphRepresentation` to PlantUML
`# Langgraph4j to PlantUML diagram` with `Utility to render graph respresentation in PlantUML` and `## Langgraph4j workflow to PlantUML diagram` (`how-tos/plantuml.ipynb:1-20`):
```java
import net.sourceforge.plantuml.SourceStringReader;
import net.sourceforge.plantuml.FileFormatOption;
import net.sourceforge.plantuml.FileFormat;
import org.bsc.langgraph4j.GraphRepresentation;
void displayDiagram( String diagram ) throws IOException {
    var reader = new SourceStringReader(diagram);
    try(var imageOutStream = new java.io.ByteArrayOutputStream()) {
        var description = reader.outputImage( imageOutStream, 0, new FileFormatOption(FileFormat.PNG));
        var imageInStream = new java.io.ByteArrayInputStream(  imageOutStream.toByteArray() );
        var image = javax.imageio.ImageIO.read( imageInStream );
        display(  image );
    }
}
```
Demo diagram text is `@startuml / title my first diagram / A --> B / @enduml` with dependency `net.sourceforge.plantuml:plantuml-mit:1.2025.3` (`how-tos/plantuml.ipynb:18-24`).

### hooks.ipynb + `Hooks.java` — `NodeHook.WrapCall`
`# Hooks Samples` (`how-tos/hooks.ipynb:1`). Java companion defines `LoggingNodeHook<State extends AgentState>(Logger log) implements NodeHook.WrapCall<State>` with `applyWrap(String nodeId, State state, RunnableConfig config, AsyncNodeActionWithConfig<State> action)` logging start/end via `config.nodeId()` (`how-tos/src/test/java/org/bsc/langgraph4j/Hooks.java:28-40`):
```java
log.info("node action fo node '{}' start with state:{}", config.nodeId(), state);
return action.apply(state, config)
        .whenComplete( ( result, exception ) -> {
            log.info("node action fo node '{}' end with request update:{}", config.nodeId(), CollectionsUtils.toString(result));
        });
```
Test wires `new StateGraph<>(MessagesState.SCHEMA, State::new).addWrapCallNodeHook(new LoggingNodeHook<>(log)).addNode("node_1", ...).addNode("node_2", ...).addNode("node_3", ...).addNode("node_4", ...).addEdge(START,"node_1")...compile()` and invokes with `GraphInput.noArgs(), RunnableConfig.empty()` (`how-tos/src/test/java/org/bsc/langgraph4j/Hooks.java:55-72`).

### llm-streaming.ipynb / llm-streaming-springai.ipynb / getting-started.ipynb / logging.ipynb
`# How to integrate Langchain4j LLM streaming in Langgraph4j` and its Spring-AI variant, `# Getting Started`, and the logging notebook whose first cell pins `slf4jVersion = "2.0.9"` and `langgraph4jVersion = "1.9.3"` (`how-tos/llm-streaming.ipynb:1`, `how-tos/llm-streaming-springai.ipynb:1`, `how-tos/getting-started.ipynb:1`, `how-tos/logging.ipynb:1-6`).

## Issue reproductions and test/support sources
Issue notebooks verify reported bugs: `#99 Edge Update Logic Error During Subgraph Processing`, `#118 How to interrupt graph while streaming node output?`, plus `issue51`, `issue78`, `issue93`, `issue305` notebooks (`how-tos/issue99.ipynb:1-4`, `how-tos/issue118.ipynb:1-4`). Java tests in `how-tos/src/test/java/org/bsc/langgraph4j` include `AgentWebITest` (Tavily `WebSearchContentRetriever` with `maxResults(3)` + Ollama `qwen2.5-coder:latest` at `http://localhost:11434`, `temperature(0.0)`, `TAVILY_API_KEY`), `AgenticRagStubTest` (deterministic `BlogTools.retrieveBlogPosts` returning the two-reward-hacking-types string, `LC4jToolService.builder().toolsFromObject(...)`, `node_async`/`edge_async`, `MessagesState`), `BasicReflectionITest`/`BasicReflectionStubTest`, `CorrectiveRagITest`/`CorrectiveRagStubTest`/`CorrectiveRagWorkflow`, `Issue100Test`, `Issue102Test`, `Issue104Test`, `Issue118ITest`, `Issue128ITest`, `Issue99Test`, `MCPIntegrationITest`, `MultiAgentSupervisorITest`, `PlanAndExecuteITest`/`PlanAndExecuteStubTest`, `PromptChainingStubTest`, `StreamingParallelBranchFlowTest`, `StreamingTestITest` (`how-tos/src/test/java/org/bsc/langgraph4j/AgentWebITest.java:17-40`, `how-tos/src/test/java/org/bsc/langgraph4j/AgenticRagStubTest.java:31-52`):

| Support file | Exact behavior |
|---|---|
| `DotEnvConfig.java` | `load()` walks up to 3 parents for `.env` then `System.getProperties().putAll(properties)`; `valueOf(key)` prefers `System.getenv(key)` then `System.getProperty(key)` (`how-tos/src/test/java/org/bsc/langgraph4j/DotEnvConfig.java:12-40`) |
| `docker-compose.yml` | `pgvector/pgvector:pg16` service `mcp-test`, db `mcp_db` / user `admin` / password `bsorrentino`, port `5432:5432`, mounts `./init_schema.sql` (`how-tos/src/docker/docker-compose.yml:1-17`) |
| `init_schema.sql` | `project` (`project_id`, `name`, `description`) and `issue` (`issue_id`, `project_id`, `title`, `description`, `status`, `priority`) tables with `status IN ('Open','In Progress','Resolved','Closed','Reopened')`, `priority IN ('Low','Medium','High','Critical')`, `ON DELETE CASCADE`, plus sample rows (`how-tos/src/docker/init_schema.sql:1-44`) |

> Truncation note: the chunk truncates the bodies of `adaptiverag.ipynb`, `agentexecutor-mcp.ipynb`, `agentexecutor.ipynb`, `agentic-rag.ipynb`, `basic-reflection.ipynb`, `corrective-rag.ipynb`, `getting-started.ipynb`, `hooks.ipynb`, `issue118.ipynb`, `issue305.ipynb`, `issue51.ipynb`, `issue78.ipynb`, `issue93.ipynb`, `issue99.ipynb`, `llm-streaming-springai.ipynb`, `llm-streaming.ipynb`, `multi-agent-supervisor.ipynb`, `parallel-branch.ipynb`, `persistence.ipynb`, `plan-and-execute.ipynb`, `plantuml.ipynb`, `prompt-chaining.ipynb`, `react-demo.ipynb`, `streaming-parallel-branch.ipynb`, `subgraph-as-compiledgraph.ipynb`, `subgraph-as-nodeaction.ipynb`, `subgraph-as-stategraph.ipynb`, `time-travel.ipynb`, and `wait-user-input.ipynb`, so only the visible cells/excerpts above are documented and the cut tails are not guessed.

**Covers:** `how-tos/README.md`, `how-tos/*.ipynb` (`adaptiverag`, `agentexecutor-mcp`, `agentexecutor`, `agentic-rag`, `basic-reflection`, `corrective-rag`, `getting-started`, `hooks`, `issue118`, `issue305`, `issue51`, `issue78`, `issue93`, `issue99`, `llm-streaming-springai`, `llm-streaming`, `logging`, `multi-agent-supervisor`, `parallel-branch`, `persistence`, `plan-and-execute`, `plantuml`, `prompt-chaining`, `react-demo`, `streaming-parallel-branch`, `subgraph-as-compiledgraph`, `subgraph-as-nodeaction`, `subgraph-as-stategraph`, `time-travel`, `wait-user-input`), `how-tos/convertnb.sh`, `how-tos/pom.xml`, `how-tos/logging.properties`, `how-tos/src/docker/docker-compose.yml`, `how-tos/src/docker/init_schema.sql`, `how-tos/src/test/java/org/bsc/langgraph4j/*.java`
