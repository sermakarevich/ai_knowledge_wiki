[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Dify is an open-source LLM app development platform for going from prototype to production with AI workflow, RAG pipeline, agents, model management, and observability.
## Key points
- Dify is an open-source LLM app development platform combining AI workflow, RAG pipeline, agent capabilities, model management, and observability features (`README.md:70`).
- Observability integrations named out-of-box are Opik, Langfuse, and Arize Phoenix (`README.md:70`).
- Minimum system requirements before installing are CPU >= 2 Core and RAM >= 4 GiB (`README.md:76-79`).
- The easiest start path is Docker Compose v2.24.0 or later via `docker/docker-compose.yaml`, copying `.env.example` to `.env` and running `docker compose up -d` (`README.md:83-89`).
- After startup the dashboard is reached at `http://localhost/install` to begin initialization (`README.md:92`).
- Seven key features are listed: Workflow, comprehensive model support, Prompt IDE, RAG Pipeline, Agent, LLMOps, and Backend-as-a-Service (`README.md:106-126`).
- Three usage modes are offered: hosted Dify Cloud, self-hosted Community Edition, and Dify Enterprise with SSO/RBAC/SLAs (`README.md:132-140`).

---
## Positioning
Dify is an open-source LLM app development platform. Its intuitive interface combines AI workflow, RAG pipeline, agent capabilities, model management, observability features (including [Opik](https://www.comet.com/docs/opik/integrations/dify), [Langfuse](https://docs.langfuse.com), and [Arize Phoenix](https://docs.arize.com/phoenix)) and more, letting you quickly go from prototype to production (`README.md:70`).

## Quick start
Before installing Dify, minimum system requirements (`README.md:76-79`):

| Requirement | Minimum |
|---|---|
| CPU | >= 2 Core |
| RAM | >= 4 GiB |

The easiest way to start the Dify server is through [Docker Compose](docker/docker-compose.yaml) with Docker and Docker Compose v2.24.0 or later installed (`README.md:83`):

```bash
cd dify
cd docker
cp .env.example .env
docker compose up -d
```
(`README.md:85-90`)

After running, access the Dify dashboard at [http://localhost/install](http://localhost/install) and start the initialization process (`README.md:92`).

Seeking help: refer to the [FAQ](https://docs.dify.ai/getting-started/install-self-hosted/faqs) if setup fails; contributors should refer to the [guide to deploying from source code](https://docs.dify.ai/getting-started/install-self-hosted/local-source-code) (`README.md:98-100`).

## Key features
1. **Workflow**: Build and test powerful AI workflows on a visual canvas (`README.md:106-107`).
2. **Comprehensive model support**: Seamless integration with hundreds of proprietary / open-source LLMs from dozens of inference providers and self-hosted solutions, covering GPT, Mistral, Llama3, and any OpenAI API-compatible models (`README.md:109-110`).
3. **Prompt IDE**: Intuitive interface for crafting prompts, comparing model performance, and adding additional features such as text-to-speech to a chat-based app (`README.md:114-115`).
4. **RAG Pipeline**: Extensive RAG capabilities covering document ingestion to retrieval, with out-of-box support for text extraction from PDFs, PPTs, and other common document formats (`README.md:117-118`).
5. **Agent**: Autonomous agents with a sandbox of their own: they run commands, install software, and handle files to get open-ended tasks done; skills come from [Dify Marketplace](https://marketplace.dify.ai/?category=tool), MCP servers, or your own APIs, usable as a chat app or workflow step (`README.md:120`).
6. **LLMOps**: Monitor and analyze application logs and performance over time; improve prompts, datasets, and models based on production data and annotations (`README.md:122-123`).
7. **Backend-as-a-Service**: All of Dify's offerings come with corresponding APIs for integration into your own business logic (`README.md:125-126`).

## Using Dify (editions)

| Edition | Description |
|---|---|
| Cloud | Hosted [Dify Cloud](https://cloud.dify.ai); see [pricing page](https://dify.ai/pricing); support at `cloud@dify.ai` (`README.md:132-133`) |
| Self-hosting Community Edition | Run in your environment via the Quick start starter guide and [documentation](https://docs.dify.ai) (`README.md:135-137`) |
| Dify Enterprise | Self-hosting with SSO, RBAC Security and Enterprise Support SLAs via solution-representative form (`README.md:139-140`) |

## Advanced setup
For custom configuration, observability, and deployment options, see [Advanced Setup](docs/ADVANCED_SETUP.md) (`README.md:146`).

## Community and security
Contact channels (`README.md:154-157`):

- [GitHub Discussions](https://github.com/langgenius/dify/discussions)
- [GitHub Issues](https://github.com/langgenius/dify/issues) (read `CONTRIBUTING.md` first)
- [Discord](https://discord.gg/FngNHpbcY7)
- [X](https://x.com/dify_ai)

Report vulnerabilities privately through GitHub Security Advisories per `SECURITY.md`; do not disclose them in public issues, discussions, or pull requests (`README.md:163`).

## Macro components
Top-level macro-component inventory listed in the chunk (`README.md:165-186`):

- `.agents/`, `.claude/`, `.devcontainer/`, `.github/`, `.vite-hooks/`
- `api/`, `cli/`, `dev/`, `dify-agent/`, `dify-agent-runtime/`, `docker/`, `docs/`, `e2e/`
- `packages/`, `scripts/`, `sdks/`, `skills/`, `web/`, `top-level-files/`

No truncated files were noted in this chunk.

**Covers:** `README.md`, `docker/docker-compose.yaml`, `docs/ADVANCED_SETUP.md`, top-level macro-component inventory (`.agents/`, `.claude/`, `.devcontainer/`, `.github/`, `.vite-hooks/`, `api/`, `cli/`, `dev/`, `dify-agent/`, `dify-agent-runtime/`, `docker/`, `docs/`, `e2e/`, `packages/`, `scripts/`, `sdks/`, `skills/`, `web/`)
