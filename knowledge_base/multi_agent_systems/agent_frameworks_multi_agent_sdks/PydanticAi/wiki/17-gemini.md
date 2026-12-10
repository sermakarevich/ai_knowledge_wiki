> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .gemini
**In one sentence:** The `.gemini` component disables Gemini code review via a single two-line YAML setting.
## Key points
- The `.gemini` component consists of exactly 1 source file, `.gemini/config.yaml` (`.gemini/config.yaml:1`).
- `.gemini/config.yaml` is a 3-line YAML file presented in full in the chunk (`.gemini/config.yaml:1-3`).
- The file defines a single top-level key `code_review` (`.gemini/config.yaml:1`).
- The `code_review` mapping sets the nested key `disable` to `true` (`.gemini/config.yaml:2`).
- The effective behavior of the setting is that Gemini code review is turned off for the repository (`.gemini/config.yaml:1-2`).
---
## .gemini/config.yaml
A 3-line YAML config that disables Gemini code review (`.gemini/config.yaml:1-3`).

| Config / flag | Value | Effect |
|---|---|---|
| `code_review.disable` | `true` | Disables Gemini code review (`.gemini/config.yaml:1-2`) |

Verbatim excerpt (`.gemini/config.yaml:1-2`):
```
code_review:
  disable: true
```

No truncated files were noted in this chunk; the single file is presented in full.

**Covers:** `.gemini/config.yaml`
