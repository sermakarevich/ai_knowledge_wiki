[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` component holds two standalone maintenance utilities — one that migrates declarative test YAML files in place to the new A2A task/message format, and one that re-downloads the local `a2a.json` schema to match the installed `a2a-sdk`.
## Key points
- `scripts/migrate_declarative_tests.py` migrates declarative test YAML files in place to the new A2A spec format while preserving comments and formatting (scripts/migrate_declarative_tests.py:1).
- `is_migrated(data)` treats a file as done when `expected_gateway_output` is missing or empty, or when any event already has `kind == "task"` (scripts/migrate_declarative_tests.py:14).
- `transform_data(data)` wraps each legacy event as `{"type": ..., "kind": "task", "id": "*"}` with a derived `contextId` and a `status`/`message` object, converting string `text_contains` to a list and carrying over extra assertion keys (scripts/migrate_declarative_tests.py:29).
- The migration CLI scans a root directory recursively (`root_path.glob("**/*.yaml")`), supports `--dry-run` and `-v/--verbose`, configures `ruamel.yaml` with `preserve_quotes = True`, `indent(mapping=2, sequence=4, offset=2)` and `width = 4096`, and prints a migration summary (scripts/migrate_declarative_tests.py:119).
- `scripts/sync_a2a_schema.py` synchronizes the local `a2a.json` schema with the version matching the installed `a2a-sdk`, fetching it from the official A2A GitHub repo via a version-specific tag (scripts/sync_a2a_schema.py:1).
- The sync target is fixed at `PROJECT_ROOT / "src" / "solace_agent_mesh" / "common" / "a2a_spec" / "a2a.json"`, with the SDK version from `importlib.metadata.version("a2a-sdk")`, the tag from `construct_git_tag()` as `f"v{version}"`, and the base URL parsed from the `# filename:` header of the installed `a2a/types.py` (scripts/sync_a2a_schema.py:17).
- `download_schema_with_fallback()` walks patch versions downward (`major.minor.patch` down to `major.minor.0`), rewrites the URL with the tag, treats HTTP 404 as try-next-patch, and fails fast on other status codes, `httpx.RequestError`, or `IOError` (scripts/sync_a2a_schema.py:129).
---
## migrate_declarative_tests.py — declarative-test A2A migration
Detects old-format files via `is_migrated` and rewrites `expected_gateway_output` in place via `transform_data`, driven by a directory-scanning `main()` (scripts/migrate_declarative_tests.py:14).

Verbatim detection logic:

```python
def is_migrated(data: dict) -> bool:
    """Checks if the YAML data appears to be in the new format."""
    if "expected_gateway_output" not in data:
        return True  # No section to migrate, so it's "done"

    events = data.get("expected_gateway_output")
    if not events:  # Handles empty list case: expected_gateway_output: []
        return True  # Nothing to migrate, so consider it done.

    for event in events:
        if isinstance(event, dict) and event.get("kind") == "task":
            return True
    return False
```

Verbatim transform skeleton (new root structure plus `contextId` derivation):

```python
            # 1. Create the new root structure
            new_event = {
                "type": event.get("type"),
                "kind": "task",
                "id": "*",
            }

            # 2. Derive contextId
            context_id = (
                data.get("gateway_input", {})
                .get("external_context", {})
                .get("a2a_session_id")
            )
            if not context_id:
                # Fallback for older tests that might not have this structure
                test_case_id = data.get("test_case_id", "unknown_test")
                context_id = f"session_{test_case_id}"  # Best guess
```

`task_state` inference and `status.message` construction (verbatim):

```python
            # 3. Build the status object, inferring task_state if missing.
            task_state = event.get("task_state")
            if task_state is None:
                if event.get("type") == "final_response":
                    task_state = "completed"
                else:
                    task_state = "unknown"
```

```python
            # 4. Build the status.message object
            message = {
                "kind": "message",
                "messageId": "*",
                "role": "agent",
            }
```

```python
            # 5. Relocate content_parts
            content_parts = event.get("content_parts", [])
            if content_parts:
                # Handle text_contains string-to-list conversion
                for part in content_parts:
                    if "text_contains" in part and isinstance(
                        part["text_contains"], str
                    ):
                        part["text_contains"] = [part["text_contains"]]
                message["parts"] = content_parts
```

Extra keys are carried over except `type`, `task_state`, `content_parts` (scripts/migrate_declarative_tests.py:103):

```python
            # 6. Handle other assertions
            for key, value in event.items():
                if key not in ["type", "task_state", "content_parts"]:
                    new_event[key] = value
```

CLI flags (`main()` with `argparse`):

| Flag | Definition |
|---|---|
| `path` (positional) | `type=str`, help: `The root directory to scan for YAML files (e.g., 'tests/integration/scenarios_declarative/test_data').` (scripts/migrate_declarative_tests.py:125) |
| `--dry-run` | `action="store_true"`, help: `Perform a dry run without modifying any files. Reports which files would be changed.` (scripts/migrate_declarative_tests.py:130) |
| `-v` / `--verbose` | `action="store_true"`, help: `Enable verbose output.` (scripts/migrate_declarative_tests.py:135) |

Run behavior: rejects a non-directory `path` with `Error: Path ... is not a valid directory.` and `sys.exit(1)`; loads each `**/*.yaml` with `ruamel.yaml` (`preserve_quotes`, `width = 4096` to avoid breaking long JSON strings); skips migrated files, transforms the rest unless `--dry-run`; prints `Total YAML files found`, `Files already migrated (skipped)`, `Files to be migrated`, plus `** DRY RUN COMPLETE. No files were modified. **` or `** MIGRATION COMPLETE. N files were modified. **` (scripts/migrate_declarative_tests.py:119).

## sync_a2a_schema.py — A2A schema synchronization
Resolves the schema version from the installed SDK, builds a version-tagged GitHub URL, and downloads it to the local spec directory (scripts/sync_a2a_schema.py:1).

Fixed paths (verbatim):

```python
PROJECT_ROOT = Path(__file__).parent.parent
SCHEMA_DIR = PROJECT_ROOT / "src" / "solace_agent_mesh" / "common" / "a2a_spec"
SCHEMA_PATH = SCHEMA_DIR / "a2a.json"
```

Version/tag helpers (verbatim signatures):

```python
def get_sdk_version() -> str:
def construct_git_tag(version: str) -> str:
def find_sdk_types_file() -> Path:
def parse_url_from_header(types_file_path: Path) -> str:
def modify_url_with_tag(url: str, tag: str) -> str:
def parse_protocol_version_from_file(types_file_path: Path) -> Optional[str]:
def download_schema_with_fallback(base_url: str, version: str, save_path: Path):
def main():
```

Key behaviors, each cited:

- `get_sdk_version()` calls `importlib.metadata.version("a2a-sdk")` and exits 1 with `Error: 'a2a-sdk' package not found.` when absent (scripts/sync_a2a_schema.py:22).
- `construct_git_tag()` returns `f"v{version}"`, e.g. `'0.5.1' -> 'v0.5.1'` (scripts/sync_a2a_schema.py:34).
- `find_sdk_types_file()` uses `importlib.util.find_spec("a2a.types")` and exits 1 if `spec`/`spec.origin` is missing or on error (scripts/sync_a2a_schema.py:39).
- `parse_url_from_header()` reads the first 5 lines of `types.py` for `# filename: https?://...` via `re.search(r"#\s*filename:\s*(https?://\S+)", line)` and exits 1 if not found (scripts/sync_a2a_schema.py:54).
- `modify_url_with_tag()` substitutes a 40-hex commit hash or `refs/heads/<branch>` segment with the tag via `re.subn(r"/(?:[a-f0-9]{40}|refs/heads/\w+)/", f"/{tag}/", url)`, falling back to replacing `/main/` and exiting 1 if both fail (scripts/sync_a2a_schema.py:78).
- `parse_protocol_version_from_file()` matches `class AgentCard\(.*?protocol_version:.*?=\s*'([^']+)'` with `re.DOTALL`, returning the version or `None` with a warning (scripts/sync_a2a_schema.py:99).
- `download_schema_with_fallback()` requires at least `X.Y.Z`, loops `patch` down to `0`, `GET`s each versioned URL with `httpx.Client()` and `follow_redirects=True`, saves a 200 response to `save_path` (creating parents), continues on 404, and `sys.exit(1)` on unexpected status, `httpx.RequestError`, `IOError`, or exhausting all patches (scripts/sync_a2a_schema.py:129).
- `main()` prints `--- Starting A2A Schema Synchronization ---`, prefers the `AgentCard` `protocol_version` and falls back to the SDK package version with `Warning: Falling back to a2a-sdk package version.`, then parses the base URL and downloads (scripts/sync_a2a_schema.py:200).

No truncated files were noted in the chunk; both source files (215 and 221 lines) are fully present.

**Covers:** `scripts/migrate_declarative_tests.py`, `scripts/sync_a2a_schema.py`
