[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# No-Skills Ablation, Cost/Time Tradeoffs, and Skill Definition
**In one sentence:** In the 18-configuration aggregate, curated Skills outscore no Skills while runtime errors stay rare (0.8%), per-trial cost spans ~$0.15–$22.70 without tracking capability monotonically, Skills lift the fleet mean +16.6 pp at broadly unchanged agent time, and a Skill is defined as a portable procedural package under `environment/skills/` with a required `SKILL.md`.
## Key points
- No Skills (4,698 trials): 31.3% / 5.4% / 62.7% / 0.6%, versus Curated Skills (4,698 trials): 47.7% / 4.7% / 46.5% / 1.0%, with Overall (9,396 trials): 39.5% / 5.1% / 54.6% / 0.8%.
- Runtime errors in the latest 18-configuration aggregate total 78 of 9,396 (0.8%), dominated by command timeouts (72), plus agent timeout wall-clock/idle (5) and verifier error (1), with zero agent-process crashes and zero subprocess crashes.
- Per-trial cost spans roughly two orders of magnitude: cheapest are OpenHands + Gemini 3.1 Flash Lite ($0.15–0.22) and OpenHands + GPT-5.4 Mini ($0.25–0.30); mid-range Gemini and GPT-5.5 ($0.8–3.1); most expensive are OpenHands + Claude Opus 4.8 ($14.02–22.70), Opus 4.7 ($6.37–10.99), and Sonnet 4.6 (~$10–12.3).
- Cost does not track capability monotonically: OpenHands + GPT-5.5 attains the highest with-Skills pass rate (67.3%) at $1.67 per trial — about eight times cheaper than OpenHands + Claude Opus 4.8 (54.1% at $14.02).
- Skills do not move token usage in one direction: higher with Skills for Gemini 3.1 Pro (1.82M → 4.02M), Claude Sonnet 4.6 (1.83M → 2.87M), Gemini 3.1 Flash Lite (3.19M → 4.83M), but lower for Claude Opus 4.7 (1.77M → 1.09M), Opus 4.8 (2.91M → 2.43M), and Gemini 3.5 Flash (2.83M → 2.67M).
- Curated Skills lift the fleet mean 33.9% → 50.5% (+16.6 pp) at broadly unchanged agent time; the slower half of the fleet runs faster with Skills (e.g., OpenHands + Claude Opus 4.7: 10.0 → 6.5 minutes per task), and the 4–9-minute band contains both the strongest and weakest configurations while the slowest, OpenHands + Grok 4.3, remains below the with-Skills fleet mean.
- A Skill must satisfy four operational criteria — procedural content, task-class applicability, structured components (SKILL.md plus optional resources), and portability as ordinary file-system content — and explicitly excludes system prompts, few-shot examples, RAG retrievals, and tool documentation.
---
## No-Skills vs Curated Skills aggregate
**Covers:** aggregate outcome row + Table 17 runtime errors

| Condition | N | Col 3 | Col 4 | Col 5 | Col 6 |
|---|---|---|---|---|---|
| No Skills | 4,698 | 31.3% | 5.4% | 62.7% | 0.6% |
| Curated Skills | 4,698 | 47.7% | 4.7% | 46.5% | 1.0% |
| Overall | 9,396 | 39.5% | 5.1% | 54.6% | 0.8% |

Table 17: Runtime errors in the latest 18-configuration aggregate (trials with no scored result; 78 of 9,396 = 0.8%). Classified from the recorded error/error_category fields.

| Error class | Count | Source |
|---|---|---|
| Command timeout | 72 | Shell command exceeded its per-command limit |
| Agent-process crash | 0 | ACP internal/transport error |
| Agent timeout (wall-clock/idle) | 5 | Agent exceeded its wall-clock or idle budget |
| Subprocess crash | 0 | Local subprocess/transport closed unexpectedly |
| Verifier error | 1 | Verifier crash or timeout |
| Total | 78 | 0.8% of selected public trials |

## L.3 Cost-Performance Tradeoff
**Covers:** L.3 Cost-Performance Tradeoff

- "Per-trial cost spans roughly two orders of magnitude across the lineup."
- Cheapest priced configurations are "OpenHands + Gemini 3.1 Flash Lite ($0.15–0.22) and OpenHands + GPT-5.4 Mini ($0.25–0.30)"; the "Gemini and GPT-5.5 configurations occupy the mid-range ($0.8–3.1 per trial)".
- Most expensive: "OpenHands + Claude Opus 4.8 at $14.02–22.70 per trial, OpenHands + Claude Opus 4.7 at $6.37–10.99, and OpenHands + Claude Sonnet 4.6 at roughly $10–12.3."
- "Cost does not track capability monotonically: OpenHands + GPT-5.5 attains the highest with-Skills pass rate (67.3%) at $1.67 per trial—about eight times cheaper than OpenHands + Claude Opus 4.8 (54.1% at $14.02)."
- Token usage with Skills is bidirectional:
  - More tokens with Skills: "OpenHands + Gemini 3.1 Pro 1.82M → 4.02M; OpenHands + Claude Sonnet 4.6 1.83M → 2.87M; OpenHands + Gemini 3.1 Flash Lite 3.19M → 4.83M", "consistent with the agent reading and acting on the additional Skill context".
  - Fewer tokens with Skills: "OpenHands + Claude Opus 4.7 1.77M → 1.09M; OpenHands + Claude Opus 4.8 2.91M → 2.43M; OpenHands + Gemini 3.5 Flash 2.83M → 2.67M", "consistent with Skills letting the model reach a solution with less exploratory work."
- "Where providers expose prompt-caching fields, cache reads can account for a material share of effective input tokens, so realized cost under cached pricing can differ substantially from standard-rate estimates."

## L.4 Time–Performance Tradeoff and Figure 15
**Covers:** L.4 Time–Performance Tradeoff + Figure 15

- "Figure 15 plots resolution rate against mean agent wall-clock per task—the agent-execution span of each selected trial (agent runtime only), averaged within each task and then across the 87 tasks—for both Skills conditions, over the same selection as Table 10."
- "Curated Skills lift the fleet mean by +16.6 pp at broadly unchanged agent time; the slower half of the fleet runs faster with Skills (e.g., OpenHands + Claude Opus 4.7: 10.0 → 6.5 minutes per task)."
- "Speed and capability are not in tension: the 4–9-minute band contains both the strongest and the weakest configuration, while the slowest, OpenHands + Grok 4.3, remains below the with-Skills fleet mean."
- Figure 15 caption: "Resolution rate vs. mean agent wall-clock per task (minutes, log scale), without (left) and with (right) curated Skills; dashed lines mark fleet means."
- Figure 15 fleet means: "skills lift the fleet mean 33.9% → 50.5% (+16.6 pp)", with left panel "fleet mean 33.9%" and right panel "fleet mean 50.5%".

## M SkillsBench Construction Details and M.1 Skill Definition and Boundary
**Covers:** M construction-details intro + M.1 Skill Definition and Boundary (+ M.2 header only)

- "This appendix collects the construction and quality-control details summarized in §3. It is kept separate from the other appendices so that the benchmark definition, submission process, and leakage safeguards can be inspected as a single unit; the contributor-facing format and PR-level review mechanics (CI commands, checklists, report template, lifecycle) are documented in Appendix B."
- "A Skill is an artifact satisfying four operational criteria:"
  - "Procedural content: Contains how-to guidance, workflows, standard operating procedures, or domain conventions rather than factual retrieval."
  - "Task-class applicability: Applies to a class of problems rather than a single benchmark instance."
  - "Structured components: Includes a SKILL.md file plus optional resources such as scripts, templates, references, or worked examples."
  - "Portability: Is represented as ordinary file-system content, making it easy to edit, version, share, and use across Skills-compatible agent harnesses."
- Exclusions: "This definition explicitly excludes system prompts, which lack file-structured resources; few-shot examples [Brown et al., 2020], which are primarily declarative rather than procedural; RAG retrievals [Lewis et al., 2020], which provide factual context rather than procedural workflows; and tool documentation [Schick et al., 2023, Qin et al., 2024], which describes tool capabilities rather than how to solve a task class."
- "The boundary is not absolute–for example, a StackOverflow answer may mix factual and procedural content–but these criteria provide an operational definition for benchmark construction."
- "In S KILLS B ENCH, each Skill is a modular package under environment/skills/. The required SKILL.md specifies how to approach a task class, while optional resources may include executable scripts, code templates, reference documentation, or examples that the agent can invoke or consult."
- Chunk ends at header "M.2 Task Package" with no further body in this chunk.
