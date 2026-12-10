> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .cursor
**In one sentence:** The `.cursor` component is a set of six Cursor editor rules (`.mdc` files) that enforce comment, logging, docs, Taskfile, and test conventions for the Hatchet codebase.
## Key points
- Defines comment rules banning section-separator banners and what-only narration, requiring why-explanations plus contextual `TODO`/`FIXME` and `NOTE:` usage (.cursor/rules/code-comments.mdc:16-19).
- Sets Python conventions: Google-style docstrings with `:param:` and `:returns:`, specific `# type: ignore[attr-defined]` codes, and shared `from hatchet_sdk.logger import logger` instead of per-module loggers (.cursor/rules/code-comments.mdc:23-40).
- Sets Go conventions: godoc on exported types/functions, `(required)`/`(optional)` inline struct-field annotations, and a `l` (not `logger`) `*zerolog.Logger` field built via `logger.NewDefaultLogger("service-name")` with chained `.Err(err).Str(...).Msg(...)` calls (.cursor/rules/code-comments.mdc:29-51).
- Declares SDK examples under `sdks/{python,typescript/src/v1,go,ruby}/examples/` as source of truth, `examples/{lang}/` mirrors as generated (except hand-maintained `examples/*/guides/`), regenerated via `task generate-docs` (.cursor/rules/docs-snippet-workflow.mdc:67-98).
- Defines snippet markers `# > Step Title` / `# !!` (`// >` / `// !!` for TS/Go), snake_case key derivation, and MDX reference form `snippets.{lang}.{example_dir}.{file_stem}.{snippet_key}` (.cursor/rules/docs-snippet-workflow.mdc:83-104).
- Enforces docs prose style for `frontend/docs/**/*.mdx` (no em dashes, no "under the hood", "durable task" terminology, no "cycle" for agent loops) and routes SDK reference edits through `.claude/skills/sdk-reference-docs/SKILL.md` with `task generate-sdk-docs` instead of hand-editing generated `.mdx` (.cursor/rules/docs-writing-style.mdc:118-131) (.cursor/rules/sdk-reference-docs.mdc:146-151).
- Prefers `task <task-name>` over raw shell commands (e.g. `task generate-sqlc`, `task test`, `task lint-go`, `task migrate`, `task pre`) and specifies the TypeScript e2e setup: engine via `task start-dev`, `pnpm test:e2e` from `sdks/typescript/`, `makeE2EClient()` harness, and workflow registration in `e2e-worker.ts` (.cursor/rules/taskfile.mdc:164-173) (.cursor/rules/typescript-e2e-tests.mdc:189-209).
---
## Rule frontmatter
| File | `description` | `alwaysApply` | `globs` |
|---|---|---|---|
| `.cursor/rules/code-comments.mdc` | `Comment and logging conventions for the Hatchet codebase` | `true` | — |
| `.cursor/rules/docs-snippet-workflow.mdc` | `How to edit SDK code examples and regenerate snippets` | `false` | `sdks/python/examples/**/*,sdks/typescript/src/v1/examples/**/*,sdks/go/examples/**/*,sdks/ruby/examples/**/*,examples/**/*` |
| `.cursor/rules/docs-writing-style.mdc` | `Writing style conventions for Hatchet documentation` | `false` | `frontend/docs/**/*.mdx` |
| `.cursor/rules/sdk-reference-docs.mdc` | `SDK reference docs pipeline — regenerating references, ownership rules, gotchas, adding a new SDK language` | `false` | `sdks/*/docs/**`, `frontend/docs/content/docs/reference/**`, `.github/workflows/gen-sdk-docs.yml` |
| `.cursor/rules/taskfile.mdc` | `Prefer Taskfile tasks over raw shell commands` | `true` | — |
| `.cursor/rules/typescript-e2e-tests.mdc` | `Running and writing TypeScript SDK e2e tests` | `false` | `sdks/typescript/**/*.e2e.ts` |

