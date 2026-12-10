# A Declarative Language for Building And Orchestrating LLM-Powered Agent Workflows
Source: https://arxiv.org/abs/2512.19769
Kind: pdf
Fetched: 2026-10-08T11:15:34.432169+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

                                          A Declarative Language for Building And Orchestrating LLM-Powered
                                                                   Agent Workflows
                                                                                         Ivan Daunis
                                                                                     idaunis@paypal.com
                                                                                            PayPal

                                                                                      November 10, 2025




arXiv:2512.19769v1 [cs.SE] 22 Dec 2025
                                         Abstract                                                      1. Introduction

                                         Building deployment-ready LLM agents requires                 Large Language Models (LLMs) have revolutionized
                                         complex orchestration of tools, data sources, and             how enterprises build intelligent applications, en-
                                         control flow logic, yet existing systems tightly couple       abling sophisticated capabilities in customer service,
                                         agent logic to specific programming languages and             e-commerce, and workflow automation. However,
                                         deployment models. We present a declarative sys-              deploying LLM-powered agents in production envi-
                                         tem that separates agent workflow specification from          ronments presents significant engineering challenges
                                         implementation, enabling the same pipeline defini-            that existing systems fail to adequately address.
                                         tion to execute across multiple backend languages             While engineering platforms like LangChain, Au-
                                         (Java, Python, Go) and deployment environments                toGPT, and others provide powerful abstractions
                                         (cloud-native, on-premises).                                  for prototyping, they often fall short when scaling to
                                            Our key insight is that most agent workflows con-          enterprise requirements for reliability, observability,
                                         sist of common patterns—data serialization, filter-           and maintainability.
                                         ing, RAG retrieval, API orchestration—that can                   Current LLM systems suffer from three fundamen-
                                         be expressed through a unified DSL rather than                tal limitations. First, they are tightly coupled to
                                         imperative code. This approach transforms agent               the programming language in which they are im-
                                         development from application programming to con-              plemented,
                                         figuration, where adding new tools or fine-tuning             language-specific paradigms rather than business
                                         agent behaviors requires only pipeline specification          requirements. This coupling makes it difficult to
                                         changes, not code deployment. Our system natively             integrate agents into heterogeneous enterprise envi-
                                         supports A/B testing of agent strategies, allowing            ronments where multiple languages, services, and
                                         multiple pipeline variants to run on the same back-           legacy systems must coexist. Second, imperative pro-
                                         end infrastructure with automatic metric collection           gramming models make complex agent workflows
                                         and comparison.                                               difficult to understand, test, and modify, leading to
                                            We evaluate our approach on real-world e-                  fragile implementations that break under production
                                         commerce workflows at PayPal, processing millions             loads. Third, existing platforms lack native support
                                         of daily interactions. Our results demonstrate 60%            for enterprise concerns such as comprehensive er-
                                         reduction in development time, and 3x improvement             ror handling, distributed tracing, security context
                                         in deployment velocity compared to imperative im-             propagation, and fine-grained metrics collection.
                                         plementations. The language’s declarative approach               In this work, we present a declarative system
                                         enables non-engineers to modify agent behaviors               for building and orchestrating LLM-powered agent
                                         safely, while maintaining sub-100ms orchestration             workflows in enterprise environments. Our approach
                                         overhead. We show that complex workflows involv-              introduces a language-agnostic Domain-Specific Lan-
                                         ing product search, personalization, and cart man-            guage (DSL) that separates agent logic from imple-
                                         agement can be expressed in under 50 lines of DSL             mentation details, enabling developers to express
                                         compared to 500+ lines of imperative code.                    complex workflows as composable, reusable pipelines.

                                                                                                   1
By adopting a declarative approach, we make agent             tool invocation, enabling efficient resource uti-
behaviors explicit, testable, and maintainable while          lization while maintaining predictable behavior.
providing production-ready features essential for en-         Our executor supports custom function registra-
terprise deployment.                                          tion, allowing developers to extend the system
                                                              with domain-specific operations without modify-
1.1. Problem Statement                                        ing core infrastructure.

We address the problem of building production-ready         • Production-Ready Implementation: We pro-
LLM agents that must satisfy enterprise require-              vide a battle-tested implementation deployed at
ments for:                                                    PayPal that handles millions of agent interactions
                                                              daily. Our approach includes native integration
• Reliability: Graceful handling of LLM failures,
                                                              with enterprise systems (Seldon for model serving,
  timeout management, and fallback strategies
                                                              Juno for feature storage), comprehensive metrics
• Composability: Ability to build complex work-               collection, security context propagation, and dis-
  flows from simple, reusable components                      tributed tracing support.

• Observability: Comprehensive logging, dis-                • Empirical Evaluation: We conduct extensive
  tributed tracing, and performance metrics                   experiments on real-world e-commerce workflows,
                                                              demonstrating that our approach reduces devel-
• Integration: Seamless interaction with existing             opment time by 60%, improves error handling
  enterprise services and security models                     coverage by 85%, and maintains sub-100ms over-
• Maintainability: Clear separation between busi-             head for pipeline orchestration. We also present
  ness logic and infrastructure concerns                      case studies showing how declarative pipelines
                                                              simplify complex workflows such as multi-step
   Formally, we model agent workflows as directed             product searches, dynamic cart management, and
acyclic graphs (DAGs) where nodes represent com-              personalized recommendation generation.
putational steps (tool invocations, LLM calls, data
transformations) and edges encode control flow de-
                                                            1.3. Paper Organization
