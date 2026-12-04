> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Reduce hallucinations - Claude Platform Docs

*Basis: the digest and the single wiki page only. No outside sources were checked, so every "not shown" below means "not shown in this page", not "false".*

## Claims vs. evidence

| Claim in the guide | Evidence given | Assessment |
|---|---|---|
| Letting Claude say "I don't know" "can drastically reduce false information" | None. One example prompt, no numbers | Plausible, but unmeasured. "Drastically" is a marketing word here |
| Extract word-for-word quotes first for documents over 20k tokens | None. The 20k threshold has no stated origin | Sensible practice. The cutoff looks like a rule of thumb, not a tested boundary |
| Cite a quote per claim, retract claims with no quote | None | Mechanically checkable, which is its strength. Still, the model itself judges "supported" |
| Best-of-N: inconsistency across runs may signal hallucination | None | Known idea (self-consistency). The guide says "may", which is honest |
| Reviewing summarized thinking exposes faulty logic | None | Weak. Summarized thinking is a summary, not the raw reasoning, so it may not show why the answer was wrong |
| Hallucination hurts "even in the most advanced models" | None | A general statement, not a finding |

Short version: the page is a list of recipes with no benchmarks, no error rates, no before/after comparisons. Everything rests on the reader's trust.

## Genuinely new vs. repackaged

- **Repackaged:** almost all of it. Permission to abstain, quote-grounding, self-consistency (best-of-N), and iterative self-checking are standard prompt-engineering advice that has circulated for years.
- **Product-specific, but small:** the instruction to use thinking with `display: "summarized"` ties the advice to a current Claude API feature. That is the only part that is tied to this platform.
- **Useful packaging:** the three worked examples (M&A report, GDPR/CCPA policy audit, press release) make the patterns concrete. The "remove the claim and leave empty [] brackets" trick is a neat, visible failure signal.
- **Not new, and not claimed to be:** the guide does not pretend to be research. It is documentation.

## Weaknesses and blind spots

1. **No measurement.** No numbers on how much each technique helps, what it costs, or when it fails.
2. **Self-verification circularity.** "Find a supporting quote for each claim" asks the same model to audit itself. It can fabricate a quote or pick a loosely matching one. The page does not say to check quotes against the source with code (a plain string match would do).
3. **Two different problems blended.** Hallucination from missing knowledge (the model invents facts) and unfaithfulness to a given document (the model drifts from the context) need different fixes. The page treats them together.
4. **Consistent is not correct.** Best-of-N catches random errors. A model that is confidently and repeatedly wrong gives the same answer N times and passes the test.
5. **Cost and latency ignored.** Best-of-N, two-step quoting, and iterative refinement multiply tokens and time. No guidance on when this is worth it.
6. **"Use only provided documents" is a request, not a guarantee.** The model can still blend in memorized knowledge. No advice on testing for leaks.
7. **Retrieval quality is missing.** If the documents are wrong or incomplete, grounded answers are wrong too. Nothing on retrieval, freshness, or conflicting sources.
8. **No evaluation loop.** No suggestion to build a test set of known-answer questions to measure hallucination rate before and after a prompt change.
9. **Thin on agents.** Multi-step tool use, where errors compound across steps, is not covered.
10. **Captured page quality.** The wiki chunk is titled "Cookie settings" because the capture began with a consent banner; the whole guide is one page, so depth is limited by the source itself.

## Applicability

When it works: documents are supplied, claims can be traced to text, and a wrong answer has a clear cost (legal, compliance, reporting). When it does not: open-ended knowledge questions, where there is no source to quote.

**Relevance to my work**
- **AI/ML engineering:**
  - Use the "I don't know" instruction and quote-first pattern as default prompt blocks for any document-QA or summarization pipeline.
  - Replace the model's own "find a supporting quote" step with a programmatic check that each quote is a literal substring of the source. This closes the circularity gap (weakness 2).
  - Build a small labeled set (answerable and unanswerable questions) and measure abstention rate and false-claim rate. The guide gives no baseline, so we must create one.
  - Cheap, calibrated judges (e.g. `jev check`) could score "is this claim supported by this quote" at far lower cost than a second full LLM pass.
- **Agentic systems:**
  - Best-of-N and iterative refinement map to retry/verify loops, but cap the spend. Each pass costs tokens and compounds latency.
  - Agents should be allowed to return "insufficient information" as a valid terminal state instead of guessing, and the orchestrator should handle that state explicitly.
  - Verification should be external (tests, tool results, string matches), not the same model re-reading its own work.
- **Elisity data platform:**
  - For questions over the data lake (Athena results, asset and policy data), ground answers in the returned rows: require the model to cite the query result and say "no data" when a query returns nothing.
  - For KB and runbook Q&A (the `elisity-kb` content), apply "use only provided documents" and require the cited passage, so engineers can verify a runbook step before running it.
  - Numeric claims (counts, percentages) should be recomputed by code, not trusted from model prose.
  - Customer-facing security summaries are a high-cost-of-error area; the retract-unsupported-claims pattern fits well.

## What this changes

- Little in what we know; it confirms existing practice rather than adding to it.
- It gives a ready checklist to audit our own prompts: do they permit abstention, force quotes first, and demand per-claim support?
- It sharpens one decision: do verification in code where possible, and treat model self-checks as a second line, not the first.
- It suggests adding a hallucination test set to our evaluation habits, which the guide itself never asks for.

## Verdict

Sound, low-risk, widely agreed advice presented without any evidence of size or cost. Worth using as a baseline checklist, but not worth treating as a source of findings. The real gains will come from adding what it leaves out: programmatic quote checks, measurement, and cost limits.

**adopt** (as a baseline prompt checklist, paired with our own measurement)
