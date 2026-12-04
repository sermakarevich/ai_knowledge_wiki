> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# DSL Data Manipulation and Interpolation
**In one sentence:** The declarative language supports `${variable}` interpolation with nested-path and array-index access, branching, JSON marshal/unmarshal and map operations, LLM tool orchestration with typed responses, hybrid compile-time/runtime validation, five compiler/executor optimizations, small-step formal semantics, and shared-state agent coordination with decaying working memory.
## Key points
- All string values support interpolation with `${variable}` syntax, including nested path access `${user.profile.name}` and array indexing `${items[0].price}`.
- Branching uses `runPipelineWhen` and `runPipelineWhenElse`, with conditions checking variable equality, path existence in nested objects, or combinations via logical operators such as `AgenticCondition.varEquals("user.tier", "premium").and(AgenticCondition.pathExists("cart", "items"))`.
- Bidirectional structured-data/JSON transformations are provided by `marshal`, `unmarshalList`, `unmarshalMap`, `findMatchingItem` with JSONPath expressions, and `setMapValue`/`getMapValue` for nested structures.
- LLM and tool orchestration uses pipeline-scope `addTool`, `toolRequest` with automatic tool selection, parameter marshaling and result injection, `addMessage` for user/assistant/system history, and `chatRequest` for direct LLM invocation without tools.
- Responses accumulate with explicit `addResponse`, `removeResponse` by identifier, `clearResponse`, and `updateResponse`, with custom types such as `ProductList` and `ErrorMessage` and an example `ToolOutput` response with content `"${formatted}"`.
- Validation is hybrid: compile-time structural validation, variable-flow analysis, and tool-signature checking plus runtime dynamic path resolution, type coercion such as strings to numbers, and schema validation of tool inputs/outputs.
- The compiler/executor applies five optimizations: dead-code elimination after `doReturn`, pipeline fusion of adjacent data operations, parallel execution of independent segments, lazy evaluation with streaming, and TTL-based caching/memoization with shared sub-pipeline results.
- Formal and multi-agent semantics define small-step rules (14)–(15), deterministic execution supporting termination and variable-safety verification, shared-state coordination `ai (Σt) → Σt+1`, tool selection `selectTool(g, T) = arg max sim(t, g) · P(s|t)` (16), and working-memory decay `relevance(m, t) = e−λ(t−taccess)` (17) with short-term store `k ≤ 7`.
---
## String interpolation
**Covers:** §4.2, interpolation paragraph

All string values support interpolation using the `${variable}` syntax. Nested path access (`${user.profile.name}`) and array indexing (`${items[0].price}`) are fully supported.

## Control-flow primitives
**Covers:** §4.2.1

The language provides three primary control flow mechanisms, detailed here as conditional execution:

- Conditional Execution: Constructs like `runPipelineWhen` and `runPipelineWhenElse` enable branching based on runtime conditions.
- Conditions can check variable equality, path existence in nested objects, or combine multiple conditions using logical operators.

Verbatim example from chunk:

```java
.runPipelineWhenElse(
    AgenticCondition.varEquals("user.tier",
           "premium")
        .and(AgenticCondition.pathExists("cart",
               "items")),
    Pipeline.builder() // Premium user flow
        .function("applyDiscount", 0.15)
        .addResponse(...),
    Pipeline.builder() // Standard user flow
```

## Serialization operations
**Covers:** §4.2.2

The language provides bidirectional transformations between structured data and JSON representations:

| Primitive | Behavior stated in chunk |
|---|---|
| `marshal` | Converts objects or lists to JSON strings |
| `unmarshalList` | Parses JSON arrays into object lists |
| `unmarshalMap` | Parses JSON objects into object maps |
| `findMatchingItem` | Queries collections using JSONPath expressions |
| `setMapValue` / `getMapValue` | Update nested object structures |

## LLM and tool integration
**Covers:** §4.2.3 and Listing 5

The language provides first-class support for LLM interaction and tool orchestration:

- Message Management: The `addMessage` primitive appends messages to the conversation history, supporting user, assistant, and system roles. Messages can include structured data, function calls, and multimodal content.
- Tool Registration and Invocation: Tools are registered at pipeline scope using `addTool`, making them available for LLM discovery. The `toolRequest` primitive invokes an LLM with registered tools, automatically handling tool selection, parameter marshaling, and result injection.
- Chat Completion: The `chatRequest` primitive performs direct LLM invocation without tool access, useful for generation tasks that don't require external data.

Verbatim Listing 5 from chunk:

```java
.addTool(searchTool, cartTool, checkoutTool)
.addMessage(userMessage("Find␣products␣under␣$50"))
.toolRequest("gpt-4o") // LLM selects and invokes tools
.forEach("toolResults", "result",
    Pipeline.builder()
        .marshal("result", "formatted")
        .addResponse(Response.builder()
            .type("ToolOutput")
            .content("${formatted}")
            .build()))
```

