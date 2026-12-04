> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# scripts
**In one sentence:** Standalone manual CLI runners for PDF-input inspection, docs version freezing/migration, and SDK trace demos that are not part of the shipped library.
## Key points
- `age90_file_input_runner.py` exercises PDF input handling in four modes (`inspect`, `fallback`, `payload`, `kickoff`, plus `all`) without requiring an LLM except in kickoff mode (scripts/age90_file_input_runner.py:172-230).
- `docs/freeze_current_edge.py` is a manual escape-hatch wrapper around `crewai_devtools.docs_versioning.freeze` for one-off Edge freezes, idempotent on re-run (scripts/docs/freeze_current_edge.py:242-255).
- `docs/freeze_historical_versions.py` freezes historical releases listed in `HISTORICAL_TAGS` by extracting `docs/en`, `docs/pt-BR`, `docs/ko`, `docs/ar` and enterprise-api YAMLs at each git tag into `docs/v<tag>/` (scripts/docs/freeze_historical_versions.py:362-390).
- `docs/prefix_version_paths.py` performs the one-time `docs/docs.json` migration to directory-based versioning with `v<X.Y.Z>/` and `edge/` prefixes, wildcard canonical redirects, and pruning of missing pages (scripts/docs/prefix_version_paths.py:519-548).
- `wharf_runner.py` runs a three-agent Flow (`research` -> `verify` -> `summarize`) over Firecrawl's hosted MCP server to exercise SDK tracing with concurrent runs via `asyncio.gather` (scripts/wharf_runner.py:980-1083).
- All scripts resolve the repo checkout as their root (`Path(__file__).resolve().parents[1]`) and add local `lib/*/src` paths or load `.env` instead of using installed packages (scripts/age90_file_input_runner.py:32-33, scripts/wharf_runner.py:903-908).
---
## age90_file_input_runner.py
Manual runner for `AGE-90` PDF input handling (scripts/age90_file_input_runner.py:10-17). Entry usage verbatim (scripts/age90_file_input_runner.py:12-16):

```
uv run python scripts/age90_file_input_runner.py
uv run python scripts/age90_file_input_runner.py --mode fallback
uv run python scripts/age90_file_input_runner.py --mode payload --pdf ./sample_story.pdf
uv run python scripts/age90_file_input_runner.py --mode kickoff --pdf ./sample_story.pdf
```

Functions (scripts/age90_file_input_runner.py:36-230):
- `_content_summary(block)` returns a compact non-base64 summary keeping only `type`, `file_id`, `file_url`, `filename`, `image_url`, and truncated `file_data` (scripts/age90_file_input_runner.py:36-46).
- `_sanitize_payload(value)` recursively shortens `file_data` strings to 100 chars plus length before printing payloads (scripts/age90_file_input_runner.py:49-63).
- `inspect_native_path(pdf_path, provider, api)` formats `{"document": pdf}` via `format_multimodal_content` and reports block count plus whether an `input_file` block exists (scripts/age90_file_input_runner.py:66-86).
- `inspect_fallback_tool(pdf_path)` runs `ReadFileTool()._run("document")` and reports char length, `Base64:` marker presence, and a 1200-char preview (scripts/age90_file_input_runner.py:89-103).
- `run_crew_kickoff(pdf_path, model, api, prompt, *, payload_only=False)` builds `LLM(model, temperature=0)`, a `PDF Analyst` Agent, single Task, and Crew, then calls `crew.kickoff(input_files={"document": PDFFile(...)})`; in `payload_only` mode it patches `OpenAICompletion._handle_responses` to print the sanitized payload and stop (scripts/age90_file_input_runner.py:106-169).
- `main()` dispatches on `--mode`: `inspect`/`all` calls native inspection, `fallback`/`all` calls tool inspection, `payload` calls kickoff with `payload_only=True`, `kickoff`/`all` calls real kickoff (scripts/age90_file_input_runner.py:209-230).

