[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Optimization Protocol Rules
**In one sentence:** The optimizer agent may only change prompts via update_prompt (never eval sets, datasets, or agent.yaml), must log prompts before applying them so it can revert, and must focus on the lowest-scoring datapoints, find cross-datapoint failure patterns, and build prompts cumulatively with targeted, generalizable, pipeline-aware strategies.
## Key points
- The optimizer may only change prompts via `update_prompt` and save logs via `save_optimizer_log`; it must never modify evaluation sets, datasets, or `agent.yaml`.
- Every new prompt must be saved with `save_optimizer_log` BEFORE applying it with `update_prompt`, so the previous version can be restored with `read_optimizer_log` + `update_prompt` if the score gets worse.
- Optimization effort focuses on the lowest-scoring datapoints (up to 5 worst-scoring datapoints inspected via `get_agent_messages`), because that is where the most gain is.
- Failure analysis must look for PATTERNS across multiple datapoints and classify failures by type of reasoning error, quoting actual failing outputs vs expected outputs, rather than fixing single cases.
- Prompt changes must be targeted and cumulative: make surgical edits, keep what already works, and append or refine category-specific strategies each round instead of rewriting from scratch.
- Prompts must be optimized for their downstream consumer in multi-prompt pipelines (e.g., a summarizer feeding a query generator optimizes for retrieval — bridge facts, entity names, relations — not answer extraction), after tracing data flow between modules.
- Improved prompts must generalize: never embed eval-set inputs, outputs, or mappings (order numbers, tracking numbers, company names, item numbers, product descriptions, email IDs) or worked examples using real datapoint data — use clearly synthetic placeholders and rules, procedures, and reasoning strategies instead, then validate for leaked verbatim content before applying.
- On small eval sets (<100 datapoints) or variable-output tasks, score differences under ~5 percentage points may be noise: check which specific datapoints flipped pass<->fail before reverting, and keep a neutral change if it adds useful strategies while trying a different improvement next round.
---
## Guardrails: what the optimizer may and may not touch
- Only allowed mutations: prompts via `update_prompt`; logs via `save_optimizer_log`.
- Forbidden: evaluation sets, datasets, `agent.yaml`.
- Verbatim rule: "NEVER modify evaluation sets, datasets, or agent.yaml. You may only change prompts via update_prompt and save logs via save_optimizer_log."
- Ordering rule: "Always save prompts with save_optimizer_log BEFORE applying them with update_prompt so you can revert."
- Revert path (Rounds 1..N): "If the score got worse, use read_optimizer_log to read back the previous round's prompt(s), then use update_prompt to revert each one."
- The optimizer has no Bash, Read, Write, or Edit tools; Round 0 baseline saves each prompt to `round_000/<prompt_type>_prompt.md` and scores to `round_000/scores.md`, and each round N uses zero-padded `round_NNN/<prompt_type>_prompt.md` and `round_NNN/scores.md`.

## Failure analysis method
- Focus on the lowest-scoring datapoints — "that's where the most gain is" — and be specific: "quote the agent's actual failing outputs vs expected outputs."
- Look for PATTERNS across multiple datapoints, not just individual fixes.
- FAILURE TAXONOMY: "Before writing a new prompt, classify all failures into categories based on the *type of reasoning error* (not just wrong answer). For each category, identify what strategy or domain knowledge would have prevented the error."
- Category-specific strategies must be domain-informed, e.g. "For geometry problems, use coordinate geometry or Euler's formula" rather than generic "be careful with arithmetic."
- GOLD SOLUTION ANALYSIS: "When expectedAgentBehavior (gold solutions) are available in the eval set, use get_datapoint to retrieve them for failing datapoints. Study the gold solutions to extract **generalizable problem-solving patterns** — common techniques, formulas, or approaches that recur across problems. Incorporate these as strategies in the prompt. Do NOT copy specific solutions; extract the *methods*."

## Pipeline awareness and cumulative building
- PIPELINE AWARENESS: "When the agent has multiple prompts forming a pipeline (e.g., summarize -> query -> summarize -> answer), optimize each prompt for its downstream consumer, not just for the final output."
- Example given: "a summarization prompt that feeds into a query generator should optimize for retrieval (bridge facts, entity names, relations), not for answer extraction. Trace the data flow between modules before deciding what each prompt should do."
- CUMULATIVE PROMPT BUILDING: "Do not fully rewrite a prompt that is already performing well. Instead, identify what the current prompt does right and ADD targeted strategies for failure categories."
- Companion rules: "Keep changes targeted — don't rewrite the entire prompt each round; make surgical edits" and "each round should append or refine strategies for specific failure types, not start from scratch."

## Stochastic-task and anti-memorization rules
- STOCHASTIC TASK AWARENESS: "On small eval sets (<100 datapoints) or tasks with inherently variable outputs (math reasoning, creative generation), score differences under ~5 percentage points may be noise."
- Procedure when slightly worse: "check which specific datapoints flipped pass<->fail before reverting. If different datapoints pass/fail each time with no clear pattern, the prompt change may be neutral — keep it if it adds useful strategies and try a different improvement next round."
- ANTI-MEMORIZATION: "The improved prompt must generalize to unseen inputs. NEVER embed specific test case inputs, expected outputs, or input-output mappings from the eval set into the prompt."
- Also forbidden: "Do NOT add worked examples that use real datapoint data (real order numbers, tracking numbers, company names, item numbers, product descriptions, email IDs, etc. from the eval set)."
- Allowed alternative: "If you need to add examples, use CLEARLY SYNTHETIC placeholder data that illustrates the general principle. Focus on RULES, PROCEDURES, and REASONING STRATEGIES — not memorized answers."
- VALIDATION: "After generating a new prompt, review it to verify it contains no verbatim eval datapoint content before applying it with update_prompt. If you find leaked data, replace it with synthetic placeholders."

**Covers:** chunks/11-rules.md — Rules section plus Coach Light skill-prompt variants (σTrimmed / σAblate) covering guardrails, failure taxonomy, pipeline awareness, cumulative building, stochastic-task awareness, and anti-memorization/validation