Verbatim frontmatter excerpts:
```yaml
# .cursor/rules/code-comments.mdc
description: Comment and logging conventions for the Hatchet codebase
alwaysApply: true
```
```yaml
# .cursor/rules/docs-snippet-workflow.mdc
description: How to edit SDK code examples and regenerate snippets
globs: sdks/python/examples/**/*,sdks/typescript/src/v1/examples/**/*,sdks/go/examples/**/*,sdks/ruby/examples/**/*
alwaysApply: false
```
```yaml
# .cursor/rules/taskfile.mdc
description: Prefer Taskfile tasks over raw shell commands
alwaysApply: true
```

## Comment conventions
Rules from `.cursor/rules/code-comments.mdc:16-25`:
```md
- Do NOT add section-separator comments like `# ----------- section name -----------` or `// ===== section =====`. Use whitespace and clear naming instead.
- Do NOT add comments that narrate what the code does (e.g., `// Import the module`, `// Return the result`). Comments explain **why**, not **what**.
- `TODO` and `FIXME` comments must include context: `// TODO: reason` or `// FIXME: description of the issue`.
- `NOTE:` for important non-obvious context: `// NOTE: we break this into a separate query because CTEs can't see modified rows`.
```
Python specifics (`.cursor/rules/code-comments.mdc:23-25`):
- Docstrings: Google style with `:param:` and `:returns:` for public APIs.
- Type ignores must be specific: `# type: ignore[attr-defined]`, never bare `# type: ignore`.
- Linter suppressions (`# noqa: E501`) are fine in generated code; avoid in hand-written code.

Go specifics (`.cursor/rules/code-comments.mdc:29-31`):
- Exported types and functions must have godoc comments.
- Struct fields use inline comments for `(required)` / `(optional)` annotations.
- Logger field is named `l`, not `logger` or `log`.

## Logging conventions
Python (`.cursor/rules/code-comments.mdc:39-42`):
```python
from hatchet_sdk.logger import logger  # named "hatchet"
```
- Do NOT create per-module loggers with `logging.getLogger(__name__)` in SDK code (`.cursor/rules/code-comments.mdc:40`).
- Levels: `debug` for internals, `info` for key events, `warning` for recoverable issues, `error` for failures, `exception` for failures with tracebacks (`.cursor/rules/code-comments.mdc:41`).
- Use `logger.exception(...)` (not `logger.error` + `traceback`) when logging caught exceptions (`.cursor/rules/code-comments.mdc:42`).

Go (`.cursor/rules/code-comments.mdc:46-51`):
```go
// d.l.Error().Err(err).Str("key", val).Msg("description")
```
- Create loggers via `logger.NewDefaultLogger("service-name")` with kebab-case service names (`.cursor/rules/code-comments.mdc:46`).
- Store as `*zerolog.Logger` in a struct field named `l` (`.cursor/rules/code-comments.mdc:47`).
- Chain structured fields before the message: `d.l.Error().Err(err).Str("key", val).Msg("description")` (`.cursor/rules/code-comments.mdc:48`).
- Use `.Err(err)` to attach errors, prefer `.Msg()` with structured fields over `.Msgf()`, and log errors at the point of handling, not at every level (`.cursor/rules/code-comments.mdc:49-51`).
- Avoid logging state at every line (`.cursor/rules/code-comments.mdc:35`).

## Docs snippet workflow
Source of truth (`.cursor/rules/docs-snippet-workflow.mdc:67-79`):
- `sdks/python/examples/`, `sdks/typescript/src/v1/examples/`, `sdks/go/examples/`, `sdks/ruby/examples/` are edited; mirrors under `examples/{lang}/` are **generated** and never edited directly.
- Exception: `examples/*/guides/` is not generated (the old `sdks/guides/` tree no longer exists) and is hand-maintained in place.

Snippet markers (`.cursor/rules/docs-snippet-workflow.mdc:83-86`):
- Use `# > Step Title` (or `// >` for TS/Go) to open a snippet and `# !!` (or `// !!`) to close it; the title converts to snake_case (e.g. `# > Simple Step Retries` → `simple_step_retries`); markers are stripped from generated mirrors.

Regeneration (`.cursor/rules/docs-snippet-workflow.mdc:90-98`):
```bash
task generate-docs
# or directly: cd frontend/snippets && python -X utf8 generate.py
```
- Regenerates the `examples/{lang}/` mirrors and `frontend/docs/lib/generated/snippets/index.ts`, then formats the output.

