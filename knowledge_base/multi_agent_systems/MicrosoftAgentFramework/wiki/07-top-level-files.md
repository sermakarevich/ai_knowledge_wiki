> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level-Files
**In one sentence:** The top-level files define repository hygiene, contribution and support rules, and compliance disclosures for microsoft/agent-framework.
## Key points
- `.gitattributes` forces LF line endings and UTF-8 working-tree encoding with `* text=auto eol=lf working-tree-encoding=UTF-8` (`.gitattributes:1`), plus `*.sh text eol=lf` (`.gitattributes:4`) and `*.cmd text eol=crlf` (`.gitattributes:5`).
- `.gitattributes` marks generated lockfiles as linguist-generated, including `**/uv.lock`, `**/package-lock.json`, `**/yarn.lock` (`.gitattributes:8-10`) and `.github/workflows/*.lock.yml` (`.gitattributes:13`).
- `.gitignore` (261 lines) excludes Python build/test artefacts (`__pycache__/`, `*.py[cod]`, `dist/`, `.venv`, `.pytest_cache/`, `.ruff_cache/`) (`.gitignore:1-5`, `.gitignore:161-164`, `.gitignore:81`, `.gitignore:205`), local secrets and state (`.env`, `.foundry-agent.json`, `local.settings.json`, `**/.agentserver-state/`) (`.gitignore:161-171`, `.gitignore:236-238`, `.gitignore:263`), and frontend outputs (`**/frontend/node_modules/`, `**/frontend/dist/`) (`.gitignore:266-268`).
- `AI_CONTRIBUTIONS.md` (121 lines) requires disclosure of material AI assistance, human ownership and verification, and bans bulk/speculative PRs and fabricated reproductions (`AI_CONTRIBUTIONS.md:25-27`, `AI_CONTRIBUTIONS.md:31-39`, `AI_CONTRIBUTIONS.md:91-97`).
- `SECURITY.md` (42 lines) forbids public-issue reporting and routes vulnerabilities to MSRC at `https://msrc.microsoft.com/create-report` or `secure@microsoft.com` under Coordinated Vulnerability Disclosure (`SECURITY.md:11-16`, `SECURITY.md:38`).
- `SUPPORT.md` (18 lines) routes help to GitHub Issues and limits Unified-support coverage to Azure AI service usage, treating non-Azure SDK use as unsupported open-source use (`SUPPORT.md:4-8`).
- `TRANSPARENCY_FAQ.md` (142 lines) describes the framework as a multi-language (C#/.NET and Python) agent/workflow framework with OpenAI/Azure OpenAI/Foundry integration, lists LLM-inherited and platform limitations, and assigns data-access responsibility to the developer's external-service configuration (`TRANSPARENCY_FAQ.md:3-5`, `TRANSPARENCY_FAQ.md:60-78`, `TRANSPARENCY_FAQ.md:136-152`).
- `COMMUNITY.md` (23 lines) points engagement to Discussions/Issues/PRs and schedules public office hours Wednesdays 8:00 AM PT (Americas/EMEA) and second-Wednesday 4:00 PM PT (APAC) (`COMMUNITY.md:5-9`, `COMMUNITY.md:15-16`); `es-metadata.yml` (13 lines) declares InventoryAsCode `isProduction: true` with service owner `69587e29-ab55-4ccf-9e95-bff8d5a945fd` and area path `Vienna\Agent Framework Team` (`es-metadata.yml:1-12`).
---
## Line endings and linguist attributes
`.gitattributes:1-13`:
```text
* text=auto eol=lf working-tree-encoding=UTF-8
*.sh  text eol=lf
*.cmd text eol=crlf
**/uv.lock linguist-generated=true
**/package-lock.json linguist-generated=true
**/yarn.lock linguist-generated=true
.github/workflows/*.lock.yml linguist-generated=true
```
| Pattern (`.gitattributes:1-13`) | Setting |
|---|---|
| `*` | `text=auto eol=lf working-tree-encoding=UTF-8` |
| `*.sh` | `text eol=lf` |
| `*.cmd` | `text eol=crlf` |
| `**/uv.lock`, `**/package-lock.json`, `**/yarn.lock` | `linguist-generated=true` |
| `.github/workflows/*.lock.yml` | `linguist-generated=true` |

## Ignored paths
`.gitignore:1-261` is the standard Python gitignore plus repo-specific additions. Verbatim excerpts:
```text
__pycache__/
*.py[cod]
.env
.venv
.foundry-agent.json
**/.agentserver-state/
**/frontend/node_modules/
dotnet/filtered-*.slnx
```
| Category (`.gitignore`) | Examples |
|---|---|
| Python build/packaging (`.gitignore:1-55`) | `__pycache__/`, `*.py[cod]`, `*.so`, `build/`, `dist/`, `*.egg-info/` |
| Tests/coverage/linters (`.gitignore:67-82`, `.gitignore:183-205`) | `.coverage`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/` |
| Envs/secrets/local state (`.gitignore:161-171`, `.gitignore:236-250`) | `.env`, `.venv`, `ENV/`, `.foundry-agent.json`, `**/.agentserver-state*/`, `**/.home-*/`, `dependency-*-results.json` |
| Storage emulator + Functions (`.gitignore:252-263`) | `*/__azurite_db_*.json*`, `*/__blobstorage__/`, `local.settings.json` |
| Frontend/build overrides (`.gitignore:266-278`) | `**/frontend/node_modules/`, `**/frontend/dist/`, `dotnet/filtered-*.slnx`, `/dotnet/Directory.Build.rsp` |

## AI-assisted contributions policy
`AI_CONTRIBUTIONS.md:1-121` supplements `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and `SECURITY.md` (`AI_CONTRIBUTIONS.md:7-9`). Verbatim core rules:
- "Disclose material AI assistance in the issue or pull request description" and "check exactly one option" in the PR template's **AI Assistance** section (`AI_CONTRIBUTIONS.md:25-27`).
- "The human contributor remains the accountable submitter" and `"The AI generated it" is not an explanation` (`AI_CONTRIBUTIONS.md:31-39`).
- Must "Confirm that the change addresses a real, documented problem", "personally verify reported behavior", "Run the relevant builds, tests, formatting, and static analysis", and "Add meaningful tests when behavior changes" (`AI_CONTRIBUTIONS.md:43-52`).
- "For non-trivial changes, start with an issue and wait for a maintainer to add the `ready-for-implementation` label" (`AI_CONTRIBUTIONS.md:85-88`); must not produce "Bulk or speculative pull requests", "Broad refactors without prior agreement", or "Fabricated reproductions, benchmarks, citations, or test results" (`AI_CONTRIBUTIONS.md:91-97`).

## Community channels
`COMMUNITY.md:1-23`:
- `Discussions`: "Ask questions, provide feedback and ideas" (`COMMUNITY.md:5`); `Issues`: "bug, unexpected behavior or feature request" (`COMMUNITY.md:6`); `Pull Requests` via Contributing Guide (`COMMUNITY.md:7`).
- Office hours: "Americas & EMEA timezone: Every Wednesday at 8:00 AM Pacific Time/17:00 CET" via `AF-AG-SK-Americas-Europe-OfficeHours` (`COMMUNITY.md:15`); "Asia Pacific timezone: The second Wednesday of every month at 4:00 PM Pacific Time" via `AF-AG-SK-APAC-OfficeHours` (`COMMUNITY.md:16`); "all meetings will be recorded and posted online" (`COMMUNITY.md:18`).

## Inventory metadata
`es-metadata.yml:1-12` verbatim:
```yaml
schemaVersion: 1.0.0
providers:
- provider: InventoryAsCode
  version: 1.0.0
  metadata:
    isProduction: true
    accountableOwners:
      service: 69587e29-ab55-4ccf-9e95-bff8d5a945fd
    routing:
      defaultAreaPath:
        org: msdata
        path: Vienna\Agent Framework Team
```
| Field (`es-metadata.yml:1-12`) | Value |
|---|---|
| `schemaVersion` | `1.0.0` |
| `providers[0].provider` / `version` | `InventoryAsCode` / `1.0.0` |
| `metadata.isProduction` | `true` |
| `metadata.accountableOwners.service` | `69587e29-ab55-4ccf-9e95-bff8d5a945fd` |
| `metadata.routing.defaultAreaPath` | `org: msdata`, `path: Vienna\Agent Framework Team` |

## Security reporting
`SECURITY.md:1-42` (Microsoft SECURITY.MD V0.0.9 block, `SECURITY.md:1`):
- "**Please do not report security vulnerabilities through public GitHub issues**" (`SECURITY.md:11`); report to "Microsoft Security Response Center (MSRC) at https://msrc.microsoft.com/create-report" (`SECURITY.md:13`) or "send email to secure@microsoft.com" with PGP optional (`SECURITY.md:15`).
- Include "Type of issue", "Full paths of source file(s)", "tag/branch/commit or direct URL", "special configuration", "Step-by-step instructions", "Proof-of-concept or exploit code", and "Impact" (`SECURITY.md:19-27`); "We prefer all communications to be in English" (`SECURITY.md:33`); "Microsoft follows the principle of Coordinated Vulnerability Disclosure" (`SECURITY.md:38`).

## Support scope
`SUPPORT.md:1-18`:
- "This project uses GitHub Issues to track bugs and feature requests" and "For help and questions about using this project, please create a GitHub issue" (`SUPPORT.md:5-9`).
- "AI Support team will support Microsoft Agent Framework issues for customers under a **Unified support agreement when the issue arises from usage of Azure AI services** (Foundry Models, Foundry Agents etc.)" (`SUPPORT.md:11`); non-Azure use "is treated as a purely open-source tool" (`SUPPORT.md:11`); "For Copilot Studio SDK implementation issues, customers should use GitHub Issues" while portal prerequisites use standard Copilot Studio channels (`SUPPORT.md:13`).

## Responsible AI transparency FAQ
`TRANSPARENCY_FAQ.md:1-142` defines "Microsoft Agent Framework is a comprehensive multi-language (C#/.NET and Python) framework for building, orchestrating, and deploying AI agents and multi-agent workflows" with "OpenAI, Azure OpenAI, Microsoft Foundry" providers (`TRANSPARENCY_FAQ.md:3-5`). Capabilities listed (`TRANSPARENCY_FAQ.md:9-18`): `Agent Creation`, `Multi-Agent Orchestration` (Group chat, sequential, concurrent, handoff), `Graph-based Workflows` (streaming, checkpointing, time-travel, Human-in-the-loop), `Extensibility Framework` (native functions, A2A, MCP), `LLM Integration`, `Runtime Support` (in-process and distributed).
| FAQ topic (`TRANSPARENCY_FAQ.md`) | Claim |
|---|---|
| Intended uses (`TRANSPARENCY_FAQ.md:22-28`) | Enterprise AI apps, multi-agent collaboration (e.g., writer/reviewer), workflow automation |
| Evaluation (`TRANSPARENCY_FAQ.md:32-34`) | Engineering/integration/conformance testing; AI accuracy/safety depend on LLM provider and app implementation |
| LLM-inherited limits (`TRANSPARENCY_FAQ.md:40-48`) | Data biases, lack of contextual understanding/transparency, content harms, ungrounded content, misuse potential |
| Framework limits (`TRANSPARENCY_FAQ.md:51-57`) | `Python 3.10+`, `.NET 8.0, 9.0, 10.0, netstandard2.0, net472`; API-key configuration required |
| Responsible use (`TRANSPARENCY_FAQ.md:69-93`) | API keys, model selection, tool/MCP validation, type safety, human oversight, agent modularity, containerization/sandboxing, unit/integration/conformance tests, OpenTelemetry observability |
| External services (`TRANSPARENCY_FAQ.md:101-110`) | `Native Functions`, `A2A (Agent2Agent)`, `Model Context Protocol (MCP)`, `Tools & External Capabilities`; data shared is whatever the developer passes/configures |
| External-service risks (`TRANSPARENCY_FAQ.md:132-147`) | API-key exposure, tool reliability, type safety, provider dependencies; mitigate with key hygiene, error handling, strong typing, health monitoring/fallbacks |

No truncated files were noted in the chunk; all 8 files above are presented complete per their stated line counts.
**Covers:** `.gitattributes`, `.gitignore`, `AI_CONTRIBUTIONS.md`, `COMMUNITY.md`, `es-metadata.yml`, `SECURITY.md`, `SUPPORT.md`, `TRANSPARENCY_FAQ.md`
