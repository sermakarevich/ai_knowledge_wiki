> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# scripts
**In one sentence:** Developer tooling that generates the Haystack Enterprise Platform components MDX page from source scans plus schema, and enforces double-backtick RST code style in reno release notes.
## Key points
- Generates an Enterprise Platform Components MDX table by scanning `deepset-ai/haystack` and `haystack-core-integrations` for `@component` classes and cross-referencing `schema-full-component-list.json` from `haystack-runtime` (scripts/generate_platform_components_table.py:5-12).
- Discovers components with AST parsing via `has_component_decorator`, `compute_module_path`, and `scan_for_components`, with a fast `@component` / `@super_component` string pre-filter and `SyntaxError` warning path (scripts/generate_platform_components_table.py:194-242).
- Filters schema entries in `load_platform_components` by excluded namespaces, `haystack.` / `haystack_integrations.` prefix, and excluded class names `SuperComponent` and `LLM` (scripts/generate_platform_components_table.py:248-261).
- Renders grouped Markdown tables in `build_mdx` with `Core Components` plus one section per partner label, skipping `*Generator` classes except `ChatGenerator`, and counts visible components and integrations in the header (scripts/generate_platform_components_table.py:267-326).
- Maps docs titles to absolute URLs by reading only the first 1 KB of each `*.mdx` frontmatter (`title` + `slug`) under `https://docs.haystack.deepset.ai` plus `/docs` route prefix (scripts/generate_platform_components_table.py:113-114, scripts/generate_platform_components_table.py:169-188).
- Normalizes display names through `TYPE_MAP` (`infer_type(family, fqn)`) and `PARTNER_LABELS` (`partner_label_for(fqn)`), including intentional merges `docling_serve→Docling` and `voyage_embedders→Voyage AI` (scripts/generate_platform_components_table.py:27-47, scripts/generate_platform_components_table.py:51-147).
- Rewrites single-backtick Markdown code to double-backtick RST code in `releasenotes/notes/*.yaml` via `SINGLE_BACKTICK_RE` and `fix_text(text)`, leaving ` ``code`` `, `:func:`x`` roles, and `` `text <url>`_ `` links untouched (scripts/release_note_backticks.py:5-30).
- Acts as a pre-commit hook in `main()` with `--check` and `files` args: rewrites files by default and exits non-zero on change, or only reports with `--check` (scripts/release_note_backticks.py:33-60).
---
## generate_platform_components_table.py
Scans both Haystack repos for component classes, loads the platform schema allow-list, and renders the grouped MDX page (scripts/generate_platform_components_table.py:5-12):

```python
"""
Generate a Haystack Enterprise Platform Components MDX table.

Scans deepset-ai/haystack and deepset-ai/haystack-core-integrations for classes
decorated with @component, cross-references them against the platform component
schema (schema-full-component-list.json from deepset-ai/haystack-runtime), and
writes a formatted MDX page.
"""
```

Key helpers and exact signatures (scripts/generate_platform_components_table.py:133-326):

```python
def infer_type(family: str | None, fqn: str) -> str: ...
def partner_label_for(fqn: str) -> str | None: ...
def _parse_frontmatter(text: str) -> dict[str, str]: ...
def scan_docs_links(docs_src: Path) -> dict[str, str]: ...
def has_component_decorator(node: ast.ClassDef) -> bool: ...
def compute_module_path(file_path: Path, repo_root: Path) -> str | None: ...
def scan_for_components(scan_dir: Path, repo_root: Path) -> set[str]: ...
def load_platform_components(schema_path: Path) -> dict[str, dict]: ...
def build_mdx(
    platform_components: dict[str, dict], source_components: set[str], docs_link_map: dict[str, str] | None = None
) -> tuple[str, set[str]]: ...
```

Type and partner normalization (scripts/generate_platform_components_table.py:27-47, scripts/generate_platform_components_table.py:51-147):

| Map | Key → value example |
|---|---|
| `TYPE_MAP` | `"generators"→"Generator"`, `"retrievers"→"Retriever"`, `"embedders"→"Embedder"`, `"document_stores"→"Document Store"`, `"routers"→"Router"`, `"audio"→"Audio"`; fallback `"Component"` |
| `PARTNER_LABELS` | `"amazon_bedrock"→"Amazon Bedrock"`, `"google_genai"→"Google Generative AI"`, `"docling_serve"→"Docling"` (merged with `docling`), `"voyage_embedders"→"Voyage AI"` (merged with `voyage`), unknown key → `key.replace("_", " ").title()` |

