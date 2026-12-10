> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .cursor
**In one sentence:** The `.cursor` component is a single always-applied IDE rule file that tells coding agents how to write and update Agency Swarm documentation.
## Key points
- The component consists of exactly one source file, `.cursor/rules/writing-docs.mdc` with 161 lines (`.cursor/rules/writing-docs.mdc:1`).
- The rule is always applied via frontmatter `alwaysApply: true` (`.cursor/rules/writing-docs.mdc:2`).
- Its primary goal is clarity for the target reader: show needed information with enough context to avoid confusion (`.cursor/rules/writing-docs.mdc:5`).
- It enforces concise conversational language readable by an 8th grader with full sentences and transitions where needed (`.cursor/rules/writing-docs.mdc:9-12`).
- It enforces action-first layout with code snippets at the top, essential context above code, and complex detail moved to the end (`.cursor/rules/writing-docs.mdc:13`).
- It provides separate workflows for updating existing pages versus writing new pages, including `docs/docs.json` registration and folder-structure matching (`.cursor/rules/writing-docs.mdc:121-142`).
- It standardizes Mintlify components and release-note style, plus a platform API reference note about staging versus production examples (`.cursor/rules/writing-docs.mdc:31-34,107-108,157-160`).
---
## Frontmatter and scope
Applies to `.cursor/rules/writing-docs.mdc` (`.cursor/rules/writing-docs.mdc:1`).

Verbatim frontmatter (`.cursor/rules/writing-docs.mdc:1-3`):

```md
---
alwaysApply: true
---
```

| Flag | Value | Effect (`.cursor/rules/writing-docs.mdc:2`) |
|---|---|---|
| `alwaysApply` | `true` | Rule is always applied to documentation work |

The stated goal is verbatim (`.cursor/rules/writing-docs.mdc:5`):

> When writing or improving documentation for Agency Swarm, your primary goal is clarity for the target reader: show the information they need to complete the task, with enough context to avoid confusion.

## Documentation writing rules
Covers `.cursor/rules/writing-docs.mdc:7-18` under heading `# Agency Swarm Documentation Writing Rules`.

Verbatim rules (`.cursor/rules/writing-docs.mdc:9-18`):

- Write documentation in an easy to understand conversational language.
- Use simple language and clear terms.
- Docs should be easily readable by an 8th grader.
- Be concise, but keep full sentences and transitions when they are needed for readability.
- Make documentation actionable. Place code snippets at the top so users can easily copy and paste them. Provide only essential context above the code. Move any complex or detailed explanations to the end of the page.
- The more important the information is, the higher it should be on the page.
- Highlight the important parts by using bold, components, etc.
- Hide complexity under tabs, dropdowns, etc.
- Split pages into sub pages if needed. Use ~150 visible lines as a readability target, not a hard limit. Collapsed content (for example accordions) does not count toward this target.

## Release notes rules
Covers `.cursor/rules/writing-docs.mdc:19-29`.

Verbatim intro (`.cursor/rules/writing-docs.mdc:21`):

> Use these rules for release notes so the intro stays readable and every claim stays tied to a shipped change.

| Rule (`.cursor/rules/writing-docs.mdc:23-29`) | Requirement |
|---|---|
| Non-technical intro first | Opening paragraph and each section intro in one or two sentences say what changed and why it matters in plain English |
| Grounded claims | Every phrase tied to a concrete change from repo or release diff; delete untieable phrases |
| Plain verbs | Prefer `start`, `open`, `run`, `set up`, `use`, `fix` |
| Avoid vague openers | Avoid `documented`, `surface`, `workflow`, `path`, `behavior` unless exact term required |
| Details in bullets | Bullets carry exact commands, APIs, models, limits, PR numbers, contributor names |
| Grouping | Group sections by reader value, not implementation layer |
| Internal changes | Do not present internal policy or agent-rule changes as public docs; label as internal maintenance and keep brief |

## Mintlify components reference
Covers `.cursor/rules/writing-docs.mdc:31-106`.

Intro verbatim (`.cursor/rules/writing-docs.mdc:33`):

> You can utilize various components from mintlify:

| Component (`.cursor/rules/writing-docs.mdc:35-106`) | Purpose and exact parameters |
|---|---|
| `Accordion` | Collapsible sections for optional content; exact params `title="Advanced Options"`, `defaultOpen={false}` |
| `Tabs` / `Tab` | Switch between examples; exact params `title="Python"`, `title="JavaScript"` |
| `Card` | Highlight links; exact params `title="Getting Started"`, `icon="rocket-launch"`, `href="/quickstart"` |
| `Steps` / `Step` | Sequential instructions; exact params `title="Install"`, `title="Configure"` |
| `CodeGroup` | Group related code examples |
| `ParamField` | API docs; exact params `param="name"`, `type="string"`, `required` |
| `ResponseField` | API docs; exact params `name="status"`, `type="string"` |

Verbatim excerpts (`.cursor/rules/writing-docs.mdc:39-51,60-74`):

```mdx
<Accordion title="Advanced Options" defaultOpen={false}>
  Content here
</Accordion>
```

```mdx
<Tabs>
  <Tab title="Python">Python code</Tab>
  <Tab title="JavaScript">JS code</Tab>
</Tabs>
```

```mdx
<Card title="Getting Started" icon="rocket-launch" href="/quickstart">
  Start building your first agency
</Card>
```

```mdx
<ParamField param="name" type="string" required>
  Parameter description
</ParamField>

<ResponseField name="status" type="string">
  Response field description
</ResponseField>
```

## Instructions — before starting, updating, writing new
Covers `.cursor/rules/writing-docs.mdc:108-146`.

### Before Starting (`.cursor/rules/writing-docs.mdc:110-119`)

Verbatim instruction (`.cursor/rules/writing-docs.mdc:112`):

> If style is unclear, review one or more of these examples:

| Example path (`.cursor/rules/writing-docs.mdc:114-118`) | Topic |
|---|---|
| `docs/core-framework/tools/overview.mdx` | Tools |
| `docs/core-framework/agents/overview.mdx` | Agents |
| `docs/core-framework/agencies/overview.mdx` | Agencies |
| `docs/core-framework/agencies/communication-flows.mdx` | Communication Flows |

Guidance note verbatim (`.cursor/rules/writing-docs.mdc:119`): `Use these examples as guidance, not strict templates.`

### Updating Existing Pages (`.cursor/rules/writing-docs.mdc:121-128`)

1. Analyze user feedback and determine sections to update; if feedback is large, create a to-do list and break it down (`.cursor/rules/writing-docs.mdc:123-124`).
2. Only update required parts with minimal changes; keep everything unaffected as is (`.cursor/rules/writing-docs.mdc:125`).
3. If asked to move the page, keep consistent folder and file structure matching `./docs/docs.json` (`.cursor/rules/writing-docs.mdc:126`).
4. Ask the user to review changes and provide feedback (`.cursor/rules/writing-docs.mdc:127`).

### Writing New Pages (`.cursor/rules/writing-docs.mdc:130-146`)

1. Analyze user information or code; if critical info missing, ask only minimum questions needed, e.g. use case, relevant files, example snippets, reason for feature, prerequisites (`.cursor/rules/writing-docs.mdc:132-138`).
2. Create a new page reference in `./docs/docs.json` in the appropriate group and sub group; ask for clarification if placement unclear; ensure `docs` folder structure matches `./docs/docs.json` (`.cursor/rules/writing-docs.mdc:140-142`).
3. Write page content using the same path, following all rules above (`.cursor/rules/writing-docs.mdc:143`).
4. Ask the user to review the page and implement adjustments per Updating Existing Pages (`.cursor/rules/writing-docs.mdc:144-145`).

## Additional notes, references and platform API
Covers `.cursor/rules/writing-docs.mdc:147-161`.

- `# Additional Notes` contains only a `-` placeholder bullet with no further content (`.cursor/rules/writing-docs.mdc:147-149`).
- References Mintlify Documentation at `https://www.mintlify.com/docs/llms.txt` for clarification about Mintlify components (`.cursor/rules/writing-docs.mdc:153`).
- Platform API reference rule verbatim (`.cursor/rules/writing-docs.mdc:157-160`): keep the public API reference aligned with the tested backend contract; use the verified staging server for unreleased API v2 examples and change it to production only after release; explain interruption recovery and member limits in the API integration subgroup without exposing internal deployment or billing implementation details.

**Covers:** `.cursor/rules/writing-docs.mdc`
