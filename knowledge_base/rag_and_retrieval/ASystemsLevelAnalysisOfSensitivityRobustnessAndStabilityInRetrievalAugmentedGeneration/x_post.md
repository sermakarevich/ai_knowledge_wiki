> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation — X post

## Post

Interesting read on RAG answers from a systems study on arXiv, suggesting more passages can hurt answers.
Retrieval up, answers peaked at k=3 then fell.
More context is guilty until proven useful.
Prompt had answer 82%, score 0.20.
Do you check the prompt?
https://arxiv.org/abs/2606.28337

## Long version

Interesting read on RAG answers from a systems study on arXiv, suggesting more passages can hurt answers. It ran 56 tests over chunk size and top-k: retrieval kept rising, answers peaked at k=3 then fell. More context is guilty until proven useful.
So track what survives into the prompt, not just the final score.
Worst case had the answer in the prompt 82% yet scored 0.20 exact match. Small chunks lost 23 of 500 answers before retrieval vs 3 for large chunks. Tokens grew 242 to 470 from k=2 to k=5.
Small single-corpus setup with one FLAN-T5-base generator and 452-token budget, so use as a check method, not a default.
Do you tune top-k on retrieval or on final answers?
https://arxiv.org/abs/2606.28337

## Reply

Systems RAG study on arXiv, 2026

## Media

none

## Why this angle

Core idea: broader retrieval improves coverage but can hurt generation, carried by "suggesting more passages can hurt answers".
Chose run 23 (prompt had answer 82% yet scored 0.20) over grid means because it is the compact cautionary datum the critical thinking flags. Kept k=3 peak only as observation with a small-setup caveat, since the sweet spot does not transfer.
