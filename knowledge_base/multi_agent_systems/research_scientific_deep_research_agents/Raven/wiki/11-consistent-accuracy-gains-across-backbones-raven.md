> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Consistent Accuracy Gains Across Backbones (Raven-Research, Raven-Code, Raven-Design)

**In one sentence:** Raven-Research beats the strongest baseline on all three shared backbones (by 6.6, 3.3 and 7.6 points) at comparable cost, and Raven-Code and Raven-Design extend the pattern to software engineering, database analysis and slide generation, with the largest gains on repository migration and on slides with GPT-5.6 Luna.

## Key points
- Raven-Research has the highest pooled accuracy on all three shared backbones, ahead of the strongest baseline by 6.6 (Qwen3.6-35B-A3B), 3.3 (Qwen3.5-397B-A17B) and 7.6 points (DeepSeek-V4-Flash).
- With DeepSeek-V4-Flash it reaches 69.3% on BrowseComp and 60.0% on Humanity's Last Exam, against at most 62.4% and 43.3% for the other two harnesses. DeepSeek-Harness leads by 3.4 points on xBench-DeepSearch, and all three exceed 86% on FRAMES.
- Exact McNemar tests give p < 0.02 for five of the six same-backbone comparisons. The exception is DeepSeek-Harness on Qwen3.5-397B-A17B (+3.3 points, p = 0.21).
- On DeepSeek-V4-Flash the mean cost is 0.0242 USD per question, between the two local baselines (0.0374 and 0.0211). It uses fewer input tokens (2.380M) and more output tokens (41.6k) than the baselines. It also beats three commercial services, which score 50.3% to 63.2%.
- Raven-Code has the top score in six of eight settings in Figure 16. On SWE-Refactor it is 9.5 points ahead with DeepSeek-V4-Flash and 3.0 points ahead with GPT-5.6 Luna.
- On SWE-bench Pro it solves 15 more of 731 tasks than Claude Code with Qwen3.8-27B (54.4 vs 52.4). On SWE-bench Verified it gains 0.6 points with DeepSeek-V4-Flash (3 tasks) and 1.2 points with Claude Opus 4.8 (6 tasks), out of 500.
- On DataAgentBench, Raven-Code with Claude Opus 5 reaches Pass@1 0.8762 and Pass@5 0.9097. On August 24, 2026 this was the highest Pass@1 among the entries shown.
- Raven-Design scores 80.2 (Claude Opus 5) and 72.9 (GPT-5.6 Luna) on PresentBench, against 78.3 and 52.4 for Claude Code. That is +1.9 and +20.5 points, and both scores beat every public leaderboard entry shown.

---

## Consistent accuracy gains across backbones (Raven-Research)
> "Raven-Research achieves the highest pooled accuracy with all three shared backbones, exceeding the strongest baseline by 6.6, 3.3, and 7.6 percentage points, respectively (Table 4)."

Table 4: DeepResearch Mixed. Accuracy is pooled over all questions. Input tokens (including cache reads), output tokens and cost are means per question. A dash means not measured.

| Backbone | System | Accuracy (%) | Input (M) | Output (k) | Cost (USD) |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B | MiroFlow | 47.7 | 1.493 | 11.3 | – |
| | DeepSeek-Harness | 49.7 | 4.587 | 16.2 | – |
| | Raven-Research | 56.3 | 1.706 | 30.0 | – |
| Qwen3.5-397B-A17B | MiroFlow | 48.0 | 1.799 | 15.3 | – |
| | DeepSeek-Harness | 56.0 | 0.679 | 6.6 | – |
| | Raven-Research | 59.3 | 1.837 | 7.6 | – |
| DeepSeek-V4-Flash | MiroFlow | 67.2 | 3.737 | 39.3 | 0.0374 |
| | DeepSeek-Harness | 68.9 | 2.975 | 31.8 | 0.0211 |
| | Raven-Research | 76.5 | 2.380 | 41.6 | 0.0242 |
| Commercial reference | MiroThinker-1.7 | 50.3 | ≈ 1.247 | ≈ 18.5 | 5.62 |
| | Perplexity Sonar Deep Research | 52.0 | – | 11.7 | 0.55 |
| | Gemini Deep Research (2604) | 63.2 | 1.178 | 97.0 | ≈ 1.67 |

