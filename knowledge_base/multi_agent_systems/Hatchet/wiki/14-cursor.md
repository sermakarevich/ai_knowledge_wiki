> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .cursor
**In one sentence:** The `.cursor/` directory holds six Cursor editor rule files (`.mdc`) that enforce comment, logging, docs, Taskfile, and e2e-test conventions for contributors and AI assistants working in the Hatchet codebase.
## Key points
- `.cursor/` contains 6 source files, all under `.cursor/rules/` with the `.mdc` extension (`.cursor/rules/code-comments.mdc:6`, `.cursor/rules/taskfile.mdc:154`, `.cursor/rules/typescript-e2e-tests.mdc:176`).
- `code-comments.mdc` applies always (`alwaysApply: true`) and bans section-separator comments and what-narrating comments, requiring why-explanations instead (`.cursor/rules/code-comments.mdc:11`, `.cursor/rules/code-comments.mdc:16-17`).
- `code-comments.mdc` prescribes per-language logging: Python uses the shared `from hatchet_sdk.logger import logger` and `logger.exception(...)` for caught exceptions, while Go uses `logger.NewDefaultLogger("service-name")` with a struct field named `l` of type `*zerolog.Logger` (`.cursor/rules/code-comments.mdc:39`, `.cursor/rules/code-comments.mdc:42`, `.cursor/rules/code-comments.mdc:46-47`).
- `docs-snippet-workflow.mdc` declares SDK trees (`sdks/python/examples/`, `sdks/typescript/src/v1/examples/`, `sdks/go/examples/`, `sdks/ruby/examples/`) the source of truth and forbids editing generated `examples/{lang}/` mirrors directly, except hand-maintained `examples/*/guides/` (`.cursor/rules/docs-snippet-workflow.mdc:67-75`, `.cursor/rules/docs-snippet-workflow.mdc:77-79`).
- `docs-snippet-workflow.mdc` defines snippet markers `# > Step Title` / `# !!` (or `// >` / `// !!` for TS/Go) stripped from generated mirrors, with titles converted to snake_case keys, and regeneration via `task generate-docs` (`.cursor/rules/docs-snippet-workflow.mdc:83-86`, `.cursor/rules/docs-snippet-workflow.mdc:90-98`).
- `taskfile.mdc` applies always (`alwaysApply: true`) and requires preferring `task <task-name>` over raw shell commands, checking `Taskfile.yaml` before build, test, lint, migrate, or codegen (`.cursor/rules/taskfile.mdc:158-160`, `.cursor/rules/taskfile.mdc:164`).
- `typescript-e2e-tests.mdc` scopes to `sdks/typescript/**/*.e2e.ts`, requires a running Hatchet engine (e.g. `task start-dev`), runs tests from `sdks/typescript/` with `pnpm test:e2e`, and registers workflows in `src/v1/examples/e2e-worker.ts` so the shared worker picks them up (`.cursor/rules/typescript-e2e-tests.mdc:181`, `.cursor/rules/typescript-e2e-tests.mdc:189-200`, `.cursor/rules/typescript-e2e-tests.mdc:209`).
- `docs-writing-style.mdc` and `sdk-reference-docs.mdc` constrain docs edits: no em dashes or "under the hood", "durable task" terminology with concept-page links on first use, and never hand-edit generated `.mdx` but instead edit SDK doc comments and run `task generate-sdk-docs` after reading `.claude/skills/sdk-reference-docs/SKILL.md` (`.cursor/rules/docs-writing-style.mdc:120`, `.cursor/rules/docs-writing-style.mdc:130-131`, `.cursor/rules/sdk-reference-docs.mdc:146-151`).
---
## Rule frontmatter (config)
Rule activation and scope are declared in YAML frontmatter at the top of each `.mdc` file (`.cursor/rules/code-comments.mdc:9-12`, `.cursor/rules/docs-snippet-workflow.mdc:57-61`).

