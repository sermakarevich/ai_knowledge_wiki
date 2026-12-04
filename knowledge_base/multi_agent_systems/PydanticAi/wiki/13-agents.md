> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .agents
**In one sentence:** The `.agents` component is a set of agent skills (SKILL.md playbooks plus a PR-label helper) that dictate how coding agents add models, add provider API features, complete partial PRs, gate docs parity, audit features, and push PRs.
## Key points
- The `.agents` component consists of 9 source files under `.agents/skills/` (`.agents:5`).
- The `add-new-model` skill wires a newly-released model id through literals, profile flags, adapters, and tests (`.agents/skills/add-new-model/SKILL.md:11`).
- The `add-new-model` skill requires verifying the model against the provider's live model-listing endpoint before coding (`.agents/skills/add-new-model/SKILL.md:35-48`).
- The `adding-a-provider-api-feature` skill requires reusing the existing cross-provider abstraction before designing any new API surface (`.agents/skills/adding-a-provider-api-feature/SKILL.md:191`).
- The `complete-partial-pr` skill separates the contributor's patch, the user pain point, and the integration contract, and only the contract determines the final shape (`.agents/skills/complete-partial-pr/SKILL.md:303-309`).
- The `docs-parity-reviewer` skill is a read-only final docs gate that reports findings but does not edit (`.agents/skills/docs-parity-reviewer/SKILL.md:486-489`).
- The `pushing-commits-to-the-repo` skill keeps work open until CI is green AND no comment is left unresolved (`.agents/skills/pushing-commits-to-the-repo/SKILL.md:822-823`).
---
## add-new-model
Wires a newly-released language or image-generation model id into pydantic-ai (`.agents/skills/add-new-model/SKILL.md:11-14`).

| Config / flag | Value | Effect |
|---|---|---|
| `name` | `add-new-model` | Skill identifier (`.agents/skills/add-new-model/SKILL.md:10`) |
| `user-invocable` | `true` | User can invoke directly (`.agents/skills/add-new-model/SKILL.md:12`) |
| `allowed-tools` | `Bash, Read, Edit, Write, Glob, Grep, WebFetch, WebSearch, AskUserQuestion` | Tools the skill may use (`.agents/skills/add-new-model/SKILL.md:13`) |

Verbatim excerpt (`.agents/skills/add-new-model/SKILL.md:27-31`):
```
User invokes with `provider` + `model id` (e.g. `openai gpt-5.6`). If missing, ask via `AskUserQuestion`.
```

Verification table (`.agents/skills/add-new-model/SKILL.md:39-46`):

| Provider | Verification call |
|---|---|
| OpenAI | `curl -s https://api.openai.com/v1/models -H "Authorization: Bearer $OPENAI_API_KEY"` |
| Anthropic | `curl -s https://api.anthropic.com/v1/models -H "x-api-key: $ANTHROPIC_API_KEY" -H "anthropic-version: 2023-06-01"` |
| xAI | `curl -s https://api.x.ai/v1/models -H "Authorization: Bearer $XAI_API_KEY"` |
| Google | `curl -s https://generativelanguage.googleapis.com/v1beta/models -H "x-goog-api-key: $GOOGLE_API_KEY"` |
| Groq | `curl -s https://api.groq.com/openai/v1/models -H "Authorization: Bearer $GROQ_API_KEY"` |
| Bedrock | `aws bedrock list-foundation-models --region "$AWS_REGION"` |

Image-model rule (`.agents/skills/add-new-model/SKILL.md:31`): image-only models update `KnownImageGenerationModelName` in `pydantic_ai_slim/pydantic_ai/images/__init__.py`, the direct provider adapter, and its tests, and do not change conversational `KnownModelName` unless explicitly in scope.

## adding-a-provider-api-feature
Exposes a new provider API capability through the library while reusing sibling abstractions (`.agents/skills/adding-a-provider-api-feature/SKILL.md:183-187`).

| Config / flag | Value | Effect |
|---|---|---|
| `name` | `adding-a-provider-api-feature` | Skill identifier (`.agents/skills/adding-a-provider-api-feature/SKILL.md:177`) |
| `user-invocable` | `true` | User can invoke directly (`.agents/skills/adding-a-provider-api-feature/SKILL.md:179`) |
| `allowed-tools` | `Bash(git:*), Bash(gh:*), Bash(rg:*), Bash(ls:*), Bash(uv:*), Read, Write, Edit, Glob, Grep, WebFetch, AskUserQuestion, Agent` | Tools the skill may use (`.agents/skills/adding-a-provider-api-feature/SKILL.md:180`) |

