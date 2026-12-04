> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# An Extreme Multi-label Text Classification (XMTC) Library Dataset: What if we took "Use of Practical AI in Digital Libraries" seriously? — X post

## Post

Interesting read on library AI from D'Souza et al., TIB librarians: tag books with trusted IDs, not free text.
136k EN/DE records, 207k GND terms. Trained 0.60 vs LLM-only 0.49 top-5.
My take: LLMs get close, exact needs training.
Help for catalogers?
https://arxiv.org/abs/2603.10876

## Long version

Interesting read on library AI from D'Souza et al., TIB librarians: tag books with trusted IDs, not free text.
Dataset: 136k EN/DE records, 207k GND terms, the German subject authority.
My take: LLMs guess close, exact needs training.
Trained hybrid 0.60 vs 0.49 LLM-only at top-5.
Plain retrieval trails at 0.36. Records are real catalog entries with expert labels, split into fixed train/dev/test sets.
Three systems compared: embedding retrieval, few-shot LLM plus mapping to GND, and trained ANNIF hybrid with translation and reranking.
Librarian checks found many misses were near-synonyms, and free-text guesses like Spoofing landed on the wrong GND entry.
Small human check (50 records), no proof yet it saves cataloger time.
Where would you trust such a helper: triage, suggestions, or validation?

## Reply

D'Souza et al. (TIB), 2026 — arXiv 2603.10876

## Media

Table 5: nDCG evaluation scores across systems and settings (test-set scoreboard)

## Why this angle

Core idea: library AI should map each record to trusted GND subject IDs, carried by the line "tag books with trusted IDs, not free text".
Chose the trained-vs-prompted gap (0.60 vs 0.49 top-5) over taxonomy stats because it carries the verdict that LLMs need grounding by trained rankers.
Left the fusion/mapping error taxonomies and the German-skew caveats out of the short post; pick those if you want a methods angle instead.
