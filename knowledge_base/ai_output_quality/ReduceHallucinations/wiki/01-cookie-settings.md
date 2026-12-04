> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reduce Hallucinations (Claude Platform Docs)

**In one sentence:** Claude can produce factually wrong or context-inconsistent text, and the guide reduces this with basic prompting rules (allow "I don't know", ground in quotes, verify with citations) plus advanced checks (thinking review, best-of-N, iterative refinement, restricting to provided documents).

## Key points
- Hallucination is defined as text that is factually incorrect or inconsistent with the given context; it can undermine the reliability of AI-driven solutions, even in the most advanced models.
- Giving Claude explicit permission to say it does not know "can drastically reduce false information"; the example prompt supplies the phrase "I don't have enough information to confidently assess this."
- For long documents (>20k tokens), ask Claude to extract word-for-word quotes first and then base its analysis only on those quotes, referenced by number.
- Auditable output: have Claude cite quotes and sources for each claim, or verify each claim after generation by finding a supporting quote; if none is found it must retract the claim.
- Chain-of-thought verification: use thinking with `display: "summarized"` and review the thinking blocks when an answer looks wrong, to expose faulty logic or assumptions.
- Best-of-N verification: run the same prompt several times; inconsistencies across outputs may indicate hallucinations.
- Iterative refinement: feed outputs into follow-up prompts asking Claude to verify or expand earlier statements to catch inconsistencies.
- External knowledge restriction: explicitly tell Claude to use only the provided documents, not its general knowledge.

---

## Note on the chunk heading
The chunk is titled "Cookie settings" because the page capture begins with a cookie consent banner (customize / reject all / accept all). The article body follows it and is summarized below.

## Basic hallucination minimization strategies

| Strategy | What to do | Example task |
|---|---|---|
| Allow "I don't know" | Explicitly permit admitting uncertainty | Analyzing a merger & acquisition report |
| Direct quotes for grounding | For documents >20k tokens, extract word-for-word quotes first, then do the task | Auditing a data privacy policy (GDPR/CCPA) |
| Verify with citations | Cite quotes/sources per claim; retract claims lacking a supporting quote | Drafting a press release |

### Example: Analyzing a merger & acquisition report
Prompt role: M&A advisor analyzing a report on ExampleCorp's potential acquisition of AcmeCo, focusing on financial projections, integration risks, and regulatory hurdles. Key instruction: "If you're unsure about any aspect or if the report lacks necessary information, say 'I don't have enough information to confidently assess this.'"

### Example: Auditing a data privacy policy
Prompt role: Data Protection Officer reviewing an updated policy for GDPR and CCPA compliance, in two steps:
1. Extract exact quotes most relevant to compliance; if none, state "No relevant quotes found."
2. Use the quotes to analyze compliance, "referencing the quotes by number. Only base your analysis on the extracted quotes."

### Example: Drafting a press release on a product launch
Draft a press release for AcmeSecurity Pro "using only information from these product briefs and market reports." Then: "For each claim, find a direct quote from the documents that supports it. If you can't find a supporting quote for a claim, remove that claim from the press release and mark where it was removed with empty [] brackets."

## Advanced techniques

| Technique | Mechanism |
|---|---|
| Chain-of-thought verification | Thinking with `display: "summarized"`; review summarized reasoning when an answer looks wrong |
| Best-of-N verification | Same prompt run multiple times; compare outputs for inconsistencies |
| Iterative refinement | Use outputs as inputs to follow-up prompts that verify or expand prior statements |
| External knowledge restriction | Only use provided documents, not general knowledge |

**Covers:** Whole page: cookie banner, introduction, "Basic hallucination minimization strategies", "Advanced techniques".
