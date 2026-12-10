> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Matching questions to tags, schemas and metadata

**In one sentence:** Both sources show that matching a question to schema via collective or bidirectional retrieval of a small high-recall subset beats single-vector lookup and full-schema prompting, lifting downstream SQL accuracy.

## Key points
- Schema subsetting is framed as retrieving a small subset R(x) that covers the gold elements, because full thousand-table schemas do not fit prompts, cost per-token charges, and distract the generator ([[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]])
- CRUSH4SQL hallucinates a minimal query-adequate schema K(x) with a few-shot LLM and uses each hallucinated table.column probe for nearest-neighbor candidate retrieval, bridging lexical gaps such as Cameroon to Country ([[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]])
- Candidates are filtered by a budget-limited collective objective combining entropy-discounted coverage of every probe with same-table and foreign-key connectivity, solved greedily ([[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]])
- At budget 10 CRUSH recalls 83% of gold columns on SpiderUnion, 71% on BirdUnion, and 58% of gold tables on SocialDB, beating Single DPR and ColBERT, with gains carrying into RESDSQL Exact and Execution Match up to about budget 30 ([[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]])
- The bidirectional approach enriches the question by decomposition plus keyword, keyphrase, and value extraction, then runs complementary table-first-to-columns and column-first-to-tables paths merged by table union and column aggregation ([[../../../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]])
- On BIRD the bidirectional variants reach roughly 91-93% recall at 19-26% false-positive rate and beat full-schema zero-shot execution accuracy by 3-6 points, closing about half the full-to-perfect gap without query refinement, at 6 calls and 10.5k tokens versus 300k+ tokens for CHESS ([[../../../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]])
- Failures concentrate in missed explicit columns (37%), name mismatch from formatting and casing (33%), and partial-match misses (23%), with distinct sample column values and minimal zero-shot prompts used to isolate the linking contribution ([[../../../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]])

---
## What the sources agree on
Full schemas hurt Text-to-SQL through token overhead and distracting elements, so a compact high-recall subset is the right intermediate; both cover all question parts through multiple probes or two retrieval directions rather than one embedding, and both report recall gains translating into execution-accuracy gains without fixing the SQL afterward.

## Where they differ
CRUSH4SQL hallucinates a proxy schema with no access to the client schema and optimizes coverage plus graph connectivity over dense-retrieval candidates, while the bidirectional method feeds the full schema plus distinct values to the LLM with question augmentation and merges two LLM retrieval paths by union; CRUSH4SQL is evaluated mainly by recall at fixed budgets on union-scale schemas, the other by recall versus false-positive rate and zero-shot execution accuracy with cost and latency.

## Evidence quality
Both are paper-level evaluations on Spider and BIRD family benchmarks (SpiderUnion, BirdUnion, SocialDB; BIRD dev with 1,534 pairs and Spider dev with 1,034 examples) with named baselines (Single DPR, ColBERT; CHESS, RSL-SQL) and ablations for each design piece; limits are SocialDB table-only gold labels, reported sensitivity of few-shot and smaller-model behavior, and augmentation quality around 81-82% aligned on manual review.

## Sources in this sub-topic
| source | kind | what it contributes |
|---|---|---|
| [[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary\|CRUSH4SQL]] | paper | Hallucinate-then-collectively-retrieve schema subsetting with coverage plus connectivity, evaluated on SpiderUnion, BirdUnion, and SocialDB |
| [[../../../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary\|BiSchemaLink]] | paper | Context-augmented bidirectional table-first and column-first retrieval merged by union, evaluated on BIRD and Spider for recall, FPR, accuracy, and cost |
