> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .gemini
**In one sentence:** The `.gemini` component configures Gemini Code Assist code-review behavior for the repository to review code strictly with minimal, high-severity-only comments and no separate PR summary.
## Key points
- The component consists of a single 7-line config file at `.gemini/config.yaml` (`.gemini/config.yaml:1`).
- The file header references the Gemini Code Assist customization documentation as its schema source (`.gemini/config.yaml:1`).
- It sets `have_fun: false` with the inline note "Just review the code", disabling non-review banter (`.gemini/config.yaml:2`).
- It defines a top-level `code_review:` section that scopes all remaining review settings (`.gemini/config.yaml:3`).
- It sets `comment_severity_threshold: HIGH` with the note "Reduce quantity of comments", so only high-severity findings are posted (`.gemini/config.yaml:4`).
- It defines a `pull_request_opened:` subsection under `code_review:` to control behavior when a PR is opened (`.gemini/config.yaml:5`).
- It sets `summary: false` under `pull_request_opened:` with the note "Don't summarize the PR in a separate comment", suppressing the automatic PR summary comment (`.gemini/config.yaml:6`).
---
## config.yaml
The only module is `.gemini/config.yaml` (`.gemini/config.yaml:1`), reproduced verbatim:

```yaml
# https://developers.google.com/gemini-code-assist/docs/customize-gemini-behavior-github
have_fun: false  # Just review the code
code_review:
  comment_severity_threshold: HIGH  # Reduce quantity of comments
  pull_request_opened:
    summary: false  # Don't summarize the PR in a separate comment
```

| Parameter | Value | Effect stated in file |
|---|---|---|
| `have_fun` (`.gemini/config.yaml:2`) | `false` | "Just review the code" |
| `code_review.comment_severity_threshold` (`.gemini/config.yaml:4`) | `HIGH` | "Reduce quantity of comments" |
| `code_review.pull_request_opened.summary` (`.gemini/config.yaml:5-6`) | `false` | "Don't summarize the PR in a separate comment" |

No truncated files are noted in the chunk; the single listed source file is complete as shown above.
**Covers:** `.gemini/config.yaml`