Figure 15a (DeepSeek-V4-Flash, accuracy by source): Raven-Research gets 69.3% on BrowseComp and 60.0% on Humanity's Last Exam. The other two harnesses get at most 62.4% and 43.3%. The source says these larger margins account for an important part of the overall advantage. All three harnesses exceed 86% on FRAMES. DeepSeek-Harness leads Raven-Research by 3.4 points on xBench-DeepSearch. Raven-Research still has the strongest aggregate performance.

Figure 15b (paired gains of Raven-Research, pp): vs MiroFlow +8.6 (Qwen3.6-35B-A3B), +11.3 (Qwen3.5-397B-A17B), +9.3 (DeepSeek-V4-Flash). vs DeepSeek-Harness +6.6, +3.3, +7.6 on the same backbones. Intervals are stratified bootstrap 95% CIs over all questions.

## Paired statistical comparisons
Exact McNemar tests over all questions give p < 0.02 for five of the six same-backbone comparisons. The remaining one, against DeepSeek-Harness with Qwen3.5-397B-A17B, shows a positive 3.3-point difference with p = 0.21 (the hollow marker in Figure 15b). The numerical gains are therefore consistent across all six comparisons, with statistical support in five.

## Higher accuracy at comparable inference cost
With DeepSeek-V4-Flash, Raven-Research combines the highest accuracy with a mean cost of 0.0242 USD per question, between the costs of the two locally evaluated baselines. It uses fewer input tokens and more output tokens than both. It beats the three commercial reference services (50.3% to 63.2%, Figure 15c). Those services use their own models and search stacks, with provider-specific cost accounting (Appendix C.3). The source concludes that the shared-backbone comparison is the clearest evidence of a good balance between answer quality and inference cost.

## 7.4 Raven-Code: repository-aware software engineering
Raven-Code writes, runs and debugs code in the working directory assigned by the Host Agent. It targets errors from incomplete repository context: edits to stale file contents, changes that violate project conventions, and completion claims unsupported by tests.

- Plugin `code-flow` adds the repository's own instruction files (such as AGENTS.md and CLAUDE.md) to every model call. It warns the agent when other sessions share the directory.
- The tool interface follows common coding assistants and adds safeguards. An edit is refused unless the session has read the current version of the file. Every Python write returns a syntax check. The shell returns partial output when a command times out.
- Coding instructions are selected by model family. They ask the agent to reproduce a failure before editing, make minimal root-cause fixes and prefer the project's own tests as evidence.
- Each task ends with a harness manifest derived from repository state (base commit, uncommitted files, diff). It is an execution record independent of the model's account of its work.

**Setup.** SWE-bench Pro (731 tasks), SWE-bench Verified (500), the 80-task code subset of WorkBuddy Bench, and SWE-Refactor (20 tasks, whole-repository stack migration). Local systems run in AgentEval, an internal framework with a disposable container per attempt and the official grading code. Patches are generated without network access on SWE-bench Pro and with network access on Verified. Hollow markers in Figure 16 are public leaderboard values (Appendix C.4).

**Results (Figure 16).**

| Benchmark / backbone | Raven-Code | Comparison |
|---|---|---|
| SWE-bench Pro, Qwen3.8-27B | 54.4 | Claude Code 52.4 |
| SWE-bench Verified, DeepSeek-V4-Flash | 91.0 | DeepSeek-Harness 90.4, OpenCode 90.2 |
| SWE-bench Verified, Claude Opus 4.8 | 87.0 | Claude Code (VALS.ai) 85.8 |
| WorkBuddy-Code, DeepSeek-V4-Flash | 78.1 | Claude Code 76.7, OpenCode 76.1, Hermes Agent 74.1 |
| WorkBuddy-Code, Claude Opus 4.8 | 76.7 | Claude Code 77.9, CodeBuddy 74.4 |
| WorkBuddy-Code, Qwen3.6-35B-A3B | 60.2 | OpenCode 60.6, Claude Code 58.4, Hermes Agent 53.9, Codex 50.7 |
| SWE-Refactor, DeepSeek-V4-Flash | 16.5 | Claude Code 7.0 |
| SWE-Refactor, GPT-5.6 Luna | 13.5 | Codex 10.5 |

