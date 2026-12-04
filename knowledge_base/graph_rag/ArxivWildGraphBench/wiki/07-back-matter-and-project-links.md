> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Back Matter and Project Links: Appendix Prompt Templates (Figures 8–11)
**In one sentence:** This chunk preserves the appendix prompt templates for summary-question generation and for post-hoc filtering of summary, single-fact, and multi-fact questions (Figures 8–11, pp. 17–18).
## Key points
- Figure 8 defines the topic-centered summary-question generation prompt, which takes a topic path, optional body excerpt, and gold statements and returns JSON `{"question": "..."}` of 20–200 characters.
- The Figure 8 prompt requires one natural-language encyclopedic overview question anchored to the most specific (last 1–2 elements) topic in the path, using gold statements only as soft guidance.
- Figure 8 imposes strict constraints: no mention of Wikipedia/article/section/heading, no 4+ consecutive-word copies from gold statements, and no leaking of exact numbers, dates, long proper names, or verbatim event descriptions.
- Figure 9 defines the summary-question filtering prompt as post-hoc verification that references collectively support every key factual claim in each candidate gold statement, returning `{"items": ["idx": 1, "keep": true/false, "reason": "brief"], "summary": "brief"}` with strict keep=false when unsure.
- Figure 10 defines the single-fact question filtering prompt, which judges whether references holistically justify the Q/A pair and returns `{"supported": true/false, "reason": "brief"}` without explaining the reasoning process.
- Figure 11 defines the multi-fact question filtering prompt, which sets `all_needed = false` if any single reference alone supports all key factual claims (numbers, named entities, relationships, conditions), and `all_needed = true` only when at least two references must be combined.
- All three filtering prompts instruct the judge to use only the given references and ignore outside world knowledge.
---
## Figure 8: Prompt for Summary question generation
**Covers:** Figure 8, p. 17

Template inputs are `{{SECTION_PATH}}`, `{{BODY_EXCERPT}}`, and `{{GOLD_STATEMENTS_LIST}}`:

> "You are constructing a TOPIC-CENTERED SUMMARY QUESTION for a topic. TOPIC PATH (broad -> specific): {{SECTION_PATH}} OPTIONAL BODY EXCERPT (for natural phrasing only): {{BODY_EXCERPT}} GOLD STATEMENTS (facts that a good answer SHOULD cover; do NOT quote them): {{GOLD_STATEMENTS_LIST}}"

Task bullets (verbatim in substance):
- "Write ONE natural-language question that asks for a concise, encyclopedic-style overview of the MOST SPECIFIC topic (typically the LAST 1–2 elements of the path)."
- "Use the GOLD STATEMENTS only as soft guidance to choose what aspects to emphasize, so that the answer naturally tends to cover those facts."
- "The question must remain strongly anchored to the leaf topic in the path."

Strict constraints (verbatim):
- "DO NOT mention Wikipedia/article/section/heading or similar meta words."
- "DO NOT copy any span of 4+ consecutive words from any gold statement."
- "Avoid leaking specific factual details from the gold statements in the question (especially exact numbers, exact dates, long proper names, or verbatim event descriptions)."
- "You may mention high-level aspects (e.g., "history", "structure", "major components", "development", "reception") if they align with the leaf topic and the gold statements."
- "20–200 characters."

Output contract: `Return JSON ONLY: {"question": "..."}`

## Figure 9: Prompt for summary question filtering
**Covers:** Figure 9, p. 17

Template inputs are `{{WIKI_TITLE}}`, `{{SECTION_PATH}}`, `{{LEAF_TOPIC}}`, plus dynamically inserted items each with a STATEMENT and REFERENCES.

Verbatim task framing:

> "You are doing a POST-HOC VERIFICATION for a citation-based summary dataset. ARTICLE TITLE: {{WIKI_TITLE}} LEAF SECTION TOPIC PATH: {{SECTION_PATH}} Leaf topic (most specific): {{LEAF_TOPIC}}"

Per-item rule: "keep=true only if the REFERENCES (collectively) contain enough information to support ALL key factual claims in the STATEMENT" and "keep=false if key facts are missing, contradicted, or the references are irrelevant/noisy."

Rules (verbatim): "Use ONLY the given references; ignore outside knowledge." and "Be fairly strict: if unsure due to missing evidence, set keep=false."

Output contract: `Return JSON ONLY: {"items":["idx":1,"keep":true/false,"reason":"brief"], "summary":"brief"}` (with placeholder text "[Items are dynamically inserted here]").

## Figure 10: Prompt for Single-fact question filtering
**Covers:** Figure 10, p. 17–18

Template inputs are `{{QUESTION}}`, `{{ANSWER}}`, `{{REFERENCES_CONTENT_BUNDLE}}`:

> "You are checking whether the provided REFERENCES collectively support a Q&A. Q: {{QUESTION}} A: {{ANSWER}} REFERENCES (may include some noise, read holistically): {{REFERENCES_CONTENT_BUNDLE}}"

Rules (verbatim):
- "If the references together contain the key facts to justify the answer, return supported=true."
- "If key facts are missing or contradicted, return supported=false."

Output contract: `Return JSON ONLY (do NOT explain your reasoning process, be concise): {"supported": true/false, "reason": "brief"}`

## Figure 11: Prompt for Multi-fact question filtering
**Covers:** Figure 11, p. 18

Template inputs are `{{QUESTION}}`, `{{STATEMENT}}`, `{{REFERENCES_CONTENT_BUNDLE}}` (statement used as reference answer):

> "You are given a factual STATEMENT (used as the reference answer for a QA pair), together with the QUESTION and several reference documents cited from Wikipedia. QUESTION: {{QUESTION}} REFERENCE ANSWER (STATEMENT): {{STATEMENT}} REFERENCES: {{REFERENCES_CONTENT_BUNDLE}}"

Rules (verbatim):
1. "Consider ONLY the information contained in the given references. Ignore any outside world knowledge."
2. "For EACH reference individually, imagine you only had that single reference:" — "If that single reference ALONE already contains enough information to support ALL key factual claims in the STATEMENT (numbers, named entities, relationships, important conditions), then that reference is "individually sufficient" to justify the STATEMENT."
3. "If ANY single reference is individually sufficient, then the multi-reference pattern is NOT truly necessary. → In this case, set all_needed = false."
4. "Only if NO single reference is individually sufficient (each one misses some essential facts), and you really need to COMBINE at least two references to cover the full STATEMENT, set all_needed = true."

Gloss: ""Key factual claims" means the main facts expressed by the STATEMENT, not minor stylistic details."

Output contract: `Return JSON ONLY: {"all_needed": true/false, "reason": "brief"}`

**Covers:** Figures 8–11 prompt templates, pp. 17–18 (no references tail or project links present in this chunk body)
