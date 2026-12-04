> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level Files
**In one sentence:** Repo-root files define text/line-ending/diff/LFS handling, ignored build/secret/test artifacts, Codecov project-status setting, MIT license terms, security/support routing, AutoGen 0.2-vs-0.4 FAQs, and Responsible-AI disclosures.
## Key points
- `.gitattributes` forces per-extension text/line-ending/diff rules and LFS handling for images plus `linguist-generated`/`linguist-documentation` overrides for protos and docs (09-top-level-files.md:9-104).
- `.gitignore` excludes Python, Node, .NET, docs, IDE, credential, cache, and test-output artifacts including `OAI_CONFIG_LIST`, `key_openai.txt`, `registry.json`, and `artifacts` (09-top-level-files.md:108-317).
- `codecov.yml` contains only a `coverage.status.project: off` setting, disabling Codecov project status checks (09-top-level-files.md:321-325).
- `FAQ.md` states AutoGen 0.4 is a ground-up async/distributed/cross-language rewrite and a breaking change, while 0.2 remains maintained and installed via `pip install autogen-agentchat~=0.2` (09-top-level-files.md:330-369).
- `LICENSE-CODE` is the MIT License copyrighted to Microsoft Corporation with `AS IS` no-warranty terms (09-top-level-files.md:427-448).
- `SECURITY.md` is the Microsoft Security Response Center block requiring private reports via MSRC or `secure@microsoft.com` and forbidding public GitHub issues for vulnerabilities (09-top-level-files.md:455-493).
- `SUPPORT.md` routes bugs/features to GitHub Issues, usage questions to GitHub Discussions, and limits support to those resources (09-top-level-files.md:499-516).
- `TRANSPARENCY_FAQS.md` declares AutoGen research-only, documents evaluation on six applications plus GAIA SOTA as of March 1 2024, and prescribes Docker execution, human-in-the-loop, agent modularity, and GPT-4o defaults for responsible use (09-top-level-files.md:523-578).
---
## .gitattributes — line endings, diff drivers, LFS, linguist
Covers source-code text rules, Docker/docs/config handling, image LFS, and generated/documentation overrides (09-top-level-files.md:6-104).

Verbatim header and representative rules:

```
# Source code (09-top-level-files.md:9)
*.bash            text eol=lf (09-top-level-files.md:10)
*.bat             text eol=crlf (09-top-level-files.md:11)
*.css             text diff=css eol=lf (09-top-level-files.md:14)
*.py              text diff=python eol=lf (09-top-level-files.md:30)
Dockerfile        text eol=lf (09-top-level-files.md:45)
*.md              text diff=markdown eol=lf (09-top-level-files.md:49)
package-lock.json text eol=lf -diff (09-top-level-files.md:82)
*.png filter=lfs diff=lfs merge=lfs -text (09-top-level-files.md:93)
```

| Pattern group | Setting (verbatim) | Purpose cited |
|---|---|---|
| `*.sh`, `*.bash`, `*.json`, `*.toml`, `*.yaml`, `Makefile` | `text eol=lf` | Force LF line endings (09-top-level-files.md:10-90) |
| `*.bat`, `*.cmd`, `*.ps1` | `text eol=crlf` | Force CRLF line endings (09-top-level-files.md:11-29) |
| `*.css`/`*.scss`, `*.html`, `*.php`, `*.rb`, `*.md` | `text diff=<lang>` | Language-aware diffs (09-top-level-files.md:14-53) |
| `*.map`, `*.lock`, `package-lock.json`, `yarn.lock` | `text -diff` | Suppress diff for generated/lock artifacts (09-top-level-files.md:24-85) |
| `*.png`, `*.jpg`, `*.jpeg` | `filter=lfs diff=lfs merge=lfs -text` | Git LFS binary handling (09-top-level-files.md:93-95) |

Linguist overrides (verbatim):

```
python/packages/autogen-ext/src/autogen_ext/runtimes/grpc/protos/*.py linguist-generated (09-top-level-files.md:97)
python/packages/autogen-ext/src/autogen_ext/runtimes/grpc/protos/*.pyi linguist-generated (09-top-level-files.md:98)
python/packages/autogen-ext/tests/protos/*.py linguist-generated (09-top-level-files.md:99)
python/packages/autogen-ext/tests/protos/*.pyi linguist-generated (09-top-level-files.md:100)
docs/** linguist-documentation (09-top-level-files.md:101)
python/docs/** linguist-documentation (09-top-level-files.md:102)
dotnet/website/** linguist-documentation (09-top-level-files.md:103)
```