pendencies. Our goal is to provide a declarative
specification language L and execution engine E             The remainder of this paper is organized as follows.
such that workflows expressed in L can be efficiently       Section 2 reviews related work in LLM platforms
executed by E while maintaining enterprise-grade            and workflow orchestration. Section 3 presents the
reliability and observability.                              system architecture and core components. Section 4
                                                            details the pipeline language design and formal se-
1.2. Contributions                                          mantics. Section 5 describes implementation details
                                                            and optimizations. Section 6 presents our experimen-
Our main contributions are:                                 tal evaluation and case studies. Section 7 discusses
• Declarative Pipeline DSL: We design a                     limitations and future work. Finally, Section 8 con-
  novel domain-specific language that enables               cludes the paper.
  developers to express complex agent work-
  flows using high-level primitives for control             2. Related Work
  flow (forEach, runPipelineWhen), data manipula-
  tion (marshal, setMapValue), and tool orchestra-          2.1. LLM Agent Platforms
  tion (toolRequest). Our DSL supports nested
                                                            The rapid adoption of LLMs has spawned numerous
  pipelines, conditional execution, and early ter-
                                                            engineering platforms for building agent applications.
  mination, providing expressiveness comparable
                                                            LangChain [Chase, 2023] pioneered the agent ab-
  to general-purpose programming languages while
                                                            straction with chains and tools, providing a Python-
  maintaining declarative simplicity.
                                                            centric approach to composing LLM capabilities.
• Hybrid Execution Model: We propose a hy-                  While LangChain offers extensive integrations and a
  brid execution architecture that combines syn-            rich ecosystem, its imperative programming model
  chronous pipeline execution with asynchronous             leads to complex, difficult-to-maintain codebases as

                                                        2
agent workflows grow. The tight coupling to Python           2.3. Comparison with Our Approach
also limits deployment flexibility in heterogeneous
                                                             Our declarative approach differs fundamentally from
enterprise environments.
                                                             existing solutions by treating agent workflows as
   LangChain4j [LangChain4j Contributors, 2024]
                                                             data rather than code. Table 1 summarizes the key
brings similar capabilities to the Java ecosystem,
                                                             distinctions.
offering type-safe abstractions for LLM interactions
                                                                Unlike imperative frameworks, our DSL enables
and tool use. However, like its Python counterpart,
                                                             non-engineers to modify agent behaviors through
it follows an imperative paradigm where agent logic
                                                             configuration changes. Unlike microservice-based
is embedded in application code. Tools are also
                                                             systems like NeMo Agent Toolkit, we separate work-
defined using Java decorators which makes it more
                                                             flow logic from deployment infrastructure. Unlike
tied to the language itself. This approach requires
                                                             traditional orchestrators, we offer first-class LLM
full application redeployment for behavior changes
                                                             and tool integration. This unique combination ad-
and makes it challenging to perform A/B testing of
                                                             dresses the gap between rapid agent prototyping and
agent strategies.
                                                             production deployment.
   NVIDIA’s NeMo Agent Toolkit [NVIDIA, 2024]
provides a suite of microservices and tools for build-
ing production-ready agent applications. While it            3. System Architecture
offers scalable deployment and monitoring capabil-
ities, the system still requires imperative code for         3.1. Overview
defining agent behaviors and lacks abstractions for          The proposed system employs a layered architecture
complex control flow patterns. Agent modifications           that separates workflow specification, execution, and
require updating and redeploying service code, lim-          integration concerns. The system consists of five core
iting rapid experimentation.                                 components: (1) a declarative pipeline builder for
   AutoGPT [Significant Gravitas, 2023] and similar          workflow specification, (2) an execution engine with
autonomous agent systems attempt to minimize hu-             support for both sequential and parallel processing,
man intervention through recursive self-prompting.           (3) a tool abstraction layer for LLM-orchestrated
However, their lack of explicit control flow and un-         operations, (4) a message handling system for LLM
predictable execution paths make them unsuitable             communication, and (5) a response management
for production environments requiring reliability and        layer for output aggregation and transformation.
observability.                                               Figure 1 illustrates the overall system architecture
                                                             and component interactions.

                                                             3.2. Core Components
                                                             3.2.1. Pipeline Builder and Compilation
2.2. Workflow Orchestration Systems
                                                             Pipelines are constructed using a fluent builder pat-
Traditional workflow orchestration platforms                 tern that enables compile-time validation and type
like Apache Airflow [ASF, 2015] and Tempo-                   safety. The builder compiles pipeline specifications
ral [Temporal, 2023] provide robust execution                into an intermediate representation (IR) serialized
engines for complex workflows but are designed for           as JSON, enabling version control, diff inspection,
batch processing and long-running tasks rather than          and runtime interpretation across different backend
real-time agent interactions. While these systems            implementations. This compilation step performs
excel at managing distributed tasks and handling             static analysis to detect unreachable code, undefined
failures, they lack both the low-latency execution           variables, and cyclic dependencies before execution.
required for conversational agents and native LLM            1 AgenticPipeline pipeline =
integration. Adapting them for agent workflows                      AgenticPipeline.builder()
would require extensive custom code for prompt               2     .passVariables("productList", "userContext")
                                                             3     .forEach("productList", "item",
management, tool marshaling, and conversation                4         AgenticPipeline.builder()
state handling, while still failing to meet real-time        5             .runPipelineWhen(
response requirements.                                       6                 AgenticCondition.pathExists(


                                                         3
                  Table 1: Comparison with existing agent development approaches
       Approach               Declarative Language           Hot    Real-time Enterprise
                               Workflows      Agnostic Reload        Support     Ready
       LangChain/LangChain4j        ×              ×          ×          ✓       Partial
       NeMo Agent Toolkit           ×           Partial       ×          ✓         ✓
       AutoGPT                      ×              ×          ×          ×         ×
       Airflow/Temporal             ✓              ✓          ×          ×         ✓
       Our System                   ✓              ✓          ✓          ✓         ✓


 7                   "item.price"),                        the tool’s pipeline, and formats results according to
 8               AgenticPipeline.builder()                 the LLM’s expected schema.
 9                   .marshal("item", "formatted")
10                   .addResponse(/*...*/)
                                                           1  AgenticTool searchTool = AgenticTool.builder()
11                   .build())
                                                           2      .name("searchProducts")
12           .build())
                                                            3     .description("Search␣for␣products␣by␣query")
