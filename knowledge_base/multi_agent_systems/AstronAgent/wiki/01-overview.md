[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Astron Agent is an enterprise-grade, commercial-friendly Agentic Workflow development platform for orchestrating AI workflows, models, tools/MCP, RPA, and team collaboration into scalable production-ready agent apps (01-overview.md:30-31).
## Key points
- Astron Agent integrates AI workflow orchestration, model management, AI and MCP tool integration, RPA automation, and team collaboration in one platform (01-overview.md:30).
- The platform targets high-availability deployment so organizations can rapidly build scalable, production-ready intelligent agent applications (01-overview.md:31).
- Its enterprise rationale is stability from the iFLYTEK Astron Agent Platform core, native intelligent RPA for cross-system integration, deep model/tool compatibility with custom extensions, and Apache 2.0 commercial-friendly licensing (01-overview.md:36-39).
- Key capabilities are full-stack high-availability development/build/optimize/manage with one-click deployment, controllable RPA execution closing the loop "from decision to action", plug-and-play iFLYTEK Open Platform tools, and flexible API-to-on-premises-MaaS model access (01-overview.md:44-47).
- Quick start offers Docker Compose as the recommended path (`cd docker/astronAgent`, `cp .env.example .env`, `docker compose -f docker-compose-with-auth.yaml up -d`) versus Helm for Kubernetes, which is still under development (01-overview.md:91-146).
- After Docker startup the chunk documents Casdoor at `http://localhost:8000` (admin/`123`), the app frontend at `http://localhost/`, plus Astron Cloud at `https://agent.xfyun.cn` as a ready-to-use alternative (01-overview.md:128-135,157).
- The project is Apache 2.0 with free commercial use, lists enterprise adopters and community events/meetups, and is listed in the CNCF Landscape under AI agent/workflow orchestration (01-overview.md:51-82,193,198-204).
---
## Platform definition
> `Astron Agent is an **enterprise-grade, commercial-friendly** Agentic Workflow development platform that integrates AI workflow orchestration, model management, AI and MCP tool integration, RPA automation, and team collaboration features.` (01-overview.md:30)
> `The platform supports **high-availability** deployment, enabling organizations to rapidly build **scalable, production-ready** intelligent agent applications and establish their AI foundation for the future.` (01-overview.md:31)

Languages for the README surface (01-overview.md:23):

| Item | Value |
|---|---|
| Default | English |
| Translations | `docs/zh/README.md`, `docs/ja/README.md` |

## Why choose / key features
Verbatim enterprise claims (01-overview.md:36-39):

- **Stable and Reliable**: `Built on the same core technology as the iFLYTEK Astron Agent Platform, providing enterprise-grade reliability with a fully available high-availability version open source.`
- **Cross-System Integration**: `Natively integrates intelligent RPA, efficiently connecting internal and external enterprise systems, enabling seamless interaction between Agents and enterprise systems.`
- **Enterprise-Grade Open Ecosystem**: `Deeply compatible with various industry models and tools, supporting custom extensions and flexibly adapting to diverse enterprise scenarios.`
- **Business-Friendly**: `Released under the Apache 2.0 License, with no commercial restrictions, allowing free commercial use.`

Verbatim feature list (01-overview.md:44-47):

| Feature | Verbatim capability |
|---|---|
| Enterprise-Grade High Availability | `Full-stack capabilities for development, building, optimization, and management. Supports one-click deployment with strong reliability.` |
| Intelligent RPA Integration | `Enables cross-system process automation, empowering Agents with controllable execution to achieve a complete loop "from decision to action."` |
| Ready-to-Use Tool Ecosystem | `Integrates massive AI capabilities and tools from the [iFLYTEK Open Platform](https://www.xfyun.cn), validated by millions of developers, supporting plug-and-play integration without extra development.` |
| Flexible Large Model Support | `Offers diverse access methods, from rapid API-based model access and validation to one-click deployment of enterprise-level MaaS (Model as a Service) on-premises clusters, meeting needs of all scales.` |

## Quick start and deployment
Two deployment methods are offered `to meet different scenarios` (01-overview.md:87).

### Option 1: Docker Compose (Recommended for Quick Start)
Verbatim sequence (01-overview.md:93-122):

```bash
# Clone the repository
git clone https://github.com/iflytek/astron-agent.git

# Navigate to the Docker deployment directory
cd docker/astronAgent

# Copy environment configuration
cp .env.example .env

# Configure environment variables
vim .env
```

| Parameter | Exact value in chunk |
|---|---|
| Repo URL | `https://github.com/iflytek/astron-agent.git` |
| Deploy dir | `docker/astronAgent` |
| Env template | `.env.example` → `.env` |
| Env docs | `docs/DEPLOYMENT_GUIDE_WITH_AUTH.md#step-2-configure-astronagent-environment-variables` (01-overview.md:115) |
| Start command | `docker compose -f docker-compose-with-auth.yaml up -d` (01-overview.md:121) |

### Service access addresses
Verbatim after-startup map (01-overview.md:128-135):

| Service | Address / credential |
|---|---|
| Casdoor Admin Interface | `http://localhost:8000` |
| Application Frontend (nginx proxy) | `http://localhost/` |
| Default Casdoor login | username: `admin`, password: `123` |

### Option 2: Helm (For Kubernetes Environments)
> `🚧 **Note**: Helm charts are currently under development. Stay tuned for updates!` (01-overview.md:141)

```bash
# helm install astron-agent astron-agent/astron-agent
``` (01-overview.md:144-146)

Full deployment details are delegated to `docs/DEPLOYMENT_GUIDE_WITH_AUTH.md` (01-overview.md:151).

## Cloud, docs, and support
- **Astron Cloud:** `Astron Cloud provides a ready-to-use environment for creating and managing Agents. Get quick access at [https://agent.xfyun.cn](https://agent.xfyun.cn).` (01-overview.md:157)
- **Using Guide:** `https://www.xfyun.cn/doc/spark/Agent03-%E5%BC%80%E5%8F%91%E6%8C%87%E5%8D%97.html` (01-overview.md:159)
- Documentation index (01-overview.md:165-174):

| Label | Target |
|---|---|
| Integration Guide | `docs/guide/integration.md` |
| Deployment Guide | `docs/DEPLOYMENT_GUIDE.md` |
| Configuration | `docs/CONFIGURATION.md` |
| Quick Start / Development Guide / Best Practices / Use Cases / FAQ | `https://www.xfyun.cn/doc/spark/...` links |
| Tutorial | Feishu wiki link |
| Open Source Workflows | `https://awesome-astron-workflow.dev/#workflows` |

- Support channels are `GitHub Discussions`, `Issues`, Discord invite `https://discord.gg/YgG2v9NEMH`, and a WeChat Work Group QR at `./docs/imgs/WeCom_Group.png` (01-overview.md:180-186).
- License: `This project is licensed under the [Apache 2.0 License](LICENSE), allowing free use, modification, distribution, and commercial use without any restrictions.` (01-overview.md:193)
- CNCF: `Astron Agent is listed in the [CNCF Landscape](https://landscape.cncf.io/?landscape=observability-and-analysis&group=ai-native&item=ai-agent--workflow-orchestration--astron-agent).` (01-overview.md:203-204)

## Repo shape (macro components)
The chunk's macro-component inventory (01-overview.md:206-219):

- `.gemini/`
- `.github/`
- `console/`
- `core/`
- `docker/`
- `docs/`
- `examples/`
- `faq/`
- `helm/`
- `makefiles/`
- `website/`
- `top-level-files/`

No truncated-file notice appears in this chunk, so no cut files are reported.

**Covers:** `README.md` (platform definition, enterprise rationale, features, adopters/events, Docker Compose/Helm quick start, service addresses, cloud/docs/support/license as captured in `chunks/01-overview.md:1-204`); repo top-level inventory in `chunks/01-overview.md:206-219`
