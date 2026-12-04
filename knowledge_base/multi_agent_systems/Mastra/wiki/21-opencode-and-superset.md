[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# OpenCode and Superset Config
**In one sentence:** This component holds two tiny root dot-configs — an OpenCode agent setting pinning model and scope, and a Superset sandbox lifecycle script for setup/teardown.
## Key points
- The `.opencode` component consists of a single source file `.opencode/mastra.json` (`.opencode/mastra.json:1`).
- `.opencode/mastra.json` pins the agent model to `"google/gemini-2.5-flash"` (`.opencode/mastra.json:2`).
- `.opencode/mastra.json` sets the agent scope to `"thread"` (`.opencode/mastra.json:3`).
- The `.superset` component consists of a single source file `.superset/config.json` (`.superset/config.json:1`).
- `.superset/config.json` defines a `setup` array with three shell steps and an empty `teardown` array (`.superset/config.json:2`, `.superset/config.json:8`).
- The first `setup` step runs `"pnpm install"` to install dependencies (`.superset/config.json:3`).
- The second `setup` step copies `"$SUPERSET_ROOT_PATH/.env.local"` to `.env.local` while ignoring failure (`|| :`) (`.superset/config.json:4`).
- The third `setup` step starts a detached background build via `"nohup pnpm build > /dev/null 2>&1 &"` (`.superset/config.json:5`).
---
## .opencode
Verbatim excerpt of `.opencode/mastra.json`:

```json
{
  "model": "google/gemini-2.5-flash",
  "scope": "thread"
}
```

| Parameter | Value | Location |
|---|---|---|
| `model` | `google/gemini-2.5-flash` | `.opencode/mastra.json:2` |
| `scope` | `thread` | `.opencode/mastra.json:3` |

## .superset
Verbatim excerpt of `.superset/config.json`:

```json
{
  "setup": [
    "pnpm install",
    "cp \"$SUPERSET_ROOT_PATH/.env.local\" .env.local 2>/dev/null || :",
    "nohup pnpm build > /dev/null 2>&1 &"
  ],
  "teardown": []
}
```

| Parameter | Value | Location |
|---|---|---|
| `setup[0]` | `pnpm install` | `.superset/config.json:3` |
| `setup[1]` | `cp "$SUPERSET_ROOT_PATH/.env.local" .env.local 2>/dev/null \|\| :` | `.superset/config.json:4` |
| `setup[2]` | `nohup pnpm build > /dev/null 2>&1 &` | `.superset/config.json:5` |
| `teardown` | `[]` (empty, no teardown steps) | `.superset/config.json:8` |

**Covers:** `.opencode/mastra.json`, `.superset/config.json`
