[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` component is a static redirect shim that maps legacy LangGraph URLs to `docs.langchain.com` and publishes an `llms.txt` index.
## Key points
- `docs/` contains 4 source files and publishes no library code, only a redirect site plus an LLM index (`03-docs.md:5`) — `docs/.gitignore:1` ignores the generated `_site/` output directory (`03-docs.md:8-9`).
- `docs/generate_redirects.py:163-176` implements `generate_redirects()`, which loads `redirects.json`, wipes and recreates `_site/`, then writes one HTML file per redirect entry (`03-docs.md:163-175`).
- Redirect pages use zero-delay meta refresh plus canonical link, `noindex`, and hash-preserving JavaScript defined in `HTML_TEMPLATE` (`docs/generate_redirects.py:49-63`), with separate `ROOT_HTML_TEMPLATE` (`docs/generate_redirects.py:65-81`) and `CATCHALL_404_TEMPLATE` (`docs/generate_redirects.py:83-102`) for the root index and 404 fallback.
- Any path not in the redirect map falls back to `DEFAULT_REDIRECT = "https://docs.langchain.com/oss/python/langgraph/overview"` (`docs/generate_redirects.py:38`), used for both the root `index.html` (`docs/generate_redirects.py:203-207`) and `404.html` catchall (`docs/generate_redirects.py:209-212`).
- `llms.txt` cannot use HTML redirects, so the script publishes the live docs-site index fetched from `CANONICAL_LLMS_URL` and only falls back to the committed `docs/llms.txt` copy (`docs/generate_redirects.py:214-226`); `fetch_canonical_llms_txt()` validates host, size, encoding, and heading before accepting it (`docs/generate_redirects.py:111-160`).
- `docs/llms.txt:1-3` is the committed fallback Markdown index titled `# Docs by LangChain: LangGraph (Python)` listing ~40 doc links under `## LangGraph (Python)` (`03-docs.md:235-287`).
- `docs/redirects.json:1` is a flat old-path to new-URL map (e.g. `"/how-tos/stream-values"` to `"https://docs.langchain.com/oss/python/langgraph/streaming"`) covering streaming, graph-api, memory, cloud/LangSmith, and tutorial relocations (`03-docs.md:291-414`); the chunk truncates this file at `/concepts/sdk` (`03-docs.md:415-416`), so entries after that point were cut and are not described here.
---
## docs/.gitignore — generated output exclusion
Excludes the generated site directory (`docs/.gitignore:1`):
```
_site/
```
**Covers:** `docs/.gitignore`
## docs/generate_redirects.py — redirect-site generator
Entry point and usage (`docs/generate_redirects.py:15-27`):
```
"""
Generate HTML redirect files from redirects.json.

Usage:
    python generate_redirects.py

This script reads redirects.json and generates individual HTML files
for each redirect path. Each HTML file uses meta refresh (0 delay)
which is SEO-friendly and treated similarly to 301 redirects by Google.

To add new redirects, simply edit redirects.json and re-run this script.
"""
```

Configuration constants (`docs/generate_redirects.py:37-47`):

| Name | Value | Purpose |
|---|---|---|
| `DEFAULT_REDIRECT` | `"https://docs.langchain.com/oss/python/langgraph/overview"` | Fallback URL for root index and 404 catchall |
| `CANONICAL_LLMS_URL` | `"https://docs.langchain.com/oss/python/langgraph/llms.txt"` | Live `llms.txt` fetched on every deploy |
| `ALLOWED_LLMS_HOST` | `"docs.langchain.com"` | Only host accepted for fetch and post-redirect URL |
| `LLMS_FETCH_TIMEOUT` | `30` | `urlopen` timeout in seconds |
| `LLMS_MAX_BYTES` | `1_000_000` | Maximum accepted `llms.txt` body size |

HTML templates (`docs/generate_redirects.py:49-102`):
```
HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Redirecting...</title>
    <link rel="canonical" href="{url}">
    <meta name="robots" content="noindex">
    <script>var anchor=window.location.hash.substr(1);location.href="{url}"+(anchor?"#"+anchor:"")</script>
    <meta http-equiv="refresh" content="0; url={url}">
</head>
<body>
Redirecting...
</body>
</html>
"""
```
The root template (`docs/generate_redirects.py:65-81`) adds `<h1>Documentation has moved</h1>` and a `docs.langchain.com` link; the catchall template (`docs/generate_redirects.py:83-102`) instead uses `window.location.replace("{default_url}")` with `{default_url}` placeholder.

URL allowlist (`docs/generate_redirects.py:105-108`):
```
def is_allowed_llms_url(url):
    """Return True if url is HTTPS on the one host we accept content from."""
    parsed = urllib.parse.urlsplit(url)
    return parsed.scheme == "https" and parsed.hostname == ALLOWED_LLMS_HOST
```

Fetch with degraded-to-stale semantics (`docs/generate_redirects.py:111-160`): returns `None` on disallowed host (`docs/generate_redirects.py:118-120`), re-checks `response.url` after redirects (`docs/generate_redirects.py:126-129`), catches `urllib.error.URLError`, `http.client.HTTPException`, `TimeoutError`, `OSError` (`docs/generate_redirects.py:134-139`), rejects bodies over `LLMS_MAX_BYTES` (`docs/generate_redirects.py:143-145`), rejects non-UTF-8 (`docs/generate_redirects.py:147-151`), and rejects text not starting with `"# "` or lacking `"https://docs.langchain.com/"` (`docs/generate_redirects.py:156-158`).

Generation logic (`docs/generate_redirects.py:163-228`):
```
script_dir = Path(__file__).parent
output_dir = script_dir / "_site"
```
- Loads `redirects.json` via `json.load` (`docs/generate_redirects.py:168-169`), removes existing `_site/` with `shutil.rmtree` and recreates it (`docs/generate_redirects.py:172-175`).
- Per-entry path rule (`docs/generate_redirects.py:178-194`): strips leading `/`, treats empty path as `index.html`, paths with a suffix of length `<= 5` as direct files, and all others as `<path>/index.html` for directory-style URLs.
- Writes each entry with `HTML_TEMPLATE.format(url=new_url)` (`docs/generate_redirects.py:200`), creates root `index.html` from `ROOT_HTML_TEMPLATE` only if absent (`docs/generate_redirects.py:204-207`), always writes `404.html` from `CATCHALL_404_TEMPLATE` (`docs/generate_redirects.py:210-212`).
- `llms.txt` step (`docs/generate_redirects.py:216-226`): writes fetched text when not `None`, else copies committed `llms.txt` as a possibly-stale fallback, else skips with `No llms.txt fetched and no committed fallback; skipping`.

**Covers:** `docs/generate_redirects.py`
## docs/llms.txt — committed fallback index
Header (`docs/llms.txt:1-3`):
```
# Docs by LangChain: LangGraph (Python)

> Markdown index of the LangGraph (Python) documentation.
```
Body is a bullet list under `## LangGraph (Python)` (`docs/llms.txt:5-50`) with entries such as (`03-docs.md:244-286`):
- `[Memory](https://docs.langchain.com/oss/python/langgraph/add-memory.md)`
- `[Graph API overview](https://docs.langchain.com/oss/python/langgraph/graph-api.md)`
- `[GRAPH_RECURSION_LIMIT](https://docs.langchain.com/oss/python/langgraph/errors/GRAPH_RECURSION_LIMIT.md)`
- `[LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview.md)`
- `[Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents.md)`

**Covers:** `docs/llms.txt`
## docs/redirects.json — legacy-path map
A single JSON object mapping old paths to new absolute URLs (`docs/redirects.json:1-297+`), e.g. (`03-docs.md:292-300`):
```
"/how-tos/stream-values": "https://docs.langchain.com/oss/python/langgraph/streaming",
"/how-tos/state-reducers": "https://docs.langchain.com/oss/python/langgraph/graph-api#define-and-update-state",
"/how-tos/memory": "https://docs.langchain.com/oss/python/langgraph/add-memory",
"/cloud/how-tos/copy_threads": "https://docs.langchain.com/langsmith/use-threads",
"/prebuilt": "https://docs.langchain.com/oss/python/langchain/agents",
```

| Old-path prefix | Target cluster | Example (`03-docs.md` lines) |
|---|---|---|
| `/how-tos/stream-*` | `.../langgraph/streaming` | `03-docs.md:293-299` |
| `/how-tos/sequence`, `/how-tos/branching`, `/how-tos/command`, `/how-tos/async` | `.../langgraph/graph-api#...` anchors | `03-docs.md:301-314` |
| `/how-tos/memory*`, `/agents/memory` | `.../langgraph/add-memory` | `03-docs.md:315-318` |
| `/how-tos/persistence_*`, `/how-tos/subgraph-persistence` | `.../langgraph/add-memory#...` | `03-docs.md:321-324` |
| `/cloud/*`, `/concepts/langgraph_*` | `.../langsmith/...` | `03-docs.md:326-328`, `03-docs.md:400-406` |

Truncation note: the chunk cuts `docs/redirects.json` mid-entry at `"/concepts/sdk": "https://d` (`03-docs.md:415-416`) with `... (truncated, 16152 more characters)`; contents beyond that point are not claimed here.

**Covers:** `docs/redirects.json`

**Covers:** `docs/.gitignore`, `docs/generate_redirects.py`, `docs/llms.txt`, `docs/redirects.json`
