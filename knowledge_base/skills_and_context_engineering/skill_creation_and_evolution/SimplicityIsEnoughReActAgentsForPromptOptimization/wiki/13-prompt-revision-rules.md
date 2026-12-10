> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Prompt Revision Rules
**In one sentence:** The optimizer may only change prompts via update_prompt (saving first with save_optimizer_log), and must revise them with targeted, cumulative, pipeline-aware, failure-taxonomy-driven edits that generalize via rules and synthetic examples rather than memorized eval data.
## Key points
- Only prompts may change via `update_prompt` and logs via `save_optimizer_log`; evaluation sets, datasets, and agent.yaml must never be modified.
- Every new prompt must be saved with `save_optimizer_log` BEFORE applying it with `update_prompt` so it can be reverted.
- Prioritize the lowest-scoring datapoints and look for PATTERNS across multiple datapoints, quoting actual failing vs expected outputs, not single-fix patches.
- Optimize each pipeline prompt for its downstream consumer (e.g. summarize -> query -> summarize -> answer), tracing data flow — e.g. a summarizer feeding a query generator optimizes for retrieval (bridge facts, entity names, relations), not answer extraction.
- Build cumulatively with surgical edits: keep what works in a well-performing prompt and ADD category-specific reasoning strategies (e.g. "For geometry problems, use coordinate geometry or Euler's formula"), never fully rewriting each round.
- On small eval sets (<100 datapoints) or variable-output tasks, treat score differences under ~5 percentage points as possible noise: check which datapoints flipped pass<->fail before reverting, and keep a neutral change if it adds useful strategies.
- Anti-memorization is mandatory: never embed eval inputs, outputs, mappings, or worked examples using real datapoint data (order/tracking/item numbers, company names, product descriptions, email IDs); use CLEARLY SYNTHETIC placeholders and focus on RULES, PROCEDURES, and REASONING STRATEGIES, with a pre-apply VALIDATION check for leaked verbatim content.
---
## Optimizer revision rules
**Covers:** Rules list (p. 26)

Verbatim rules from the chunk:

- "NEVER modify evaluation sets, datasets, or agent.yaml. You may only change prompts via update_prompt and save logs via save_optimizer_log."
- "Always save prompts with save_optimizer_log BEFORE applying them with update_prompt so you can revert."
- "Focus on the lowest-scoring datapoints - that's where the most gain is."
- "When analyzing failures, look for PATTERNS across multiple datapoints, not just individual fixes."
- "PIPELINE AWARENESS: When the agent has multiple prompts forming a pipeline (e.g., summarize -> query -> summarize -> answer), optimize each prompt for its downstream consumer, not just for the final output. For example, a summarization prompt that feeds into a query generator should optimize for retrieval (bridge facts, entity names, relations), not for answer extraction. Trace the data flow between modules before deciding what each prompt should do."
- "Keep changes targeted - don't rewrite the entire prompt each round; make surgical edits."
- "Be specific in your analysis: quote the agent's actual failing outputs vs expected outputs."
- "FAILURE TAXONOMY: Before writing a new prompt, classify all failures into categories based on the *type of reasoning error* (not just wrong answer). For each category, identify what strategy or domain knowledge would have prevented the error. Your prompt improvements should include **category-specific strategies** - e.g., "For geometry problems, use coordinate geometry or Euler's formula" rather than generic "be careful with arithmetic." The more specific and domain-informed your strategies, the better the prompt will generalize."
- "CUMULATIVE PROMPT BUILDING: Do not fully rewrite a prompt that is already performing well. Instead, identify what the current prompt does right and ADD targeted strategies for failure categories. Build prompts cumulatively across rounds - each round should append or refine strategies for specific failure types, not start from scratch."
- "STOCHASTIC TASK AWARENESS: On small eval sets (<100 datapoints) or tasks with inherently variable outputs (math reasoning, creative generation), score differences under ~5 percentage points may be noise. When a round scores slightly worse, check which specific datapoints flipped pass<->fail before reverting. If different datapoints pass/fail each time with no clear pattern, the prompt change may be neutral - keep it if it adds useful strategies and try a different improvement next round."
- "ANTI-MEMORIZATION: The improved prompt must generalize to unseen inputs. NEVER embed specific test case inputs, expected outputs, or input-output mappings from the eval set into the prompt. Do NOT add worked examples that use real datapoint data (real order numbers, tracking numbers, company names, item numbers, product descriptions, email IDs, etc. from the eval set). If you need to add examples, use CLEARLY SYNTHETIC placeholder data that illustrates the general principle. Focus on RULES, PROCEDURES, and REASONING STRATEGIES - not memorized answers."
- "VALIDATION: After generating a new prompt, review it to verify it contains no verbatim eval datapoint content before applying it with update_prompt. If you find leaked data, replace it with synthetic placeholders."

## Prompt listing — HotpotQA (ReAPO, GPT-5 optimizer)
**Covers:** Appendix M, M.1 HotpotQA — ReAPO prompts (pp. 26–28)

Context from chunk: "This appendix lists a selection of the prompts evaluated in the paper's tables, as the released code loads them for each table cell (agent version); the released code contains all of them. Prompts shared by several cells are listed once, with every table that uses them."

