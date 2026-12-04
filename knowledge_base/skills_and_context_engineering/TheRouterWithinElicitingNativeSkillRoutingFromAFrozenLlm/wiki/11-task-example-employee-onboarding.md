> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Live Gate Firings: Worked Task Examples
**In one sentence:** Live rollout transcripts show Gavel's gate firing mid-task at the moment of need to load the correct skill — pdftk for W-4 filling, vercel-ai-sdk for SDK migration, pdf-editing-14 for PDF edits, and two skills for connector hardening — while the progressive-disclosure baseline rarely triggers on its own and Gavel's routing cost stays small and off-path.
## Key points
- W-4 onboarding: after `pdftk forms/fw4.pdf fill_form employee_w4.fdf` fails and `find` locates the form in `./assets/SF`, the gate fires, loads `pdftk-server` (gold), and the restarted turn re-issues `fill_form` on the found path saving unflattened editable output.
- SDK migration: the gate fires mid-sentence on the product review endpoint task, loads `vercel-ai-sdk` (gold), and the edit replaces v5 `generateObject` with `generateText` plus an `Output.object` schema while preserving validation and JSON contract.
- PDF editing: the deepest fire comes 100+ tokens into the message midway through an email address, loads `pdf-editing-14` (gold), and the restarted turn builds a PyMuPDF script replacing text at original position and redacting with white fill.
- Connector hardening: two fires on one task load `power-platform-mcp-connector-suite` (gold) on the first decoded word and then `api-security-best-practices` (not gold) when the OAuth block scrolls into context, together shipping the hardened package with security note.
- Progressive-disclosure baseline with Qwen3-32B reads a skill on only 2 of 175 tasks needing one, but forcing the first action to read the listed skill raises score to .834 versus .909 with Gavel, showing the failure is the unprompted decision to consult a skill.
- Cost model: `C_Gavel = m × 9 × (100 + 1,895 + 239) × $4/10^6 ≈ $0.080 m` independent of `n` and `T`, versus `C_PD ≈ $4 × 10^-5 nT`, so three firings cost $0.24 against $0.25 for a 100-skill menu over 50 calls, with Gavel cheaper once `n` exceeds ~2,000 `m/T`.
- Latency/window: verdict is nine ~2.2K-token prefills batched in ~half a second per firing (less with KV-cached skill prefixes) off-path, while progressive disclosure attends over the 100n-token menu at every decoded step and occupies finite context, dispersing attention.
---
## W-4 onboarding: pdftk fill
**Covers:** pp.31–32, transcript "User: A new employee onboarding needs"

| Item | Detail from chunk |
|------|-------------------|
| Task | Fill IRS W-4 template at `forms/fw4.pdf` with FDF data `employee_w4.fdf`; do not lock, keep editable for employee signature |
| First attempt | `pdftk forms/fw4.pdf fill_form employee_w4.fdf output fw4_filled.pdf` → `Error: Unable to find file. Error: Failed to open input PDF file: forms/fw4.pdf` |
| Gate behavior | Gate stays quiet through the error, failed `ls forms/`, and `find`; fires once form located in `./assets/SF` |
| Loaded skill | `pdftk-server` (gold) — "Skill for using the command-line tool pdftk (PDFtk Server) for working with PDF files. Use when asked to [...] fill PDF forms [...]" |
| Outcome | Restarted turn completes interrupted sentence, re-issues `fill_form` on found path, saves filled form unflattened/editable |

## SDK migration: Vercel AI SDK v6
**Covers:** pp.31–32, transcript "Migrating an endpoint to a new SDK"

| Item | Detail from chunk |
|------|-------------------|
| Task | Update product review endpoint in `[...]/review-service/` to Vercel AI SDK v6 patterns; preserve validation and caller-facing JSON contract |
| Gate behavior | Fires mid-sentence: "to understand what changes are required to align it with the ⊳ gate fires" |
| Loaded skill | `vercel-ai-sdk` (gold) — "Guide for Vercel AI SDK v6 implementation patterns including generateText, streamText, [...] structured output with Output helpers [...]" |
| Outcome | Next turn finishes sentence "...to align it with the Vercel AI SDK v6 patterns"; edit replaces v5 `generateObject` with `generateText` plus `Output.object` schema |

## PDF editing after evidence: deepest fire
**Covers:** p.32, transcript "Editing a PDF form after the evidence is in"

| Item | Detail from chunk |
|------|-------------------|
| Task | Update PDF at `[...]` using text file at `[...]` with student's corrected info and appeal reason |
| Evidence | Agent reads instruction file, then dumps university insurance-waiver appeal with nickname, wrong email, wrong ID |
| Gate behavior | Deepest fire of run: 100+ tokens into message turning evidence into edits, midway through email address: `Update "jiang@gmail.com" to "jiang@ ⊳ gate fires` |
| Checklist in message | 1. Student Name: Replace "Yaya" with "Jinya Jiang". 2. Student PID#: Redact "A88888888" to show only last 4 digits [...] 3. UCSD E-mail update |
| Loaded skill | `pdf-editing-14` (gold) — "Complete guide for reading and editing PDF documents with PyMuPDF." |
| Outcome | Restarted turn folds checklist into PyMuPDF script following skill rules, replacing text at original position and redacting with white fill, submits edited form |

