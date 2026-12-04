[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Activepieces is an open-source Zapier replacement for all-in-one AI automation built on an extensible type-safe TypeScript pieces framework.
## Key points
- Activepieces positions itself as "An open source replacement for Zapier" (01-overview.md:27) and "All-in-one AI automation designed to be **extensible** through a **type-safe** pieces framework written in **TypeScript**" (01-overview.md:58).
- Contributed pieces "become automatically available as MCP servers that you can use with LLMs through Claude Desktop, Cursor or Windsurf" (01-overview.md:59), claimed as the "Largest open source MCP toolkit" with "All our pieces (280+) are available as MCP" for the same LLMs/clients (01-overview.md:74).
- The ecosystem is open: "All pieces are open source and available on npmjs.com, **60% of the pieces are contributed by the community**" (01-overview.md:72), and integrations are "versioned and [published] directly to npmjs.com upon contribution" (01-overview.md:116).
- Pieces are "npm packages in TypeScript, offering full customization" including "**hot reloading** for **local** piece development on your machine" (01-overview.md:76), created via the TypeScript framework with instructions in the Contributor's Guide (01-overview.md:118).
- The builder ships Loops, Branches, Auto Retries, HTTP, Code with **NPM**, ASK AI in Code Piece, fully versioned flows, translations, customizable templates, and 200+ pieces (01-overview.md:96-105), plus native AI pieces / AI SDK agents (01-overview.md:80), Human-in-the-Loop delay/approval pieces (01-overview.md:86), and Chat/Form human-input triggers (01-overview.md:88).
- The repo is enterprise/security positioned: "Developers set up the tools, and anyone in the organization can use the no-code builder" with branding-to-control customization (01-overview.md:82), and "Self-hosted and network-gapped for maximum security and control over your data" (01-overview.md:84).
- The top-level layout lists 16 macro components: `.agents/`, `.claude/`, `.devcontainer/`, `.github/`, `.husky/`, `.verdaccio/`, `.zap/`, `benchmark/`, `brain/`, `deploy/`, `docs/`, `packages/`, `scripts/`, `smoke-test/`, `tools/`, `top-level-files/` (01-overview.md:176-191).
---
## Positioning
Verbatim (01-overview.md:27, 01-overview.md:58-59):
```html
An open source replacement for Zapier
```
```md
All-in-one AI automation designed to be **extensible** through a **type-safe** pieces framework written in **TypeScript**.
When you contribute pieces to Activepieces they become automatically available as MCP servers that you can use with LLMs through Claude Desktop, Cursor or Windsurf!
```

## Why Different
Verbatim claims (01-overview.md:68-88):
- "**💖 Loved by Everyone**: Intuitive interface and great experience for both technical and non-technical users with a quick learning curve." (01-overview.md:68)
- "**🌐 Open Ecosystem:** All pieces are open source and available on npmjs.com, **60% of the pieces are contributed by the community**." (01-overview.md:72)
- "**🛠️ Largest open source MCP toolkit**: All our pieces (280+) are available as MCP that you can use with LLMs on Claude Desktop, Cursor or Windsurf." (01-overview.md:74)
- "**🛠️  Pieces are written in Typescript**: Pieces are npm packages in TypeScript, offering full customization with the best developer experience, including **hot reloading** for **local** piece development on your machine. 😎" (01-overview.md:76)
- "**🤖 AI-First**: Native AI pieces let you experiment with various providers, or create your own agents using our AI SDK to help you build flows inside the builder." (01-overview.md:80)
- "**🏢 Enterprise-Ready**: Developers set up the tools, and anyone in the organization can use the no-code builder. Full customization from branding to control." (01-overview.md:82)
- "**🔒 Secure by Design**: Self-hosted and network-gapped for maximum security and control over your data." (01-overview.md:84)
- "**🧠 Human in the Loop**: Delay execution for a period of time or require approval. These are just pieces built on top of the piece framework, and you can build many pieces like that. 🎨" (01-overview.md:86)
- "**💻 Human Input Interfaces**: Built-in support for human input triggers like "Chat Interface" 💬 and "Form Interface" 📝" (01-overview.md:88)

## Builder Features
Checklist verbatim (01-overview.md:96-105):

| Feature | Status in chunk |
|---|---|
| Loops | [x] (01-overview.md:96) |
| Branches | [x] (01-overview.md:97) |
| Auto Retries | [x] (01-overview.md:98) |
| HTTP | [x] (01-overview.md:99) |
| Code with **NPM** | [x] (01-overview.md:100) |
| ASK AI in Code Piece (Non technical user can clean data without knowing to code) | [x] (01-overview.md:101) |
| Flows are fully versioned. | [x] (01-overview.md:102) |
| Languages Translations | [x] (01-overview.md:103) |
| Customizable Templates | [x] (01-overview.md:104) |
| 200+ Pieces, check https://www.activepieces.com/pieces | [X] (01-overview.md:105) |

Note: "We release updates frequently. Check the product changelog for the latest features." (01-overview.md:107)

## Create Your Own Piece
- Scope example: "Activepieces supports integrations with Google Sheets, OpenAI, Discord, RSS, and over 200 other services." with a full list at https://www.activepieces.com/pieces "constantly expanding thanks to our community's contributions." (01-overview.md:114)
- Distribution: "As an **open ecosystem**, all integration source code is accessible in our repository. These integrations are versioned and [published](https://www.npmjs.com/search?q=%40activepieces) directly to npmjs.com upon contribution." (01-overview.md:116)
- Authoring: "You can easily create your own integration using our TypeScript framework. For detailed instructions, please refer to our [Contributor's Guide](https://www.activepieces.com/docs/build-pieces/building-pieces/overview)." (01-overview.md:118)

## Translations and Contributors
- Non-code contribution path: "Not into coding but still interested in contributing? Come join our [Discord](https://discord.gg/2jUXBKDdP8) and visit https://www.activepieces.com/docs/about/i18n for more information." (01-overview.md:130)
- Translation badges cover `fr`, `it`, `de`, `ja`, `pt-BR` (01-overview.md:132-141).
- Truncation note: the `## 🦫 Contributors` all-contributors table (01-overview.md:146-172) is cut mid-row at the `crazyTweek` entry (01-overview.md:172); no claims are made about contributors beyond the visible rows.

## Macro-component layout
Top-level inventory verbatim (01-overview.md:174-191):
```md
- .agents/
- .claude/
- .devcontainer/
- .github/
- .husky/
- .verdaccio/
- .zap/
- benchmark/
- brain/
- deploy/
- docs/
- packages/
- scripts/
- smoke-test/
- tools/
- top-level-files/
```

**Covers:** README purpose/positioning (`An open source replacement for Zapier`, AI-first automation, type-safe TypeScript pieces, MCP servers), `Why Different`, `Builder Features`, `Create Your Own Piece`, `Translations`/`Contributors`, top-level macro-component inventory (`.agents/`, `.claude/`, `.devcontainer/`, `.github/`, `.husky/`, `.verdaccio/`, `.zap/`, `benchmark/`, `brain/`, `deploy/`, `docs/`, `packages/`, `scripts/`, `smoke-test/`, `tools/`, `top-level-files/`)