13    .build(); // Static validation at build time
                                                            4     .addParameter(AgenticParameter.builder()
Listing 1: Pipeline builder example with compile-           5         .name("query")
                                                            6         .type("string")
time validation                                             7         .required(true)
                                                            8         .build())
                                                            9     .pipeline(AgenticPipeline.builder()
3.2.2. Pipeline Executor                                   10         .function("elasticSearch", "${query}")
                                                           11         .marshal("results", "formatted")
The executor implements a hybrid execution model           12         .addResponse(AgenticResponse.builder()
supporting both sequential and parallel step pro-          13             .type("ProductList")
cessing. Sequential steps maintain state consistency       14             .content("${formatted}")
                                                           15             .build())
through an immutable variable store, while paral-          16         .build())
lel steps execute in isolated contexts with results        17     .build();
merged deterministically. The executor supports
early termination through doReturn statements and          Listing 2: Tool definition with parameter validation
implements retry logic with exponential backoff for
transient failures.
   Key executor capabilities include:
• Variable Scoping: Lexically scoped variables             3.2.4. LLM Request and Message Handling
  with copy-on-write semantics for nested pipelines
                                                           The message handling system manages conversa-
• Error Boundaries: Try-catch-finally blocks with          tion state and LLM interactions through a unified
  error propagation and recovery strategies                interface. Each LLM is registered with a unique
                                                           identifier and configuration (model, temperature, to-
• Resource Management: Connection pooling,                 ken limits). Messages flow through a preprocessing
  timeout enforcement, and graceful degradation            pipeline for context injection, prompt templating,
• Instrumentation: Automatic metric collection,            and security filtering before reaching the LLM. Re-
  distributed tracing, and audit logging                   sponse parsing handles both structured (JSON) and
                                                           unstructured outputs, with automatic retry for mal-
                                                           formed responses.
3.2.3. Tool Abstraction Layer
                                                              The system maintains conversation history with
Tools in our declarative system are themselves             sliding window management, automatically prun-
pipelines that can be discovered and invoked by            ing old messages while preserving semantic context
LLMs through standardized interfaces. Each tool            through summarization. Tool execution requests
declares its parameters, description, and implemen-        from LLMs are intercepted, validated, and routed to
tation pipeline. When an LLM requests tool execu-          the appropriate tool pipeline, with results injected
tion, the tool executor marshals arguments, executes       back into the conversation flow.

                                                       4
                                   Pipeline DSL                            Static Validation
                                                                                                     Compilation
                                  Builder Pattern                                                      Phase


                                     JSON IR



 Variable Store                                                            Exec Context               Execution
                                Pipeline Executor                                                      Phase




                            Service Integration Layer
                                                                                                      Integration
       iterate                                                                                           Phase
                    Tools              LLMs              Functions



                               Response Aggregator
                                                                                                       Response
                                                                                                        Phase
                                  Final Response

Figure 1: System architecture showing the complete pipeline lifecycle. User-defined pipelines are validated
and compiled to a JSON intermediate representation (IR). The executor maintains variable state and
execution context while orchestrating calls to tools, LLMs, and custom functions. Responses from all
services are aggregated and can either feed back into the executor for continued processing or produce the
final output.


3.2.5. Custom Functions                                           systems (e.g., payment processing, inventory man-
                                                                  agement)
Custom functions provide an extensibility mecha-
nism for integrating enterprise-specific logic and ex-       • Response Generation: Functions can append
ternal services into pipeline execution. Unlike tools,         responses to the pipeline output, enabling custom
which are discovered and invoked by LLMs, func-                result formatting
tions are deterministically called by the pipeline
with explicit arguments. Each function is registered         • Error Handling: Functions integrate with the
with the executor prior to pipeline execution and              pipeline’s error boundaries, supporting graceful
bound to a unique identifier.                                  degradation for service failures
   Functions operate as first-class pipeline citizens
with full access to the execution context:                    1 // Function registration
                                                              2 executor.registerFunction("calculateTax", (args)
• Context Manipulation: Functions can read                           -> {
                                                              3     Double price = (Double) args.get("price");
  and modify the variable store, enabling stateful
                                                              4     String region = (String) args.get("region");
  computations across pipeline steps                          5     Double taxRate = taxService.getRate(region);
                                                              6
• Service Integration: Functions encapsulate                  7      args.outputValues().put("tax", price *
  calls to external APIs, databases, and enterprise                      taxRate);


                                                         5
 8         args.responses().add(Response.builder()               data manipulation, service calls) and composed
 9             .type("TaxCalculation")                           hierarchically. Sub-pipelines encapsulate reusable
10             .content(Map.of("amount", price *
                                                                 logic, promoting code reuse and modular design.
                   taxRate))
11             .build());
                                                              • Clean Separation of Concerns: Agent logic
12   });
13                                                              remains independent of infrastructure concerns.
14 // Pipeline invocation                                       The same pipeline can execute against different
15 Pipeline.builder()                                           LLM providers, storage backends, and deployment
16     .setValue("price", 99.99)
                                                                environments without modification.
