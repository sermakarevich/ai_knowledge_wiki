> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Architecture, Executor, and Responses
**In one sentence:** User-defined pipelines are validated and compiled to a JSON intermediate representation (IR), orchestrated by an executor that maintains variable state while calling tools, LLMs, and deterministic custom functions through a four-phase flow, with all responses aggregated for feedback or final output under four design principles.
## Key points
- Pipelines are validated and compiled to a JSON intermediate representation (IR), while the executor maintains variable state and execution context for calls to tools, LLMs, and custom functions.
- Custom functions are deterministically called by the pipeline with explicit arguments, registered with the executor prior to execution and bound to a unique identifier, unlike tools which are discovered and invoked by LLMs.
- Functions are first-class pipeline citizens with full access to execution context, supporting context manipulation (read/modify variable store), service integration (external APIs, databases, enterprise systems such as payment processing and inventory management), response generation, and error handling via pipeline error boundaries.
- Responses support multiple formats (JSON, HTML, plain text) and types (data, messages, UI components), carry metadata including execution time, token usage, and lineage information, and are aggregated with deduplication and post-processing transformations.
- Execution follows four deterministic phases: 1. Initialization, 2. Step Processing, 3. Tool Orchestration, 4. Response Aggregation.
- Architecture adheres to four design principles: Declarative Specification, Type Safety and Validation, Hierarchical Composability, and Clean Separation of Concerns.
- The DSL pipeline grammar defines `P ::= ϵ | S; P` with 9 step forms (passVars, setValue, forEach, when, toolRequest, addMessage, addResponse, function, return) and conditions `C ::= equals(e1,e2) | exists(path)` with `∧, ∨, ¬`.
---
## System architecture (Figure 1)
**Covers:** Figure 1 caption and pipeline lifecycle

> "Figure 1: System architecture showing the complete pipeline lifecycle. User-defined pipelines are validated and compiled to a JSON intermediate representation (IR). The executor maintains variable state and execution context while orchestrating calls to tools, LLMs, and custom functions. Responses from all services are aggregated and can either feed back into the executor for continued processing or produce the final output."

Mechanism:

| Stage | What happens |
|---|---|
| Validate + compile | User-defined pipelines validated and compiled to JSON IR |
| Execute | Executor maintains variable state and execution context; orchestrates calls to tools, LLMs, custom functions |
| Aggregate | Responses from all services aggregated; either feed back into executor for continued processing or produce final output |

## Custom functions (§3.2.5)
**Covers:** §3.2.5 Custom Functions + Listing 3

> "Custom functions provide an extensibility mechanism for integrating enterprise-specific logic and external services into pipeline execution."
> "Unlike tools, which are discovered and invoked by LLMs, functions are deterministically called by the pipeline with explicit arguments."
> "Each function is registered with the executor prior to pipeline execution and bound to a unique identifier."
> "Functions operate as first-class pipeline citizens with full access to the execution context"

Capabilities stated in chunk:

- Context Manipulation: Functions can read and modify the variable store, enabling stateful computations across pipeline steps.
- Service Integration: Functions encapsulate calls to external APIs, databases, and enterprise systems (e.g., payment processing, inventory management).
- Response Generation: Functions can append responses to the pipeline output, enabling custom result formatting.
- Error Handling: Functions integrate with the pipeline's error boundaries, supporting graceful degradation for service failures.

Listing 3 verbatim (function registration and invocation):

```
// Function registration
executor.registerFunction("calculateTax", (args) -> {
    Double price = (Double) args.get("price");
    String region = (String) args.get("region");
    Double taxRate = taxService.getRate(region);
    args.outputValues().put("tax", price * taxRate);
    args.responses().add(Response.builder()
        .type("TaxCalculation")
        .content(Map.of("amount", price * taxRate))
        .build());
});
// Pipeline invocation
Pipeline.builder()
    .setValue("price", 99.99)
    .setValue("region", "CA")
    .function("calculateTax", "${price}", "${region}")
    .addResponse(Response.builder()
        .content("Total with tax: ${price + tax}")
        .build())
```

> "This separation between tools (LLM-invoked) and functions (pipeline-invoked) provides precise control over execution flow while maintaining flexibility for both autonomous and deterministic operations."

## Response management (§3.2.6)
**Covers:** §3.2.6 Response Management

