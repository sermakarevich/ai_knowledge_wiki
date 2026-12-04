> [[index|Wiki]] | [[summary|Summary]]

# Reduce hallucinations - Claude Platform Docs — Digest

## 1. [[wiki/01-cookie-settings|Reduce Hallucinations (Claude Platform Docs)]]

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

## The argument in five moves
1. Hallucination is defined as text that is wrong or inconsistent with the given context, and it threatens the reliability of AI solutions even in the best models.
2. The cheapest fix is permission: let Claude say it does not know, so uncertainty replaces invention.
3. For long documents, ground the work by extracting word-for-word quotes first and analyzing only those quotes.
4. Make output auditable: every claim carries a quote or source, and any claim without support is retracted.
5. When answers still look wrong, apply advanced checks: review summarized thinking, compare best-of-N runs, and refine iteratively.
6. Finally, close the door on outside knowledge by restricting Claude to the provided documents.