17     .setValue("region", "CA")
18     .function("calculateTax", "${price}",
            "${region}")                                      3.4. Execution Flow
19     .addResponse(Response.builder()
20         .content("Total␣with␣tax:␣${price␣+␣tax}")         Pipeline execution follows a deterministic flow model
21         .build())                                          with four phases:
     Listing 3: Function registration and invocation
                                                              1. Initialization: The executor validates the
  This separation between tools (LLM-invoked) and                pipeline IR, initializes the variable store with in-
functions (pipeline-invoked) provides precise control            put parameters, and establishes security context.
over execution flow while maintaining flexibility for            Service connections are lazy-loaded and health-
both autonomous and deterministic operations.                    checked.

                                                              2. Step Processing: Each pipeline step executes
3.2.6. Response Management                                       in sequence (or parallel where specified), reading
Responses represent the final outputs of pipeline exe-           from and writing to the shared variable store. Con-
cution, supporting multiple formats (JSON, HTML,                 trol flow operators (forEach, runPipelineWhen)
plain text) and types (data, messages, UI compo-                 create nested execution contexts with inherited
nents). The response manager aggregates outputs                  variables.
from multiple pipeline steps, handles deduplication,
                                                              3. Tool Orchestration:           When encountering
and applies post-processing transformations. Each
                                                                 toolRequest operations, the executor invokes the
response carries metadata including execution time,
                                                                 specified LLM with available tools. The LLM’s
token usage, and lineage information for debugging.
                                                                 tool calls are parsed, validated, and executed as
                                                                 sub-pipelines, with results formatted and returned
3.3. Design Principles                                           to the LLM for continued reasoning.
Our architecture adheres to four fundamental design
                                                              4. Response Aggregation: Throughout execution,
principles:
                                                                 responses are collected in order. Upon comple-
• Declarative Specification: Workflows are ex-                   tion, the response manager applies final trans-
  pressed as data structures rather than code, en-               formations, computes metrics, and returns the
  abling static analysis, visualization, and cross-              aggregated result set to the caller.
  language portability. This approach reduces cog-
                                                                 This execution model ensures predictable behavior
  nitive complexity and makes agent behaviors au-
                                                              while maintaining flexibility for complex agent work-
  ditable by non-programmers.
                                                              flows involving multiple LLMs, tools, and external
• Type Safety and Validation: The system en-                  services.
  forces type constraints at multiple levels—pipeline
  construction, variable access, and tool invocation.         4. Pipeline Language Design
  Pipelines can be unit tested in isolation using
  mock LLMs and services, ensuring correctness                4.1. Language Overview
  before deployment.
                                                              We design a domain-specific language (DSL) for ex-
• Hierarchical Composability: Complex work-                   pressing agent workflows as composable pipelines.
  flows are built from simple primitives (control flow,       The language provides high-level abstractions for

                                                          6
control flow, data manipulation, tool orchestration,          8         .addResponse(...)
and LLM interaction while maintaining the expres-             9   )
siveness needed for complex enterprise workflows.            Listing 4:     Conditional execution with nested
Our DSL is embedded within a builder pattern for             pipelines
compile-time validation but compiles to a language-
agnostic JSON intermediate representation for cross-
platform execution.                                          • Iteration: The forEach construct iterates over
                                                               collections, binding each element to a variable
Definition 1 (Pipeline Grammar). A pipeline P is
                                                               in a nested pipeline scope. Early termination
defined by the grammar:
                                                               is supported through doReturn, enabling efficient
          P ::= ϵ | S; P                           (1)         search operations.
          S ::= passVars(v1 , ..., vn )            (2)       • Pipeline Composition: Pipelines can invoke
                | setValue(v, e)                   (3)         sub-pipelines through runPipelineWhen, enabling
                | forEach(vlist , vitem , P )      (4)         modular workflow design. Sub-pipelines inherit
                                                               parent variables through explicit passing via
                | when(C, Pt , Pf )                (5)
                                                               passVariables, maintaining clear data flow.
                | toolRequest(llmid )              (6)
                | addMessage(M )                   (7)
                                                             4.2.2. Data Manipulation
                | addResponse(R)                   (8)
                                                             Our DSL provides comprehensive data manipulation
                | function(f, args)                (9)
                                                             capabilities:
                | return()                        (10)
          C ::= equals(e1 , e2 ) | exists(path)   (11)       • Variable Management: Variables are scoped
                | C1 ∧ C2 | C1 ∨ C2 | ¬C          (12)         within the pipeline and support hierarchical ac-
          e ::= v | c | ${v } | e.f ield          (13)         cess. The passVariables construct explicitly de-
                                                               clares data dependencies, while setValue enables
where v denotes variables, c constants, M messages,            variable assignment with support for complex ex-
and R responses.                                               pressions.

                                                             • String Interpolation: All string values sup-
4.2. Core Language Constructs
                                                               port interpolation using the ${variable} syntax.
4.2.1. Control Flow Primitives                                 Nested path access (${user.profile.name}) and
                                                               array indexing (${items[0].price}) are fully sup-
The language provides three primary control flow
                                                               ported.
mechanisms:
                                                             • Serialization Operations: The language pro-
• Conditional       Execution:      Constructs like
                                                               vides bidirectional transformations between struc-
    runPipelineWhen and runPipelineWhenElse enable
                                                               tured data and JSON representations:
    branching based on runtime conditions. Condi-
    tions can check variable equality, path existence             • marshal: Converts objects or lists to JSON
    in nested objects, or combine multiple conditions               strings
    using logical operators.
                                                                  • unmarshalList: Parses JSON arrays into object
                                                                    lists
