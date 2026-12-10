[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# releasenotes
**In one sentence:** The `releasenotes/` tree is Haystack's reno-based changelog source, where `config.yaml` defines the release-note schema and one YAML file per PR under `notes/` records user-facing changes.
## Key points
- `releasenotes/config.yaml` configures reno with `default_branch: main` and `collapse_pre_releases: true` (releasenotes/config.yaml:9-10).
- The file sets `prelude_section_name: highlights` and a `template:` with eight active sections: `highlights`, `upgrade`, `features`, `enhancements`, `issues`, `deprecations`, `security`, `fixes` (releasenotes/config.yaml:12-45).
- The rendered `sections:` list maps slugs to titles (`upgrade` → "Upgrade Notes", `features` → "New Features", etc.) and retains legacy `prelude`/`preview` entries only to avoid reno lint errors (releasenotes/config.yaml:47-58).
- Contribution rules in `releasenotes/notes/AGENTS.md` require one concise user-facing note per PR, only under sections from `config.yaml`, with `upgrade` notes for breaking/user-visible changes including affected users, old/new behavior, and migration steps (releasenotes/notes/AGENTS.md:68-69).
- `releasenotes/notes/CLAUDE.md` contains only `@AGENTS.md`, delegating to the same guidelines (releasenotes/notes/CLAUDE.md:133).
- Each change note is a small YAML file named `<slug>-<16-hex-hash>.yaml` (e.g. `Merge-AsyncPipeline-into-Pipeline-73c83002fd647297.yaml`), carrying one or more section keys (releasenotes/notes/Merge-AsyncPipeline-into-Pipeline-73c83002fd647297.yaml:153).
- `upgrade` notes document breaking migrations such as removing `AsyncPipeline` in favor of `Pipeline.run_async` and requiring `unsafe=True` to load serialized Jinja `custom_filters` (releasenotes/notes/Merge-AsyncPipeline-into-Pipeline-73c83002fd647297.yaml:155, releasenotes/notes/Require-unsafe-mode-for-serialized-Jinja-custom-filters-d8d1cb6cd3a36f95.yaml:191).
- `security` notes record hardening fixes such as the `QUOTE_SPANS_RE` ReDoS fix and dotted-callable-path deserialization checks (releasenotes/notes/SentenceSplitter-ReDoS-fix-ca91b020cab50bf6.yaml:218, releasenotes/notes/Validate-intermediate-callable-modules-during-deserialization-b8a680e8d292ad4d.yaml:230).
---
## config.yaml — reno configuration
Schema and rendering for all release notes (releasenotes/config.yaml:9-12):
```yaml
default_branch: main
collapse_pre_releases: true
pre_release_tag_re: (?P<pre_release>-(?:[ab]|rc)+\d*)$
prelude_section_name: highlights
```
Verbatim `template:` body (releasenotes/config.yaml:14-45):
```yaml
template: |
  ---
  highlights: >
      Replace this text with content to appear at the top of the section for this
      release. The highlights might repeat some details that are also present in other notes
      from the same release, that's ok. Not every release note requires highlights,
      use this section only to describe major features or notable changes.
  upgrade:
    - |
      List upgrade notes here, or remove this section.
      Upgrade notes should be rare: only list known/potential breaking changes,
      or major changes that require user action before the upgrade.
      Notes here must include steps that users can follow to 1. know if they're
      affected and 2. handle the change gracefully on their end.
  features:
    - |
      List new features here, or remove this section.
  enhancements:
    - |
      List new behavior that is too small to be
      considered a new feature, or remove this section.
  issues:
    - |
      List known issues here, or remove this section. For example, if some change is experimental or known to not work in some cases, it should be mentioned here.
  deprecations:
    - |
      List deprecations notes here, or remove this section. Deprecations should not be used for something that is removed in the release, use upgrade section instead. Deprecation should allow time for users to make necessary changes for the removal to happen in a future release.
  security:
    - |
      Add security notes here, or remove this section.
  fixes:
    - |
      Add normal bug fixes here, or remove this section.
```
### Section table (`sections:`)
| Slug | Rendered title | Status |
|---|---|---|
| `upgrade` | Upgrade Notes | active (releasenotes/config.yaml:49) |
| `features` | New Features | active (releasenotes/config.yaml:50) |
| `enhancements` | Enhancement Notes | active (releasenotes/config.yaml:51) |
| `issues` | Known Issues | active (releasenotes/config.yaml:52) |
| `deprecations` | Deprecation Notes | active (releasenotes/config.yaml:53) |
| `security` | Security Notes | active (releasenotes/config.yaml:54) |
| `fixes` | Bug Fixes | active (releasenotes/config.yaml:55) |
| `prelude` | prelude | legacy, kept to avoid lint errors (releasenotes/config.yaml:57) |
| `preview` | preview | legacy, kept to avoid lint errors (releasenotes/config.yaml:58) |
The `highlights` section is implicitly included and has no `sections:` row (releasenotes/config.yaml:48).
## notes/AGENTS.md and CLAUDE.md — authoring rules
Verbatim guidelines (releasenotes/notes/AGENTS.md:68-71):
- "Add `upgrade` notes for breaking/user-visible changes in `releasenotes/notes/` — explain affected users, old/new behavior, and migration steps"
- "Write one concise, user-facing note file per PR, only for in-scope changes and only under sections from `releasenotes/config.yaml`; name the affected APIs/configs and the old and new behavior, describe impact in user terms rather than private helpers, and leave unrelated note files untouched"
- "Highlight APIs in `releasenotes/notes/` only with examples or clear use cases — shows practical value"
- "Check the PR's own release note against the shipped behavior — API names, and reStructuredText formatting with double backticks for inline code; leave existing notes alone"
`CLAUDE.md` is one line verbatim (releasenotes/notes/CLAUDE.md:133):
```
@AGENTS.md
```
## notes/*.yaml — file convention
Every note starts with `---` followed by one or more section keys, each a list with a `|` literal-block entry (releasenotes/notes/Add-link_format-to-PDFConverters-acf33b361b5b377d.yaml:78-80):
```yaml
---
features:
  - |
    Added a ``link_format`` parameter to both ``PyPDFToDocument`` and ``PDFMinerToDocument`` components, matching the existing functionality in ``DOCXToDocument``.
```
Multi-section files combine keys, e.g. `features:` + `enhancements:` + `fixes:` in the PDF `link_format` note (releasenotes/notes/Add-link_format-to-PDFConverters-acf33b361b5b377d.yaml:78-87), and `upgrade:` + `security:` in the Jinja custom-filters note (releasenotes/notes/Require-unsafe-mode-for-serialized-Jinja-custom-filters-d8d1cb6cd3a36f95.yaml:190-196).
## notes/*.yaml — upgrade (breaking changes and migrations)
Representative verbatim excerpts:
- `AsyncPipeline` removal (releasenotes/notes/Merge-AsyncPipeline-into-Pipeline-73c83002fd647297.yaml:155-157):
  ```
  ``AsyncPipeline`` has been removed. Its asynchronous capabilities are now part of the single ``Pipeline``
  class, which provides both a synchronous ``run`` method and the asynchronous ``run_async``,
  ``run_async_generator``, and ``stream`` methods (mirroring how components expose ``run`` and ``run_async``).
  ```
  With migration snippet replacing `from haystack import AsyncPipeline` with `from haystack import Pipeline` (releasenotes/notes/Merge-AsyncPipeline-into-Pipeline-73c83002fd647297.yaml:159-171).
- Serialized Jinja filters now need unsafe mode (releasenotes/notes/Require-unsafe-mode-for-serialized-Jinja-custom-filters-d8d1cb6cd3a36f95.yaml:191-193):
  ```
  Serialized ``OutputAdapter`` and ``ConditionalRouter`` components containing Jinja
  ``custom_filters`` must now be loaded with ``Pipeline.load(..., unsafe=True)`` (or the
  equivalent ``Pipeline.loads`` / ``Pipeline.from_dict`` option).
  ```
- `Multiplexer` → `BranchJoiner` rename with `highlights:` + `upgrade:` + `features:` + `deprecations:` in one file; upgrade text: "`BranchJoiner` has the very same interface as `Multiplexer`. To upgrade your code, just rename any occurrence of `Multiplexer` to `BranchJoiner` and ajdust the imports accordingly." (releasenotes/notes/add-branch-joiner-037298459ca74077.yaml:782-794).
- `DocumentNDCGEvaluator` default matching changed from `id` to `content`, with escape hatch ``document_comparison_field="id"`` (releasenotes/notes/add-document-comparison-field-to-ndcg-evaluator-f9abbbd556f49c04.yaml:1074-1081).
- Agent reserved keys: `exit_reason` and `continue_run` redefinition now raises `ValueError` (releasenotes/notes/add-agent-exit-reason-891106b7a8ccbe54.yaml:389-391, releasenotes/notes/add-agent-hooks-4584408a3a2a2ad4.yaml:408-410).
## notes/*.yaml — security
Verbatim excerpts (each file carries a `security:` key):
- `SentenceSplitter` ReDoS (releasenotes/notes/SentenceSplitter-ReDoS-fix-ca91b020cab50bf6.yaml:217-218): "Made QUOTE_SPANS_RE regex ReDoS-safe. This prevents potential catastrophic backtracking on malicious inputs".
- Jinja filter sandbox gap (releasenotes/notes/Require-unsafe-mode-for-serialized-Jinja-custom-filters-d8d1cb6cd3a36f95.yaml:195-198): "Prevent arbitrary callables registered as serialized Jinja custom filters from executing while a pipeline is loaded in safe mode. Jinja can invoke filters with constant arguments during template compilation, and its sandbox does not apply callable-safety checks to filters."
- Callable-path traversal (releasenotes/notes/Validate-intermediate-callable-modules-during-deserialization-b8a680e8d292ad4d.yaml:230-232): "Harden callable deserialization by checking the real module of every object traversed in a dotted callable path. This prevents an allowlisted module from exposing an object defined in an unallowlisted module that leads back to an otherwise allowlisted final callable."
## notes/*.yaml — features, enhancements, fixes
- `features:` announce new components/parameters, e.g. ``after_tool`` hook on `Agent` registered as ``hooks={"after_tool": [my_hook]}`` (releasenotes/notes/add-after-tool-hook-d8d0779aaf65ce66.yaml:310-314); `before_llm`/`before_tool`/`on_exit` hook points with `run(state)` protocol and `@hook` decorator (releasenotes/notes/add-agent-hooks-4584408a3a2a2ad4.yaml:413-428); `before_run`/`after_run` once-per-run points (releasenotes/notes/add-before-run-after-run-hook-points-79609e8eda11fb6e.yaml:758-765); `link_format` on `PyPDFToDocument`/`PDFMinerToDocument` with links appended at page bottom (releasenotes/notes/Add-link_format-to-PDFConverters-acf33b361b5b377d.yaml:80-81).
- `enhancements:` record small behavior changes, e.g. `ChatPromptBuilder` deep-copies `ChatMessages` so all meta fields copy correctly (releasenotes/notes/adapt-chat-promp-builder-message-copy-6aa4de39363ffbf2.yaml:241); `Agent` tracks approximate `context_tokens` in `State` under `context_tokens`, refreshed after every LLM call (releasenotes/notes/add-agent-context-tokens-831273f057452c71.yaml:373-377); `XLSXToDocument` pipe-escaping and `nan`-cell fixes (releasenotes/notes/xlsx-markdown-escape-25b936b365fd48f1.yaml, releasenotes/notes/xlsx-markdown-missing-value-3f0c1de84b6a29c7.yaml).
- `fixes:` record bug corrections, e.g. `list[T]` outputs connecting to `Iterable[T]` inputs pass through without conversion (releasenotes/notes/Allow-list-outputs-to-connect-to-iterable-inputs-85e3b10639ef6594.yaml:114-115); `PDFMinerToDocument` serialization dropping custom `layout_params` such as `char_margin=0.5` falling back to `2.0` (releasenotes/notes/Add-link_format-to-PDFConverters-acf33b361b5b377d.yaml:88-92); `AnswerJoiner.run` docstring omitting `sort_by_score` ordering semantics (releasenotes/notes/Document-AnswerJoiner-sort_by_score-behavior-7fbbbe01de73fcc5.yaml:142-146).
## notes/*.yaml — legacy preview/prelude and highlights
- Retired `preview:` notes (still present in history) announce early components, e.g. "Adapt GPTGenerator to use strings for input and output" (releasenotes/notes/adapt-gpt-generator-bb7f52bd67f6b197.yaml:250); "Add CohereGenerator compatible with Cohere generate endpoint" (releasenotes/notes/add-CohereGenerator-ca55e5b8e46df754.yaml:258); "Add MarkdownToTextDocument, a file converter that converts Markdown files into a text Documents." (releasenotes/notes/add-MarkdownToTextDocument-f97ec6c5fb35527d.yaml:268).
- `prelude:` appears in a few older notes, e.g. the `LostInTheMiddleRanker` introduction citing Liu et al. "Lost in the Middle: How Language Models Use Long Contexts" (releasenotes/notes/add-lost-in-the-middle-ranker-6ad7dda754fad5a9.yaml:1610-1617).
- `highlights:` tops major releases, e.g. "`BranchJoiner` … renamed to better explain its functionalities" (releasenotes/notes/add-branch-joiner-037298459ca74077.yaml:782-784) and "`FallbackChatGenerator` that tries multiple chat providers one by one" (releasenotes/notes/add-fallback-chat-generator-ffe557ca01fcdaca.yaml:1247).
- No file in this chunk was truncated; all 1397 entries carry their full line counts (e.g. `config.yaml (51 lines)`, `AGENTS.md (9 lines)`), so no content is guessed here.
**Covers:** releasenotes/config.yaml; releasenotes/notes/AGENTS.md; releasenotes/notes/CLAUDE.md; releasenotes/notes/*.yaml (per-PR reno notes: highlights, upgrade, features, enhancements, issues, deprecations, security, fixes, plus legacy preview/prelude)
