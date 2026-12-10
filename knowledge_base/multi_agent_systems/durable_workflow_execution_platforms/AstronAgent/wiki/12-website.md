[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Website
**In one sentence:** The `website/` directory is a retained historical static landing page for Astron Agent, while the live docs site is now built from `docs/` with VitePress and published via GitHub Pages and Vercel.
## Key points
- `website/` is explicitly described as "历史保留的静态站点源码" (historically retained static site source), not the current live site source (website/README.md:3).
- The live site `https://iflytek.github.io/astron-agent/` is built from the `docs/` directory with VitePress (website/README.md:5).
- GitHub Pages publishing is driven by `.github/workflows/deploy-pages.yml`, triggered on `main`/`master` `docs/` changes, building with `npm run docs:build` in `docs/` and publishing `docs/.vitepress/dist` with `DOCS_BASE=/astron-agent/` (website/README.md:16-21).
- First-time Pages setup requires confirming `Settings -> Pages` uses `Build and deployment` with `GitHub Actions` (website/README.md:23-27).
- Root `vercel.json` reuses `docs/.vitepress/dist` as the static output directory with `Framework Preset Other` and repo root as Root Directory (website/README.md:30-36).
- `website/index.html` is a Chinese (`zh-CN`) single-page marketing site with hero, features, architecture, quickstart, resources, community, and footer sections plus nav anchors `#features`, `#architecture`, `#quickstart`, `#resources` (website/index.html:2,21-30).
- `website/script.js` adds a scroll-reveal effect by tagging content selectors with `reveal` and using an `IntersectionObserver` with `threshold: 0.12` to add `reveal-visible` once and unobserve (website/script.js:1-28).
- `website/styles.css` implements a dark theme (`color-scheme: dark`, `--bg: #07111f`) with grid layouts for hero, features, architecture, quickstart, resources, and community, collapsing to single-column at `1024px` and adjusting nav/footer at `760px` (website/styles.css:1-13,373-375).
---
## README — retained site and publishing
The README defines the four retained files (website/README.md:7-12):

```text
- `index.html`：官网首页
- `styles.css`：样式文件
- `script.js`：轻量交互脚本
- `assets/`：站点图片与 Logo
```

Current publishing (website/README.md:16-21):

| Item | Value |
|---|---|
| Workflow | `.github/workflows/deploy-pages.yml` |
| Trigger | `main` or `master` branch, `docs/` content update |
| Build command (in `docs/`) | `npm run docs:build` |
| Publish directory | `docs/.vitepress/dist` |
| Build injection | `DOCS_BASE=/astron-agent/` |

Vercel (website/README.md:30-36):

| Item | Value |
|---|---|
| Config file | repo-root `vercel.json` |
| Output directory | `docs/.vitepress/dist` |
| Framework Preset | `Other` |
| Root Directory | repository root |

Local preview of the current docs site (website/README.md:41-44):

```bash
npm install
npm run docs:dev
```

## index.html — landing page structure
Document head declares Chinese locale, title, description, Inter font, and local stylesheet (website/index.html:2,6,9-17):

```html
<html lang="zh-CN">
<title>Astron Agent | 企业级 Agentic Workflow 平台</title>
<meta
  name="description"
  content="Astron Agent 是企业级、商业友好的 Agentic Workflow 开发平台，融合 AI 工作流编排、模型管理、MCP 与工具集成、RPA 自动化与团队协作能力。"
>
<link rel="stylesheet" href="./styles.css">
```

Nav brand and anchors (website/index.html:21-30):

```html
<a class="brand" href="#top">
  <img src="./assets/logo.svg" alt="Astron Agent logo">
  <span>Astron Agent</span>
</a>
<a href="#features">能力亮点</a>
<a href="#architecture">平台架构</a>
<a href="#quickstart">快速开始</a>
<a href="#resources">资源入口</a>
```

Hero copy and calls-to-action (website/index.html:37-45):

```html
<span class="eyebrow">Open Source · Apache 2.0 · Enterprise Ready</span>
<h1>构建面向企业落地的<br>Agentic Workflow 平台</h1>
<a class="button button-primary" href="https://github.com/iflytek/astron-agent" target="_blank" rel="noreferrer">查看源码</a>
<a class="button button-secondary" href="https://agent.xfyun.cn" target="_blank" rel="noreferrer">体验 Astron Cloud</a>
```

Hero metrics row (website/index.html:47-59):

| Metric | Subtext |
|---|---|
| 企业级高可用 | 支持面向生产环境的部署与运维 |
| MCP + RPA | 实现从决策到动作的执行闭环 |
| 多语言微服务 | 覆盖前端、Java、Python、Go 核心能力 |

Feature grid — six cards (website/index.html:79-103): 企业级高可用, 灵活模型接入, 工具与 MCP 生态, 原生 RPA 融合, 商业友好开源 (Apache 2.0), 多模块协同架构.

Architecture section shows two media cards referencing `./assets/arch.png` (总体架构) and `./assets/structure-zh.png` (模块结构, React + TypeScript / Java Spring Boot / Python FastAPI / Go) (website/index.html:114-129).

Quickstart — two steps (website/index.html:143-151):

```bash
git clone https://github.com/iflytek/astron-agent.git
cd astron-agent/docker/astronAgent
cp .env.example .env
```

```bash
docker compose -f docker-compose-with-auth.yaml up -d
```

Default entry noted as `http://localhost/` with Casdoor admin at `http://localhost:8000` (website/index.html:150).

Resources grid links to `docs/zh/DEPLOYMENT_GUIDE.md`, `docs/zh/CONFIGURATION.md`, `FAQ.md`, and `discussions` (website/index.html:164-180). Community section links to `issues` / `discussions` and embeds `./assets/wecom-group.png` (website/index.html:191-197). Footer links to GitHub, `https://agent.xfyun.cn` (Astron Cloud), and the xfyun Spark Agent quickstart doc page (website/index.html:209-212).

## script.js — scroll-reveal interaction
Full logic is 28 lines (website/script.js:1-28):

```js
const revealTargets = document.querySelectorAll(
  ".section-heading, .card, .media-card, .code-card, .resource-card, .community-card, .hero-metrics li"
);

revealTargets.forEach((element) => {
  element.classList.add("reveal");
});

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) {
        return;
      }

      entry.target.classList.add("reveal-visible");
      observer.unobserve(entry.target);
    });
  },
  {
    threshold: 0.12,
  }
);

revealTargets.forEach((element) => {
  observer.observe(element);
});
```

## styles.css — theme and layout
Dark-theme tokens (website/styles.css:1-13):

```css
:root {
  color-scheme: dark;
  --bg: #07111f;
  --bg-elevated: rgba(12, 24, 43, 0.75);
  --panel: rgba(11, 23, 42, 0.92);
  --panel-strong: #0f1d33;
  --text: #f3f7ff;
  --muted: #b8c5dd;
  --line: rgba(164, 188, 255, 0.18);
  --primary: #5da8ff;
  --primary-strong: #2f7dff;
  --accent: #66f0cf;
}
```

Key layout rules:

| Selector | Rule |
|---|---|
| `body` | `Inter`, `PingFang SC`, `Microsoft YaHei` stack over radial + linear dark gradient (website/styles.css:28-36) |
| `.hero-main` | `grid-template-columns: minmax(0, 1.08fr) minmax(0, 0.92fr)` (website/styles.css:97-103) |
| `.feature-grid, .resource-grid` | 3-column grid (website/styles.css:249-254) |
| `.architecture-grid, .quickstart-grid` | 2-column grids (website/styles.css:269-293) |
| `.code-card pre` | `#06101d` background with `SFMono-Regular, Consolas` code (website/styles.css:299-312) |
| `.reveal` / `.reveal-visible` | `opacity: 0; translateY(24px)` → `opacity: 1; translateY(0)` with `0.6s` transition (website/styles.css:362-371) |
| `@media (max-width: 1024px)` | hero, community, feature, resource, quickstart, architecture grids collapse to `1fr` (website/styles.css:373-386) |
| `@media (max-width: 760px)` | nav and footer stack vertically; section padding `72px 0` (website/styles.css:388-415) |

**Covers:** `website/README.md`, `website/index.html`, `website/script.js`, `website/styles.css`