> "Responses represent the final outputs of pipeline execution, supporting multiple formats (JSON, HTML, plain text) and types (data, messages, UI components)."

- Manager behavior: aggregates outputs from multiple pipeline steps, handles deduplication, and applies post-processing transformations.
- Metadata per response: execution time, token usage, and lineage information for debugging.

## Design principles (§3.3)
**Covers:** §3.3, four principles

> "Our architecture adheres to four fundamental design principles:"

| Principle | Chunk wording |
|---|---|
| Declarative Specification | "Workflows are expressed as data structures rather than code, enabling static analysis, visualization, and cross-language portability. This approach reduces cognitive complexity and makes agent behaviors auditable by non-programmers." |
| Type Safety and Validation | "The system enforces type constraints at multiple levels—pipeline construction, variable access, and tool invocation. Pipelines can be unit tested in isolation using mock LLMs and services, ensuring correctness before deployment." |
| Hierarchical Composability | "Complex workflows are built from simple primitives (control flow, data manipulation, service calls) and composed hierarchically. Sub-pipelines encapsulate reusable logic, promoting code reuse and modular design." |
| Clean Separation of Concerns | "Agent logic remains independent of infrastructure concerns. The same pipeline can execute against different LLM providers, storage backends, and deployment environments without modification." |

## Execution flow (§3.4)
**Covers:** §3.4, four phases

> "Pipeline execution follows a deterministic flow model with four phases:"

1. Initialization: "The executor validates the pipeline IR, initializes the variable store with input parameters, and establishes security context. Service connections are lazy-loaded and health-checked."
2. Step Processing: "Each pipeline step executes in sequence (or parallel where specified), reading from and writing to the shared variable store. Control flow operators (forEach, runPipelineWhen) create nested execution contexts with inherited variables."
3. Tool Orchestration: "When encountering toolRequest operations, the executor invokes the specified LLM with available tools. The LLM's tool calls are parsed, validated, and executed as sub-pipelines, with results formatted and returned to the LLM for continued reasoning."
4. Response Aggregation: "Throughout execution, responses are collected in order. Upon completion, the response manager applies final transformations, computes metrics, and returns the aggregated result set to the caller."

> "This execution model ensures predictable behavior while maintaining flexibility for complex agent workflows involving multiple LLMs, tools, and external services."

## Pipeline language design — overview and grammar (§4, §4.1)
**Covers:** §4–§4.1, Definition 1, control-flow excerpt, Listing 4 fragment

> "We design a domain-specific language (DSL) for expressing agent workflows as composable pipelines."
> "The language provides high-level abstractions for control flow, data manipulation, tool orchestration, and LLM interaction while maintaining the expressiveness needed for complex enterprise workflows."
> "Our DSL is embedded within a builder pattern for compile-time validation but compiles to a language-agnostic JSON intermediate representation for cross-platform execution."

Definition 1 (Pipeline Grammar) as given in chunk:

```
P ::= ϵ | S; P                           (1)
S ::= passVars(v1, ..., vn)              (2)
      | setValue(v, e)                   (3)
      | forEach(vlist, vitem, P)         (4)
      | when(C, Pt, Pf)                  (5)
      | toolRequest(llmid)               (6)
      | addMessage(M)                    (7)
      | addResponse(R)                   (8)
      | function(f, args)                (9)
      | return()                         (10)
C ::= equals(e1, e2) | exists(path)      (11)
      | C1 ∧ C2 | C1 ∨ C2 | ¬C           (12)
e ::= v | c | ${v} | e.field             (13)
```

where v denotes variables, c constants, M messages, and R responses.

Control-flow excerpt present in chunk:

- Iteration: "The forEach construct iterates over collections, binding each element to a variable in a nested pipeline scope. Early termination is supported through doReturn, enabling efficient search operations."
- Pipeline Composition: "Pipelines can invoke sub-pipelines through runPipelineWhen, enabling modular workflow design. Sub-pipelines inherit parent variables through explicit passing via passVariables, maintaining clear data flow."

Listing 4 fragment present in chunk:

```
.addResponse(...)
)
Listing 4: Conditional execution with nested pipelines
```

**Covers:** Figure 1; §3.2.5–§3.2.6; §3.3–§3.4; §4–§4.1 Definition 1 (eqs. 1–13) plus control-flow / composition excerpt as present in chunk 03-response-aggregator-response-phase-final-respons.md
