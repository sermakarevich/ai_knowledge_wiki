[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Per-Task Notes in MiniMax Code 0.8.0
**In one sentence:** This chunk is a fragmentary/garbled per-task method note for MiniMax Code `0.8.0` comparing an M4 checkpoint, M3.1-Flash, and DeepSeek-V4.1-Flash-1017 with equal task weights and several non-harmonized grading and cohort caveats.
## Key points
- The chunk is fragmentary and garbled, so no complete per-task cost result can be extracted from it beyond method-note fragments.
- It reports a comparison on an M4 checkpoint, M3.1-Flash, and DeepSeek-V4.1-Flash-1017 using equal task weights.
- Execution failures are scored zero and platform faults are excluded, leaving 434–442 valid task-rounds of 444 per arm.
- Complete-usage resource means exclude simulated-user and grader calls.
- Single-turn Bunny runs project coordinator `send_to_user` deliveries to the benchmark grader, except the reversed-role comparison and the DeepSeek + DeepSeek pairing retain original runs.
- The DeepSeek + DeepSeek pairing did not receive the BrowseComp delivery-extraction rerun, so its reported _Q_ = 0.6582 is not fully harmonized and no offline substring-matching projection or bias adjustment is applied.
- The behavioral rubric study uses a 69-evaluation cross-provider worker cohort and a 69-evaluation first-party M3.1-Flash cohort, with a 65-evaluation joint intersection agreeing within 1.3 points across arms.
---
## Method-note fragment
**Covers:** Per-task cost notes for MiniMax Code 0.8.0 (chunk 17-per-task-in-minimax-code-0-8-0)

The source chunk appears to be a truncated figure/table caption or footnote rather than complete prose; the page below preserves only its exact numbers and qualifications without inferring missing results.

| Item | Exact value from chunk |
|---|---|
| Models / checkpoints | M4 checkpoint, M3.1-Flash, DeepSeek-V4.1-Flash-1017 |
| Weighting | equal task weights |
| Valid task-rounds | 434–442 of 444 per arm |
| Execution failures | scored zero |
| Platform faults | excluded |
| Complete-usage resource means | exclude simulated-user and grader calls |
| Reported _Q_ for non-harmonized pairing | 0.6582 |
| Behavioral rubric cohorts | 69-evaluation cross-provider worker cohort; 69-evaluation first-party M3.1-Flash cohort |
| Joint intersection agreement | within 1.3 points across all arms |
| Page/figure markers in fragment | "53", "73 9", "73 2", Figure 21 |

Verbatim qualifications preserved from the chunk:

> "with equal task weights (execution failures scored zero, platform faults excluded: 434–442 valid task-rounds of 444 per arm; complete-usage resource means exclude simulated-user and grader calls)."

> "Single-turn Bunny runs project coordinator `send_to_user` deliveries to the benchmark grader, except that the reversed-role comparison and the DeepSeek + DeepSeek pairing retain original runs."

> "The latter has not received the BrowseComp delivery-extraction rerun, so its reported _Q_ = 0 _._ 6582 is not fully harmonized with the other plotted pairings; no offline substring-matching projection or estimated bias adjustment is applied."

> "Behavioral rubric extraction ignores projection markers."

> "whose 65-evaluation joint intersection agrees within 1.3 points across all arms (the reversed-role arm used a separate M4 judge endpoint)."
