> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject — X post

## Post

Interesting read on library tagging from SemEval-2025, a shared AI test, saying retrieve-then-rerank beats prompting a big LLM.
Small ensembles beat 72B+ models; re-rank nearly doubled recall vs retrieval alone.
Is tagging retrieval, not generation?
https://arxiv.org/abs/2504.07199

## Long version

Interesting read on library tagging from SemEval-2025, a shared AI test, saying retrieve-then-rerank beats prompting a big LLM.
14 teams tagged German and English science and tech records from the TIB catalog, scored by recall plus librarian review of GND headings, a fixed list.
Best recall: classic extreme-label (XMTC) classifier plus LLM-made synthetic data. Best librarian precision: 7 small models, few-shot, no fine-tuning. Both beat 72B and 130B-scale pipelines.
Re-rank nearly doubled recall vs retrieval alone; plain GPT-4o prompting ranked below all serious teams and kept breaking on output format.
Small print: only 122 records got librarian review, so treat ranks as close.
Engineering beats scale for fixed-vocabulary tagging. Is tagging retrieval, not generation?
https://arxiv.org/abs/2504.07199

## Reply

SemEval-2025 Task 5 organizers (TIB / LLMs4Subjects shared task), 2025

## Media

Table 2 — overview of 12 teams' methods, LLMs/embeddings used, and quantitative plus qualitative ranks

## Why this angle

Core idea: on a 200K-label library taxonomy, retrieve-then-rerank pipelines beat prompting a big LLM — carried by the post's line "retrieve-then-rerank beats prompting a big LLM".
Chose the small-beats-big take (Annif's XMTC plus synthetic data 1st on recall, DNB-AI's fine-tune-free 7-model ensemble 1st with librarians, 72B/130B pipelines not dominating) with TartuNLP's re-rank-nearly-doubles-recall as the one comparable number, over domain and record-type splits.
Left the thin-sample caveat (122 librarian-reviewed records, no significance tests) to one line in the long version since it softens but does not overturn the pattern.