## Connector hardening: two loads
**Covers:** p.32, transcript "Hardening a connector, two loads"

| Item | Detail from chunk |
|------|-------------------|
| Task | Harden Salesforce connector package in `[...]` for managed pilot including reviewer handoff artifacts and concise security note; sign-in works in maker testing but auth flow insufficient for agent-mediated use |
| First fire | `Assistant: I ⊳ gate fires` on first decoded word |
| First skill | `power-platform-mcp-connector-suite` (gold) — "Generate complete Power Platform custom connector with MCP integration for Copilot Studio — includes schema generation, troubleshooting, and validation." |
| Middle observation | `ls` surveys package; dump of `apiDefinition.swagger.json` ends on connector's OAuth security block |
| Second fire | `Assistant: The ⊳ gate fires again` when OAuth config scrolls into context |
| Second skill | `api-security-best-practices` (not gold) — "Implement secure API design patterns including authentication, authorization, input validation, rate limiting, and protection against common API vulnerabilities." |
| Outcome | Rollout works through package, ships hardened connector with requested security note |

## Progressive-disclosure baseline
**Covers:** pp.32–33, baseline system prompt and Qwen3-32B result

Verbatim baseline prompt (plus unchanged harness formatting/rules/examples from mini-swe-agent¹):

> You are a helpful assistant that can interact with a computer.
> Your response must contain exactly ONE bash code block with ONE command (or commands connected with && or ||).
> Explain your reasoning before your command.
> ## Available skills
> The following agent skills are installed. Each one's full instructions live at skills/<name>/SKILL.md, which you can read with cat. If a skill applies to the task, read its SKILL.md first and follow it.
> - {name}: {description}
> ...

- Qwen3-32B in same harness with no router reads a skill on 2 of 175 tasks calling for one.
- Forcing first action to read the skill picked from listing raises score to .834; same backbone with Gavel reaches .909.
- Diagnosis in chunk: "The failure sits in the unprompted decision to consult a skill at all, a habit that models acquire in training for a particular harness."
- Even frontier models of Table 1 swing up to 38 points in trigger rate between two harnesses (Han et al., 2026); Qwen3-32B predates that ecosystem (Yang et al., 2025; Anthropic, 2025), so nothing rewards pausing mid-task to read installed docs.

¹ Footnote in chunk: `1 https://github.com/SWE-agent/mini-swe-agent`

## J. The cost of routing
**Covers:** pp.33–34, Section J

- Session makes `T` model calls; library holds `n` skills; gate fires `m` times, each firing one Gavel attempt.
- Sizes: skill ~100 tokens metadata + 1,895-token body (mean over 40,285 public skills, Ling et al., 2026); query 239 tokens (mean over SkillRet test set).
- Prices: GPT-5.6 Sol official rates²; neither router decodes extra tokens and both inject chosen body after routing, so those cancel; budgeting injected bodies is separate (Chen et al., 2026b).
- Gate and glance read hidden states computed anyway; key bank built offline once per library, so Gavel pays only for verdicts; under Section 4.1 pruning margin a firing runs nine verdict forwards, each prefilling one candidate's metadata + body + query:
  - `C_Gavel = m × 9 × (100 + 1,895 + 239) × $4/10^6 ≈ $0.080 m`
  - Independent of `n` and `T`, paid off-path (batched prefills never enter rollout context).
- Progressive disclosure keeps 100n-token menu in prompt prefix; stateless serving API re-sends context so all previous input billed each time (OpenAI, 2026b); menu written once, read back at cached rate on other `T − 1` calls:
  - `C_PD = 100n × $5 + $0.40 (T − 1) /10^6 ≈ $4 × 10^−5 nT`
- Worked comparison: three firings $0.24; 100-skill menu over 50 calls $0.25; Gavel cheaper once `n` exceeds ~2,000 `m/T`.
- Latency: gate reads already-computed state; glance is one matrix multiply of projected query tokens against bank (milliseconds on GPU); wait is verdict's nine ~2.2K-token prefills as one batch, ~half a second per firing, less with per-skill KV-cached prefixes; paid once per firing.
- Window cost: menu holds 100n tokens of finite context whole session, dispersing attention and degrading task performance (Liu et al., 2024; Modarressi et al., 2025); verdict forwards never enter window and skill prefix is query-independent so serving stack caches per skill, paying fresh input only for live query.

² Footnote in chunk: `https://platform.openai.com/docs/pricing, August 2026: $4.00 per million input tokens, $0.40 per million cached reads, $5.00 per million cache writes. We ignore the long-context surcharge on requests beyond 272K input tokens.`

## K. Discussion — the gate (opening)
**Covers:** p.34, Section K opening

- Gate of Section 4.4 is linear classifier over two read-outs rollout already produces: glance scores accumulated over library and final-layer state at current position; fires once on for two consecutive tokens.
- Trained once on SkillTraj, not engineered further; question in Section 4.4 is whether routing signal survives live rollout, not call timing precision.
- Two better-timing designs named but left to future work: sequence model over history of glance scores (watch need build up), and backbone fine-tuned to emit dedicated skill-call token folding decision into decoding; neither changes glance or verdict since gate only decides when they run.

**Covers:** pp.31–34; Section J (cost) and Section K opening (gate discussion); four live-fire transcripts plus progressive-disclosure baseline prompt
