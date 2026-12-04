> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Simplicity is Enough: ReAct Agents for Prompt Optimization — X post

## Post

Interesting read on prompts from UiPath, agent builders: ReAPO, a simple loop, matches heavy GEPA search.
Tests prompts, groups failures, keeps the best.
Default to simple, spend on traces: same scores, 2-7x fewer runs, $17 vs $65.
When did simple win?
https://arxiv.org/abs/2611.36061

## Long version

Interesting read on prompts from UiPath, agent builders: ReAPO, a simple loop, matches heavy GEPA search.

Each round it scores prompts on training data, groups the worst failures, and rewrites. One lineage, best version wins, cost fixed in advance at about 6x the training set.

Default to simple, spend on traces: same scores as GEPA with 2.5-7.8x fewer runs, $17 vs $65 total, 5 vs 21 hours. Gains transfer untouched to Qwen3.5-9B, a small open model. On privacy tasks its prompt drew a cleaner boundary, 95.9 vs 90.5.

Honest catch: one bad early edit sticks around, and prompt edits cannot fix router loops. Trial it on one real multi-step task first.

When did simple last win for you?
https://arxiv.org/abs/2611.36061

## Reply

UiPath team (Dumitrescu, Rusu et al.), NeurIPS 2026.

## Media

none

## Why this angle

Core idea: a simple ReAct loop matches heavy evolutionary prompt optimization at a fraction of the cost — carried by "Default to simple, spend on traces: same scores, 2-7x fewer runs, $17 vs $65."
Chose the cost-at-parity fact because the verdict's new-default claim rests on it; left transfer (Qwen, PUPA reversal) and the ablation split for the long version.
Kept the single-lineage catch out of the 280-char post since the claim as stated (parity at lower cost) is the well-supported part, and put it in the long version instead.
