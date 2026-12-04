---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Reduce hallucinations - Claude Platform Docs

### Q1. How does the guide define a hallucination, and why does it matter?
> [!tip]- Answer
> A hallucination is text that is factually incorrect or inconsistent with the given context. It can undermine the reliability of AI-driven solutions, even in the most advanced models. See [[wiki/01-cookie-settings|Reduce Hallucinations]].

### Q2. What is the cheapest basic fix, and what example phrase does the guide supply?
> [!tip]- Answer
> Explicitly give Claude permission to say it does not know, which can drastically reduce false information. The example phrase is "I don't have enough information to confidently assess this," used in an M&A report analysis. See [[wiki/01-cookie-settings|Reduce Hallucinations]].

### Q3. When should you use direct quotes for grounding, and what are the two steps?
> [!tip]- Answer
> Use it for long documents (over 20k tokens). First extract word-for-word quotes relevant to the task (or state "No relevant quotes found."), then base the analysis only on those quotes, referenced by number. The guide's example is a GDPR/CCPA privacy policy audit. See [[wiki/01-cookie-settings|Reduce Hallucinations]].

### Q4. How does "verify with citations" work in the press-release example?
> [!tip]- Answer
> Claude drafts using only the provided briefs and reports, then finds a supporting direct quote for each claim. Any claim without a quote is removed, and the spot is marked with empty [] brackets. See [[wiki/01-cookie-settings|Reduce Hallucinations]].

### Q5. What is chain-of-thought verification and how is it enabled?
> [!tip]- Answer
> Use thinking with `display: "summarized"` and review the thinking blocks when an answer looks wrong. This can expose faulty logic or assumptions behind the output. See [[wiki/01-cookie-settings|Reduce Hallucinations]].

### Q6. How do best-of-N verification and iterative refinement differ?
> [!tip]- Answer
> Best-of-N runs the same prompt several times and compares outputs; inconsistencies may signal hallucinations. Iterative refinement feeds an output into follow-up prompts that ask Claude to verify or expand earlier statements, catching inconsistencies. See [[wiki/01-cookie-settings|Reduce Hallucinations]].

### Q7. What does the external knowledge restriction technique instruct Claude to do?
> [!tip]- Answer
> It tells Claude to use only the provided documents and not its general knowledge. This closes the door on invented or outside facts. See [[wiki/01-cookie-settings|Reduce Hallucinations]].

### Q8. Evaluation: You build a contract-review assistant over 50-page documents. Which techniques would you combine first, and why?
> [!tip]- Answer
> Start with the cheap basic rules: allow "I don't know", extract quotes first (documents exceed 20k tokens), and require a citation per claim with retraction of unsupported ones. Add the external knowledge restriction to keep answers inside the contract. Hold best-of-N and thinking review for cases that still look wrong, since they cost more. See [[wiki/01-cookie-settings|Reduce Hallucinations]].