Docs-link and exclusion constants (scripts/generate_platform_components_table.py:113-127):

```python
_HAYSTACK_DOCS_BASE = "https://docs.haystack.deepset.ai"
_HAYSTACK_DOCS_PREFIX = "/docs"  # Docusaurus routeBasePath
_EXCLUDED_NAMESPACES = ("deepset_cloud_custom_nodes.", "studio_internal.", "haystack_experimental.", "deepl_haystack.")
_EXCLUDED_CLASS_NAMES = {
    "SuperComponent",  # internal base class, not a user-facing component
    "LLM",  # alias not present in Haystack OS
}
_PACKAGE_ROOTS: set[str] = {"haystack_integrations", "haystack"}
_COMPONENT_DECORATORS: set[str] = {"component", "super_component"}
```

| Behavior | Detail with citation |
|---|---|
| Docs scan | `scan_docs_links` `rglob("*.mdx")`, reads first 1024 bytes for `title` + `slug`, emits `{title: absolute_url}` (scripts/generate_platform_components_table.py:169-188) |
| Source scan | `scan_for_components` counts `*.py` files, `compute_module_path` strips `__init__` and anchors at package root, skips files without `@component` text, `ast.parse` with `logger.warning` on `SyntaxError`, collects `{module_path}.{node.name}` (scripts/generate_platform_components_table.py:204-242) |
| Schema filter | Reads `definitions.Components`, drops excluded namespaces, requires `haystack.` / `haystack_integrations.` prefix, drops excluded class names, keeps `{"title": ..., "family": ...}` (scripts/generate_platform_components_table.py:248-261) |
| MDX output | Frontmatter `title: "Haystack Enterprise Components"`, `id: platform-components`, `slug: "/platform-components"`; header states `**N components** and **M integrations**`; tables use `\| Component \| Type \| Haystack Enterprise Platform \|` with `✅ Available` rows (scripts/generate_platform_components_table.py:267-326) |

Truncated content: `scripts/generate_platform_components_table.py` (497 lines) is cut in the chunk after the `Component doc page labeling` section header noting per-component doc-page directories; the remainder (~6600 characters) was not provided, so labeling/CLI-entry logic beyond `build_mdx` is not documented here.

## release_note_backticks.py
Pre-commit hook enforcing RST inline-code syntax in reno release notes (scripts/release_note_backticks.py:5-16):

```python
"""
Pre-commit hook that enforces reStructuredText inline-code syntax in reno release notes.

Release notes under ``releasenotes/notes/*.yaml`` are rendered as reStructuredText, where inline
code must use double backticks (``like_this``). A common mistake is to use Markdown-style single
backticks (`like_this`), which RST renders as italic "interpreted text" instead of code.
"""
```

Core rewrite rule (scripts/release_note_backticks.py:25-30):

```python
SINGLE_BACKTICK_RE = re.compile(r"(?<![`:])`(?!`)([^`\n]+?)`(?![`_])")

def fix_text(text: str) -> str:
    """Return ``text`` with single-backtick inline code rewritten to double backticks."""
    return SINGLE_BACKTICK_RE.sub(r"``\1``", text)
```

CLI and entry point (scripts/release_note_backticks.py:33-60):

```python
def main() -> int:
    """Entry point for the pre-commit hook."""
    parser = argparse.ArgumentParser(description="Enforce double backticks in reno release notes.")
    parser.add_argument("--check", action="store_true", help="Report problems without modifying files.")
    parser.add_argument("files", nargs="*")
```

| Flag / arg | Behavior |
|---|---|
| `--check` | Report `single backtick in: <path>` to stderr without modifying files; exit `1` if any file would change (scripts/release_note_backticks.py:33-56) |
| `files` (`nargs="*"`) | Paths to check/fix; unchanged files skipped; changed files print `fixed: <path>` and are rewritten, with hint `Review and re-stage the changes.` vs `Run without --check to fix automatically.` (scripts/release_note_backticks.py:33-56) |

```python
if __name__ == "__main__":
    raise SystemExit(main())
```

**Covers:** scripts/generate_platform_components_table.py, scripts/release_note_backticks.py