- **Complex repository tasks:** the top score in six of eight settings, with the largest margins on whole-repository migration (+9.5 and +3.0 on SWE-Refactor). Each task migrates an entire repository to a new stack over several hours.
- **Issue resolution:** 15 more of 731 tasks on SWE-bench Pro than Claude Code with Qwen3.8-27B. On Verified, +0.6 and +1.2 points equal 3 and 6 extra tasks of 500.
- **Competitive repository development:** on WorkBuddy-Code with DeepSeek-V4-Flash it wins by 1.4 to 4.0 points. With other backbones it stays close: the Claude Code entry leads by 1.2 with Claude Opus 4.8, and OpenCode leads by 0.4 with Qwen3.6-35B-A3B, where the three strongest systems are within 2.2 points.
- **Database analysis:** DataAgentBench [40] has 54 natural-language questions over 12 datasets in PostgreSQL, MongoDB, SQLite and DuckDB, with five trials per query. Raven-Code with Claude Opus 5 gets Pass@1 0.8762 and Pass@5 0.9097.

Figure 17: DataAgentBench Pass@1 on August 24, 2026 (public leaderboard values on that date).

| System | Pass@1 | Model |
|---|---|---|
| Raven-Code | 0.8762 | Claude Opus 5 |
| Permute EQ | 0.8713 | Claude Opus 5 |
| Sentinel (Actioneer) | 0.8617 | Fable-5 + Claude Opus 4.7 |
| Permute Core | 0.8413 | Claude Opus 5 |
| Alkera | 0.8411 | Fable-5 + Claude Opus 4.8 |
| Sarvam Code v0.36 | 0.8208 | GLM-5.2 |
| SCRIBE (Actioneer) | 0.8185 | Claude Opus 4.7 |
| Alkera | 0.8044 | Claude Opus 4.8 |
| LabRat + Cartographer | 0.8018 | Claude Opus 5 |
| Spacedock (Recce) | 0.7850 | GPT-5.5 |
| Sarvam Code v0.35 | 0.7812 | GLM-5.2 |

## 7.5 Raven-Design: render-and-inspect visual design
Visual defects such as overflowing text, obscured chart labels and poor layout may show up only after rendering. Raven-Design therefore renders and inspects slide decks, charts, diagrams and web interfaces. One entry in the Host Agent's registry gives access to two implementations.

- The design engine selects packaged domain skills per request, keeps a persistent Task State of goals and requirements, and renders HTML, SVG and Office outputs into pages and previews that the model inspects before delivery.
- Requests based on a user-provided template go to Raven-PPT. It specifies each slide's main claim in an outline and builds the deck with python-pptx. Each build is checked for 68 issue types, nine of which block publication. Any slide the agent has not inspected goes to a second reviewer with an empty context.

**Slide generation setup.** PresentBench [10] has 238 slide-generation tasks from five domains. The agent produces an editable PPTX file. The official evaluator scores it 0 to 100 over five equally weighted dimensions: presentation fundamentals, visual design and layout, content completeness, content correctness and content fidelity. Reported means cover successfully graded decks, and task coverage varies by configuration (Appendix C.5).

Figure 18: PresentBench overall scores.

| System | Score |
|---|---|
| Raven-Design (Claude Opus 5) | 80.2 |
| Claude Code (Claude Opus 5) | 78.3 |
| Raven-Design (GPT-5.6 Luna) | 72.9 |
| hwc-mmi-aippt | 70.8 |
| NotebookLM | 62.5 |
| Manus 1.6 | 57.8 |
| Tiangong | 54.7 |
| Zhipu | 53.6 |
| Claude Code (GPT-5.6 Luna) | 52.4 |
| PPTAgent v2 | 50.2 |
| Gamma | 49.2 |
| Doubao | 48.0 |
| Qwen | 35.9 |

Raven-Design beats Claude Code on both backbones (+1.9 and +20.5 points), "with a particularly large improvement for GPT-5.6 Luna." Both scores exceed every public leaderboard entry shown. Leaderboard entries were evaluated by the benchmark authors and their model configurations are not given. The chunk ends mid-sentence at this point.

**Covers:** Section 7.3 (end: Table 4, Figure 15, paired statistics, cost), 7.4 Raven-Code (Figures 16–17), and the start of 7.5 Raven-Design (Figure 18), pp. 46–50.