## .gitignore — build, env, secrets, test outputs
Covers editor/IDE, Python/Node/.NET artifacts, credentials, caches, and agent-test outputs (09-top-level-files.md:106-317).

| Category | Ignored paths (verbatim excerpts) |
|---|---|
| IDE/OS | `.vs/`, `.vscode`, `.idea/*`, `.DS_Store` (09-top-level-files.md:112-266) |
| Python | `__pycache__/`, `*.py[cod]`, `*.so`, `build/`, `dist/`, `*.egg-info/` (09-top-level-files.md:125-147) |
| Test/coverage | `htmlcov/`, `.coverage`, `.coverage.*`, `.pytest_cache/`, `cover/` (09-top-level-files.md:163-175) |
| Envs/secrets | `.env`, `.venv`, `venv/`, `*.config.local`, `OAI_CONFIG_LIST`, `key_openai.txt`, `key_aoai.txt`, `base_aoai.txt`, `wolfram.txt` (09-top-level-files.md:231-276) |
| Agent/test outputs | `tmp/`, `local_cache/`, `coding/`, `*tmp_code_*`, `test/agentchat/test_agent_scripts/*`, `test/test_files/agenteval-in-out/out/`, `.gitty/`, `.aider*`, `.claude/` (09-top-level-files.md:281-316) |
| .NET/docs | `artifacts`, `/site`, `docs/_build/`, `registry.json` (09-top-level-files.md:247-309) |

## codecov.yml — coverage status switch
Covers the entire 4-line Codecov config (09-top-level-files.md:319-325).

Verbatim:

```
coverage: (09-top-level-files.md:322)
  status: (09-top-level-files.md:323)
    project: off (09-top-level-files.md:324)
```

| Key | Value | Effect |
|---|---|---|
| `coverage.status.project` | `off` | Disables Codecov project status (09-top-level-files.md:322-324) |

## FAQ.md — 0.4 rewrite, maintenance, install, contacts
Covers AutoGen 0.4 scope, upgrade guidance, Studio roadmap, history, and support channels (09-top-level-files.md:327-422).

Verbatim excerpts:

```
AutoGen v0.4 is a rewrite of AutoGen from the ground up to create a more robust, (09-top-level-files.md:334)
scalable, easier to use, cross-language library for building AI Agents. (09-top-level-files.md:335)
It is a breaking change. (09-top-level-files.md:339)
```

```
There are no plans to deprecate the original AutoGen anytime soon, and both versions will be actively maintained. (09-top-level-files.md:350)
```

```
pip install autogen-agentchat~=0.2 (09-top-level-files.md:368)
```

```
Yes, this is on the [roadmap](#roadmap). (09-top-level-files.md:373)
```

```
The team worked on this internally for some time to ensure alignment before moving work back to the open in October 2024. (09-top-level-files.md:395)
```

```
Use GitHub [Issues](https://github.com/microsoft/autogen/issues) for bug reports and feature requests. (09-top-level-files.md:399)
Use GitHub [Discussions](https://github.com/microsoft/autogen/discussions) for general questions and discussions. (09-top-level-files.md:400)
```

| Question | Answer given |
|---|---|
| What is 0.4? | Async messaging, distributed agents, modular design, cross-language, observability, typing; breaking change (09-top-level-files.md:334-339) |
| Who should use 0.4? | Experimental; early adopters; stable users should stay on 0.2 (09-top-level-files.md:354-356) |
| .NET SDKs? | Python SDKs further ahead; goal is parity; more languages later (09-top-level-files.md:385) |
| License/packages? | MIT remains; `pyautogen` PyPI releases blocked by ownership change; moving to multiple packages (09-top-level-files.md:414-417) |
| Discord? | Old Discord unusable; use GitHub Discussions or new discord at `https://aka.ms/autogen-discord` (09-top-level-files.md:404) |
| Forks? | Only `https://github.com/microsoft/autogen/` is official (09-top-level-files.md:408) |

## LICENSE-CODE — MIT terms
Covers the full 22-line MIT license text (09-top-level-files.md:424-448).

