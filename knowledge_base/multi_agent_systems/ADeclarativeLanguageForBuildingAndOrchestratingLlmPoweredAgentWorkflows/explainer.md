> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# A Declarative Language for Building And Orchestrating LLM-Powered Agent Workflows — In Plain Language

## What is this about?

This paper proposes a new way to build AI agents: describe *what* the agent should do, not *how* to code it.

Today most agents are written as regular programs, usually in Python. The business logic — when to search, when to check out, how to handle errors — is buried inside application code. Change the behavior and you must change code, retest, and redeploy the whole app.

The authors, working at PayPal scale, propose the opposite: a small declarative language for agent workflows. You write a short pipeline — a list of steps such as "ask the language model," "call this tool," "loop over these results," "branch if the user is premium" — and an execution engine runs it for you.

The same pipeline definition compiles to a plain JSON format, so it can run on different backend languages (Java, Python, Go) and in different environments (cloud or on-premises) without rewriting. A workflow that took 500+ lines of normal code fits in under 50 lines of this pipeline language.

In short: agent behavior becomes configuration data, not application code.

## Why does it matter?

Because production agents need things that prototypes do not.

A demo agent can be fragile. A production agent handling millions of shopping requests a day must be reliable, observable, and easy to change. Today's popular tools fall short in at least one way:

- Python-centered frameworks tie you to one language and force a full redeployment for every behavior tweak.
- Microservice toolkits add deployment power but still bury agent logic in code.
- Fully autonomous agents have no explicit plan, so their behavior is unpredictable.
- Classic workflow engines are built for slow batch jobs, not fast back-and-forth chat with a language model.

The result is slow experimentation. Testing two agent strategies takes days because each one is a code release. Only engineers can safely make changes.

Treating workflows as data fixes this. Teams can deploy a new agent behavior like a settings change, test two variants side by side, and roll back instantly if one misbehaves. Non-engineers can adjust behavior inside safe guardrails. At PayPal, the paper reports roughly 60–67% faster development, 76% faster modifications, and about 30% fewer steps to finish a task.

## How does it work?

Think of a recipe card plus a kitchen that knows how to cook it.

1. **You write the recipe.** Using a builder, you list steps: set a value, loop over a list, branch on a condition, add a chat message, ask the language model, call a tool, add an answer, or stop early. Variables use a familiar `${name}` style, including nested paths like `${user.profile.name}`.
2. **The recipe is checked and frozen.** The system validates the pipeline before running: are variables defined, are tool inputs correct, is the structure sound? It then compiles to JSON — a portable, versionable intermediate form.
3. **The kitchen runs it in four phases.** The executor sets up variables and security, runs each step in order (or in parallel when safe), handles language-model tool calls as sub-recipes, and finally gathers all answers into one result with timing and token-use info.
4. **Two kinds of helpers.** *Tools* are discovered and chosen by the language model itself. *Functions* are called directly by the recipe with explicit arguments — for exact tasks like computing tax, calling payments, or checking inventory.
5. **Safety nets are built in.** There are retries, error boundaries, timeouts, action limits, scope restrictions, and checkpoints for human approval on risky actions. Checks catch bad variable access, wrong types, and misaligned actions before or during the run.
6. **It optimizes itself.** The engine removes dead steps, merges adjacent data operations, runs independent branches in parallel, computes values only when needed, and caches repeated model and tool answers.
7. **Agents can team up.** Multiple specialized agents share one common workspace (a "blackboard"), remember recent context, recall older memories by similarity search, and follow a sense–think–act loop with a cap on steps so they cannot wander forever.

The cost is small but real: interpreting the recipe adds about 10–20ms versus hand-compiled code, and very unusual logic may need an escape hatch that steps outside the clean declarative style.

## Where can this be used?

Anywhere a language model must reliably get things done across systems:

- **E-commerce assistants:** product search, ranking, cart updates, coupon checks, and checkout — the paper's main test case.
- **Customer service:** multi-turn help flows that call inventory, orders, and payments APIs with tracing and metrics.
- **Operations automation:** approval-gated tasks where each action needs logging, confirmation, and instant rollback.
- **Experimentation teams:** groups that want to A/B test agent strategies in hours instead of days, without a full code release.
- **Mixed-language enterprises:** companies running Java, Python, and Go services that want one workflow definition to run everywhere.

It fits less well where agents must learn on their own from rewards, keep rich memory across many sessions, or explain exactly why the model reasoned a certain way — all listed as open limitations.

## Conclusions & takeaways

- Describe agent workflows as short declarative pipelines; let a shared engine handle execution, tracing, and metrics.
- Separating *what the agent does* from *how it is deployed* brings portability, testability, and speed.
- Configuration-as-code turns agent tuning from a software release into a settings change, with fast A/B tests and instant reverts.
- The trade is deliberate: slightly less freedom and a few milliseconds of overhead in exchange for reliability and maintainability.
- Open problems remain in automatic learning, long-term memory, debugging nested runs, and making model reasoning transparent.
- The bigger lesson: successful production agents need observability, modifiability, and safety — not just smarter models.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Declarative language | You say what should happen step by step; the system figures out how to run it. |
| Pipeline | The ordered recipe of steps that makes up one agent workflow. |
| Executor / execution engine | The kitchen that reads the recipe and actually runs each step. |
| Intermediate representation (IR) | The frozen JSON version of the recipe that any backend can run. |
| Tool vs. function | A tool is picked by the AI on its own; a function is called exactly when the recipe says so. |
| Interpolation (`${...}`) | A placeholder that gets filled in with a stored value when the step runs. |
| DAG | A plan with steps and arrows but no loops back, so it always moves forward. |
| Blackboard pattern | A shared noticeboard where different specialist agents read and leave notes. |
| Sense–think–act loop | Look at the situation, decide with the AI, then do something — and repeat. |
| Configuration-as-code | Agent behavior stored as versioned settings files instead of buried in programs. |
| Hot reload / hot-swap | Updating the agent's behavior without stopping and restarting the service. |
| A/B testing | Running two behavior variants side by side to see which performs better. |
