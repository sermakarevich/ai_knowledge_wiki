> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Gist comment: write-time conflict resolution and a graph-backed wiki

**In one sentence:** In a long comment (crajah, Sep 20, 2026), the author argues that an LLM wiki should resolve contradictions at write time via declared mutually exclusive predicate groups, document-order precedence and "close, never delete" edges, and should compute its index, gap detection and pending state from a graph rather than adjudicating them with LLM sweeps, backing this with LongMemEval and ECT-QA results.

## Key points

- Lint-time contradiction handling is expensive because finding a contradiction means reading both pages: quadratic in pages, repeated every sweep, with an LLM adjudicating each comparison. At write time you already hold the arriving assertion and the one it lands on, so "the cost collapses to a lookup".
- The price of write-time resolution is declaring in advance which claims are mutually exclusive, via "predicate groups" (sets of relations that cannot simultaneously hold between the same ordered pair), e.g. {generates_cash_flow, consumes_cash} and {grounds, certifies}, two of eight on company filings.
- Order by document (publication order, fiscal year, or ingest order), never by extracted dates, because models state a period only when the text happens to say so. Superseded edges are closed (marked and timestamped), never deleted. On the d'Artagnan trilogy (~645k chars), thirteen relationships were closed by a later book with no extractor-supplied dates.
- Two clocks are needed: valid time (when a fact held in the world) and belief time (when the system came to hold it), so reproducing a past answer is a query parameter.
- On LongMemEval (499 of 500 instances), the system scores 94.0% overall vs Zep's 71.2% (temporal-reasoning 96.2% vs 62.4%; knowledge-update 94.9% vs 83.3%); a full-context baseline scores 60.2%. Carrying validity periods through to synthesis is worth +38.4 points on temporal-reasoning and +16.3 on knowledge-update.
- On ECT-QA (six companies, sixteen quarters each) it scores 0.807 Correct vs 0.599 for TG-RAG and 0.406/0.405 for LightRAG and GraphRAG.
- Write-path gates reject rather than repair: no placeholder structure, vague predicates, pronominal or conjunctive entity names, bare quantities as entities, or inverted predicates to express denial. Failing a chunk loudly beats a placeholder that silently poisons the store.
- The index, gap detection and "pending ingest" become computed rather than adjudicated: a recursively clustered graph generates a nested index, query telemetry counts coverage gaps, and a token-budget assembler that drops oversized passages hides failures that cost eight points of LongMemEval accuracy.

## Write-time conflict resolution

The commenter agrees with @madgodinc that conflict resolution belongs at write time, "and the reason is structural rather than stylistic."

- **Why lint is costly:** "A lint pass has to find the contradiction before it can resolve it, and finding it is the expensive half." Two disagreeing pages are discoverable only by reading both. That is quadratic in pages, runs on every sweep, and an LLM adjudicates each comparison.
- **Why write time is cheap:** the comparison is already local, since you hold the arriving assertion and the one it lands on.
- **The price:** you must declare in advance which claims are mutually exclusive, as predicate groups. A later document asserting one relation against a pair that already holds the other closes the earlier edge. "No sweep, no adjudication, no second LLM call."

Two design rules:

| Rule | Reasoning |
|---|---|
| Order by document, never by extracted dates | Models state a period only when the text says so, which is rare. Document order is always available (publication order for a book series, fiscal year for filings, ingest order for everything else) and is robust to backfilling: index 2019 filings after 2024 ones and resolution is still correct, because the declared order governs, not the write order. |
| Close, never delete | A superseded edge is marked and timestamped and stays retrievable. "A wiki that silently overwrites yesterday's claim is worth less than one that can show you the succession." |

The commenter notes @gowtham0992's use of git history to spot stale memories is "the same instinct": the repository already knows which assertion came later.

**Ordinary prose:** on the d'Artagnan trilogy (three novels, ~645k chars, indexed in publication order), thirteen relationships were closed by a later book, including the ally_of edge between d'Artagnan and Aramis once a later volume recasts them as opponents.

**A second clock:** "What is true" and "what did this system believe in March" are different questions, since a source published today can restate a figure from 2019. Model valid time and belief time as separate axes. "Markdown makes this genuinely hard; it is the strongest argument for structure I know."

## Benchmark evidence

LongMemEval is long-horizon chat memory; two of its six categories (knowledge-update and temporal-reasoning) are the gist's problem directly. Full benchmark, nothing sampled, against Zep/Graphiti's published figures:

| Category | Ours (gemini-3.6-flash) | Zep (gpt-4o) |
|---|---|---|
| temporal-reasoning | 96.2% | 62.4% |
| knowledge-update | 94.9% | 83.3% |
| multi-session | 90.2% | 57.9% |
| overall | 94.0% | 71.2% |