| File | `description` | `alwaysApply` | `globs` |
|---|---|---|---|
| `.cursor/rules/code-comments.mdc` | `Comment and logging conventions for the Hatchet codebase` (`.cursor/rules/code-comments.mdc:10`) | `true` (`.cursor/rules/code-comments.mdc:11`) | none |
| `.cursor/rules/docs-snippet-workflow.mdc` | `How to edit SDK code examples and regenerate snippets` (`.cursor/rules/docs-snippet-workflow.mdc:58`) | `false` (`.cursor/rules/docs-snippet-workflow.mdc:60`) | `sdks/python/examples/**/*,sdks/typescript/src/v1/examples/**/*,sdks/go/examples/**/*,sdks/ruby/examples/**/*,examples/**/*` (`.cursor/rules/docs-snippet-workflow.mdc:59`) |
| `.cursor/rules/docs-writing-style.mdc` | `Writing style conventions for Hatchet documentation` (`.cursor/rules/docs-writing-style.mdc:111`) | `false` (`.cursor/rules/docs-writing-style.mdc:113`) | `frontend/docs/**/*.mdx` (`.cursor/rules/docs-writing-style.mdc:112`) |
| `.cursor/rules/sdk-reference-docs.mdc` | `SDK reference docs pipeline — regenerating references, ownership rules, gotchas, adding a new SDK language` (`.cursor/rules/sdk-reference-docs.mdc:138`) | `false` (`.cursor/rules/sdk-reference-docs.mdc:143`) | `sdks/*/docs/**`, `frontend/docs/content/docs/reference/**`, `.github/workflows/gen-sdk-docs.yml` (`.cursor/rules/sdk-reference-docs.mdc:139-142`) |
| `.cursor/rules/taskfile.mdc` | `Prefer Taskfile tasks over raw shell commands` (`.cursor/rules/taskfile.mdc:158`) | `true` (`.cursor/rules/taskfile.mdc:159`) | none |
| `.cursor/rules/typescript-e2e-tests.mdc` | `Running and writing TypeScript SDK e2e tests` (`.cursor/rules/typescript-e2e-tests.mdc:180`) | `false` (`.cursor/rules/typescript-e2e-tests.mdc:182`) | `sdks/typescript/**/*.e2e.ts` (`.cursor/rules/typescript-e2e-tests.mdc:181`) |

## Code comments (`code-comments.mdc`)
Verbatim conventions (`.cursor/rules/code-comments.mdc:16-19`):

> - Do NOT add section-separator comments like `# ----------- section name -----------` or `// ===== section =====`. Use whitespace and clear naming instead.
> - Do NOT add comments that narrate what the code does (e.g., `// Import the module`, `// Return the result`). Comments explain **why**, not **what**.
> - `TODO` and `FIXME` comments must include context: `// TODO: reason` or `// FIXME: description of the issue`.
> - `NOTE:` for important non-obvious context: `// NOTE: we break this into a separate query because CTEs can't see modified rows`.

Python-specific (`.cursor/rules/code-comments.mdc:21-25`):

- Docstrings: Google style with `:param:` and `:returns:` for public APIs.
- Type ignores must be specific: `# type: ignore[attr-defined]`, never bare `# type: ignore`.
- Linter suppressions (`# noqa: E501`) are fine in generated code; avoid in hand-written code.

Go-specific (`.cursor/rules/code-comments.mdc:27-31`):

- Exported types and functions must have godoc comments.
- Struct fields use inline comments for `(required)` / `(optional)` annotations.
- Logger field is named `l`, not `logger` or `log`.

## Logging (`code-comments.mdc`)
General rule: avoid logging state at every line (`.cursor/rules/code-comments.mdc:35`).

Python (`.cursor/rules/code-comments.mdc:39-42`):

- Import the shared logger: `from hatchet_sdk.logger import logger` (named `"hatchet"`).
- Do NOT create per-module loggers with `logging.getLogger(__name__)` in SDK code.
- Levels: `debug` for internals, `info` for key events, `warning` for recoverable issues, `error` for failures, `exception` for failures with tracebacks.
- Use `logger.exception(...)` (not `logger.error` + `traceback`) when logging caught exceptions.

Go (`.cursor/rules/code-comments.mdc:46-51`):

- Create loggers via `logger.NewDefaultLogger("service-name")` with kebab-case service names.
- Store as `*zerolog.Logger` in a struct field named `l`.
- Chain structured fields before the message: `d.l.Error().Err(err).Str("key", val).Msg("description")`.
- Use `.Err(err)` to attach errors — do not format errors into the message string.
- Use `.Msgf()` only when dynamic values are needed; prefer `.Msg()` with structured fields.
- Log errors at the point of handling, not at every level of the call stack.

## Docs snippet workflow (`docs-snippet-workflow.mdc`)
Source of truth is the SDK trees; mirrors under `examples/{lang}/` are generated and must not be edited directly (`.cursor/rules/docs-snippet-workflow.mdc:67-75`):

> SDK example code lives in the SDK trees:
> - `sdks/python/examples/`
> - `sdks/typescript/src/v1/examples/`
> - `sdks/go/examples/`
> - `sdks/ruby/examples/`
> The mirrors under `examples/{lang}/` are **generated** from those trees. Never edit generated mirrors directly; edit the SDK copy and regenerate.

Exception: `examples/*/guides/` is not generated (the old `sdks/guides/` source tree no longer exists) and is hand-maintained in place (`.cursor/rules/docs-snippet-workflow.mdc:77-79`).

Snippet markers use `# > Step Title` (or `// >` for TS/Go) to open and `# !!` (or `// !!`) to close; the generator converts the title to snake_case (e.g. `# > Simple Step Retries` → `simple_step_retries`) and strips markers from generated mirrors (`.cursor/rules/docs-snippet-workflow.mdc:83-86`).

Regeneration after editing any example under `sdks/`, run from repo root (`.cursor/rules/docs-snippet-workflow.mdc:90-98`):