| Flag | Default | Meaning |
|---|---|---|
| `--mode` | `inspect` | One of `inspect`, `fallback`, `payload`, `kickoff`, `all`; only `kickoff` calls an LLM (scripts/age90_file_input_runner.py:174-179) |
| `--pdf` | `lib/crewai-files/tests/fixtures/agents.pdf` | PDF file to test (scripts/age90_file_input_runner.py:32-33,180-185) |
| `--provider` | `gpt-4o-mini` | Provider/model string for formatting inspection (scripts/age90_file_input_runner.py:186-190) |
| `--model` | `openai/gpt-4o-mini` | CrewAI model for real kickoff mode (scripts/age90_file_input_runner.py:191-195) |
| `--api` | `responses` | API variant; empty string omits it (scripts/age90_file_input_runner.py:196-200) |
| `--prompt` | `Summarize the uploaded PDF in 3 bullet points. Do not guess.` | Task prompt for kickoff mode (scripts/age90_file_input_runner.py:201-205) |

Requires `OPENAI_API_KEY` for `openai/` models unless `payload_only` (scripts/age90_file_input_runner.py:117-120), and exits if the PDF path does not exist (scripts/age90_file_input_runner.py:214-215).

## docs/freeze_current_edge.py
Standalone CLI wrapper around `crewai_devtools.docs_versioning.freeze`, called by `devtools release` during its docs PR step (scripts/docs/freeze_current_edge.py:242-247). Usage verbatim (scripts/docs/freeze_current_edge.py:251):

```
python scripts/docs/freeze_current_edge.py 1.15.0
```

Behavior (scripts/docs/freeze_current_edge.py:281-319):
- Takes positional `version` as `X.Y.Z` with no leading `v` (scripts/docs/freeze_current_edge.py:283-286).
- Resolves docs root via `git rev-parse --show-toplevel` plus `docs` (scripts/docs/freeze_current_edge.py:271-278).
- Calls `freeze(args.version, docs_root)`, mapping `InvalidVersionError` / `MissingEdgeSourcesError` to `ERROR:` on stderr with exit 1 (scripts/docs/freeze_current_edge.py:289-297).
- Idempotent: existing snapshot directory and existing `docs.json` entry are both detected; prints `Snapshot directory already exists: ...` and re-runs only the `docs.json` migration (scripts/docs/freeze_current_edge.py:253-254,300-302).
- On fresh freeze prints `Froze Edge -> <snapshot> (<files_copied> files, <openapi_refs_rewritten> openapi refs rewritten)` and a `docs/docs.json` summary of inserted/skipped language blocks and upserted canonical-URL redirects, plus a `Commit message suggestion: [docs-freeze] snapshot docs for <version_slug>` (scripts/docs/freeze_current_edge.py:303-318).

## docs/freeze_historical_versions.py
Freezes historical doc versions from git tags into Mintlify-idiomatic `docs/v<tag>/` folders whose name appears verbatim in the URL (scripts/docs/freeze_historical_versions.py:330-343). Usage verbatim (scripts/docs/freeze_historical_versions.py:347-349):

```
python scripts/docs/freeze_historical_versions.py
python scripts/docs/freeze_historical_versions.py --tag 1.14.7
python scripts/docs/freeze_historical_versions.py --force
```

