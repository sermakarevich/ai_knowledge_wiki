> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Reduce hallucinations - Claude Platform Docs — X post

## Post

Anthropic's guide to fewer hallucinations has no benchmarks, no error rates. Advice, not research.

Still a fine checklist for document Q&A:
1. Let Claude say "I don't know"
2. Make it quote the document first
3. Drop claims without a quote

Do you verify the quotes in code?

## Long version

Anthropic's guide to fewer hallucinations has no benchmarks, no error rates. It's advice, not research. Even "can drastically reduce false information" comes with no number.

Still a good checklist for any document Q&A:
1. Let Claude say "I don't know" instead of guessing
2. For documents over 20k tokens, make it copy word-for-word quotes first, then answer only from them
3. Make each claim carry a quote, and remove claims that have none

The weak spot: the same model finds the quote for its own claim. It can invent one or pick a loose match. A plain string match against the source catches that, and the guide never mentions it.

Do you check quotes in code, or trust the model?

## Reply

Source: Anthropic, Claude Platform Docs "Reduce hallucinations", undated. https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations

## Media

none

## Why this angle

The take rests on critical_thinking.md: "Sound, low-risk, widely agreed advice presented without any evidence of size or cost" and weakness 2, "Find a supporting quote for each claim asks the same model to audit itself."
I led with the missing evidence (the guide's own "can drastically reduce" has no number) and kept the three basic strategies as the checklist; best-of-N and thinking review were cut as less useful. Alternative angle: best-of-N catches random errors but not consistent ones.
