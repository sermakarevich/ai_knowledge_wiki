> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# skills
**In one sentence:** Agent skills for the `difyctl` CLI packaged in the standard Agent Skills layout (one folder per skill with `SKILL.md`) that teach an agent how to discover and run Dify server operations via `difyctl`.
## Key points
- Provides Agent Skills for the `difyctl` CLI using one folder per skill, each with a `SKILL.md`, with no index to maintain (skills/README.md:11-12).
- Installs via `difyctl install skills <dir>`, downloading from GitHub at install time from the commit `difyctl` was built from, with `--from` overriding to any GitHub folder or local folder, and the same files installable via `npx skills add langgenius/dify --skill difyctl -g` (skills/README.md:14-17).
- Defines the base skill `difyctl` plus scenario skills named `difyctl-<scenario>`, where `SKILL.md` frontmatter has `name` equal to the folder name and `description` stating when to use the skill (skills/README.md:21-25).
- Treats `difyctl` as a thin client over a server-published operation catalog where business commands are discovered at run time, not built in, with dotted operation ids (e.g. `run.console_app.chat`) typed as words (skills/difyctl/SKILL.md:47-53).
- Requires `--json` (or `DIFY_OUTPUT=json`) for machine-readable output, since help and errors are text on a terminal and JSON in a pipe while results and streams are always JSON (skills/difyctl/SKILL.md:49).
- Runs operations as `difyctl run <words>` with per-field flags, `--input` for whole bodies, plus `difyctl`-only flags `--stream`, `--only`, `--output`, `--verbose`, and a folded streaming-result envelope with `hints` for next steps (skills/difyctl/SKILL.md:68-80).
- Uses a single active login (`difyctl login --server https://...`, `difyctl use workspace <id>`) with `DIFY_SERVER`/`DIFY_TOKEN` script bypass, and documents background device-flow handling plus `--no-browser`, `--no-keyring`, `--insecure`, `--no-wait`, `--resume` variants (skills/difyctl/SKILL.md:88-90).
---
## Layout and contribution rules
> `skills/README.md` (27 lines) is the layout/install/adding guide; `skills/difyctl/SKILL.md` (60 lines) is the base skill consumed by agents.

Verbatim layout statement:

> `They use the standard Agent Skills layout: one folder per skill, each with a SKILL.md. There is no index to maintain.` (skills/README.md:11-12)

Verbatim install statement:

> ``difyctl install skills <dir>` downloads them from GitHub at install time, from the commit that difyctl was built from. `--from` points at any GitHub folder with the same layout, or at a local folder. The same files install through the Vercel installer: `npx skills add langgenius/dify --skill difyctl -g`.` (skills/README.md:14-17)

Adding a skill (skills/README.md:21-31):

- One folder per skill: `difyctl` is the base skill, scenario skills are `difyctl-<scenario>` (skills/README.md:21-22).
- `SKILL.md` frontmatter has `name` (equal to the folder name: lowercase letters, digits, dashes) and `description`; the description says when to use the skill and the base skill quotes it (skills/README.md:23-25).
- Any files may sit beside `SKILL.md`: `references/`, `scripts/`, `assets/`; commit scripts as executable (`chmod +x`) since the installer keeps the bit (skills/README.md:26-27).
- A scenario skill opens with: Read `../difyctl/SKILL.md` first (skills/README.md:28).
- Every `difyctl <command>` named in backticks must exist in the command tree; every dotted op id must exist in `cli/test/fixtures/catalog.json` (skills/README.md:29-30).
- List every scenario skill in the base skill's "Other skills" section (skills/README.md:31).

Currency note (verbatim):

> `A change here reaches users with the next difyctl build. Anyone can get it sooner with `--from https://github.com/langgenius/dify/tree/main/skills`.` (skills/README.md:33-34)

## Base skill identity
Frontmatter (verbatim, skills/difyctl/SKILL.md:41-43):