- A full-context baseline (whole history in the prompt) scores 60.2%, "worth keeping in mind whenever someone suggests a long context window makes this architecture unnecessary."
- **Caveats:** not a controlled head-to-head; Zep's figures are as published and judged by a single gpt-4o, versus a three-model panel here; two years separate the model generations "in a direction I cannot sign". One instance of 500 is excluded (a session both extraction prompts refused), so the denominator is 499.
- **Ablation:** carrying each relation's validity period through to synthesis (not merely storing it) is worth +38.4 points on temporal-reasoning and +16.3 on knowledge-update, paired on one fixed graph per instance so re-indexing noise cannot explain it. "Storing time is not the hard part. Rendering it into the prompt is."

ECT-QA is the adversarial version: earnings-call transcripts, six companies, sixteen consecutive quarters each, every metric restated every quarter so only the date distinguishes sixteen competing values.

| System | Correct (element-wise protocol) |
|---|---|
| This system | 0.807 |
| TG-RAG | 0.599 |
| LightRAG | 0.406 |
| GraphRAG | 0.405 |

Measured on their corpus slice with a judge they cannot run, so a few points of margin are approximate. The point is that "the two categories which separate systems most are the two that turn on time", and the gap is measurable at benchmark scale.

## Model output as untrusted input: the write path

Responding to @ShootJackal's "model output as untrusted input": verifying an answer against source catches what the model said, but the earlier problem is what the extractor may put into the store. Every extracted record passes deterministic gates, stated as rejections rather than repairs (a record that cannot be made into a well-formed assertion is dropped, not guessed at):

- no placeholder structure
- no vague predicates
- no pronominal or conjunctive entity names
- no bare quantities as entities
- no inverting a predicate to express a denial

The placeholder rule is argued hardest: a synthesised stand-in is indistinguishable from genuine structure once stored, so a transient provider outage mid-run permanently poisons the store. "Failing the chunk loudly is the only option that keeps the artifact trustworthy. A wiki that compounds is a wiki whose early errors compound too."

## Computed instead of adjudicated

**The index.** Building on @kriss-b's observation that the Statement of Applicability naturally becomes the index, the commenter generates the index from a clustered graph: cluster entities into communities, summarise each, then build a topic tree by recursive supergraph clustering (one node per cluster, edge weights summed across the cut, re-cluster, repeat per level).

- A hierarchy built by sweeping a resolution parameter gives levels but no containment guarantee, so drill-down "is lying".
- Recursing over the supergraph guarantees nesting by construction, since level n+1 is built from level n's own nodes.
- Parent summaries are synthesised from child summaries, capping added LLM cost at roughly the cluster count per level.
- Result: an index at several zoom levels that nobody maintains and that cannot drift, because it is derived.

**Lint's other half (gaps).** A wiki cannot normally say what it does not cover. Recording which entities and communities each query touched turns this into counting: which regions got least retrieval attention and which entities were never retrieved. A hash of the query, not its text, is stored so telemetry does not become a second sensitive dataset.

**Common pattern.** @wy-cats found the same with "pending ingest" working better as computed state than as a flag: "A flag has to be maintained and can be wrong; a computed value cannot drift from what it describes. An LLM sweep is the expensive way to rediscover something the write path, a clustering, or a counter already knew."

## The assembler blind spot

Between retriever and model sits an assembler fitting retrieved material into a token budget. A greedy assembler that stops at the first oversized passage silently contributes nothing from that channel, and a wiki page or filing section is routinely larger than a per-channel budget. The model then answers "no information available" while holding the answer, unread.

- Retrieval metrics cannot see this: they are computed over what was found, not what survived into the prompt, so recall@k reads as perfect.
- On LongMemEval the gap between clipping oversized passages and dropping them is eight points of end-to-end accuracy, "larger than most differences between retrieval strategies".
- Remedy: log how many retrieved characters actually reach the model. "One number, and it makes the whole failure class visible."

## Markdown vs structure, and resources

- Markdown is readable, diffable and hand-editable; a graph gives all three up. Which wins depends on whether the wiki is read mostly by people or mostly by systems.
- Both layers are open source and run entirely on PostgreSQL with pgvector, ordinary tables for the graph, one backup, one transaction spanning graph and application rows, no additional services.
- post-graph-rag (the retrieval layer): https://github.com/crajah/post-graph-rag
- post-graph (graph substrate alone, no LLM dependency): https://github.com/crajah/post-graph
- Evaluation and method: https://arxiv.org/abs/2608.24921
- Other write-path problems worth comparing notes on: entity resolution across documents, and structural negation so "not a subsidiary of" is never retrieved as "subsidiary of".

**Covers:** the whole chunk "Uh oh!" (a single gist comment by crajah, Sep 20, 2026), from the write-time conflict argument through the closing repository links. The loading-error text at the start and "Sorry, something went wrong" at the end are page noise.
