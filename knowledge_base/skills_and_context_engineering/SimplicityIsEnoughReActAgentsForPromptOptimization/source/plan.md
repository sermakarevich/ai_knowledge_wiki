# Plan — Simplicity is Enough: ReAct Agents for Prompt Optimization

Source chunks: 22 (from `chunks.json` index/slug/title list only; bodies not read).
Target wiki pages live in `wiki/` as `NN-<kebab-topic>.md`.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-simplicity-is-enough-react-agents-for | 01-reapo-overview-and-claims.md | Paper thesis: ReAPO ReAct-loop optimizer, sufficiency claim, contributions |
| 02-2-2-related-work-adapting-llms | 02-related-work-prompt-optimization.md | Related work: single-prompt, multi-stage/compound, and agentic optimization |
| 03-figure-2-overview-of-reapo-left | 03-reapo-method-react-loop.md | ReAPO method: problem formulation, ReAct loop, tool interface, protocol |
| 04-cost-wall-time-min-2-3-22 | 04-cost-efficiency-results.md | Efficiency results: rollouts, tokens, API cost, wall-time vs GEPA |
| 05-breakdowns-execution-traces-or-failure-diagnosti | 05-results-analysis-ablation.md | Results-Analysis ablation: traces/diagnostics vs score-only on public benchmarks |
| 06-11-openai-gpt-5-system-card-technical | 06-references-and-model-cards.md | References tail: GPT-5 system card and cited frontier-model sources |
| 07-c-qwen3-5-9b-on-enterprise-agentic-tasks | 07-open-source-enterprise-agentic-tasks.md | Qwen3.5-9B as optimizer/system on enterprise agentic tasks |
| 08-selection-on-the-training-split-and | 08-selection-and-generalization.md | Train-split selection, validation regime, and test generalization |
| 09-schema-input-denialcode-str-remittancecode-str | 09-claim-history-task-schema.md | Enterprise Claim History task schema (denial/remittance inputs) |
| 10-tools-available | 10-agent-tool-interface.md | MCP tool inventory available to the optimizer agent |
| 11-rules | 11-optimization-protocol-rules.md | Skill-prompt rules: evaluation, accept/revert, error attribution |
| 12-rounds-1-n-optimization | 12-optimization-rounds-loop.md | Round structure 1..N: evaluate, revise, re-evaluate loop |
| 13-rules | 13-prompt-revision-rules.md | Prompt-revision rules: anti-memorization and transferability constraints |
| 14-what-to-include-examples-of-good | 14-prompt-content-guidelines.md | What to include in optimized prompts, with good-example patterns |
| 15-general-instructions-output-only-the | 15-general-output-instructions.md | General output instructions for optimized system prompts |
| 16-f-additional-helpful-identities-and-facts | 16-math-identities-and-facts.md | Math appendix: helpful identities and facts for reasoning tasks |
| 17-generate-response-module-strict-instruction-foll | 17-response-module-instruction-following.md | generate_response module: strict instruction-following behavior |
| 18-craft-redacted-request-you-are-preparing-a-priva | 18-privacy-preserving-request-module.md | craft_redacted_request module: privacy-preserving delegation (PUPA) |
| 19-examples-for-style-adapt-as-needed | 19-prompt-examples-style.md | Worked prompt examples for style and adaptation |
| 20-your-task-search-historical-claim | 20-historical-claim-search-task.md | Historical claim-search task: enterprise lookup workflow |
| 21-3-scheduling-behavior | 21-scheduling-behavior.md | Meeting-management scheduling behavior rules |
| 22-4-output-format | 22-output-format-spec.md | Output-format specification for agent answers |