Verbatim excerpt (`.agents/skills/adding-a-provider-api-feature/SKILL.md:191-193`):
```
**Before designing anything, find the existing cross-provider abstraction that governs this capability and let its shape decide the API.**
```

Governing abstractions enumerated (`.agents/skills/adding-a-provider-api-feature/SKILL.md:199-203`):

| Abstraction | Example |
|---|---|
| per-tool flag | `ToolDefinition.strict: bool \| None` in `tools.py`, resolved in `models/__init__.py::_customize_tool_def` |
| shared `ModelSettings` field | `thinking`, `service_tier` in `settings.py` |
| provider-prefixed settings field | `anthropic_cache`, `openai_prompt_cache_key`, `groq_reasoning_effort` |
| message-stream marker | `CachePoint` in `UserPromptPart.content` in `messages.py` |
| `ModelProfile` capability flag | `openai_supports_strict_tool_definition`, `bedrock_supports_prompt_caching` |

Defaulting rule (`.agents/skills/adding-a-provider-api-feature/SKILL.md:218`): default on only when enabling it cannot change observable behavior and cannot cost the user; otherwise keep it opt-in (`.agents/skills/adding-a-provider-api-feature/SKILL.md:220-226`).

## complete-partial-pr
Evaluates and completes an issue or PR whose patch fixes only a narrow symptom (`.agents/skills/complete-partial-pr/SKILL.md:280-281`).

| Config / flag | Value | Effect |
|---|---|---|
| `name` | `complete-partial-pr` | Skill identifier (`.agents/skills/complete-partial-pr/SKILL.md:278`) |
| `user-invocable` | `true` | User can invoke directly (`.agents/skills/complete-partial-pr/SKILL.md:281`) |
| `allowed-tools` | `Bash(git:*), Bash(gh:*), Bash(jq:*), Bash(rg:*), Bash(sed:*), Bash(ls:*), Bash(cat:*), Bash(mkdir:*), Bash(date:*), Bash(uv:*), Read, Write, Edit, Glob, Grep, WebFetch, AskUserQuestion, Agent` | Tools the skill may use (`.agents/skills/complete-partial-pr/SKILL.md:282`) |

Verbatim excerpt (`.agents/skills/complete-partial-pr/SKILL.md:303-309`):
```
1. The contributor's exact patch.
2. The underlying user pain point.
3. The integration contract Pydantic AI should support.
Only (3) determines the final shape. The submitted patch is evidence, not the boundary.
```

Scope classes (`.agents/skills/complete-partial-pr/SKILL.md:414-418`): `Required`, `Regression test`, `Nice to have`, `Out of scope`.

## docs-parity-reviewer
Final documentation gate for `pydantic-ai-harness` capability PRs; reports gaps, does not edit (`.agents/skills/docs-parity-reviewer/SKILL.md:484-490`).

| Config / flag | Value | Effect |
|---|---|---|
| `name` | `docs-parity-reviewer` | Skill identifier (`.agents/skills/docs-parity-reviewer/SKILL.md:485`) |
| `context` | `fork` | Runs in fork context (`.agents/skills/docs-parity-reviewer/SKILL.md:487`) |
| `model` | `sonnet` | Pinned model (`.agents/skills/docs-parity-reviewer/SKILL.md:488`) |
| `disallowed-tools` | `Edit, Write, NotebookEdit` | Read-only gate (`.agents/skills/docs-parity-reviewer/SKILL.md:489`) |

Verbatim excerpt (`.agents/skills/docs-parity-reviewer/SKILL.md:506-507`):
```
Both are hand-maintained. A change to one that is not reflected in the other is
the failure mode you exist to catch.
```

The two docs checked are the capability `README.md` under `src/pydantic_ai_harness/pydantic_ai_harness/` and the flat unified doc at `docs/harness/<capability>.md` (`.agents/skills/docs-parity-reviewer/SKILL.md:496-499`).

## i-have-adhd
Shapes every agent response for an ADHD reader who reviews work but does not code (`.agents/skills/i-have-adhd/SKILL.md:580-586`).

| Config / flag | Value | Effect |
|---|---|---|
| `name` | `i-have-adhd` | Skill identifier (`.agents/skills/i-have-adhd/SKILL.md:579`) |
| `user-invocable` | `true` | Applies to ANY message, even casual (`.agents/skills/i-have-adhd/SKILL.md:580-581`) |

Verbatim excerpt (`.agents/skills/i-have-adhd/SKILL.md:601`):
```
The first line is the outcome, the answer, or the decision you need — never the runway.
```

