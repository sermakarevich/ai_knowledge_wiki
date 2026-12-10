[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .cursor
**In one sentence:** The `.cursor` component configures Cursor editor behavior for Langflow via a Docusaurus documentation rule and a Biome configuration pointer.
## Key points
- Scopes the `docs_development` rule to documentation paths with `globs` for `docs/**/*.{md,mdx}`, `docs/**/*.{js,jsx,ts,tsx}`, `docs/package*.json`, `docs/docusaurus.config.js`, `docs/sidebars.js`, and `docs/static/**/*`, with `alwaysApply: false` (`.cursor/rules/docs_development.mdc:3-10`).
- Declares the documentation stack as Node.js `v22.12 LTS`, `npm`, and `Docusaurus v3` (`.cursor/rules/docs_development.mdc:22-25`).
- Defines the `cd docs` dev-service workflow (`npm install`, `npm run start`, auto-reload, `http://localhost:3000/`) grounded in the `docs/` source directory (`.cursor/rules/docs_development.mdc:28-35`).
- Prescribes the `docs/` directory layout, including `docs/docs/` content subtrees (`agents/`, `get-started/`, `tutorials/`, `components/`, `flows/`, `deployment/`, `develop/`, `support/`, `contributing/`, `api-reference/`, `_partial-*.mdx`) plus `src/`, `static/`, `sidebars.js`, `docusaurus.config.js`, and `package.json` (`.cursor/rules/docs_development.mdc:42-61`).
- Enforces MDX writing conventions: frontmatter with only `title` and `slug` and no duplicate `# h1`, standard imports (`Icon`, `Tabs`, `TabItem`, partials), `:::tip` / `:::warning` / `:::danger` admonitions, and images in `static/img/` with descriptive alt text (`.cursor/rules/docs_development.mdc:68-77`, `.cursor/rules/docs_development.mdc:82-89`, `.cursor/rules/docs_development.mdc:93-105`, `.cursor/rules/docs_development.mdc:109-112`).
- Supplies copy-paste templates for Component pages (one-sentence description, use-in-flow steps, `| Name | Type | Description |` parameter table) and API pages (`POST /api/v1/endpoint`, request-body table, `curl` example) (`.cursor/rules/docs_development.mdc:120-139`, `.cursor/rules/docs_development.mdc:143-166`).
- Requires `npm run build` / `npm run serve` verification, `make api_examples_local` and `make api_examples_local_syntax` checks, accuracy/completeness/clarity/navigation review, current screenshots, sentence-case headers, second-person present-tense voice, and `Langflow` / `Component` / `Flow` / `API` / `JSON` terminology (`.cursor/rules/docs_development.mdc:174-195`, `.cursor/rules/docs_development.mdc:203-218`).
- Routes production documentation changes through pull requests to the **release branch** (not `main`), with build artifacts in `build/` served via CDN, and points the editor's Biome integration at `src/frontend/biome.json` via `biome.configurationPath` (`.cursor/rules/docs_development.mdc:232-236`, `.cursor/settings.json:2`).
---
## Rules — docs development guideline
Rule frontmatter declares when the guideline applies (`.cursor/rules/docs_development.mdc:1-10`):

```
---
description: "Guidelines for developing and maintaining Langflow documentation using Docusaurus, including content structure, style, and deployment processes."
globs:
  - "docs/**/*.{md,mdx}"
  - "docs/**/*.{js,jsx,ts,tsx}"
  - "docs/package*.json"
  - "docs/docusaurus.config.js"
  - "docs/sidebars.js"
  - "docs/static/**/*"
alwaysApply: false
---
```

| Field | Value |
|---|---|
| `description` | `"Guidelines for developing and maintaining Langflow documentation using Docusaurus, including content structure, style, and deployment processes."` |
| `globs` | `"docs/**/*.{md,mdx}"`, `"docs/**/*.{js,jsx,ts,tsx}"`, `"docs/package*.json"`, `"docs/docusaurus.config.js"`, `"docs/sidebars.js"`, `"docs/static/**/*"` |
| `alwaysApply` | `false` |

Environment prerequisites are exact strings (`.cursor/rules/docs_development.mdc:22-25`):

| Requirement | Value |
|---|---|
| **Node.js** | `v22.12 LTS` for runtime |
| **Package Manager** | `npm` for dependency management |
| **Documentation Framework** | `Docusaurus v3` |

Dev-service workflow (`.cursor/rules/docs_development.mdc:28-35`):

```bash
cd docs
npm install       # Install dependencies
npm run start     # Start dev server
```

- Auto-reloads on documentation changes, served at `http://localhost:3000/`, with documentation source `docs/` (`.cursor/rules/docs_development.mdc:33-35`).

Documented directory layout (`.cursor/rules/docs_development.mdc:42-61`):

```
docs/
├── docs/                    # Main documentation content
│   ├── agents/              # Agent and MCP guides
│   ├── get-started/         # Getting started guides
│   ├── tutorials/          # Langflow tutorials
│   ├── components/          # Component documentation
│   ├── flows/               # Guides to build, run, and test flows
│   ├── deployment/          # Guides for deploying and hosting a Langflow server
│   ├── develop/             # Guides for developing apps with Langflow
│   ├── support/             # Help and release notes
│   ├── contributing/        # Contribution guidelines
│   ├── api-reference/       # API documentation
│   └── _partial-*.mdx       # Shared content partials (imported by other pages)
├── src/                     # Custom React components
├── static/                  # Static assets (images, etc.)
├── sidebars.js              # Sidebar configuration
├── docusaurus.config.js     # Main configuration
└── package.json             # Dependencies
```

Writing conventions require every `.mdx` file to use only `title` and `slug`, with the `title` value serving as the page heading and no duplicate `# h1` afterward (`.cursor/rules/docs_development.mdc:68-77`):

```
---
title: Page Title
slug: /page-slug
---
```

Standard MDX imports after frontmatter (`.cursor/rules/docs_development.mdc:82-87`):

```
import Icon from "@site/src/components/icon";
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';
import SomePartial from '@site/docs/_partial-some-content.mdx';
```

Icon and partial usage: `<Icon name="IconName" aria-hidden="true" />` always includes `aria-hidden="true"` with the button name bolded next to it (e.g. `<Icon name="Play" aria-hidden="true" /> **Run**`), and `<SomePartial />` embeds shared content partials (`.cursor/rules/docs_development.mdc:89-90`).

Admonitions (`.cursor/rules/docs_development.mdc:93-105`):

```
:::tip
Use for helpful tips.
:::

:::warning
Use for potential issues.
:::

:::danger
Use for critical warnings.
:::
```

Images use `![Descriptive alt text](/img/some-image.png)` with files in `static/img/` and descriptive alt text (`.cursor/rules/docs_development.mdc:109-112`).

Component page template (`.cursor/rules/docs_development.mdc:120-139`):

```
---
title: Component Name
slug: /component-name
---

import Icon from "@site/src/components/icon";

One-sentence description of what the component does.

## Use the Component Name component in a flow

Step-by-step instructions for using the component.

## Component Name parameters

| Name | Type | Description |
|------|------|-------------|
| `input_name` | MessageTextInput | Description of the input. |
| `output_name` | Message | Description of the output. |
```

API page template (`.cursor/rules/docs_development.mdc:143-166`):

```
---
title: API Endpoint Name
slug: /api-endpoint-name
---

## Endpoint

`POST /api/v1/endpoint`

## Request body

| Parameter | Type | Description |
|-----------|------|-------------|
| `param` | string | Description. |

## Example

```bash
curl -X POST http://localhost:7860/api/v1/endpoint \
  -H "Authorization: Bearer your-token" \
  -H "Content-Type: application/json" \
  -d '{"param": "value"}'
```
```

Testing, review, and style checks use these exact commands and criteria (`.cursor/rules/docs_development.mdc:174-183`, `.cursor/rules/docs_development.mdc:185-195`):

```bash
cd docs
npm run build     # Build static site
npm run serve     # Serve built site locally
```

```bash
make api_examples_local          # Run API sample files against a local Langflow server
make api_examples_local_syntax   # Syntax-check API sample files without executing them
```

| Check | Rule |
|---|---|
| **Accuracy** | Verify all code examples work |
| **Completeness** | Ensure all features are documented |
| **Clarity** | Review for clear, concise language |
| **Navigation** | Test sidebar and cross-references |
| Screenshots | Keep up-to-date with current UI; consistent browser/OS; highlight relevant UI elements; descriptive file names |

Style rules prescribe professional-but-approachable tone, second-person (`"you"`) voice, present tense, short scannable paragraphs, sentence-case headers, inline code with `backticks`, **bold** for UI elements, *italic* for emphasis, parallel-structure lists, and capitalizations `Langflow`, `Component`, `Flow`, `API`, `JSON` (`.cursor/rules/docs_development.mdc:203-218`).

Deployment and checklist require local `npm run build` / `npm run serve` testing, PRs to the **release branch** (not directly to `main`), `build/` artifacts served via CDN, and checklist items covering `npm run start`, markdown conventions, tested code examples, alt text, functional internal links, updated sidebar navigation, style-guide compliance, current screenshots, cross-references, successful `npm run build`, and release-branch targeting (`.cursor/rules/docs_development.mdc:226-236`, `.cursor/rules/docs_development.mdc:240-250`).

## Editor settings
`settings.json` contains one configuration key (`.cursor/settings.json:1-3`):

```json
{
  "biome.configurationPath": "src/frontend/biome.json"
}
```

| Key | Value |
|---|---|
| `biome.configurationPath` | `"src/frontend/biome.json"` |

**Covers:** `.cursor/rules/docs_development.mdc`, `.cursor/settings.json`
