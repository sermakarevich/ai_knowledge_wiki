> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: llm-wiki · GitHub

Scope: Karpathy's "LLM Wiki" idea file (April 2026) plus the long comment thread under it (Sep–Oct 2026). The thread contains the only evidence in the document. Karpathy's own text is a pattern, not a study.

## Claims vs. evidence

| Claim | Evidence in the source | Verdict |
|---|---|---|
| RAG "rediscovers knowledge from scratch on every question", so nothing accumulates | Argument by description only. No comparison with a RAG baseline. | Plausible, unproven |
| An LLM-kept wiki works because bookkeeping cost drops to near zero | Argument by analogy (Memex, abandoned wikis). The one commenter who asked for benchmarks (oefi) got a joke reply. | Unproven |
| `index.md` is enough at ~100 sources and a few hundred pages, no embeddings | Author's own experience. Comment from securityguy says keyword search plus agent-set triggers worked without vectors, and does not claim it beats vectors. | Weak support, no numbers |
| Knowledge compounds when good answers are filed back | Anecdote only. kaimys: "the more we added, the more useful". | Anecdotal |
| Write-time conflict resolution beats lint-time (crajah) | Concrete numbers: LongMemEval 94.0% vs Zep 71.2%, ECT-QA 0.807 vs 0.599. Self-reported by the system's author, on 499 of 500 instances, with no independent rerun. | Real data, but unreplicated |
| sqz saves tokens (24.7% average, 3,003 compressions) | Self-reported session stats. The author admits whole-file re-reads were 1 in 542 reads, so the 92–96% figures apply only to rare repeats. Also says token savings are not billing savings under prompt caching. | Honest, modest, vendor data |
| Cortex quote checking prevents fabricated citations | Test counts (439 to 3,068) show effort, not effectiveness. A past bug let a forged file boundary earn VERIFIED. | Design claim, not measured |

Pattern: the core idea has no measurements. The measured claims come from commenters promoting their own tools.

## Genuinely new vs. repackaged

**Repackaged**
- Memex-style personal knowledge store, wikis, Zettelkasten-style linking. The gist itself cites Bush.
- Index file plus append-only log is classic documentation practice.
- Ingest, query, lint maps onto ETL, serving and data-quality checks.
- Compiling knowledge once instead of re-deriving it is caching or materialised views. Synapse MCP states this outright as the DRY principle.
- Schema file (CLAUDE.md / AGENTS.md) is existing agent practice.

**Genuinely new or sharpened**
- The framing of LLM as maintainer and human as curator. This is the key insight: the bottleneck was never storage or search, it was upkeep labour.
- Filing query answers back as pages, so exploration is also an ingest path.
- Lint as a first-class operation run by the LLM.
- From the comments, the sharper ideas: write-time conflict resolution with "close, never delete" edges and two clocks (valid time vs belief time); the observation that the agent often never consults the wiki at all (orcosto-lab: 2 of 9 sessions re-diagnosed a known failure); and mechanical quote checking with no model involved.

The comments contain more engineering insight per line than the gist. The gist is the seed, the thread is the field report.

## Weaknesses and blind spots

- **No evaluation.** No retrieval quality, no cost, no error rates. "Works surprisingly well" is the whole evidence for the central claim.
- **Error compounding.** The LLM writes the pages and later reads them as truth. A wrong summary is then cited by other pages. The gist's raw layer is immutable, but nothing checks wiki claims against it. Only the Cortex and sidleo comments address this ("unverified" marking, quote checking).
- **Scale ceiling is unstated.** Index-first reading is fine at ~100 sources. Beyond that there is no guidance. Ingest touching 10–15 pages per source also means cost and drift grow with the wiki.
- **Retrieval is not the real problem, use is.** The orcosto-lab audit shows the agent skips the lookup. The gist's answer (put it in the schema) is a rule, not a guarantee. Their own fix admits "it can still be skipped".
- **Contradiction handling is hand-waved.** Lint "flags" contradictions, but finding them is quadratic and LLM-judged, as crajah argues. The gist gives no mechanism for deciding which claim wins.
- **Single-user bias.** Multi-writer, access control, and review gates are barely discussed. Team use is listed as a use case, yet permissions are only in comments.
- **Thread quality is mixed.** Many comments are product ads (FERRSTUDIO, the repeated sqz README posted twice via email). Numbers there are vendor claims. The sqz thread is mostly off-topic for a wiki.
- **Security.** Wiki text goes into agent context, so a poisoned source page is a prompt-injection path. Not discussed.

## Applicability

The idea is cheap to try and low-risk because it is plain markdown in git. The risk sits in trusting the output without checks.

**Relevance to my work**

- **AI/ML engineering**
  - This knowledge base (`~/ai`, with digest, summary, wiki pages, critical analysis) already is this pattern. The useful part is what it lacks: a lint pass, a log, and write-time gates.
  - Run lint as a scheduled job through `af`. Check for contradictions, orphans and stale claims. Report them rather than auto-fix.
  - Use `jev` for cheap classification of page types or node types, as one commenter suggests, instead of an LLM call per page.
  - For evaluation: build a small question set over the KB and compare index-first reading against search. This fills the gap the gist leaves open.
- **Agentic systems**
  - The "agent never consults memory" finding matters most. Put short lessons in tool descriptions or hooks, not only in AGENTS.md.
  - Treat memory writes as gated: reject rather than repair, return a commit SHA as proof of save, mark unconfirmed content as unverified.
  - The sqz ideas (deterministic compression, lazy tool descriptions, regret signals) are worth a look for long agent sessions. Check the vendor numbers on our own traces first, because prompt caching can cancel the savings.
- **Elisity data platform**
  - A wiki of schemas, table meanings, Athena query recipes and known data quirks would help agents that query the data lake. These facts change slowly and are re-derived often today.
  - Fit is good for runbooks and component docs (the `elisity-kb` content). Fit is poor for raw telemetry or anything that changes by the minute.
  - Customer or network data must not be ingested into a wiki that an agent can quote. Keep it to metadata, definitions and procedures.
  - Staleness is the main risk: table schemas change. A `lnk stale`-style check (does the referenced table or column still exist?) is directly reusable.

## What this changes

- Frame knowledge work as "compile once, keep current" and ask for a lint pass on every KB, not only an ingest pass.
- Add three items to our KB workflow: an append-only log, a lint job via `af`, and a rule that answers worth keeping get filed back.
- Do not rely on schema rules alone. Pair them with hooks or tool descriptions.
- Be sceptical of benchmark numbers in comments until reproduced. Ask for baselines.
- Suggest to the user: add this analysis, and the write-time conflict and quote-checking ideas, to the `skills_and_context_engineering` topic.

## Verdict

The core idea is simple, sound and already half-adopted in our KB, but it is unmeasured. The best material is in the comments: write-time gates, quote checking and the "agent skips the lookup" audit. Take the pattern, add the safeguards the gist omits, and measure it on our own questions before trusting it for Elisity data.

**trial**
