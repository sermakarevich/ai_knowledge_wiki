> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# TopoGraphRAG-Bench: Evaluating Multimodal GraphRAG on Layout-Grounded Evidence Reasoning — X post

## Post

Interesting read on TopoGraphRAG-Bench from Li et al, NC State team: RAG must trace links, not just passages.
2,024 Qs, 201 docs: single, linked, 3-6 joins.
Hops decide, not recall. Text-only HippoRAG 0.90 to 0.17 text to mixed bridge.
Answers or steps?
https://arxiv.org/abs/2610.09360

## Long version

Interesting read on TopoGraphRAG-Bench from Li et al, NC State team: RAG must trace links, not just passages.
Built from text, figure, table units: 2,024 Qs, 201 long docs, single, bridge chains, 3-6 joins
Hops decide, not recall. RAG-Anything leads retrieval, MegaRAG tops steps.
Text-only HippoRAG falls 0.90 to 0.17 from text to mixed bridge; cross-modal synthesis tops out near 0.43, overall accuracy ties near 0.53.
I would copy the step-coverage check into my own evals before trusting answer scores.
Are you scoring answers or the steps behind them?
https://arxiv.org/abs/2610.09360

## Reply

Ruochi Li et al. (NC State / UNT / Wyoming), NeurIPS 2026 Evaluations track, arXiv Oct 2026.

## Media

none

## Why this angle

The paper's core idea is that document RAG must recover the evidence topology, not just retrieve passages, carried by the line "RAG must trace links, not just passages". I chose the recall-vs-hops rank flip (RAG-Anything tops retrieval while MegaRAG tops steps) over the accuracy leaderboard because the accuracy CIs overlap (0.530 vs 0.535, a tie) while the step-coverage collapse (HippoRAG 0.90 to 0.17 text to mixed bridge) is structural and survives every split.
