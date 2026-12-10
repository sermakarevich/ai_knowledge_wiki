[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Pillar B: Online Evaluations — "The Monitor"
**In one sentence:** monday Service complements static offline evals with LangSmith online multi-turn evaluators that score whole production conversation trajectories in real time, while managing the judges as version-controlled TypeScript code deployed via a CI/CD reconciliation loop.
## Key points
- Offline evals are static snapshots of synthetic or sanitized examples, so monday added Online Evaluations running on real production traces in real time to capture production unpredictability.
- Because their agent handles complex multi-turn dialogues, success is defined by the entire conversation trajectory toward resolution, not by any single response.
- LangSmith's Multi-Turn Evaluator uses LLM-as-a-judge with custom prompts to grade the whole thread, measuring high-level outcomes like user satisfaction, tone, and goal resolution.
- The multi-turn setup went live quickly: a custom inactivity window marks when a session is "complete" and ready for evaluation, and a sampling rate balances data volume against LLM costs.
- Judges moved into the repo as structured TypeScript objects (Evaluations as Code), e.g. a `MultiSignalEvaluationPrompt` named `conversation-analysis` on `gpt-5.2-pro` with high reasoning effort, so they get version control, peer review, and CI/CD like production code.
- Code-based judges unlocked AI-IDE prompt refinement (Cursor, Claude Code) and offline evaluations of the judges themselves before they touch production traffic, aided by LangChain's Documentation MCP, LangSmith MCP, and LangChain Chat.
- A custom `yarn eval deploy` CLI in CI/CD keeps the repo as Source of Truth via a three-step Reconciliation Loop: Sync Prompts, Reconcile Rules, Prune zombie evaluations/prompts.
---
## Online, Multi-Turn Evaluations
**Covers:** Pillar B: Online Evaluations — "The Monitor" / Online, Multi-Turn Evaluations

| Fact | Detail from chunk |
|---|---|
| Offline evals | "often used to catch regressions in a controlled sandbox" but "essentially static snapshots of synthetic or sanitized examples" |
| Why online | "To capture the unpredictability of production, we needed Online Evaluations—running on real production traces in real-time." |
| Multi-turn success | "success is often not defined by a single response, but by the entire conversation trajectory" — how the agent guides the user toward a resolution over several turns |
| Mechanism | "LangSmith's Multi-Turn Evaluator, which leverages LLM-as-a-judge to score end-to-end threads"; custom prompts grade the entire conversation trajectory instead of individual runs in isolation |
| Outcomes scored | "user satisfaction, tone, and goal resolution" |
| Speed to live | "What's most impressive is how quickly we were able to go live. The LangSmith platform makes the multi-turn setup incredibly intuitive" |
| Controls | Custom inactivity window to pinpoint exactly when a session is "complete" and ready for evaluation; sampling rate to balance data volume with LLM costs |

## Evaluations as Code (EaC)
**Covers:** Pillar B / Evaluations as Code (EaC)

> "As we moved from prototype to production, we wanted to manage our 'judges' with the same standards we apply to any other production code: version control, peer reviews, and automated CI/CD pipelines."

> "To achieve this, we moved the source of truth into our repository, defining our 'judges' as structured TypeScript objects."

Judge definition (verbatim, `conversation-analysis.ts`):

```ts
export const conversationAnalysis = new MultiSignalEvaluationPrompt({
  name: 'conversation-analysis',
  variables: ['all_messages'],
  modelConfig: { model: 'gpt-5.2-pro', reasoning: { effort: 'high' } },
  extractionFields: [
    new ExtractionField({ key: 'human_handoff', type: 'boolean', includeComment: true }),
    new ExtractionField({ key: 'meaningful_interaction', type: 'boolean', includeComment: true }),
    new ExtractionField({ key: 'is_automated_resolution', type: 'boolean', includeComment: true }),
    // ... additional atomic signals
  ],
  systemPrompt: `You are an expert conversation analyst...`,
  humanPrompt: `Analyze the following conversation:

<conversation>

{{{all_messages}}}

</conversation>`,
});
```

| Capability unlocked | Detail from chunk |
|---|---|
| AI-IDE refinement | "leverage AI IDEs like Cursor and Claude Code to refine complex prompts directly within our primary workspace" |
| Pre-production judge testing | "write offline evaluations for our judges to ensure accuracy before they ever touch production traffic" |
| Migration aids | "LangChain's IDE integrations. We used the Documentation MCP to pull library context into our editor and the LangSmith MCP to fetch runs and feedback directly. The LangChain Chat was also a useful reference for clarifying specific implementation details." |

## Deployment
**Covers:** Pillar B / Deployment

> "To close the loop, we built a custom CLI command, yarn eval deploy, that runs in our CI/CD pipeline. This ensures our repository remains the absolute Source of Truth for our evaluation infrastructure."

> "When we merge a PR, our synchronization engine performs a three-step Reconciliation Loop:"

| Step | Action (verbatim) |
|---|---|
| 1. Sync Prompts | "Pushes TypeScript definitions to the LangSmith Prompt Registry." |
| 2. Reconcile Rules | "Compares local evaluations (rules) definitions against active production ones, updating or creating them automatically." |
| 3. Prune | "Identifies and deletes 'zombie' evaluations/prompts from the LS platform if these are no longer present in the codebase." |

## The Evolution of the Stack: Looking Ahead
**Covers:** Pillar B / The Evolution of the Stack: Looking Ahead

> "As our evaluation logic matured, we wanted to manage it with the same rigor as production code— version control, PR reviews, CI/CD. LangSmith's API-first architecture made this natural to implement, allowing our custom deployment pipeline to sync our TypeScript definitions directly to the LangSmith platform."

> "This gave us the best of both worlds: LangSmith's powerful evaluation infrastructure with our team's GitOps workflow. We expect this pattern to become even more common as the ecosystem matures, potentially evolving into standardized 'Evaluations as Infrastructure' tooling similar to Terraform modules."
