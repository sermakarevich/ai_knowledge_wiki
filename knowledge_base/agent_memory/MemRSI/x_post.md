> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution — X post

## Post

Interesting read on agent memory from Liu (Georgia Tech) and Wei (Meta), suggesting split notes from answers, let the writer fix training.
Source-linked notes do it: 77.5 avg, +8.6 over UniversalRAG, half size.
Copy notes, test loop. Would you trust it?
https://arxiv.org/pdf/2611.36706

## Long version

Interesting read on agent memory from Liu (Georgia Tech) and Wei (Meta), suggesting split notes from answers, let the writer fix training.
A dedicated writer keeps State/History/Records notes linked to the source chats plus images, while a frozen reader answers from those alone.
Training compares note options for the same chat on answer quality, then the writer proposes fixes to its own training loop and keeps only tweaks that help held-out chats.
My take: copy the notes setup now, treat the self-fix loop as an experiment.
Full system scores 77.5 avg, 8.6 over UniversalRAG, at half the size; the loop itself adds 2.4 to reach 88.0 on Mem-Gallery.
Caveat: winners were picked by one frozen judge on four held-out chats, so read the loop gain as promising, not proven.
Would you let an agent rewrite the rules it learns by?
https://arxiv.org/pdf/2611.36706

## Reply

Liu, Wei et al. (Georgia Tech / Meta), arXiv, Nov 2026.

## Media

none

## Why this angle

The source's core idea is a memory-writing agent split from the answering agent, allowed to revise its own training loop — carried by the post's line "split notes from answers, let the writer fix training". Chose the structured-notes evidence (77.5 avg, +8.6 over UniversalRAG, half size) over the transfer highs (up to +11.3) because it supports the copy-now verdict from expert.md; kept the single-judge caveat because the +2.4 loop gain rests on it.