1 .runPipelineWhenElse(
2     AgenticCondition.varEquals("user.tier",                     • unmarshalMap: Parses JSON objects into object
           "premium")                                               maps
3         .and(AgenticCondition.pathExists("cart",
               "items")),                                         • findMatchingItem: Queries collections using
4     Pipeline.builder() // Premium user flow                       JSONPath expressions
5         .function("applyDiscount", 0.15)
6         .addResponse(...),                                      • setMapValue/getMapValue: Update nested ob-
7     Pipeline.builder() // Standard user flow                      ject structures

                                                         7
4.2.3. LLM and Tool Integration                              Responses support custom types, enabling down-
                                                             stream services to handle different response cate-
The language provides first-class support for LLM
                                                             gories (e.g., ProductList, ErrorMessage) appropri-
interaction and tool orchestration:
                                                             ately.
• Message Management: The addMessage primi-
  tive appends messages to the conversation history,         4.3. Type System and Validation
  supporting user, assistant, and system roles. Mes-
  sages can include structured data, function calls,         Our declarative language employs a hybrid type
  and multimodal content.                                    system that combines static validation at pipeline
                                                             construction with dynamic type checking at run-
• Tool Registration and Invocation: Tools                    time. This dual approach ensures both early error
  are registered at pipeline scope using addTool,            detection during the compilation phase and flexible
  making them available for LLM discovery. The               handling of dynamic data during execution.
  toolRequest primitive invokes an LLM with regis-              Compile-Time Validation. The system per-
  tered tools, automatically handling tool selection,        forms three categories of static analysis during
  parameter marshaling, and result injection.                pipeline construction. First, structural validation
                                                             ensures well-formed pipeline structure, verifying
                                                             matched control flow blocks and valid nesting of
 1 .addTool(searchTool, cartTool, checkoutTool)
 2 .addMessage(userMessage("Find␣products␣under␣             constructs. Second, variable flow analysis tracks vari-
        $50"))                                               able declarations and usage throughout the pipeline,
 3 .toolRequest("gpt-4o") // LLM selects and                 detecting undefined variable access and potential
        invokes tools                                        null references before execution. Third, tool signa-
 4 .forEach("toolResults", "result",
 5     Pipeline.builder()
                                                             ture checking validates that tool invocations match
 6         .marshal("result", "formatted")                   declared parameter types and that all required fields
 7         .addResponse(Response.builder()                   are provided.
 8             .type("ToolOutput")                              Runtime Type Checking. Dynamic validation
 9             .content("${formatted}")
10             .build()))
                                                             complements static analysis by handling aspects that
                                                             cannot be determined at compile time. The system
       Listing 5: Tool orchestration pattern                 performs dynamic path resolution to validate that
                                                             object paths exist before access, preventing runtime
                                                             errors from missing nested fields. Type coercion au-
• Chat Completion: The chatRequest primitive                 tomatically converts between compatible types (e.g.,
  performs direct LLM invocation without tool ac-            strings to numbers) when semantically appropriate,
  cess, useful for generation tasks that don’t require       reducing boilerplate type conversion code. Finally,
  external data.                                             schema validation ensures that tool inputs and out-
                                                             puts conform to their declared schemas, catching
4.2.4. Response Management                                   integration errors early in the execution flow.
                                                                This hybrid approach balances the safety of static
Pipelines accumulate responses throughout execu-
                                                             typing with the flexibility needed for dynamic agent
tion, with explicit control over the response list:
                                                             workflows, where data structures often depend on
• addResponse: Appends a typed response with ar-             external service responses and user inputs.
  bitrary content

• removeResponse: Removes specific responses by              4.4. Optimization Strategies
  identifier                                                 The pipeline compiler and executor apply several
                                                             optimizations to improve performance:
• clearResponse:     Removes all accumulated re-
  sponses
                                                             1. Dead Code Elimination: Removes unreachable
• updateResponse: Modifies existing response con-               code segments after doReturn statements. Static
  tent                                                          analysis prunes never-true conditional branches.

                                                         8
2. Pipeline Fusion: Combines adjacent data ma-                   Definition 2 (Agent Coordination Model). An
   nipulation operations into single passes. For exam-           agent system A = {a1 , ..., an } coordinates through
   ple, sequential setValue operations are batched,              shared state Σ where:
   and multiple marshal calls on the same data are
                                                                 • Each agent ai has capabilities Ci and goals Gi
   merged.
                                                                 • Agents communicate by reading/writing to shared
3. Parallel Execution: Identifies independent                      variable store
   pipeline segments through dependency analysis.
   Non-overlapping forEach iterations and indepen-               • Coordination follows: ai (Σt ) → Σt+1
   dent tool calls execute concurrently with auto-                  This enables emergent behaviors where special-
   matic result synchronization.                                 ized agents (search, recommendation, transaction)
                                                                 collaborate without explicit orchestration.
4. Lazy Evaluation: Variables are computed only
   when accessed, avoiding unnecessary computation
                                                                 5.1.2. Tool Discovery and Selection
   for unused values. Large datasets are streamed
   rather than materialized when possible.                       Agents discover available tools dynamically through
                                                                 a capability registry:
5. Caching and Memoization: LLM responses
   and tool results are cached with TTL-based inval-               selectTool(g, T ) = arg max sim(t, g) · P (s|t) (16)
                                                                                           t∈T
   idation. Identical sub-pipelines share execution
                                                                 The system maintains success probabilities for each
   results within the same parent context.
                                                                 tool based on historical execution, enabling agents
                                                                 to learn tool preferences over time.
4.5. Formal Semantics
We define operational semantics for core constructs              5.2. Agent Memory Management
using small-step semantics. Let σ represent the                  5.2.1. Working Memory Model
variable store, ρ the response accumulator, and τ
the tool registry:                                               Each agent maintains working memory with capacity
                                                                 constraints mimicking human cognitive limitations:
        ⟨setValue(v, e); P, σ, ρ, τ ⟩                            Definition 3 (Agent Working Memory). Working
           → ⟨P, σ[v 7→ eval(e, σ)], ρ, τ ⟩           (14)       memory Mw consists of:
        ⟨when(C, Pt , Pf ); P, σ, ρ, τ ⟩                         • Short-term store: Last k interactions (typically
               (
                   ⟨Pt ; P, σ, ρ, τ ⟩ if eval(C, σ)                k ≤ 7)
           →                                          (15)
                   ⟨Pf ; P, σ, ρ, τ ⟩ else                       • Active goals: Current objectives being pursued

These semantics ensure deterministic execution and               • Tool results: Recent tool invocation outcomes
enable formal reasoning about pipeline behavior,                   Memory items decay following:
supporting verification of properties such as termi-
nation and variable safety.                                                relevance(m, t) = e−λ(t−taccess )       (17)

                                                                 5.2.2. Long-term Memory Integration
5. Implementation Details
                                                                 Agents access long-term memory through vector sim-
5.1. Agent Orchestration Architecture                            ilarity search over past interactions. Agents recall
                                                                 memories with similarity above threshold θ:
5.1.1. Multi-Agent Coordination
                                                                      recall(q) = {m ∈ ML : sim(m, q) > θ}         (18)
The system supports multiple agents operating
within a single pipeline, each with distinct capabili-           where sim(m, q) = cos(embed(m), embed(q)). This
ties and objectives. Agents are coordinated through              enables agents to reference relevant past experiences
a blackboard architecture pattern:                               without maintaining full conversation history.

                                                             9
5.3. Agent Decision Making                                     5.4.2. State Tracking Across Turns
5.3.1. Planning and Execution Model                            Agent state persists across conversation turns
                                                               through explicit state variables:
Agents follow a sense-think-act cycle implemented
through pipeline primitives:                                   Definition 4 (Conversation State). State St at turn
                                                               t consists of:
1. Sense: Gather context through tool invocations
   and variable inspection                                     • User intent vector It ∈ Rd

2. Think: LLM reasoning to determine next actions              • Completed goals Gcompleted ⊆ G
3. Act: Execute selected tools or generate responses           • Active tool contexts Tactive

     The system enforces bounded rationality through:          • Conversation phase ϕ ∈ {discovery, action}

     maxSteps(pipeline) ≤ log(|goals|) · |tools|   (19)
                                                               5.5. Agent Safety and Alignment
5.3.2. Conditional Reasoning Patterns                          5.5.1. Behavioral Boundaries
Agent decision-making is expressed through condi-              The system enforces safety through declarative con-
tional pipeline structures:                                    straints:
 1 .toolRequest("agent-llm") // Agent thinks about
        situation                                              1. Action Limits: Maximum tool invocations per
 2 .runPipelineWhen(                                              conversation
 3     AgenticCondition.varContains("toolResponse",
            "search"),
 4     Pipeline.builder() // Search pathway                    2. Scope Boundaries: Restricted variable access
 5         .function("searchProducts")                            patterns
 6         .toolRequest("agent-llm") // Re-evaluate
 7 )                                                           3. Verification Points: Required human confirma-
 8 .runPipelineWhen(
                                                                  tion for critical actions
 9     AgenticCondition.varContains("toolResponse",
            "checkout"),
10     Pipeline.builder() // Transaction pathway
11         .function("processCheckout")
                                                               5.5.2. Goal Alignment Verification
12 )
                                                               Agent actions are verified against declared goals. An
          Listing 6: Agent reasoning pattern                   action a is aligned with goals G if:

                                                                            max contributes(a, g) > τ                 (21)
                                                                             g∈G
5.4. Multi-turn Conversation Management
                                                                 Actions failing alignment checks trigger fallback
5.4.1. Context Window Optimization
                                                               pipelines ensuring safe degradation.
The system optimizes context windows for multi-
turn agent conversations:
                                                               5.6. Performance Characteristics for Agent
Theorem 1 (Optimal Context Window). For con-                        Systems
versation with average turn length L and relevance             5.6.1. Response Time Bounds
decay λ, optimal window size is:
                                                               Agent response time is bounded by:
                          log(ϵ)
                                             
           w∗ = min              , tokenLimit/L    (20)                                                X
                            λ                                   Tresponse ≤ TLLM · (1 + |tools|) +               Ttool (t)
                                                                                                     t∈invoked
where ϵ is minimum relevance threshold.                                                                               (22)

                                                          10
5.6.2. Scalability Analysis                                  6.3. Case Study: Multi-Intent Session
The system scales linearly with concurrent agents:           To illustrate the system’s capabilities, we trace a
                                                             representative multi-intent session:
Theorem 2 (Agent Scalability). For n concurrent
agents with overlap factor α ∈ [0, 1]:                       1. User: "Find a gaming laptop under $1000"
                                            n − 1 2. Pipeline: Executes product search → inventory
T hroughput(n) = n · T hroughput(1) · (1 − α ·    )
                                               n       check → ranking (parallel)
                                             (23)
                                                    3. User: "Add the second one to cart"
  This enables deployment of specialized agent
teams without quadratic coordination overhead.      4. Pipeline: Reference resolution → cart update →
                                                       total recalculation

6. Preliminary Evaluation                                    5. User: "Apply any available coupons"

We present initial results from deploying our system         6. Pipeline: Promotion search → eligibility check
in a preliminary testing in e-commerce environment,             → discount application
processing customer interactions for product search,
cart management, and checkout flows.                            The declarative pipeline completed this session in
                                                             6 steps versus 11 in the imperative baseline, primar-
                                                             ily through parallel execution and conditional path
6.1. Methodology                                             optimization.
We compared our declarative pipeline approach
against a baseline imperative implementation us-             6.4. Limitations
ing traditional function chaining. Both systems
                                                             This preliminary evaluation has several limitations:
were evaluated on 1,000 real customer sessions with
identical LLM backends (gpt-4o) and tool sets.               • Limited dataset size (1,000 sessions)

                                                             • Single domain (e-commerce) evaluation
6.2. Metrics and Results
The declarative approach demonstrates significant            • No comparison with other declarative systems
improvements across both development and run-                • Performance metrics from single deployment envi-
time metrics (Table 2). Development time de-                   ronment
creased by 67% (48 to 16 hours) while modification
time—critical for production systems—improved by                Comprehensive benchmarking across multiple do-
76% (8.5 to 2.0 hours). These gains validate our             mains and comparison with state-of-the-art agent
hypothesis that declarative specifications reduce im-        architectures remains future work. However, these
plementation complexity without sacrificing perfor-          initial results suggest that declarative pipeline ab-
mance.                                                       stractions can meaningfully improve both developer
  Runtime efficiency also improved markedly: task            experience and runtime performance in production
success rate increased from 78% to 89%, while aver-          agent systems.
age steps to completion dropped by 30% (9.2 to 6.4
steps), indicating that explicit control flow enables
more efficient execution paths than emergent be-             7. Discussion
haviors in imperative implementations. The system
                                                             7.1. Lessons from Preliminary Testing De-
maintains production-viable latency (P95: 185ms
                                                                  ployment
vs. 240ms) despite interpretation overhead. Per-
haps most striking, identical functionality required         Our three-month preliminary testing including the
74% fewer lines of code (220 vs. 850), demonstrating         processing of millions of agent interactions revealed
that our DSL primitives effectively abstract common          several insights about declarative agent architec-
agent patterns.                                              tures:

                                                        11
                   Table 2: Comparison of declarative vs. imperative implementations
                 Metric                      Imperative Baseline Our Approach
                 Task Success Rate                     78%                  89%
                 Avg. Steps to Completion               9.2                  6.4
                 Lines of Code                         850                  220
                 Development Time (hours)               48                   16
                 P95 Latency (ms)                      240                  185
                 Modification Time (hours)*             8.5                  2.0
                                  *
                                      Time to add new tool or modify workflow


   Configuration-as-Code Paradigm: Maintain-                     Performance vs. Flexibility: The interpreta-
ing agent behaviors as versioned configuration files          tion overhead of pipeline execution adds 10-20ms
fundamentally changed our development workflow.               latency compared to compiled code. However, this
A/B testing competing agent strategies became triv-           enables dynamic modification, comprehensive instru-
ial—teams could experiment with different pipeline            mentation, and cross-language portability—benefits
structures by deploying configuration changes rather          that outweigh the modest performance cost for most
than code. This reduced experimentation cycles                agent applications.
from days to hours and enabled non-engineers                     Abstraction vs. Control: Hiding LLM inter-
to safely modify agent behaviors within defined               action details behind tool and message abstractions
guardrails.                                                   simplifies common cases but can frustrate users need-
   Dynamic Pipeline Management: The ability                   ing fine-grained control. We addressed this through
to load and modify pipelines from external storage            escape hatches (custom functions) that allow direct
(database, cache, or configuration service) without           LLM access when needed, though this breaks the
service restarts proved invaluable. Hot-swapping              declarative paradigm.
pipelines enabled rapid incident response—when
an agent misbehaved, we could revert to previous
configurations instantly. This architectural choice           7.3. Limitations
trades some type safety for operational flexibility, a        Several limitations constrain the current system:
worthwhile exchange in testing environments.                     Learning and Adaptation: While pipelines
   Emergent Optimization Patterns: This new                   can be modified based on performance metrics, the
declarative structure exposed optimization oppor-             language lacks native reinforcement learning sup-
tunities invisible in imperative code. Common sub-            port. Agents cannot automatically improve their
graphs across pipelines could be automatically iden-          strategies from experience without external interven-
tified and cached. Parallel execution points emerged          tion. Integrating online learning while maintaining
naturally from dependency analysis rather than ex-            declarative simplicity remains an open challenge.
plicit programming. These systematic optimizations               Complex State Management: The system
would be difficult to achieve with traditional agent          handles conversation-level state well but struggles
implementations.                                              with long-term memory across sessions. Implement-
                                                              ing vector databases or knowledge graphs within the
7.2. Design Trade-offs                                        declarative paradigm requires awkward workarounds
                                                              that break abstraction boundaries.
Our architectural design involved several deliberate             Debugging Challenges: While declarative
trade-offs:                                                   pipelines simplify understanding agent logic, de-
  Expressiveness vs. Safety: While the DSL can                bugging runtime failures can be challenging. Stack
express complex workflows, we intentionally limit             traces through nested pipelines and async tool calls
certain operations (unbounded recursion, arbitrary            obscure error origins. Better debugging tools specif-
code execution) to prevent malformed pipelines.               ically designed for pipeline execution would signifi-
This restriction occasionally requires workarounds            cantly improve developer experience.
but prevents entire classes of runtime failures.                 Limited Reasoning Transparency: The cur-

                                                         12
rent pipeline architecture treats LLMs as black               8. Conclusion
boxes, providing no insight into reasoning processes.
As agent explainability becomes critical for produc-
tion systems, the language needs mechanisms to
expose and validate LLM decision-making.                      In this paper, we presented a declarative approach
                                                              for building and orchestrating LLM-powered agent
                                                              workflows in enterprise environments. By sepa-
                                                              rating workflow specification from implementation
7.4. Future Directions
                                                              through a language-agnostic DSL, we enable the
Our approach opens several research directions:               same pipeline definitions to execute across multiple
   Adaptive Pipeline Synthesis: Rather than                   backend languages and deployment environments,
hand-crafting pipelines, future systems could learn           fundamentally changing how production agents are
optimal pipeline structures from interaction logs.            developed and maintained.
This requires solving the program synthesis problem              Our key contributions include: (1) a novel domain-
in the space of agent workflows—a challenging but             specific language with primitives for control flow,
promising direction.                                          data manipulation, and tool orchestration that cap-
   Formal Verification: The declarative nature                tures common agent patterns in a fraction of the
enables formal reasoning about agent behaviors. De-           code required by imperative approaches; (2) a hybrid
veloping verification tools that prove properties like        execution model that combines predictable pipeline
termination, goal satisfaction, and safety constraints        execution with dynamic LLM-driven tool selection;
would increase trust in autonomous agents.                    and (3) a production-validated implementation pro-
   Distributed Agent Coordination: Extending                  cessing millions of daily interactions with demon-
the architecture to coordinate multiple agents across         strated improvements in development velocity (67%
distributed systems requires new primitives for syn-          reduction), maintainability (76% faster modifica-
chronization, consensus, and conflict resolution while        tions), and runtime efficiency (30% fewer steps to
maintaining declarative simplicity.                           completion).
   Neurosymbolic Integration: Combining such                     The evaluation on real-world e-commerce work-
declarative pipelines with neural components beyond           flows validates our hypothesis that declarative ab-
LLMs—vision models, reinforcement learning agents,            stractions can simplify agent development without
differentiable reasoning modules—could enable more            sacrificing performance. Perhaps more significantly,
sophisticated agent capabilities while preserving in-         the system enables non-engineers to safely mod-
terpretability.                                               ify agent behaviors through configuration changes,
                                                              democratizing agent development and accelerating
                                                              experimentation cycles from days to hours.
7.5. Broader Implications                                        This work suggests a broader principle: as LLM
                                                              agents become critical infrastructure, the systems
This work suggests that successful agent design archi-        supporting them must evolve beyond prototyping
tectures must balance multiple concerns beyond raw            tools to address production concerns of reliability,
capability. Production agent systems require observ-          observability, and maintainability. The declarative
ability, modifiability, and safety guarantees that are        paradigm offers one path forward, providing formal
difficult to achieve with imperative approaches. The          reasoning capabilities while maintaining operational
declarative paradigm, while constraining in some              flexibility.
ways, provides a foundation for building trustworthy             Future work will explore adaptive pipeline synthe-
agent systems at scale.                                       sis to automatically learn optimal workflow struc-
   The separation of agent logic from implementa-             tures from interaction logs, formal verification meth-
tion details also has organizational implications. It         ods to prove safety properties of agent behaviors, and
enables new collaboration models where domain ex-             distributed coordination primitives for multi-agent
perts define agent behaviors while engineers focus on         systems. As LLM capabilities continue to advance,
platform capabilities. This separation of concerns            we believe declarative pipeline architectures will play
could accelerate agent deployment across industries           an essential role in bridging the gap between power-
by lowering technical barriers.                               ful models and trustworthy production systems.

                                                         13
Acknowledgments
We thank the PayPal AI team for their valuable
contributions to this work: Zhi Xuan and Jun Sheng
Ng for extensive performance testing, Yun-Shiuan
Chuang and Sudhanshu Garg for implementing e-
commerce workflows that validated the language’s
expressiveness.


References
[ASF, 2015] ASF (2015). Apache Airflow: A plat-
  form to programmatically author, schedule and
  monitor workflows. https://airflow.apache.org/.
  Apache Software Foundation. Accessed: Novem-
  ber 2025.

[Chase, 2023] Chase, H. (2023). LangChain: Build-
  ing applications with LLMs through composabil-
  ity. https://github.com/langchain-ai/langchain.
  Accessed: November 2025.

[LangChain4j Contributors, 2024] LangChain4j
  Contributors     (2024).         LangChain4j:
  Java    library     for   LLM     applications.
  https://github.com/langchain4j/langchain4j.
  Accessed: November 2025.

[NVIDIA, 2024] NVIDIA (2024). NeMo Agent
  Toolkit: Scalable and optimizable agent microser-
  vices. https://github.com/NVIDIA/NeMo-Agent-
  Toolkit. NVIDIA Corporation. Accessed: Novem-
  ber 2025.

[Significant Gravitas, 2023] Significant     Grav-
   itas (2023).      AutoGPT: An experimental
   open-source attempt to make GPT-4 fully
   autonomous.      https://github.com/Significant-
   Gravitas/AutoGPT.         Accessed: November
   2025.

[Temporal, 2023] Temporal (2023).       Temporal:
  Durable execution platform. https://temporal.io/.
  Temporal Technologies, Inc. Accessed: November
  2025.




                                                      14