Verbatim excerpts:

```
MIT License (09-top-level-files.md:427)
    Copyright (c) Microsoft Corporation. (09-top-level-files.md:429)
    Permission is hereby granted, free of charge, to any person obtaining a copy (09-top-level-files.md:431)
    THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR (09-top-level-files.md:441)
    IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, (09-top-level-files.md:442)
```

## SECURITY.md — Microsoft vulnerability reporting
Covers the `V0.0.9` Microsoft security block, reporting routes, and disclosure policy (09-top-level-files.md:450-494).

Verbatim excerpts:

```
<!-- BEGIN MICROSOFT SECURITY.MD V0.0.9 BLOCK --> (09-top-level-files.md:453)
**Please do not report security vulnerabilities through public GitHub issues.** (09-top-level-files.md:463)
Microsoft follows the principle of [Coordinated Vulnerability Disclosure](https://aka.ms/security.md/cvd). (09-top-level-files.md:491)
<!-- END MICROSOFT SECURITY.MD BLOCK --> (09-top-level-files.md:493)
```

| Field | Value |
|---|---|
| Report portal | `https://msrc.microsoft.com/create-report` (09-top-level-files.md:465) |
| Email fallback | `secure@microsoft.com`, PGP available, 24-hour response target (09-top-level-files.md:467-469) |
| Required details | Issue type, file paths, tag/branch/commit, repro config/steps, PoC, impact (09-top-level-files.md:473-479) |
| Preferred language | English (09-top-level-files.md:487) |

## SUPPORT.md — issues vs. discussions
Covers the 18-line support policy (09-top-level-files.md:496-516).

Verbatim excerpts:

```
This project uses [GitHub Issues](https://github.com/microsoft/autogen/issues) (09-top-level-files.md:503)
to track bugs and feature requests. (09-top-level-files.md:504)
For help and questions about using this project, please use (09-top-level-files.md:508)
[GitHub Discussion](https://github.com/microsoft/autogen/discussions). (09-top-level-files.md:509)
Support for this project is limited to the resources listed above. (09-top-level-files.md:515)
```

## TRANSPARENCY_FAQS.md — Responsible AI disclosure
Covers intended uses, evaluation, limitations, and operational safeguards (09-top-level-files.md:518-578).

Verbatim excerpts:

```
AutoGen is a framework for simplifying the orchestration, optimization, and automation of LLM workflows. (09-top-level-files.md:524)
Please note that AutoGen is an open-source library under active development and intended for  use for research purposes. (09-top-level-files.md:538)
We performed testing for Responsible AI harm e.g., cross-domain prompt injection and all tests returned the expected results with no signs of jailbreak. (09-top-level-files.md:551)
We evaluated [a team of AutoGen agents](https://github.com/microsoft/autogen/tree/gaia_multiagent_v01_march_1st/samples/tools/autogenbench/scenarios/GAIA/Templates/Orchestrator) on the [GAIA benchmark](https://arxiv.org/abs/2311.12983), and got [SOTA results](https://huggingface.co/spaces/gaia-benchmark/leaderboard) as of March 1, 2024. (09-top-level-files.md:553)
```

| Safeguard | Guidance given |
|---|---|
| Code execution | Use Docker containers; prefer function calls over free-form code; customize environment (09-top-level-files.md:574) |
| Human involvement | Overseers give feedback; users confirm code before execution (09-top-level-files.md:575) |
| Agent modularity | Vary information access; add dedicated safeguard agent (09-top-level-files.md:576) |
| LLMs | Default GPT-4o inherits provider RAI filters; review OpenAI/Azure policies; add moderation/safety metaprompts (09-top-level-files.md:577) |

Limitations listed verbatim include `Data Biases`, `Lack of Contextual Understanding`, `Lack of Transparency`, `Content Harms`, `Inaccurate or ungrounded content`, and `Potential for Misuse`, plus multi-agent amplifications for privacy, accountability, trust, and code-execution security (09-top-level-files.md:557-571). No truncated files were noted in the chunk; all eight files are documented above.

**Covers:** `.gitattributes`, `.gitignore`, `codecov.yml`, `FAQ.md`, `LICENSE-CODE`, `SECURITY.md`, `SUPPORT.md`, `TRANSPARENCY_FAQS.md`
