> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Memory Matters, but Retrieval Is Not Enough: An Empirical Study of Memory Systems — X post

## Post

Interesting read on memory from Waseem et al. with Etteplan, an engineering firm: memory helps, but fetching is not using.
Acontext, a skill memory, fetched ~15 notes/run, used 15%; tasks finished 2.5% at best.
Count use, not fetches. Do you check yours?
https://arxiv.org/abs/2611.35997

## Long version

Interesting read on memory from Waseem et al. with Etteplan, an engineering firm: memory helps, but fetching is not using.

They ran 3 memory systems (Mem0, Hindsight, Acontext, each a way to store and fetch notes across steps) against no memory on 40 six-step shopping tasks where each step builds on earlier ones, with 3 models.

Memory raised partial progress (Mem0 0.32 vs 0.24 with no memory), yet full 6-step tasks finished 2.5% at best, and the busiest system, Acontext, fetched ~15 notes a run but only 15% got used. Gains also depended on the model: biggest with GPT-5.5, near zero with Gemini 3.5 Flash.

So count use, not fetches, and test memory with the exact model you will ship. One caution: scores come from a single GPT-4o-mini judge, so treat this as a method to copy, not a ranking to buy from. Do you check yours?
https://arxiv.org/abs/2611.35997

## Reply

Waseem, Shuvo and Islam with Etteplan (2026), arXiv.

## Media

Figure 1 — fixed retrieve-prompt-generate-score-write pipeline with three-record cap.

## Why this angle

The source's core idea is that memory moves agents further through dependent work but fetching notes is not using them, carried by the line "memory helps, but fetching is not using." The Acontext volume-vs-use contrast (most fetched at ~15/run, least used at 15%) was chosen because it is the single fact that proves retrieval is not enough, and the 2.5% ceiling was kept because it stops the reader from overclaiming. The model-dependence and judge caveat went to the long version so the short post stays one idea plus one number.