```yaml
---
name: difyctl
description: 'Base skill for the difyctl CLI: find any command or Dify operation through help and run it as a command. Use when the task involves difyctl or a Dify server from the command line.'
---
```

Core model (verbatim, skills/difyctl/SKILL.md:47):

> `difyctl talks to a Dify server. Business commands are not built in: the server publishes a catalog of operations, and each one is a command you discover at run time.`

Output rule (verbatim, skills/difyctl/SKILL.md:49):

> `Always pass `--json`. Help and errors are text on a terminal and JSON in a pipe; `--json` (or `DIFY_OUTPUT=json`) forces JSON. Results and streams are always JSON.`

## Finding what the CLI can do
Operation id form (skills/difyctl/SKILL.md:53):

> `An operation id is dotted, `run.console_app.chat`, and is typed as words: `difyctl run console_app chat`. Ids come from the server and can change, so look them up instead of assuming them.`

Four views under `help` (skills/difyctl/SKILL.md:55-60):

| # | Command | Purpose |
|---|---|---|
| 1 | `difyctl help --json` | The map; start here (skills/difyctl/SKILL.md:57) |
| 2 | `difyctl help <namespace> --json` | Everything under one namespace, e.g. `difyctl help get`; bare `difyctl get --json` prints the same (skills/difyctl/SKILL.md:58) |
| 3 | `difyctl help <words> --json` | Plain-word search, e.g. `difyctl help upload file`; top 20 entries plus `total`; widen words when nothing fits (skills/difyctl/SKILL.md:59) |
| 4 | `difyctl help <id> --json` | One descriptor, dotted or spaced id; for an operation shows `input` (JSON Schema), `bind`, `kind`, `examples`, `pins` (currently `workspace_id`); `<command> --help` prints the same (skills/difyctl/SKILL.md:60) |

Modifiers and offline behavior (skills/difyctl/SKILL.md:62-64):

- `--all` adds operations the server marks internal (skills/difyctl/SKILL.md:62).
- `--full` on bare `help` prints every descriptor; rarely needed (skills/difyctl/SKILL.md:62).
- Not logged in, or server unreachable, gives local commands plus one line on stderr (skills/difyctl/SKILL.md:64).

## Running an operation
General invocation (skills/difyctl/SKILL.md:68):

```sh
difyctl run console_app workflow --app-id <id> --inputs '{"a":1}'
```

Field-to-flag mapping (verbatim, skills/difyctl/SKILL.md:68):

> `Each top-level field of `input` is a flag, dashes for underscores. Scalars take a value; objects, maps and lists of objects take a JSON literal or `@file.json`; lists of scalars repeat the flag. Fields named `input`, `stream`, `only`, `output`, `verbose`, `json` or `help` have no flag; pass them through `--input`.`

Whole-body input (verbatim, skills/difyctl/SKILL.md:70):

> ``--input '{"a":1}'`, `--input @file.json` or `--input @-` (stdin) sends the whole body; field flags merge over it. A dotted id is a command with the dots as spaces: `run.console_app.workflow` is `difyctl run console_app workflow`.`

App-mode ops and file handling (verbatim, skills/difyctl/SKILL.md:72):

> `Run an app with the op for its mode: `run console_app workflow`, `run console_app chat`, `run console_app advanced_chat`, `run console_app completion`. First `difyctl describe console_app --app-id <id> --json` and read `input_schema`; that is the shape of `inputs`. Local files go under `files`, keyed by the app's file variable name (`{"files":{"doc":"./r.pdf"}}` or a list of paths); files for the run itself under `attachments`; URLs straight into `inputs`.`

## difyctl-only flags, results, errors
`difyctl`-only flags (skills/difyctl/SKILL.md:76):

| Flag | Behavior |
|---|---|
| `--stream` | Prints each event of a streaming op as one JSON line instead of folding them (skills/difyctl/SKILL.md:76) |
| `--only <event>` | Filters streamed events; repeatable (skills/difyctl/SKILL.md:76) |
| `--output <path>` | Saves a file-kind response; default is current directory under server filename, or `<op-id>.<ext>` (skills/difyctl/SKILL.md:76) |
| `--verbose` | Adds raw server response to errors (skills/difyctl/SKILL.md:76) |

