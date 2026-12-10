> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** deer-workflow is an open-source Dynamic Workflow runtime for building observable, reusable Agent graphs, piloting DeerFlow 3.0 (DeerWork) (README.md:21-24).
## Key points
- deer-workflow is an open-source Dynamic Workflow runtime for building observable, reusable Agent graphs (README.md:21-22).
- It is a pilot project for DeerFlow 3.0, also known as DeerWork (README.md:24).
- It implements Graph Engineering code-first: TypeScript defines valid execution paths while Coding Agents do semantic work inside each node (README.md:45).
- Control flow, phases, inputs, and failure handling live in reviewable TypeScript rather than an opaque Agent conversation (README.md:47-48).
- Codex is the default Agent runtime, Claude Code and Pi are built in, and the public Agent interface remains vendor-neutral (README.md:49-50).
- Interactive runs provide a phase-aware TUI while automation can consume a stable JSONL event stream (README.md:51-52).
- A bundled `workflow-creator` Skill generates runnable TypeScript Workflow modules from a natural-language description via `deer-workflow create` (README.md:65-67).
---
## Positioning
deer-workflow is described as `An open-source Dynamic Workflow runtime for building observable, reusable Agent graphs.` (README.md:21-22) and as `a pilot project for [**DeerFlow 3.0**](https://github.com/bytedance/deer-flow), also known as **DeerWork**` (README.md:24).
Its design statement is `Deer Workflow is a code-first implementation of **[Graph Engineering](https://www.aibuilderclub.com/blog/graph-engineering-guide-2026)**: TypeScript defines the valid execution paths, while Coding Agents perform the semantic work inside each node.` (README.md:45).
Three principles follow (README.md:47-52):
- `Code is the plan.` — control flow, phases, inputs, and failure handling in reviewable TypeScript (README.md:47-48).
- `Agents are replaceable.` — Codex default; Claude Code and Pi built in; public Agent interface vendor-neutral (README.md:49-50).
- `Execution is observable.` — phase-aware TUI for interactive runs; stable JSONL event stream for automation (README.md:51-52).
Runtime badges declare Bun, TypeScript, Codex CLI default agent, and npm package `@deerwork-ai/deer-workflow` (README.md:14-18).
## Quick start
Prerequisites are `Install [Bun](https://bun.sh) and sign in to [Codex CLI](https://github.com/openai/codex), then install the released CLI:` (README.md:58-59):
```bash
bun install --global @deerwork-ai/deer-workflow
```
Generation is described as `Describe the orchestration you want. Deer Workflow asks Codex to apply the [bundled workflow-creator Skill](./skills/workflow-creator/) and writes a runnable TypeScript module:` (README.md:65-67):
```bash
deer-workflow create \
  "Create a Workflow that accepts a topics string array, researches each topic in parallel, and synthesizes a report" \
  > workflow.ts
```
Execution with example input (README.md:78-83):
```bash
deer-workflow run ./workflow.ts \
  --input '{"topics":["Agent Skills","Dynamic Workflows"]}'
```
Observability modes: `Interactive terminals show phases and Markdown logs in a live TUI. For servers, CI, and process pipelines, add --print or -p to stream one JSON event per stdout line.` (README.md:85-87).
| Flag | Meaning (verbatim) | Source |
|---|---|---|
| `--agent claude` / `--agent pi` | `Use --agent claude or --agent pi to generate with another installed Harness. Codex remains the default.` | README.md:75-76 |
| `--input` | JSON input for the generated Workflow, e.g. `--input '{"topics":["Agent Skills","Dynamic Workflows"]}'` | README.md:81-82 |
| `--print` / `-p` | `stream one JSON event per stdout line` for `servers, CI, and process pipelines` | README.md:85-87 |
The guide pointer is `Want to understand or edit the generated module? Continue with the [Getting Started guide](./docs/index.md).` (README.md:89-90).
## Examples
Two in-repo examples are listed (README.md:96-100):
- `[Deep Research](./examples/deep-research/README.md) discovers research angles, investigates them in parallel, verifies claims, and produces an interactive HTML report.` (README.md:96-98).
- `[Blog Writer](./examples/blog-writer/README.md) plans an article, drafts its sections through a pipeline, reviews them, and returns structured output.` (README.md:99-100).
`These examples live in the repository. Clone or download it before running their documented commands.` (README.md:102-103).
## Documentation
| Link (verbatim) | Description (verbatim) | Source |
|---|---|---|
| `./docs/index.md` | `Getting Started — learn the execution model and build a Workflow step by step.` | README.md:109-110 |
| `./docs/api.md` | `API Reference — inspect exact functions, types, events, and runtime behavior.` | README.md:111-112 |
| `./skills/workflow-creator/SKILL.md` | `Workflow Creator Skill — see the instructions used to generate Workflow modules.` | README.md:113-114 |
| `./README.zh-CN.md` | `简体中文文档` | README.md:115 |
## Development setup
Clone and install (README.md:121-127):
```bash
git clone https://github.com/deerwork-ai/deer-workflow.git
cd deer-workflow
bun install
```
Run the CLI from source (README.md:129-133):
```bash
bun run dev -- --help
```
Validate with the full quality gate before submitting (README.md:139-143):
```bash
bun run check
```
Contribution note: `Codex CLI is the default Agent runtime, not an architectural dependency. ClaudeAgent and PiAgent ship as built-in Harnesses; integrations for other Coding Agents are welcome.` (README.md:149-151), with `See the [Getting Started guide](./docs/index.md#develop-the-repository) for the full command reference.` (README.md:153-154).
## Package layout
The chunk lists these macro components verbatim (README.md:156-165):
| Path | Listed as |
|---|---|
| `.github/` | macro component |
| `.husky/` | macro component |
| `docs/` | macro component |
| `examples/` | macro component |
| `skills/` | macro component |
| `src/` | macro component |
| `tests/` | macro component |
| `top-level-files/` | macro component |
No further contents of these directories are present in this chunk.
**Covers:** README.md (repo purpose, positioning, install, quickstart, examples, docs index, dev setup); macro-component directory list (`.github/`, `.husky/`, `docs/`, `examples/`, `skills/`, `src/`, `tests/`, `top-level-files/`)
