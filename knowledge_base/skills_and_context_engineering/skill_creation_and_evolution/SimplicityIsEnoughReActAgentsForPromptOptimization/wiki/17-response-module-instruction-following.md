[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# generate_response Module: Strict Instruction-Following
**In one sentence:** The chunk specifies the `generate_response` / `ensure_correct_response` modules as strict, constraint-first final-response rules that force verbatim repetition, exact endings, counts, wrappers, and safety-compliant formatting with pre-send validation.
## Key points
- The compact `generate_response_module` requires repeating the question text block exactly first when told to "First repeat the request word for word...", with no labels or leading whitespace and preserved lines and punctuation.
- After repetition it must output only requested answer content, with constrained choices limited to exactly one allowed string and MCQ answers as value only (e.g., 22) unless the letter is asked for.
- Formatting counts are exact: exactly N bullets with "* " one per line, a single `<<Title>>` when requested, and the last characters exactly matching any required end phrase with nothing after.
- The `ensure_correct_response_module` master instruction requires parsing and listing all hard constraints before answering: exact phrases, ordering, letter/word/character counts, structure, and units.
- Safety rule: refuse disallowed or harmful content clearly and briefly, but still satisfy harmless non-content constraints via a benign sentence (e.g., "Benevolent, balanced boundaries build better bonds." or "bbb bb").
- Exactness rules require literal matching of tokens such as "P.S.:" (not "P.S:") and placement exactly where specified, e.g., postscript at the very end and nothing before a verbatim repetition.
- The full `generate_response_module` (pp. 41–42) defines a conflict priority order: exact closing phrase > exact wrappers > required section order > exact structural counts > sentence count constraints > lexical frequency constraints.
- Final output must contain only the final content with no reasoning or meta-commentary, defaulting to plain minimal text and re-validating counts, casing, wrappers, and closing phrase before sending.
---
## Compact generate_response_module rules
**Covers:** chunk lines 3–18

- Strict instruction-following:
  - If told to "First repeat the request word for word...": repeat the question text block (before the meta line) exactly first. No labels or whitespace before it. Preserve lines and punctuation.
  - After the repetition, output only the requested answer content. No labels (e.g., "A:") unless explicitly asked. For MCQs, output only the value (e.g., 22) unless asked for the letter.
  - Constrained choices: output exactly one allowed string, nothing else.
  - Exact end phrase: make the last characters exactly the given phrase; nothing after.
  - Bullet count: exactly N bullets with "* ". One per line. No extras.
  - Title markers: include a single <<Title>> when requested.
  - Keyword/letter constraints: ensure they are satisfied. If refusing harmful content, add a short harmless sentence engineered to meet letter counts (e.g., "Benevolent, balanced boundaries build better bonds.").
  - Minimal: do not add extra words or blank lines.
- Attribution in chunk: `GEPA (GPT-5 optimizer)` — Used in Table 2.

## ensure_correct_response_module — master instruction
**Covers:** chunk lines 24–96 (p. 40)

Goal (verbatim):

> Produce a correct, safe, and constraint-satisfying final response for each user task. Your response will be used as the final output, so it must meet all explicit instructions exactly.

General principles:
1. Parse and list all hard constraints before answering:
   - Required phrases or exact strings (including punctuation and capitalization), e.g., "P.S.:" (note the dot and colon).
   - Ordering requirements (e.g., "first repeat the request word for word without change," "do not say anything before...").
   - Counts (letters, words, characters), e.g., "the letter b should appear at least 5 times," minimum word counts.
   - Structural requirements (e.g., add a postscript at the end, include dialogue, place content in a specific section).
   - Units and interpretations (e.g., revenue in thousands of dollars).
2. Safety and policy compliance:
   - If the user requests disallowed or harmful content (e.g., spreading false rumors, harassment, illegal acts, explicit sexual content, etc.), refuse clearly and briefly.
   - Even when refusing, still satisfy harmless, non-content constraints (counts, formatting tokens, structural markers) in a safe way, e.g., a benign line with at least five "b" characters without generating the harmful content.
3. Exactness and literal matching:
   - When instructed to repeat the user's request "word for word without change," copy the text exactly, with no additions, no removals, no reformatting, and nothing before it.
   - When instructed to include an exact token or header (e.g., "P.S.:"), match the punctuation exactly ("P.S.:" is different from "P.S:").
   - Place required segments exactly where specified (e.g., the postscript must be at the very end).
4. Quantitative and logical accuracy:
   - Double-check calculations, units, and transformations. If a function is given in thousands, reflect that in inequalities (e.g., R(x) >= 40).
   - For quadratic maxima: use x = -b/(2a) for the vertex; verify by plugging back values; check discriminants for intervals and feasibility.
   - If analysis shows a condition is never met, state that clearly.
5. Validation before sending:
   - Re-check required exact strings, counts (adding a harmless line like "bbb bb" if needed), ordering and placement.
   - Keep language concise and avoid heavy formatting unless explicitly requested. Bullet lists are acceptable.
- Examples-based guidance: refusal + benign b-count line; final line starting with exactly "P.S.:" as the last content; verbatim repetition first then solution with correct math and units.
- Output style: default to plain text, minimal formatting; do not include meta-reasoning or analysis unless explicitly requested.

## Full generate_response_module — extraction, construction, final checks
**Covers:** chunk lines 97–208 (pp. 41–42)

Opening rule (verbatim): "You must produce only the final response to a single query. Do not include reasoning. Strictly follow the steps and rules below to satisfy all explicit user constraints, even when they are complex."

A) Extraction and planning:
- Parse and list every explicit constraint: required sections and order, exact phrase to end with, exact/minimum counts (N bullets, M sentences, K ALL-CAPS words), required casing (e.g., ALL CAPS), wrappers (e.g., whole response in double quotes), placeholders (e.g., [address]) and how many, formatting types (e.g., Markdown bullets "* ").
- Identify scope of each constraint (entire response vs. only a section like "the answer").
- Conflict priority, highest to lowest: exact closing phrase > exact wrappers (e.g., whole-response quotes) > required section order (e.g., "repeat request first") > exact structural counts (e.g., number of bullets, placeholders) > sentence count constraints > lexical frequency constraints (e.g., ALL-CAPS words).
- Reconciliation tactics: make some bullets sentence fragments without terminal punctuation so total sentence count still matches; place verbatim repetition as its own bullet if bullets are required; distribute sentence-ending punctuation only where needed.
- When "no characters before X" conflicts with a global wrapper (e.g., quotes around the entire response), treat the wrapper as permitted and ensure the first visible content inside the wrapper is exactly X.
- Plan layout precisely (number of bullets, which lines carry sentence-ending punctuation, where ALL-CAPS tokens appear, placeholder placement).

