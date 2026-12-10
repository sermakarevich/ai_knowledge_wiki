> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude` component is two self-updating agent skills that prescribe how to build Hatchet CLI TUI views and how to regenerate SDK reference docs.
## Key points
- Provides a `build-tui-view` skill for creating Terminal User Interface views in the Hatchet CLI with `bubbletea` and `lipgloss` using a modular per-file view architecture in `views/` (`.claude/skills/build-tui-view/SKILL.md:11-13`).
- Declares itself a self-updating document that must be verified against the codebase and updated immediately when inaccuracies, new patterns, missing info, or user corrections are found (`.claude/skills/build-tui-view/SKILL.md:9`, `.claude/skills/build-tui-view/SKILL.md:21-46`).
- Mandates a frontend-first workflow: locate the corresponding view under `frontend/app/src/pages/main/v1/`, study `{feature}-columns.tsx` columns, `use-{feature}.tsx` hooks, and `lib/api/queries.ts` endpoints, then map them to Go `client.API().V1WorkflowRunListWithResponse()` calls (`.claude/skills/build-tui-view/SKILL.md:89-91`, `.claude/skills/build-tui-view/SKILL.md:148-174`).
- Requires all TUI views to use reusable components from `view.go` instead of copy-pasted styling: `RenderHeader()` for detail views/modals, `RenderHeaderWithViewIndicator()` for primary list views, `RenderInstructions()`, and `RenderFooter()` (`.claude/skills/build-tui-view/SKILL.md:230-236`, `.claude/skills/build-tui-view/SKILL.md:236-258`, `.claude/skills/build-tui-view/SKILL.md:293-329`).
- Defines the standard `View()` structure (header, instructions, content, footer) and the `tui.go` plus `views/` architecture with `cmd/hatchet-cli/cli/tui.go`, `cmd/hatchet-cli/cli/tui/` views, and the Hatchet theme in `cmd/hatchet-cli/cli/internal/styles/styles.go` (`.claude/skills/build-tui-view/SKILL.md:331-361`, `.claude/skills/build-tui-view/SKILL.md:80-88`, `.claude/skills/build-tui-view/SKILL.md:363-381`).
- Provides an `sdk-reference-docs` skill stating reference sections under `frontend/docs/content/docs/reference/{python,typescript,go,ruby}` are generated from SDK source and never hand-edited, regenerated via `task generate-sdk-docs` variants, with deterministic output and CI in `.github/workflows/gen-sdk-docs.yml` (`.claude/skills/sdk-reference-docs/SKILL.md:11-13`, `.claude/skills/sdk-reference-docs/SKILL.md:15-27`).
- Documents per-language generator pipelines, ownership/merge rules for `.mdx` and `meta.json`, MDX gotchas, and a 5-step procedure for adding a new SDK language (`.claude/skills/sdk-reference-docs/SKILL.md:29-36`, `.claude/skills/sdk-reference-docs/SKILL.md:38-45`, `.claude/skills/sdk-reference-docs/SKILL.md:47-54`, `.claude/skills/sdk-reference-docs/SKILL.md:56-62`).
---
## Build TUI view skill
Source: `.claude/skills/build-tui-view/SKILL.md` (`.claude/skills/build-tui-view/SKILL.md:1-6`).

Verbatim frontmatter (`.claude/skills/build-tui-view/SKILL.md:1-6`):
```yaml
---
name: build-tui-view
description: Provides instructions for building Hatchet TUI views in the Hatchet CLI.
version: 1.0
last_updated: 2026-01-09
self_updating: true
---
```

Project context (`.claude/skills/build-tui-view/SKILL.md:80-88`):
| Setting | Value |
|---|---|
| Framework | `bubbletea` |
| Styling | `lipgloss` |
| TUI Command Location | `cmd/hatchet-cli/cli/tui.go` |
| Views Location | `cmd/hatchet-cli/cli/tui/` directory |
| Theme | `cmd/hatchet-cli/cli/internal/styles/styles.go` |
| Frontend Reference | `frontend/app/src/pages/main/v1/` directory |

Frontend-to-Go mapping excerpt (`.claude/skills/build-tui-view/SKILL.md:148-174`):
```typescript
// Frontend
api.v1WorkflowRunList(tenantId, {
  offset: 0,
  limit: 100,
  since: createdAfter,
  only_tasks: true,
})
```
```go
// Go equivalent
client.API().V1WorkflowRunListWithResponse(
  ctx,
  client.TenantId(),
  &rest.V1WorkflowRunListParams{
    Offset: int64Ptr(0),
    Limit: int64Ptr(100),
    Since: &since,
    OnlyTasks: true,
  },
)
```

Reusable components — exact function names and parameters (`.claude/skills/build-tui-view/SKILL.md:236-258`, `.claude/skills/build-tui-view/SKILL.md:293-329`):
```go
header := RenderHeader("Workflow Details", v.Ctx.ProfileName, v.Width)
header := RenderHeader("Task Details", v.Ctx.ProfileName, v.Width)
header := RenderHeader("Filter Tasks", v.Ctx.ProfileName, v.Width)
header := RenderHeaderWithViewIndicator("Runs", v.Ctx.ProfileName, v.Width)
header := RenderHeaderWithViewIndicator("Workflows", v.Ctx.ProfileName, v.Width)
instructions := RenderInstructions("Your instructions here  •  Use bullets to separate items", v.Width)
footer := RenderFooter([]string{"↑/↓: Navigate", "Enter: Select", "Esc: Cancel", "q: Quit"}, v.Width)
```

Standard view structure (`.claude/skills/build-tui-view/SKILL.md:331-361`):
```go
func (v *YourView) View() string {
    var b strings.Builder

    // 1. Header (always) - USE REUSABLE COMPONENT
    header := RenderHeader("View Title", v.Ctx.ProfileName, v.Width)
    b.WriteString(header)
    b.WriteString("\n\n")

    // 2. Instructions (when helpful) - USE REUSABLE COMPONENT
    instructions := RenderInstructions("Your instructions", v.Width)
    b.WriteString(instructions)
    b.WriteString("\n\n")

    // 3. Main content
    // ... your view-specific content ...

    // 4. Footer (always) - USE REUSABLE COMPONENT
    footer := RenderFooter([]string{
        "control1: Action1",
        "control2: Action2",
    }, v.Width)
    b.WriteString(footer)

    return b.String()
}
```

Truncation note: `.claude/skills/build-tui-view/SKILL.md` is 1969 lines but the chunk truncates after the `File Structure` / `View Files` heading at `- Loc`; content beyond that point was cut and is not claimed here.

## SDK reference docs skill
Source: `.claude/skills/sdk-reference-docs/SKILL.md` (`.claude/skills/sdk-reference-docs/SKILL.md:1-6`).

Verbatim frontmatter (`.claude/skills/sdk-reference-docs/SKILL.md:1-6`):
```yaml
---
name: sdk-reference-docs
description: How the SDK reference docs pipeline works — regenerating references for the Python/TypeScript/Go/Ruby SDKs, adding a new SDK language, and known gotchas. Use when working on docs generation, sdks/*/docs generators, or content/docs/reference.
version: 1.0
last_updated: 2026-08-24
self_updating: true
---
```

Core rule (`.claude/skills/sdk-reference-docs/SKILL.md:11-13`):
> The SDK reference sections under `frontend/docs/content/docs/reference/{python,typescript,go,ruby}` are **generated from SDK source** — doc comments and docstrings are the source of truth. Never hand-edit generated `.mdx`.

Commands (`.claude/skills/sdk-reference-docs/SKILL.md:15-23`):
```bash
task generate-sdk-docs             # all four languages (also part of `task generate`)
task generate-sdk-docs-python      # sdks/python/docs/generate.sh
task generate-sdk-docs-typescript  # sdks/typescript/docs/generate.sh
task generate-sdk-docs-go          # (cd sdks/go && go run ./docs/generator)
task generate-sdk-docs-ruby        # sdks/ruby/docs/generate.sh
```

Per-language pipelines (`.claude/skills/sdk-reference-docs/SKILL.md:29-36`):
| Language | Pipeline | Notes |
|------------|----------|-------|
| Python | mkdocs (mkdocstrings, `markdown-export` plugin) → deterministic converter → mdx | Feature-client md stubs are auto-created from `Hatchet` client introspection. Doc prose lives in docstrings; the converter is verbatim-faithful. |
| TypeScript | typedoc (custom theme `docs/markdown-theme.mjs`) → `docs/generate.ts` | entryPoints derived by globbing `src/v1/client/features/*.ts` — new feature clients need zero config. |
| Go | `sdks/go/docs/generator` (stdlib `go/doc`) | Feature clients auto-discovered from `Client` methods returning `*features.X`. Also parses `pkg/worker`. |
| Ruby | `sdks/ruby/docs/generate.rb` (YARD registry + RBS sigs) | Static parse — no SDK gem install needed. New public methods on core classes auto-append. |

Ownership rules (`.claude/skills/sdk-reference-docs/SKILL.md:38-45`): generators own every `.mdx` in their section plus `feature-clients/meta.json`; section `meta.json` is merged not overwritten; hand-authored pages exist only in Python (`asyncio`, `pydantic`, `lifespans`, `dependency-injection`, `dataclasses`); `reference/meta.json` and `reference/index.mdx` are hand-maintained; generators hard-fail on unreachable pages or missing `frontend/docs/reference-map.json` entries.

Adding a new SDK language (`.claude/skills/sdk-reference-docs/SKILL.md:56-62`):
1. Build a generator under `sdks/<lang>/docs/` emitting `client.mdx`, `context.mdx`, `runnables.mdx`, `feature-clients/*.mdx` + `feature-clients/meta.json` into `frontend/docs/content/docs/reference/<lang>/`.
2. Hand-write the initial `<lang>/meta.json` (`client`, `context`, `feature-clients`, `runnables`).
3. Add a `generate-sdk-docs-<lang>` task to the root Taskfile and wire it into `generate-sdk-docs`.
4. Add the language to `.github/workflows/gen-sdk-docs.yml`.
5. Add `"<lang>"` to `frontend/docs/content/docs/reference/meta.json`.

**Covers:** `.claude/skills/build-tui-view/SKILL.md`, `.claude/skills/sdk-reference-docs/SKILL.md`