Behavior (scripts/docs/freeze_historical_versions.py:393-508):
- `HISTORICAL_TAGS` lists 17 tags from `1.10.0` through `1.14.7` (scripts/docs/freeze_historical_versions.py:362-379).
- `SNAPSHOT_PATHS` lists `docs/en`, `docs/pt-BR`, `docs/ko`, `docs/ar`, plus `docs/enterprise-api.base.yaml`, `docs/enterprise-api.en.yaml`, `docs/enterprise-api.ko.yaml`, `docs/enterprise-api.pt-BR.yaml` (scripts/docs/freeze_historical_versions.py:381-390).
- `freeze_version(tag, *, force=False)` skips existing `docs/v<tag>/` unless `--force` (which `shutil.rmtree`s it), warns on missing tags or missing snapshot paths, then pipes `git archive --format=tar <tag> <paths>` into `tar -x --strip-components=1 -C <target>` so the extracted layout drops the leading `docs/` segment (scripts/docs/freeze_historical_versions.py:423-463).
- Files not present at a tag are silently skipped via `git cat-file -e <tag>:<path>` filtering, so older tags produce smaller snapshots (scripts/docs/freeze_historical_versions.py:330-336,411-420).
- `_rewrite_openapi_refs` rewrites `openapi: "/enterprise-api.<lang>.yaml` to `openapi: "/v<tag>/enterprise-api.<lang>.yaml` in every `*.mdx` so frozen pages render against their own spec copy (scripts/docs/freeze_historical_versions.py:476-485).

| Flag | Meaning |
|---|---|
| `--tag` (repeatable) | Limit to specific tag(s); default is all `HISTORICAL_TAGS` (scripts/docs/freeze_historical_versions.py:490-494) |
| `--force` | Overwrite existing snapshot directories (scripts/docs/freeze_historical_versions.py:495-500) |

## docs/prefix_version_paths.py
One-time migration rewriting `docs/docs.json` from shared `docs/<lang>/...` sources to per-version snapshots under `docs/v<X.Y.Z>/<lang>/...`, inserting an `Edge` entry pointing at `docs/edge/<lang>/...` (scripts/docs/prefix_version_paths.py:520-529). Run-once usage verbatim (scripts/docs/prefix_version_paths.py:542):

```
python scripts/docs/prefix_version_paths.py
```

> Note: this file was truncated in the chunk after `_rewrite_destination_to_version` (chunk notes `... (truncated, 3004 more characters)`); claims below cover only the visible portion up to that function.

Behavior from visible portion (scripts/docs/prefix_version_paths.py:561-851):
- Constants: `VERSION_SLUG_RE = ^v\d+\.\d+\.\d+$`, `LATEST_DEFAULT_VERSION = "v1.14.7"`, `EDGE_VERSION = "Edge"`, `EDGE_PREFIX = "edge"`, `LATEST_TAG = "Latest"`, `KNOWN_LOCALES = ("en", "pt-BR", "ko", "ar")`, `PAGE_EXTENSIONS = (".mdx", ".md")` (scripts/docs/prefix_version_paths.py:561-571).
- `_walk_pages` recursively applies a transform to bare page strings inside `pages`/`tabs`/`groups` (scripts/docs/prefix_version_paths.py:578-595).
- `_make_prefixer(locale, slug_prefix)` prefixes `<locale>/...` pages with `<slug>/` and leaves `index` or already-prefixed paths alone (scripts/docs/prefix_version_paths.py:598-616).
- `_prefix_version_entry` clones an entry with `v<X.Y.Z>/` paths and adds `tag: "Latest"` to the default entry (scripts/docs/prefix_version_paths.py:619-630).
- `_build_edge_entry` deep-copies the latest entry, renames version to `Edge`, drops `default`, and swaps the version segment for `edge/` so Edge serves at `/edge/<locale>/...` without colliding with canonical `/<locale>/...` URLs (scripts/docs/prefix_version_paths.py:633-659).
- `_migrate_language_block` detects already-migrated blocks (Edge present plus `edge/`- or `vX/`-prefixed pages), prefixes every versioned entry, prunes pages whose files do not exist, builds Edge from the prefixed latest entry, and drops emptied groups/tabs (scripts/docs/prefix_version_paths.py:662-726).
- `_update_redirects` upserts wildcard `/<locale>/:slug*` -> `/<default>/<locale>/:slug*` redirects for each locale and rewrites pre-existing redirect destinations to land directly on the default version because Mintlify does not chain redirects (scripts/docs/prefix_version_paths.py:794-842).
- Re-runs are idempotent: already-prefixed pages are left alone and the Edge entry is only inserted if absent (scripts/docs/prefix_version_paths.py:545-547).