MDX reference form (`.cursor/rules/docs-snippet-workflow.mdc:102-104`):
```
snippets.{lang}.{example_dir}.{file_stem}.{snippet_key}
```

## Docs writing style
Scoped to `frontend/docs/**/*.mdx` (`.cursor/rules/docs-writing-style.mdc:112`):
- Do NOT use em dashes (—); use commas, parentheses, or separate sentences; prefer short, direct sentences (`.cursor/rules/docs-writing-style.mdc:120-121`).
- Do not use "under the hood" (`.cursor/rules/docs-writing-style.mdc:125`).
- Do not use the word "cycle" for agent loops; use "child spawning" or "self-spawning child task" (`.cursor/rules/docs-writing-style.mdc:129`).
- Use "durable task" (not "durable function" or "durable workflow step") and link concept terms to concept pages on first use, e.g. `[durable task](/concepts/durable-workflows/durable-task-execution)` (`.cursor/rules/docs-writing-style.mdc:130-131`).

## SDK reference docs pipeline
Canonical rule (`.cursor/rules/sdk-reference-docs.mdc:146-151`):
> Before editing anything under `frontend/docs/content/docs/reference/` or `sdks/*/docs/`, read the canonical guide at `.claude/skills/sdk-reference-docs/SKILL.md` and follow it.
- Never hand-edit generated `.mdx`; edit SDK doc comments/docstrings and run `task generate-sdk-docs` instead.
- Keep generator output deterministic; never put `{/* */}` JSX comments in MDX files (prettier corrupts them).

## Taskfile preference
Core rule (`.cursor/rules/taskfile.mdc:164-173`):
- **Prefer the Taskfile** over raw shell commands; run `task <task-name>` (or `task <task-name> -- <args>`) instead of invoking tools directly.
- Check `Taskfile.yaml` before build, test, lint, migrate, or codegen commands.

| Operation | Task (not raw command) |
|---|---|
| SQL codegen | `task generate-sqlc` (not raw `sqlc generate`) |
| Full codegen | `task generate` or `task generate-all` |
| Go tests | `task test` or `task test-integration` |
| Linting | `task lint` or `task lint-go` |
| Migrations | `task migrate`, `task goose-migrate`, `task empty-migration` |
| Formatting | `task pre` (or `task fmt-go`, `task fmt-app`, `task fmt-docs`) |
| Dev setup | `task setup`, `task start-db`, `task start-dev` |

- Use raw commands only when no task exists or the user explicitly asks for a specific command (`.cursor/rules/taskfile.mdc:173`).

## TypeScript E2E tests
Running (`.cursor/rules/typescript-e2e-tests.mdc:189-200`):
```bash
# All e2e tests (from sdks/typescript/, engine running via `task start-dev`)
pnpm test:e2e
# Specific test file
pnpm test:e2e durable.e2e.ts
# Specific test by name pattern
pnpm test:e2e durable.e2e.ts -t "durable replay reset"
```
- The e2e harness automatically spawns a shared worker (`src/v1/examples/e2e-worker.ts`) via `jest.e2e-global-setup.ts` and tears it down after tests (`.cursor/rules/typescript-e2e-tests.mdc:202`).

Structure (`.cursor/rules/typescript-e2e-tests.mdc:206-209`):
- Test files live alongside workflows in `src/v1/examples/<feature>/`; workflows in `workflow.ts`, tests in `<feature>.e2e.ts`.
- Use `makeE2EClient()` from `src/v1/examples/__e2e__/harness.ts` for the Hatchet client.
- Register new workflows/tasks in `src/v1/examples/e2e-worker.ts` so the shared worker picks them up.

**Covers:** `.cursor/rules/code-comments.mdc`, `.cursor/rules/docs-snippet-workflow.mdc`, `.cursor/rules/docs-writing-style.mdc`, `.cursor/rules/sdk-reference-docs.mdc`, `.cursor/rules/taskfile.mdc`, `.cursor/rules/typescript-e2e-tests.mdc`
