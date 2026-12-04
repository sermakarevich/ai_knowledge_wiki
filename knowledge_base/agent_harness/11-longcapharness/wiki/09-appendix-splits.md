[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Splits: Category Subtask Dev/Test Totals and Recall
**In one sentence:** The chunk reports appendix dev/test/total counts for 34 subtasks (2,192 dev / 59,423 test / 61,615 total) and the LongBench-v2 domain split (50 dev / 403 test / 453 total, 10 dev per domain).
## Key points
- The appendix table covers 34 subtasks with 2,192 development, 59,423 test, and 61,615 total records.
- Recall subtasks each total 500 records: json_kv (54 dev / 446 test), niah_multikey_2 (5 / 495), niah_multikey_3 (5 / 495), and niah_multivalue (6 / 494).
- RAG subtasks total 1,500–3,000 each: rag_hotpotqa (45 / 1,455 / 1,500), rag_natural_questions (90 / 2,910 / 3,000), rag_popqa (720 / 2,280 / 3,000), and rag_triviaqa (90 / 2,910 / 3,000).
- ICL and RULER subtasks each total 2,500 records, with small dev counts (5–15) and ~2,485–2,495 test records each.
- Re-rank has one subtask, rerank_msmarco, with 210 dev / 405 test / 615 total records.
- LongBench-v2 (Table 9) breaks 50 development and 403 held-out evaluation records across five non-code domains, with ten development records per domain.
- In LongBench-v2, test records exclude the development subset, and one table note states the subtask breakdown sums over all five lengths.
---
## Dev/test/total by category and subtask
**Covers:** Appendices: dev/test split table, capability decompositions, and per-task details.

| Category | Subtask | Dev. | Test | Total |
|---|---|---:|---:|---:|
| Recall | json_kv | 54 | 446 | 500 |
| Recall | niah_multikey_2 | 5 | 495 | 500 |
| Recall | niah_multikey_3 | 5 | 495 | 500 |
| Recall | niah_multivalue | 6 | 494 | 500 |
| RAG | rag_hotpotqa | 45 | 1,455 | 1,500 |
| RAG | rag_natural_questions | 90 | 2,910 | 3,000 |
| RAG | rag_popqa | 720 | 2,280 | 3,000 |
| RAG | rag_triviaqa | 90 | 2,910 | 3,000 |
| ICL | icl_banking77 | 15 | 2,485 | 2,500 |
| ICL | icl_clinic150 | 15 | 2,485 | 2,500 |
| ICL | icl_nlu | 15 | 2,485 | 2,500 |
| ICL | icl_trec_coarse | 15 | 2,485 | 2,500 |
| ICL | icl_trec_fine | 15 | 2,485 | 2,500 |
| Re-rank | rerank_msmarco | 210 | 405 | 615 |
| LongQA | infbench_choice | 155 | 345 | 500 |
| LongQA | infbench_qa | 145 | 355 | 500 |
| LongQA | narrativeqa | 150 | 350 | 500 |
| Citation | alce_asqa | 15 | 485 | 500 |
| Citation | alce_qampari | 15 | 485 | 500 |
| Summarization | infbench_sum_eng | 150 | 350 | 500 |
| Summarization | multi_lexsum | 150 | 350 | 500 |
| RULER | ruler_cwe | 5 | 2,495 | 2,500 |
| RULER | ruler_fwe | 5 | 2,495 | 2,500 |
| RULER | ruler_niah_multikey_1 | 8 | 2,492 | 2,500 |
| RULER | ruler_niah_multikey_2 | 5 | 2,495 | 2,500 |
| RULER | ruler_niah_multikey_3 | 5 | 2,495 | 2,500 |
| RULER | ruler_niah_multiquery | 7 | 2,493 | 2,500 |
| RULER | ruler_niah_multivalue | 7 | 2,493 | 2,500 |
| RULER | ruler_niah_single_1 | 13 | 2,487 | 2,500 |
| RULER | ruler_niah_single_2 | 14 | 2,486 | 2,500 |
| RULER | ruler_niah_single_3 | 7 | 2,493 | 2,500 |
| RULER | ruler_qa_1 | 15 | 2,485 | 2,500 |
| RULER | ruler_qa_2 | 15 | 2,485 | 2,500 |
| RULER | ruler_vt | 6 | 2,494 | 2,500 |
| Total | 34 subtasks | 2,192 | 59,423 | 61,615 |

Quoted table note fragment from the chunk:

> "report the length and subtask breakdowns; the latter sums over all five lengths."

## C.2 LongBench-v2 domain split (Table 9)
**Covers:** Appendix C.2 LongBench-v2 — Table 9 dev/test/total by domain.

Verbatim claim from the chunk:

> "Table 9 breaks down the 50 development and 403 held-out evaluation records across five non-code domains, with ten development records per domain."

> "Table 9: LongBench-v2 split by domain. Test records exclude the development subset."

| Domain | Development | Test | Total |
|---|---:|---:|---:|
| Single-Document QA | 10 | 165 | 175 |
| Multi-Document QA | 10 | 115 | 125 |
| Long In-context Learning | 10 | 71 | 81 |
| Long-dialogue History Understanding | 10 | 29 | 39 |
| Long Structured Data Understanding | 10 | 23 | 33 |
| Total | 50 | 403 | 453 |