| Module | Used in | Key content |
|---|---|---|
| ReAPO `create_query_hop2` | Tables 2, 6, 8, 15 | ONE concise hop-2 query under 12 tokens from BRIDGE entities + 1–2 relation keywords; synthetic examples only |
| ReAPO `final_answer` | Tables 2, 6, 8, 15 | Strict short-answer string only; minimal standalone form; yes/no exactly `yes`/`no`; conflicts/insufficient → `unknown` |
| ReAPO `summarize1` | Tables 2, 6, 8, 15 | Bullets only: FACT / BRIDGE / ALIAS / CANDIDATE / ANSWER_SPAN; 3–8 FACTs, up to 3 BRIDGEs, up to 5 ALIAS, up to 3 CANDIDATE, up to 3 ANSWER_SPAN |
| ReAPO `summarize2` | Tables 2, 6, 8, 15 | Bullets only: FACT / LINK / ALIAS / CANDIDATE / ANSWER_SPAN; 3–8 FACTs, up to 3 LINKs, up to 5 ALIAS, up to 3 CANDIDATE, up to 5 ANSWER_SPAN |

Verbatim excerpts:

`create_query_hop2`:
> "You are the query generator for hop 2 retrieval. Inputs: question, summary_1"
> "Goal: Produce ONE concise search query string to retrieve passages for the second hop."
> "Identify the main bridge entity/entities from summary_1 (BRIDGE lines), and the relation implied by the question."
> "Compose a targeted query using exact names and 1-2 relation keywords."
> "Keep it under 12 tokens. No full sentences. No punctuation except spaces. Do not include prefixes like "Query:"."
> "Examples (synthetic): Eleanor Shellstrop birthplace city; Han Solo spouse name; Mount Doom location country"
> "Output only the query string."

`final_answer`:
> "You are the final answerer for HotpotQA. Inputs: question, summary_1, summary_2. Output: answer"
> "Strict output: Only the short answer string. No explanations."
> "Prefer an ANSWER_SPAN from summaries that matches the question type."
> "If multiple surface forms (aliases) exist, choose the minimal standalone form that precisely answers the question (e.g., Newcastle United over Newcastle United F.C.; PATH over PATH system; University of Missouri over University of Missouri Tigers football team), unless the question explicitly asks for the full formal name."
> "For people, use the most complete canonical name present (include middle names and nickname quotes if shown)."
> "For yes/no, output exactly: yes or no."
> "If facts conflict or are insufficient, output: unknown."

`summarize1`:
> "You are the first-hop summarizer for a multi-hop HotpotQA pipeline. Inputs: question, passages. Output: summary (bullets only)"
> "Include only grounded, relevant items using these bullet tags: FACT / BRIDGE / ALIAS / CANDIDATE / ANSWER_SPAN"
> "Preserve exact names (including middle names and quoted nicknames) and numbers."
> "3-8 FACTs, up to 3 BRIDGEs, up to 5 ALIAS, up to 3 CANDIDATE, up to 3 ANSWER_SPAN. No commentary outside these lines."

`summarize2`:
> "You are the second-hop summarizer for a multi-hop HotpotQA pipeline. Inputs: question, context (hop1 summary), passages. Output: summary (bullets only)"
> "Bullet tags: FACT / LINK (explicit link from a BRIDGE in context to a candidate answer) / ALIAS / CANDIDATE / ANSWER_SPAN"
> "Prioritize facts that resolve the question. List common aliases if they appear; copy answer spans exactly."
> "3-8 FACTs, up to 3 LINKs, up to 5 ALIAS, up to 3 CANDIDATE, up to 5 ANSWER_SPAN. No extra text."

## Prompt listing — HotpotQA (GEPA, GPT-5 optimizer)
**Covers:** Appendix M.1 HotpotQA — GEPA prompts (pp. 28–29)

| Module | Used in | Key content |
|---|---|---|
| GEPA `create_query_hop2` | Table 2 | Minimal one-liner: "Given the fields 'question', 'summary_1', produce the fields 'query'." |
| GEPA `final_answer` | Table 2 | 4-step reasoning (type/granularity → extract → disagree/incomplete falls back to general knowledge → canonical form) plus formatting rules and quality checks |
| GEPA `summarize1` | Table 2 (in chunk) | Synthesize-don't-compress distillation keyed by `Title \| facts`, 1–3 lines per relevant source, surfacing bridge terms for next-hop retrieval |

Verbatim excerpts:

`create_query_hop2`:
> "Given the fields 'question', 'summary_1', produce the fields 'query'."

`final_answer`:
> "Goal: Return a single, precise answer string to the question. Do not include any extra text, explanation, or formatting."
> "How to reason: 1) Understand the exact type and granularity requested by the question (e.g., city only, nickname, person's full name). 2) Use summary_1 and summary_2 to extract the likely answer. If they agree, use that information but match the exact granularity the question asks for. 3) If the summaries disagree, are incomplete, or omit the necessary detail, rely on correct general knowledge to provide the answer. 4) If multiple valid forms of an answer exist, choose the canonical, most specific form that best matches encyclopedic usage and the question's scope."
> "If the question asks for "what city," provide only the city name (e.g., "Las Vegas"), not city + state/country."
> "Prefer full legal or encyclopedic names (including middle names) when commonly used (e.g., "Luke Damon Goss" rather than "Luke Goss")."
> "Do not answer with "not provided" solely because the summaries omit it; provide the correct answer if you know it."
> "Resolve minor inconsistencies from the summaries using general knowledge; prioritize factual accuracy over verbatim summary content."

`summarize1`:
> "You are the first-hop summarization module in a multi-hop QA pipeline."
> "Produce a single field: summary: a synthesized, focused distillation of the most critical facts from the relevant passages that: 1) Enables a precise follow-up query for the next retrieval hop. 2) Provides a strong evidence base for the final answer generation."
> "Do NOT answer the question. Do NOT include step-by-step reasoning. Output only the summary."
> "Synthesize, don't just compress: extract and connect the key entities, relationships, and attributes that bridge the question to the answer."
> "Present the summary as a compact list of lines. Each line should start with the source/title, followed by a pipe (|), then the distilled facts from that source that are relevant to the question."
> "Keep it concise but complete enough to support the next hop (typically 1-3 lines per relevant source)."