Rules include: every ask is a structured question (`.agents/skills/i-have-adhd/SKILL.md:608-613`), no preamble/recap/closers (`.agents/skills/i-have-adhd/SKILL.md:622-628`), and matter-of-fact error tone (`.agents/skills/i-have-adhd/SKILL.md:636-642`).

## poweruser-feature-audit
Independent power-user audit of a big new-feature PR, built from external sources before reading implementation code (`.agents/skills/poweruser-feature-audit/SKILL.md:681-690`).

| Config / flag | Value | Effect |
|---|---|---|
| `name` | `poweruser-feature-audit` | Skill identifier (`.agents/skills/poweruser-feature-audit/SKILL.md:679`) |
| `user-invocable` | `true` | User can invoke directly (`.agents/skills/poweruser-feature-audit/SKILL.md:682`) |
| `allowed-tools` | `Bash(git:*), Bash(gh:*), Bash(rg:*), Bash(ls:*), Bash(cat:*), Bash(mkdir:*), Bash(date:*), Bash(uv:*), Read, Write, Edit, Glob, Grep, WebFetch, WebSearch, AskUserQuestion, Agent` | Tools the skill may use (`.agents/skills/poweruser-feature-audit/SKILL.md:683`) |

Verbatim excerpt (`.agents/skills/poweruser-feature-audit/SKILL.md:719`):
```
'Do NOT read any code in this repository. External sources only. This research must be unbiased by the existing implementation.'
```

Artifact table (`.agents/skills/poweruser-feature-audit/SKILL.md:790-797`):

| File | Phase | Contents |
|---|---|---|
| `scope.md` | 2 | PR fact sheet |
| `<topic>.md` + `practitioner-lessons.md` | 3 | source-linked domain research |
| `test-suite-design.md` | 4 | ideal test catalog, benchmarks, architecture requirements |
| `gap-analysis-<area>.md` | 5 | four-bucket classification + unmapped tests |
| `review-items.md` | 7 | verified, numbered findings |
| `draft-pr-comments.md`, `improvement-suggestions.md` | 7 | author-ready drafts, unposted |

## pushing-commits-to-the-repo
Opens and advances a PR: title/body, labels, per-push review, CI watch, comment triage (`.agents/skills/pushing-commits-to-the-repo/SKILL.md:814-816`).

| Config / flag | Value | Effect |
|---|---|---|
| `name` | `pushing-commits-to-the-repo` | Skill identifier (`.agents/skills/pushing-commits-to-the-repo/SKILL.md:815`) |
| package label | exactly one of `pkg:core`, `pkg:harness`, `pkg:clai2`, `pkg:evals`, `pkg:graph`, `pkg:clai` | Package classification per PR (`.agents/skills/pushing-commits-to-the-repo/SKILL.md:875-877`) |
| `douwebot` label | apply via `gh pr edit <number> --add-label douwebot` | Buys one deep review of the diff as it stands (`.agents/skills/pushing-commits-to-the-repo/SKILL.md:943`) |

Verbatim excerpt (`.agents/skills/pushing-commits-to-the-repo/SKILL.md:822-823`):
```
Pushing starts a loop; it does not end the task. **Work stops only when CI is green AND no comment
is left unresolved.**
```

Companion files: `label-catalog` bash helper prints the checked-in label catalog path and refreshes it with `--refresh` using at most two GraphQL requests (`.agents/skills/pushing-commits-to-the-repo/label-catalog:970-983`); `labels.tsv` is the 192-line checked-in label catalog (`.agents/skills/pushing-commits-to-the-repo/labels.tsv:1039`).

Truncated files in this chunk (contents beyond the excerpt not verified): `.agents/skills/add-new-model/SKILL.md` (cut at gateway-parity section, 29264 more characters noted); `.agents/skills/adding-a-provider-api-feature/SKILL.md` (cut at precedent-map row, 840 more characters noted); `.agents/skills/poweruser-feature-audit/SKILL.md` (chunk output truncated after the research-constraints section).

**Covers:** `.agents/skills/add-new-model/SKILL.md`, `.agents/skills/adding-a-provider-api-feature/SKILL.md`, `.agents/skills/complete-partial-pr/SKILL.md`, `.agents/skills/docs-parity-reviewer/SKILL.md`, `.agents/skills/i-have-adhd/SKILL.md`, `.agents/skills/poweruser-feature-audit/SKILL.md`, `.agents/skills/pushing-commits-to-the-repo/SKILL.md`, `.agents/skills/pushing-commits-to-the-repo/label-catalog`, `.agents/skills/pushing-commits-to-the-repo/labels.tsv`
