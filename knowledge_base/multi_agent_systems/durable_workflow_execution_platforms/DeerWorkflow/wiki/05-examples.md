[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` component provides two runnable agent-workflow demos — `blog-writer` and `deep-research` — that show how to combine deterministic orchestration (`phase`, `pipeline`, `parallel`) with `agent` judgment to produce a Markdown article and a self-contained HTML report.
## Key points
- `blog-writer` runs `Outline → Pipeline(Draft → Review) → Assembly`, drafting and reviewing each outline section independently so one failed section does not cancel the rest (examples/blog-writer/README.md:15-17, examples/blog-writer/README.md:57-58).
- `blog-writer` validates `topic`/`audience` with `trim()` and throws `TypeError("Blog Writer requires a topic and audience.")` on empty input, defaulting `tone` to `"clear, practical, and direct"` and `keywords` to `"none"` (examples/blog-writer/workflow.ts:38-45).
- `deep-research` runs `Discovery Search → Plan → Parallel Research → Synthesis → Present`, starting with a lightweight scoping search so the planner does not design angles from an uninformed prompt (examples/deep-research/README.md:10-16).
- `deep-research` fans out one research agent per planned angle via `parallel()`, maps failed branches to `null`, filters them out, and synthesizes only completed findings into dynamically designed 3–7 editorial sections (examples/deep-research/README.md:66-68, examples/deep-research/workflow.ts:231-260).
- Both examples support CLI (`deer-workflow run <workflow.ts> --input '<json>'`), server/automation print mode (`-p`/`--print` JSONL event stream on stdout, diagnostics on stderr), and programmatic `WorkflowRunner.run()` with `runner.dispose()` (examples/blog-writer/README.md:21-33, examples/deep-research/README.md:21-34).
- `deep-research` never overwrites existing files: filename collisions become `report-2.html`, `report-3.html`, and an explicit `outputPath` overrides the agent-proposed kebab-case filename (examples/deep-research/README.md:63-65, examples/deep-research/workflow.ts:344-348).
- `deep-research` returns compact metadata (`outputPath`, `format: "html"`, `sections`, `sources`, `presented`) instead of raw HTML, and the artifact is a polished self-contained HTML report with embedded CSS/JS needing no external assets (examples/deep-research/README.md:69-73, examples/deep-research/types.ts:89-105).
---
## Blog-writer (`examples/blog-writer/`)
Opinionated editorial pipeline: outline with schema, per-section draft→review `pipeline()`, then assembly.

Declared identity and observable plan:

```typescript
export const meta = {
  name: "blog-writer",
  description: "Outlines, drafts, reviews, and assembles a technical article.",
  phases: [
    { title: "Outline" },
    { title: "Draft and review" },
    { title: "Assembly" },
  ],
  exampleArgs: {
    topic: "Dynamic Workflow",
    audience: "Agent builders",
  },
};
```
(examples/blog-writer/workflow.ts:15-27)

Input/output types:

```typescript
export interface BlogWriterInput {
  readonly topic: string;
  readonly audience: string;
  readonly tone?: string;
  readonly keywords?: readonly string[];
}
export interface BlogOutline {
  readonly title: string;
  readonly sections: string[];
}
export interface BlogSection {
  readonly heading: string;
  readonly markdown: string;
}
export interface BlogArticle {
  readonly title: string;
  readonly summary: string;
  readonly markdown: string;
}
```
(examples/blog-writer/types.ts:4-53)

Input validation and defaults:

```typescript
const topic = args.topic.trim();
const audience = args.audience.trim();
if (!topic || !audience) {
  throw new TypeError("Blog Writer requires a topic and audience.");
}
const tone = args.tone?.trim() || "clear, practical, and direct";
const keywords = args.keywords?.join(", ") || "none";
```
(examples/blog-writer/workflow.ts:38-45)

Outline stage uses a `read-only` sandbox agent with a Codex-compatible schema requiring at least 3 sections:

```typescript
const outline = await agent<BlogOutline>(/* prompt */, {
  sandbox: "read-only",
  schema: {
    type: "object",
    properties: {
      title: { type: "string" },
      sections: { type: "array", minItems: 3, items: { type: "string" } },
    },
    required: ["title", "sections"],
    additionalProperties: false,
  },
});
```
(examples/blog-writer/workflow.ts:58-82)

Draft→review pipeline with shared section schema; failures survive as `null` and are filtered with a survival count:

```typescript
const sectionResults = await pipeline(
  outline.sections,
  async (sectionBrief) => { /* draft via agent<BlogSection> with sectionSchema */ },
  async (draft) => { /* demanding-editor review via agent<BlogSection> */ },
);
const sections = sectionResults.filter(
  (section): section is BlogSection => section !== null,
);
log(`> Pipeline complete: **${sections.length}/${outline.sections.length}** sections survived drafting and review.`);
```
(examples/blog-writer/workflow.ts:95-139)

```typescript
const sectionSchema = {
  type: "object",
  properties: {
    heading: { type: "string" },
    markdown: { type: "string" },
  },
  required: ["heading", "markdown"],
  additionalProperties: false,
};
```
(examples/blog-writer/workflow.ts:185-193)

Run table:

| Mode | Command / call | Behavior |
|---|---|---|
| CLI | `deer-workflow run ./examples/blog-writer/workflow.ts --input '{"topic":"…","audience":"…"}'` | Runs from repo root (examples/blog-writer/README.md:21-24) |
| Print/automation | `deer-workflow run ./examples/blog-writer/workflow.ts -p --input '…' > blog-events.jsonl` | `--print`/`-p` exposes JSONL Event Stream on stdout; disables TUI and suppresses separate article result; diagnostics stay on stderr (examples/blog-writer/README.md:26-36) |
| Programmatic | `new WorkflowRunner(); await runner.run("./examples/blog-writer/workflow.ts", { topic, audience, tone, keywords }); runner.dispose()` | Extra `tone` and `keywords` args accepted (examples/blog-writer/README.md:40-54) |

## Deep-research (`examples/deep-research/`)
Scoping → planning → parallel research → synthesis → presentation pipeline that writes and opens a sourced HTML report.

Declared identity and observable plan:

```typescript
export const meta = {
  name: "deep-research",
  description:
    "Scopes a question, researches independent angles, and synthesizes a sourced report.",
  phases: [
    { title: "Discover" },
    { title: "Plan" },
    { title: "Research" },
    { title: "Synthesis" },
    { title: "Present" },
  ],
  exampleArgs: {
    question: "How are Agent Skills and Dynamic Workflows evolving?",
  },
};
```
(examples/deep-research/workflow.ts:19-34)

Input/discovery/finding/report/result types (exact parameter names):

| Interface | Fields |
|---|---|
| `DeepResearchInput` | `question: string`, `angles?: readonly string[]`, `outputPath?: string` (examples/deep-research/types.ts:4-13) |
| `ResearchDiscovery` | `overview: string`, `keyFacts: string[]`, `ambiguities: string[]`, `sources: string[]` (examples/deep-research/types.ts:18-31) |
| `ResearchFinding` | `angle: string`, `summary: string`, `sources: string[]` (examples/deep-research/types.ts:36-45) |
| `DeepResearchSection` | `kicker`, `title`, `lede`, `paragraphs: string[]`, `keyPoints: string[]`, `sources: string[]` (examples/deep-research/types.ts:50-68) |
| `DeepResearchReport` | `title`, `executiveSummary`, `sections: DeepResearchSection[]`, `limitations: string[]` (examples/deep-research/types.ts:73-85) |
| `DeepResearchResult` | `outputPath: string`, `format: "html"`, `sections: number`, `sources: number`, `presented: boolean` (examples/deep-research/types.ts:90-105) |

Agent schemas enforced at each stage:

```typescript
export const researchDiscoverySchema = {
  type: "object",
  properties: {
    overview: { type: "string" },
    keyFacts: { type: "array", items: { type: "string" } },
    ambiguities: { type: "array", items: { type: "string" } },
    sources: { type: "array", items: { type: "string" } },
  },
  required: ["overview", "keyFacts", "ambiguities", "sources"],
  additionalProperties: false,
};
```
(examples/deep-research/workflow.ts:39-58)

```typescript
export const researchFindingSchema = {
  type: "object",
  properties: {
    angle: { type: "string" },
    summary: { type: "string" },
    sources: { type: "array", items: { type: "string" } },
  },
  required: ["angle", "summary", "sources"],
  additionalProperties: false,
};
```
(examples/deep-research/workflow.ts:63-75)

```typescript
export const deepResearchReportSchema = {
  type: "object",
  properties: {
    title: { type: "string" },
    executiveSummary: { type: "string" },
    sections: {
      type: "array",
      minItems: 3,
      maxItems: 7,
      /* items require kicker, title, lede, paragraphs, keyPoints, sources */
    },
    limitations: { type: "array", items: { type: "string" } },
  },
  required: ["title", "executiveSummary", "sections", "limitations"],
  additionalProperties: false,
};
```
(examples/deep-research/workflow.ts:80-126)

Plan stage merges agent-proposed angles with caller angles and resolves the output filename:

```typescript
const plan = await agent<{ angles: string[]; outputFileName: string }>(/* prompt */, {
  sandbox: "read-only",
  schema: {
    type: "object",
    properties: {
      angles: { type: "array", minItems: 3, maxItems: 6, items: { type: "string" } },
      outputFileName: { type: "string" },
    },
    required: ["angles", "outputFileName"],
    additionalProperties: false,
  },
});
const angles = [...new Set([...plan.angles, ...(args.angles ?? [])])];
const requestedOutputPath =
  args.outputPath?.trim() || normalizeProposedFileName(plan.outputFileName);
```
(examples/deep-research/workflow.ts:187-217)

Parallel research with `read-only` agents that must verify scoping context and return absolute source URLs; completion is counted as `findings.length/angles.length`:

```typescript
const researchResults = await parallel(
  angles.map((angle) => async () => {
    const finding = await agent<ResearchFinding>(/* angle + question + discovery */, {
      sandbox: "read-only",
      schema: researchFindingSchema,
    });
    return finding;
  }),
);
const findings = researchResults.filter(
  (finding): finding is ResearchFinding => finding !== null,
);
```
(examples/deep-research/workflow.ts:231-257)

Synthesis designs structure from evidence (no fixed template) and then renders, saves, counts unique sources, and presents:

```typescript
const report = await agent<DeepResearchReport>(/* lead-researcher synthesis prompt */, {
  sandbox: "read-only",
  schema: deepResearchReportSchema,
});
const html = renderHtmlReport(report, question);
const outputPath = await saveHtmlReport(html, requestedOutputPath);
const sourceCount = new Set(
  report.sections.flatMap((section) => section.sources),
).size;
```
(examples/deep-research/workflow.ts:272-300)

Collision-free save (`wx` exclusive open, `report-2.html` fallback) and filename sanitization:

```typescript
for (let number = 1; ; number += 1) {
  const candidate = resolve(
    directory,
    number === 1 ? `${name}${ext}` : `${name}-${number}${ext}`,
  );
  try {
    const file = await open(candidate, "wx");
    /* writeFile + close, then return candidate */
  } catch (cause) {
    if (isAlreadyExistsError(cause)) { continue; }
    throw cause;
  }
}
```
(examples/deep-research/workflow.ts:344-373)

```typescript
function normalizeProposedFileName(value: string): string {
  const proposed = basename(value.trim())
    .replaceAll(/[^a-zA-Z0-9._-]+/g, "-")
    .replaceAll(/^-+|-+$/g, "");
  if (!proposed) {
    return "./deep-research-report.html";
  }
  return extname(proposed).toLowerCase() === ".html"
    ? `./${proposed}`
    : `./${proposed}.html`;
}
```
(examples/deep-research/workflow.ts:376-386)

Presentation attempts a `Bun.spawn` OS opener, records `presented: true/false`, and on failure logs a manual-open message instead of throwing:

```typescript
export async function presentHtmlReport(outputPath: string): Promise<void> {
  const command = presentationCommand(outputPath);
  const subprocess = Bun.spawn(command, { stdout: "ignore", stderr: "pipe" });
  /* non-zero exitCode throws; caller catches, sets presented = false, logs reason */
}
return { outputPath, format: "html", sections: report.sections.length, sources: sourceCount, presented };
```
(examples/deep-research/workflow.ts:400-333)

Run table:

| Mode | Command / call | Behavior |
|---|---|---|
| CLI | `deer-workflow run ./examples/deep-research/workflow.ts --input '{"question":"…","outputPath":"./report.html"}'` then `open report.html` | Present phase auto-opens the report; explicit `open` is only a fallback (examples/deep-research/README.md:21-27) |
| Print/automation | `deer-workflow run ./examples/deep-research/workflow.ts -p --input '…' > research-events.jsonl` | HTML artifact still written/presented; print mode suppresses only the separate result record; stdout is one JSON event per line, stderr is diagnostics (examples/deep-research/README.md:29-40) |
| Programmatic | `await runner.run<{ outputPath: string }>("…/deep-research/workflow.ts", { question, outputPath })` | Returns `result.outputPath`; `runner.dispose()` in `finally` (examples/deep-research/README.md:42-60) |

Truncated source noted in chunk: the bodies of `understanding-chinas-neo-labs.html` (2187 lines, English sample report), `understanding-chinas-neo-labs.zh-CN.html` (1880 lines, Chinese sample report), and the tail of `examples/deep-research/workflow.ts` after `presentHtmlReport` (including `presentationCommand`, `renderHtmlReport`, and `formatError` implementations) were cut in the chunk, so their contents are not documented here.

**Covers:** `examples/blog-writer/README.md`, `examples/blog-writer/README.zh-CN.md`, `examples/blog-writer/types.ts`, `examples/blog-writer/workflow.ts`, `examples/deep-research/README.md`, `examples/deep-research/README.zh-CN.md`, `examples/deep-research/example-reports/understanding-chinas-neo-labs.html` (truncated), `examples/deep-research/example-reports/understanding-chinas-neo-labs.zh-CN.html` (truncated), `examples/deep-research/types.ts`, `examples/deep-research/workflow.ts` (tail truncated)
