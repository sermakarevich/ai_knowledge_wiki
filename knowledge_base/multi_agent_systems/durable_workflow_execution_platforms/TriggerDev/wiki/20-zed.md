[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .zed
**In one sentence:** The `.zed` component configures one Zed editor task that builds the monorepo packages via pnpm.
## Key points
- Defines a single Zed task entry in a one-element JSON array (`.zed/tasks.json:10`).
- Labels the task `"Build packages"` (`.zed/tasks.json:11`).
- Runs the command `pnpm run build --filter "@trigger.dev/*" --filter trigger.dev` (`.zed/tasks.json:12`).
- Sets one env override `"foo": "bar"` appended to the terminal environment (`.zed/tasks.json:15`).
- Reuses the existing terminal tab and serializes runs with `"use_new_terminal": false` (`.zed/tasks.json:19`) and `"allow_concurrent_runs": false` (`.zed/tasks.json:21`).
- Shows the task pane on start (`"reveal": "always"`) and never auto-hides it on finish (`"hide": "never"`) (`.zed/tasks.json:26`, `.zed/tasks.json:31`).
- Uses the system shell with task and command echo enabled via `"shell": "system"`, `"show_summary": true`, and `"show_output": true` (`.zed/tasks.json:47`, `.zed/tasks.json:49`, `.zed/tasks.json:50`).
---
## .zed/tasks.json — "Build packages" task
The file contains one task object with `label` and `command` (`.zed/tasks.json:11`, `.zed/tasks.json:12`):

```json
"label": "Build packages",
"command": "pnpm run build --filter \"@trigger.dev/*\" --filter trigger.dev",
```

Environment and terminal reuse are set verbatim (`.zed/tasks.json:15`, `.zed/tasks.json:19`, `.zed/tasks.json:21`):

```json
"env": { "foo": "bar" },
"use_new_terminal": false,
"allow_concurrent_runs": false,
```

Pane visibility behavior (`.zed/tasks.json:26`, `.zed/tasks.json:31`):

```json
"reveal": "always",
"hide": "never",
```

Shell and output echo (`.zed/tasks.json:47`, `.zed/tasks.json:49`, `.zed/tasks.json:50`):

```json
"shell": "system",
"show_summary": true,
"show_output": true
```

| Parameter | Value in file | Meaning stated in file comments |
|---|---|---|
| `label` | `"Build packages"` (`.zed/tasks.json:11`) | Task name shown by Zed |
| `command` | `pnpm run build --filter "@trigger.dev/*" --filter trigger.dev` (`.zed/tasks.json:12`) | Shell command spawned for the task |
| `env` | `{ "foo": "bar" }` (`.zed/tasks.json:15`) | Env overrides appended to the terminal environment (`.zed/tasks.json:14`) |
| `use_new_terminal` | `false` (`.zed/tasks.json:19`) | Reuse the existing terminal tab instead of a new one (`.zed/tasks.json:18`) |
| `allow_concurrent_runs` | `false` (`.zed/tasks.json:21`) | Wait for existing runs rather than allowing multiple instances (`.zed/tasks.json:20`) |
| `reveal` | `"always"` (`.zed/tasks.json:26`) | Always show the task pane and focus its tab on start (`.zed/tasks.json:22`) |
| `hide` | `"never"` (`.zed/tasks.json:31`) | Do nothing with the terminal tab when the command finishes (`.zed/tasks.json:29`) |
| `shell` | `"system"` (`.zed/tasks.json:47`) | Use the system default terminal configuration (`.zed/tasks.json:34`) |
| `show_summary` | `true` (`.zed/tasks.json:49`) | Show the task line in the spawned task output (`.zed/tasks.json:48`) |
| `show_output` | `true` (`.zed/tasks.json:50`) | Show the command line in the spawned task output (`.zed/tasks.json:49`) |

**Covers:** `.zed/tasks.json`
