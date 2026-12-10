[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: BabyAI Details
**In one sentence:** BabyAI evaluates six tasks under 7×7, 5×5, and 3×3 cropped local views using the same 2,000 expert trajectories per task, with PS-RWM policies built per task-view and frozen before 100-seed evaluation.
## Key points
- Six BabyAI tasks (listed in Table 11 in the source) are evaluated under three local symbolic view sizes: default 7×7 plus smaller 5×5 and 3×3.
- Smaller views are produced by bottom-center cropping of the original local observation, applied consistently during offline construction/training and evaluation.
- PS-RWM receives the cropped observation directly, while learned baselines encode cells outside the retained region as unseen tokens.
- All view settings use the same 2,000 expert trajectories per task (per Appendix A.2.2); changing view size does not change trajectory count or length.
- For each task and view size, a PS-RWM policy is independently constructed and frozen before evaluation on 100 shared environment seeds.
- Baseline training settings follow Appendix A.2.3, and results report success rates and mean episode lengths including failures and timeouts.
---
## BabyAI view-size setup
**Covers:** Chunk 16, BabyAI paragraph (six tasks, Table 11, view-size experiment)

The chunk states:

> "BabyAI. We evaluate the six tasks in Table 11 using the default 7 × 7 local symbolic view and smaller 5 × 5 and 3 × 3 views."

Details mirrored from the source:

| Setting | Value from chunk |
|---|---|
| Tasks | Six tasks in Table 11 |
| Default view | 7×7 local symbolic view |
| Reduced views | 5×5 and 3×3, via bottom-center cropping of the original local observation |
| Consistency rule | Cropping applied consistently during offline construction or training and subsequent evaluation |
| PS-RWM input | Receives the cropped observation directly |
| Baseline input | Encodes cells outside the retained region as unseen tokens |
| Demonstration budget | Same 2,000 expert trajectories per task for all view settings, as described in Appendix A.2.2 |
| Trajectory count vs view size | Changing the view size does not change the number or length of these trajectories |
| Policy construction | For each task and view size, a PS-RWM policy is independently constructed and frozen before evaluation on 100 shared environment seeds |
| Baseline settings | Baseline training settings follow Appendix A.2.3 |
| Metrics | Success rates and mean episode lengths, including failures and timeouts |

## Note on chunk file contents
**Covers:** Chunk file lines 12–154 as stored

The stored chunk file after the BabyAI paragraph also contains adjacent appendix text (generalization variants Tables 18–19, Appendix B prompts/policy interfaces, and Appendix C token-usage Table 20). Those sections belong to other planned wiki pages and are not duplicated here; this page covers only the BabyAI view-size setup above, which is the chunk slug's planned topic per `source/plan.md`.