```bash
task generate-docs
```

or directly `cd frontend/snippets && python -X utf8 generate.py` using the repo `.venv`, which regenerates the `examples/{lang}/` mirrors and `frontend/docs/lib/generated/snippets/index.ts`, then formats the output.

MDX reference pattern (`.cursor/rules/docs-snippet-workflow.mdc:100-104`):

```
snippets.{lang}.{example_dir}.{file_stem}.{snippet_key}
```

## Docs writing style (`docs-writing-style.mdc`)
Punctuation (`.cursor/rules/docs-writing-style.mdc:118-121`):

- Do NOT use em dashes (—). Use commas, parentheses, or separate sentences instead.
- Prefer short, direct sentences over long compound ones.

Phrases to avoid (`.cursor/rules/docs-writing-style.mdc:123-125`): do not use "under the hood"; state the fact directly.

Terminology (`.cursor/rules/docs-writing-style.mdc:127-131`):

- Do not use the word "cycle" for agent loops. Use "child spawning" or "self-spawning child task" instead.
- Use "durable task" (not "durable function" or "durable workflow step") for the core execution primitive.
- Link concept terms to their concept pages on first use (e.g. `[durable task](/concepts/durable-workflows/durable-task-execution)`).

## SDK reference docs (`sdk-reference-docs.mdc`)
The SDK reference docs are generated from SDK source; before editing anything under `frontend/docs/content/docs/reference/` or `sdks/*/docs/`, read the canonical guide at `.claude/skills/sdk-reference-docs/SKILL.md` and follow it (`.cursor/rules/sdk-reference-docs.mdc:146-148`). Key rules: never hand-edit generated `.mdx` (edit SDK doc comments/docstrings and run `task generate-sdk-docs` instead), keep generator output deterministic, and never put `{/* */}` JSX comments in MDX files because prettier corrupts them (`.cursor/rules/sdk-reference-docs.mdc:149-151`).

## Taskfile (`taskfile.mdc`)
Prefer the Taskfile over raw shell commands when a suitable task exists: run `task <task-name>` (or `task <task-name> -- <args>`) instead of invoking tools directly (`.cursor/rules/taskfile.mdc:164`). Before running build, test, lint, migrate, or codegen commands, check `Taskfile.yaml` for a matching task (`.cursor/rules/taskfile.mdc:165`).

| Operation | Task (not raw command) |
|---|---|
| SQL codegen | `task generate-sqlc` (not raw `sqlc generate`) (`.cursor/rules/taskfile.mdc:166`) |
| Full codegen | `task generate` or `task generate-all` (`.cursor/rules/taskfile.mdc:167`) |
| Go tests | `task test` or `task test-integration` (`.cursor/rules/taskfile.mdc:168`) |
| Linting | `task lint` or `task lint-go` (`.cursor/rules/taskfile.mdc:169`) |
| Migrations | `task migrate`, `task goose-migrate`, `task empty-migration` (`.cursor/rules/taskfile.mdc:170`) |
| Formatting | `task pre` (or `task fmt-go`, `task fmt-app`, `task fmt-docs`) (`.cursor/rules/taskfile.mdc:171`) |
| Dev setup | `task setup`, `task start-db`, `task start-dev` (`.cursor/rules/taskfile.mdc:172`) |

Use raw commands only when no task exists for the operation or when the user explicitly asks for a specific command (`.cursor/rules/taskfile.mdc:173`).

## TypeScript e2e tests (`typescript-e2e-tests.mdc`)
Tests require a running Hatchet engine (e.g. via `task start-dev`) and run from `sdks/typescript/` (`.cursor/rules/typescript-e2e-tests.mdc:189`):

```bash
# All e2e tests
pnpm test:e2e

# Specific test file
pnpm test:e2e durable.e2e.ts

# Specific test by name pattern
pnpm test:e2e durable.e2e.ts -t "durable replay reset"
```

The e2e harness automatically spawns a shared worker (`src/v1/examples/e2e-worker.ts`) via `jest.e2e-global-setup.ts` and tears it down after tests complete (`.cursor/rules/typescript-e2e-tests.mdc:202`).

Test structure (`.cursor/rules/typescript-e2e-tests.mdc:206-209`):

- Test files live alongside their workflows in `src/v1/examples/<feature>/`.
- Workflows are defined in `workflow.ts`, tests in `<feature>.e2e.ts`.
- Use `makeE2EClient()` from `src/v1/examples/__e2e__/harness.ts` for the Hatchet client.
- Register new workflows/tasks in `src/v1/examples/e2e-worker.ts` so the shared worker picks them up.

**Covers:** `.cursor/rules/code-comments.mdc`, `.cursor/rules/docs-snippet-workflow.mdc`, `.cursor/rules/docs-writing-style.mdc`, `.cursor/rules/sdk-reference-docs.mdc`, `.cursor/rules/taskfile.mdc`, `.cursor/rules/typescript-e2e-tests.mdc`