## wharf_runner.py
Exercises SDK tracing with three standalone agents plus remote Firecrawl MCP; no local MCP process is needed and the key is sent as bearer header (scripts/wharf_runner.py:857-875). Run verbatim (scripts/wharf_runner.py:861-863):

```
python scripts/wharf_runner.py --topic 'How CrewAI Flow tracing works'
python scripts/wharf_runner.py --runs 3 --topic 'How CrewAI Flow tracing works'
python scripts/wharf_runner.py --amp-url http://localhost:3000
```

Setup (scripts/wharf_runner.py:899-921):
- Loads `ROOT/.env`, prepends `lib/crewai/src`, `lib/crewai-core/src`, `lib/cli/src`, `lib/crewai-files/src` to `sys.path`, sets `CREWAI_DISABLE_TELEMETRY=true` and `OTEL_SDK_DISABLED=false` (scripts/wharf_runner.py:903-910).
- Requires `OPENAI_API_KEY`, `FIRECRAWL_API_KEY`, optional `CREWAI_USER_PAT` and `MODEL=openai/gpt-4o-mini` (scripts/wharf_runner.py:865-870).
- `firecrawl_mcp()` returns `MCPServerHTTP(url="https://mcp.firecrawl.dev/v2/mcp", headers={"Authorization": f"Bearer {key}"})` filtered to `firecrawl_search` and `firecrawl_scrape` (scripts/wharf_runner.py:924-935).
- `FirecrawlAgent.get_mcp_tools` narrows schemas to `SearchInput(query, limit=3)` and `ScrapeInput(url, formats=["markdown"])` with `ToolFailurePolicy.RAISE` (scripts/wharf_runner.py:961-977).

Flow (scripts/wharf_runner.py:980-1045):
- `WharfDemoState` holds `topic`, `run_number`, `execution_uuid`, `trace_id` (scripts/wharf_runner.py:938-942).
- `research` (`@start`) records `execution_uuid` and `trace_id` from `get_trace_session()`, then kicks off a `Web researcher` agent with `max_iter=5` (scripts/wharf_runner.py:981-1007).
- `verify` (`@listen(research)`) kicks off a `Source verifier` agent that scrapes one source URL (scripts/wharf_runner.py:1009-1026).
- `summarize` (`@listen(verify)`) kicks off a `Research writer` agent producing at most 200 words with source links (scripts/wharf_runner.py:1028-1045).
- `run_concurrent(topic, runs)` starts independent `WharfDemoFlow(tracing=True)` instances with `asyncio.gather`; a failed run does not cancel peers, and starting inside an active execution session raises (scripts/wharf_runner.py:1056-1083).

| Flag | Default | Meaning |
|---|---|---|
| `--runs` | `1` | Number of independent concurrent runs; must be >= 1 (scripts/wharf_runner.py:1091-1096,1107-1108) |
| `--topic` | `How CrewAI Flow tracing works` | Research topic for the three-agent Flow (scripts/wharf_runner.py:1097-1101) |
| `--amp-url` | `CREWAI_PLUS_URL` / CLI settings | AMP base URL, exported as `CREWAI_PLUS_URL` (scripts/wharf_runner.py:1102-1105,1113-1114) |

Without credentials the SDK buffers spans locally and asks permission to upload after completion; declining or timing out sends nothing, and Flow completion does not confirm collector acceptance (scripts/wharf_runner.py:881-884,1132-1137).

**Covers:** scripts/age90_file_input_runner.py, scripts/docs/freeze_current_edge.py, scripts/docs/freeze_historical_versions.py, scripts/docs/prefix_version_paths.py (visible portion only; remainder truncated in chunk), scripts/wharf_runner.py