> Listing 5: Tool orchestration pattern

## Response management
**Covers:** §4.2.4

Pipelines accumulate responses throughout execution, with explicit control over the response list:

- `addResponse`: Appends a typed response with arbitrary content
- `removeResponse`: Removes specific responses by identifier
- `clearResponse`: Removes all accumulated responses
- `updateResponse`: Modifies existing response content

Responses support custom types, enabling downstream services to handle different response categories (e.g., ProductList, ErrorMessage) appropriately.

## Type system and validation
**Covers:** §4.3

> "Our declarative language employs a hybrid type system that combines static validation at pipeline construction with dynamic type checking at runtime. This dual approach ensures both early error detection during the compilation phase and flexible handling of dynamic data during execution."

Compile-Time Validation. The system performs three categories of static analysis during pipeline construction:

1. Structural validation ensures well-formed pipeline structure, verifying matched control flow blocks and valid nesting of constructs.
2. Variable flow analysis tracks variable declarations and usage throughout the pipeline, detecting undefined variable access and potential null references before execution.
3. Tool signature checking validates that tool invocations match declared parameter types and that all required fields are provided.

Runtime Type Checking. Dynamic validation complements static analysis:

1. Dynamic path resolution to validate that object paths exist before access, preventing runtime errors from missing nested fields.
2. Type coercion automatically converts between compatible types (e.g., strings to numbers) when semantically appropriate, reducing boilerplate type conversion code.
3. Schema validation ensures that tool inputs and outputs conform to their declared schemas, catching integration errors early in the execution flow.

> "This hybrid approach balances the safety of static typing with the flexibility needed for dynamic agent workflows, where data structures often depend on external service responses and user inputs."

## Optimization strategies
**Covers:** §4.4

The pipeline compiler and executor apply several optimizations to improve performance:

1. Dead Code Elimination: Removes unreachable code segments after `doReturn` statements. Static analysis prunes never-true conditional branches.
2. Pipeline Fusion: Combines adjacent data manipulation operations into single passes. For example, sequential `setValue` operations are batched, and multiple `marshal` calls on the same data are merged.
3. Parallel Execution: Identifies independent pipeline segments through dependency analysis. Non-overlapping `forEach` iterations and independent tool calls execute concurrently with automatic result synchronization.
4. Lazy Evaluation: Variables are computed only when accessed, avoiding unnecessary computation for unused values. Large datasets are streamed rather than materialized when possible.
5. Caching and Memoization: LLM responses and tool results are cached with TTL-based invalidation. Identical sub-pipelines share execution results within the same parent context.

## Formal semantics
**Covers:** §4.5, equations (14)–(15)

> "We define operational semantics for core constructs using small-step semantics. Let σ represent the variable store, ρ the response accumulator, and τ the tool registry:"

```text
⟨setValue(v, e); P, σ, ρ, τ ⟩
   → ⟨P, σ[v ↦ eval(e, σ)], ρ, τ ⟩           (14)
⟨when(C, Pt, Pf); P, σ, ρ, τ ⟩
       (
           ⟨Pt; P, σ, ρ, τ ⟩ if eval(C, σ)
   →                                          (15)
           ⟨Pf; P, σ, ρ, τ ⟩ else
```

> "These semantics ensure deterministic execution and enable formal reasoning about pipeline behavior, supporting verification of properties such as termination and variable safety."

## Agent coordination and memory in chunk tail
**Covers:** §5.1.2–§5.2.1, Definition 2, Definition 3, equations (16)–(17)

Definition 2 (Agent Coordination Model). An agent system `A = {a1, ..., an}` coordinates through shared state `Σ` where:

- Each agent `ai` has capabilities `Ci` and goals `Gi`
- Agents communicate by reading/writing to shared variable store
- Coordination follows: `ai (Σt) → Σt+1`
- This enables emergent behaviors where specialized agents (search, recommendation, transaction) collaborate without explicit orchestration.

Tool Discovery and Selection. Agents discover available tools dynamically through a capability registry:

```text
selectTool(g, T) = arg max sim(t, g) · P(s|t) (16)
                           t∈T
```

The system maintains success probabilities for each tool based on historical execution, enabling agents to learn tool preferences over time.

Definition 3 (Agent Working Memory). Working memory `Mw` consists of:

- Short-term store: Last `k` interactions (typically `k ≤ 7`)
- Active goals: Current objectives being pursued
- Tool results: Recent tool invocation outcomes

Memory items decay following:

```text
relevance(m, t) = e−λ(t−taccess)       (17)
```

Each agent maintains working memory with capacity constraints mimicking human cognitive limitations.

**Covers:** §4.2–§5.2.1; plan row `04-string-interpolation-all-string-values` → `04-dsl-data-manipulation-and-interpolation.md` for DSL data-manipulation primitives including string interpolation.