> `A flag the operation's kind does not support exits 2.` (skills/difyctl/SKILL.md:76)

Reading results (verbatim, skills/difyctl/SKILL.md:80):

> `Streaming ops fold to `{status, text, outputs?, total_tokens?, message_id?, conversation_id?, error?, hints}`. `text.answer` is the reply; `text.by_source` appears only while `status` is `incomplete`. `status` is `ended`, `failed` (exit 1), `suspended` (a form is waiting; follow `hints`) or `incomplete` (the stream broke early). Any response may carry `hints: [{summary, op, input, form?}]`, the server's next steps: next page, confirm step, reply op, form submit. Fill any `null` in `input` and pass it back with `difyctl <op, dots as spaces> --input '<input>'`.`

Errors and exit codes (verbatim envelope plus table, skills/difyctl/SKILL.md:84):

> `Errors are one envelope on stderr: `{"error":{"code","message","hint"?,"details"?,"schema"?}}`.`

| Exit | Meaning |
|---|---|
| 2 | Bad input (schema included) (skills/difyctl/SKILL.md:84) |
| 4 | Not logged in or forbidden (skills/difyctl/SKILL.md:84) |
| 6 | Catalog unavailable or unknown op; run `difyctl refresh cache` or upgrade difyctl (skills/difyctl/SKILL.md:84) |
| 7 | Rate limited (skills/difyctl/SKILL.md:84) |

Also: streaming `failed` status exits 1 (skills/difyctl/SKILL.md:80).

## Login and environment
Login/workspace commands (skills/difyctl/SKILL.md:88):

```sh
difyctl login --server https://...
difyctl use workspace <id>
difyctl get workspace
```

> ``difyctl login --server https://...` (device flow; `--no-browser` prints the URL and code; `--no-keyring` keeps the token in a file; `--insecure` skips TLS verification). One login at a time. `difyctl use workspace <id>` pins a workspace; `difyctl get workspace` shows them.` (skills/difyctl/SKILL.md:88)

Environment overrides (skills/difyctl/SKILL.md:88):

| Variable | Effect |
|---|---|
| `DIFY_SERVER` / `DIFY_TOKEN` | Skip login in scripts (skills/difyctl/SKILL.md:88) |
| `DIFY_WORKSPACE_ID` | Overrides the pinned workspace (skills/difyctl/SKILL.md:88) |
| `DIFY_CONFIG_DIR` / `DIFY_CACHE_DIR` | Move the config/cache files (skills/difyctl/SKILL.md:88) |
| `DIFY_OUTPUT=json` | Forces JSON output, equivalent to `--json` (skills/difyctl/SKILL.md:49) |

Blocking device flow (verbatim, skills/difyctl/SKILL.md:90):

> ``login` blocks until the browser approval arrives. Run `difyctl login --server <url> --no-browser` as a background job, relay the `open <url>` and `code <code>` lines from its stderr to the user, and do not cancel the job. Its exit code reports the result. In a sandbox, add `--no-keyring` and set `DIFY_CONFIG_DIR` to persistent storage on every call, so the login survives the next session. If background jobs do not survive between calls, run `login --no-wait` instead, relay the `verification_uri` and `user_code` it prints, and after the user approves run `login --resume` until it stops printing `status: pending`.`

Safety and discovery footer:

- Operations that remove or revoke have no confirmation prompt; confirm with the person first (skills/difyctl/SKILL.md:94).
- Scenario skills add guidance for one kind of task; `difyctl get skills` shows them; `difyctl install skills <skills root> --skill <name>` installs one, where `<skills root>` is the folder above the skill file's folder; re-running `difyctl install skills <skills root>` after upgrading refreshes every skill (skills/difyctl/SKILL.md:98).

**Covers:** `skills/README.md`, `skills/difyctl/SKILL.md`