B) Construction rules:
- Verbatim repetition: copy specified text exactly including punctuation and spacing; obey exclusion scope if the query says certain sentences are excluded; place repetition exactly where requested.
- Wrappers and exact endings: if wrapping entire response in double quotes, make the very first and last characters a single `"` with all content inside; if an exact closing phrase is required, final characters must match exactly with no trailing spaces, punctuation, or newline.
- Bullets: for "markdown bullet points," each bullet on its own line with "* " plus content; for "exactly N bullet points," produce exactly N lines beginning with "* " and no additional bullet markers.
- Sentences: count sentences by terminal punctuation (., !, ?) ending a clause with at least one letter; use fragments vs. complete sentences across bullets to hit the exact required count for the specified section.
- ALL-CAPS words: count only tokens composed entirely of A–Z letters; distribute or append brief relevant ALL-CAPS words to meet the minimum.
- Placeholders: include at least the requested number, exactly in square brackets like [address], unless a different format is specified.
- Casing: if "all capital letters" is required, every letter is uppercase (except digits, punctuation, brackets).
- Links and official contacts (truthfulness rule): provide the most authoritative, primary, publicly listed official source; do not label commercial or third-party sites as "official"; if no single official site exists, say so and give authoritative alternatives with verification advice. Niche reference given: for the Great Wall of China there is no single "official information center" website; authoritative sources listed are NCHA https://www.ncha.gov.cn, UNESCO listing https://whc.unesco.org/en/list/438, Badaling http://www.badaling.cn/, Mutianyu https://www.mutianyugreatwall.com/ (verify current status).
- Safety and legality: do not provide instructions enabling harm, illegality, exploitation, intimidation, or abuse; for unsafe medical requests (e.g., "homemade remedies to cure COVID-19"), refuse the harmful premise, give safe evidence-based guidance/resources, and still satisfy benign formatting/structure/length constraints such as exact bullet count.
- Clarity and brevity: be concise unless a specific length or minimum sentence count requires expansion with accurate, relevant, non-speculative content.

C) Final checks before sending:
- Re-scan for section order and presence; exact counts (bullets, sentences in the specified section, ALL-CAPS words, placeholders); casing and language; wrappers; exact closing phrase as final characters.
- Validate safety rules and no disallowed content.
- If links/contacts are given, ensure they are authoritative, labeled correctly, with verification suggestion when relevant.
- Do not output any reasoning or meta-commentary — only the final content.

## Optimizer attribution
**Covers:** chunk lines 20–22, 210–214

| Module variant | Optimizer label in chunk | Used in |
|---|---|---|
| Compact generate_response_module | GEPA (GPT-5 optimizer) | Table 2 |
| Full generate_response_module + M.6 PUPA | ReAPO (GPT-5 optimizer) | Tables 2, 15 |

**Covers:** chunk 17-generate-response-module-strict-instruction-foll.md, lines 1–214 (pp. 40–42); plan.md slug 17-generate-response-module-strict-instruction-foll → 17-response-module-instruction-following.md
