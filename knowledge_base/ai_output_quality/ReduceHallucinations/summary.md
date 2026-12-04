# Reduce hallucinations - Claude Platform Docs

**Article:** [Reduce hallucinations](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) — Claude Platform Docs (Anthropic), undated

## Human Readable TL;DR

Sometimes Claude writes things that are wrong or that do not match the documents it was given. This guide lists prompt habits that make this less likely. The basic habits are to let Claude say "I don't know", to make it copy exact quotes from long documents before it analyzes them, and to make it back each claim with a quote or remove the claim. The advanced habits are to read Claude's summarized reasoning when an answer looks wrong, to run the same prompt several times and compare the answers, to feed answers back for checking, and to forbid Claude from using anything but the supplied documents.

## TL;DR

The page defines a hallucination as text that is factually incorrect or inconsistent with the given context, and notes it can undermine the reliability of AI-driven solutions even in the most advanced models. It offers three basic strategies: explicitly allow Claude to admit uncertainty, ground long-document (over 20k tokens) work in word-for-word extracted quotes, and verify output with per-claim citations and retraction of unsupported claims. It adds four advanced techniques: chain-of-thought verification (thinking with `display: "summarized"`), best-of-N consistency checks, iterative refinement, and restricting Claude to provided documents instead of general knowledge. Each basic strategy comes with a worked prompt example (M&A report analysis, GDPR/CCPA policy audit, press release drafting).

---

## Problem & Motivation

Language models can generate text that sounds confident but is factually wrong or contradicts the context supplied in the prompt. The guide treats this as a reliability problem for anyone building products on Claude, since even the strongest models are affected. Its purpose is practical: give developers prompt-level guardrails that reduce false output and make it easier to detect when it still happens. The page appears in the "strengthen guardrails" part of the test-and-evaluate docs.

## Main Original Ideas

1. **Permission to say "I don't know".** Explicitly telling Claude it may admit uncertainty "can drastically reduce false information". The example prompt casts Claude as an M&A advisor reviewing a report on ExampleCorp's potential acquisition of AcmeCo (financial projections, integration risks, regulatory hurdles) and supplies a fixed phrase: "I don't have enough information to confidently assess this."

2. **Direct quotes for grounding.** For documents longer than 20k tokens, first ask Claude to extract word-for-word quotes relevant to the task, then base the analysis only on those quotes, referenced by number. The example is a Data Protection Officer role auditing an updated privacy policy for GDPR and CCPA compliance in two steps, with the fallback answer "No relevant quotes found."

3. **Verification with citations.** Claude must cite a quote or source for each claim, or after drafting must find a supporting quote for every claim and retract any claim without one. The example is a press release for AcmeSecurity Pro written using only the supplied product briefs and market reports, where unsupported claims are removed and their place marked with empty [] brackets.

4. **Chain-of-thought verification.** Enable thinking with `display: "summarized"` and read the thinking blocks when an answer looks wrong, so faulty logic or assumptions become visible.

5. **Best-of-N verification.** Run the same prompt several times and compare. Inconsistencies between runs may indicate hallucinations.

6. **Iterative refinement.** Feed an output into a follow-up prompt that asks Claude to verify or expand its earlier statements, which can expose inconsistencies.

7. **External knowledge restriction.** Tell Claude explicitly to use only the provided documents and not its general knowledge.

## Key Findings

The page is a how-to guide and presents no experiments, benchmarks, or measured numbers. Its one quantitative-sounding claim is qualitative: allowing uncertainty "can drastically reduce" false information. The strategies split into prevention (uncertainty permission, quote grounding, knowledge restriction) and detection (citation checks, summarized reasoning review, best-of-N, iterative refinement). The citation-based approach is auditable, because every claim in the output can be traced to a quote or removed. The page does not claim any technique eliminates hallucinations.

## Suggestions & Future Directions

The guide recommends starting with the basic strategies, which are cheap prompt changes, and adding the advanced techniques when a use case needs more assurance or when a specific answer looks wrong. It suggests combining techniques, for example grounding in quotes and then verifying each claim. It gives no roadmap or open-problems list. The captured page text also does not describe limitations or costs, such as the extra tokens spent on repeated runs.

## Authors & Institutions

Published by Anthropic as part of the Claude Platform documentation (docs.claude.com). No individual authors or publication date are given on the captured page. The text of the page capture begins with a cookie consent banner, which is not part of the article.
