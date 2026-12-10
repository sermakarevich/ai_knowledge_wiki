> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Token Statistics and Full Multi-Document QA Results

**In one sentence:** The appendix lists how many tokens each model's prompts use for the QA and key-value tasks, and gives the full accuracy tables for multi-document QA, which show the best accuracy when the answer document is first (or last) and the worst in the middle.

## Key points
- Multi-document QA prompts grow roughly linearly: for GPT-3.5-Turbo, about 1475.6 tokens (10 docs), 2946.2 (20 docs) and 4419.2 (30 docs) on average.
- LongChat-13B (16K) needs the most tokens for the same prompts (1749.9 / 3464.6 / 5181.9 average; max 7729 at 30 docs), more than MPT-30B, GPT-3.5-Turbo and Claude-1.3.
- GPT-3.5-Turbo and Claude-1.3 have identical token statistics in every table, so the numbers are shared.
- Key-value (KV) retrieval prompts are much longer: from 3768.7 average tokens (75 pairs, GPT-3.5-Turbo) up to 21467.3 (300 pairs, LongChat-13B), with very small spread (stdev 19.1–50.7).
- With 10 documents, GPT-3.5-Turbo scores 76.8% when the answer is at index 0, but 61.2% at index 4 and 62.4% at index 9.
- With 20 documents, GPT-3.5-Turbo falls from 75.8% (index 0) to 53.8% (index 9), then recovers to 63.2% (index 19).
- With 30 documents, MPT-30B-Instruct has its lowest score, 49.0%, at index 14, and its highest, 54.1%, at index 29, with 51.6% at index 0.
- The extended-context versions (Claude-1.3 100K, GPT-3.5-Turbo 16K) match their standard versions to within about 0.3 points in the 10- and 20-document tables.

---

## Token count statistics (Tables 2–4)

Table 2: Token count statistics for each of the evaluated models on the closed-book and oracle multi-document question answering settings.

| Model | 10 docs avg ± stdev | max | 20 docs avg ± stdev | max | 30 docs avg ± stdev | max |
|---|---|---|---|---|---|---|
| LongChat-13B (16K) | 1749.9 ± 112.4 | 2511 | 3464.6 ± 202.3 | 4955 | 5181.9 ± 294.7 | 7729 |
| MPT-30B | 1499.7 ± 88.5 | 1907 | 2962.4 ± 158.4 | 3730 | 4426.9 ± 230.5 | 5475 |
| GPT-3.5-Turbo | 1475.6 ± 86.5 | 1960 | 2946.2 ± 155.1 | 3920 | 4419.2 ± 226.5 | 6101 |
| Claude-1.3 | 1475.6 ± 86.5 | 1960 | 2946.2 ± 155.1 | 3920 | 4419.2 ± 226.5 | 6101 |

Table 3: Token count statistics for each of the evaluated models on each of the document question answering settings. (The extracted text labels the columns as KV-pair settings, as in Table 4 below.)

Table 4: Token count statistics for each of the evaluated models on each of the key-value (KV) retrieval settings.

| Model | 75 KV pairs avg ± stdev | max | 140 KV pairs avg ± stdev | max | 300 KV pairs avg ± stdev | max |
|---|---|---|---|---|---|---|
| LongChat-13B (16K) | 5444.5 ± 19.1 | 5500 | 10072.4 ± 24.1 | 10139 | 21467.3 ± 35.9 | 21582 |
| MPT-30B | 4110.5 ± 23.8 | 4187 | 7600.9 ± 31.1 | 7687 | 16192.4 ± 46.6 | 16319 |
| GPT-3.5-Turbo | 3768.7 ± 25.6 | 3844 | 6992.8 ± 34.1 | 7088 | 14929.4 ± 50.7 | 15048 |
| Claude-1.3 | 3768.7 ± 25.6 | 3844 | 6992.8 ± 34.1 | 7088 | 14929.4 ± 50.7 | 15048 |

## G. Full Multi-Document Question Answering Results

This section tabulates model performance when evaluated on the multi-document QA task with varying numbers of documents (Figure 5). "Index n" indicates performance when the document with the answer occurs at position n + 1, where lower indices are closer to the start of the input context. For example, index 0 refers to performance when the document with the answer is placed at the very start of the context (i.e., first amongst all documents).

### G.1 10 total retrieved documents (Table 5)

| Model | Index 0 | Index 4 | Index 9 |
|---|---|---|---|
| Claude-1.3 | 62.9% | 58.3% | 59.7% |
| Claude-1.3 (100K) | 63.1% | 58.3% | 59.7% |
| GPT-3.5-Turbo | 76.8% | 61.2% | 62.4% |
| GPT-3.5-Turbo (16K) | 76.9% | 61.0% | 62.5% |
| MPT-30B-Instruct | 60.2% | 56.2% | 59.7% |
| LongChat-13B (16K) | 72.1% | 58.9% | 58.5% |

### G.2 20 total retrieved documents (Table 6)

| Model | Index 0 | Index 4 | Index 9 | Index 14 | Index 19 |
|---|---|---|---|---|---|
| Claude-1.3 | 59.9% | 55.9% | 56.8% | 57.2% | 60.1% |
| Claude-1.3 (100K) | 59.8% | 55.9% | 57.0% | 57.4% | 60.0% |
| GPT-3.5-Turbo | 75.8% | 57.2% | 53.8% | 55.4% | 63.2% |
| GPT-3.5-Turbo (16K) | 75.7% | 57.3% | 54.1% | 55.4% | 63.1% |
| MPT-30B-Instruct | 53.7% | 51.8% | 52.2% | 52.7% | 56.3% |
| LongChat-13B (16K) | 68.6% | 57.4% | 55.3% | 52.5% | 55.0% |

### G.3 30 total retrieved documents (Table 7)

| Model | Index 0 | Index 4 | Index 9 | Index 14 | Index 19 | Index 24 | Index 29 |
|---|---|---|---|---|---|---|---|
| Claude-1.3 | 59.1% | 55.1% | 54.8% | 55.7% | 56.4% | 56.2% | 59.9% |
| Claude-1.3 (100K) | 59.1% | 55.1% | 54.9% | 55.7% | 56.6% | 56.1% | 60.0% |
| GPT-3.5-Turbo (16K) | 73.4% | 55.1% | 50.5% | 50.9% | 51.8% | 54.9% | 63.7% |
| MPT-30B-Instruct | 51.6% | 51.3% | 51.2% | 49.0% | 49.6% | 51.3% | 54.1% |
| LongChat-13B (16K) | 66.9% | 54.8% | 52.5% | 52.9% | 52.2% | 51.3% | 55.1% |

**Covers:** Tables 2–4 (token count statistics) and Appendix G, Tables 5–7 (full multi-document QA results for 10, 20 and 30 documents)
