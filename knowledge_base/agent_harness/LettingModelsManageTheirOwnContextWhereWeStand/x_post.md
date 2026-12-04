> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]
# Letting Models Manage Their Own Context: Where We Stand — X post
## Post
Interesting read on agent memory from NVIDIA, the AI chip company: let models fold old steps into summaries they can reopen.
Trial it for document research: GPT-6.1 Sol 21% to 56% on OfficeQA Pro v2.
No timing guidance, -8 points. Trust your agent?
https://arxiv.org/pdf/2611.34147
## Long version
Interesting read on agent memory from NVIDIA, the AI chip company: let models fold old steps into summaries they can reopen. Trial it for document research on tight budgets, but keep the timing guidance.
Fixed rules shorten old work at 80% memory and can drop evidence the job still needs.
Here the model watches live usage and folds chosen steps into a summary past 85%, originals archived for reopening.
The win is narrow: GPT-6.1 Sol went 21% to 56% on OfficeQA Pro v2, 90 research questions at a tight 32K budget, and Kimi K3 matched score with 41% fewer words (36M vs 62M). Coding tasks barely moved, so fixed rules win there.
Without the wait-until-85% rule, models tidy too early and lose ~8 points. Shorter prompts are not automatically cheaper: edits force recomputation, so reusing unchanged text saved ~15% prefill work with flat scores.
Small benchmarks (90 questions, 22 tasks), one serving setup: trial, not settled. Would you let your agent clean up?
https://arxiv.org/pdf/2611.34147
## Reply
Devoto and colleagues, NVIDIA technical report, Nov 2026.
## Media
none
## Why this angle
The source's core idea is that models given a collapse-and-retrieve API plus usage guidance manage their own history better than fixed harness rules under tight memory, carried by the post's line "let models fold old steps into summaries they can reopen". The take (trial for document research on tight budgets, timing guidance load-bearing) and evidence (21% to 56% at 32K; ~8-point loss without guidance; 41% fewer tokens) were chosen because they are the expert verdict's strongest supported win plus its biggest caveat, over the weaker coding-task gains and the single-setup serving prototype.
