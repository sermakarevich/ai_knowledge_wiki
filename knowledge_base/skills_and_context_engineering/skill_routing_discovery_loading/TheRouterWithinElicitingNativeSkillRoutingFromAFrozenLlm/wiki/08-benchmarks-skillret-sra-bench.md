> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmarks: SkillRet, SRA-Bench, Eval-Core
**In one sentence:** Full skill bodies in the prompt help only on SRA-Bench at large context cost, while Gavel's full ruling (glance + likelihood + judgment) beats either verdict signal alone and beats a Qwen3-Embedding-8B replacement for the glance on every benchmark.
## Key points
- Full-body menus raise both scores by seven points only on SRA-Bench, whose entries are procedural web pages with uninformative titles; on SkillRet the adjudicated score falls by 2.2 points and on Eval-Core changes amount to one to three queries.
- Gavel stays 16 adjudicated points ahead on SRA-Bench and 10 on SkillRet in the body-menu comparison, and missing information does not explain remaining errors: on SkillRet the gold's complete body is in the prompt for 92% of queries, yet the picker chooses another skill in 29% of them.
- The context cost of bodies is large: the median prompt grows from 1.3K tokens to 28K–52K, and a single pick takes 26 to 124 seconds of prefill.
- The full ruling `g + αL + γV` scores highest on every benchmark in Table 3, ahead of the better single-signal variant by 1.9 adjudicated points on SkillRet, 3.8 on SRA-Bench, 4.6 on SkillTraj, and three queries on each Eval-Core pool.
- The likelihood carries SkillRet (+5.4 points over glance) where queries spell out the task in detail, while the judgment carries SRA-Bench and SkillTraj where the question is whether a procedural page or mid-rollout state calls for the skill; the likelihood lowers the glance by four queries on each Eval-Core pool.
- The verdict lifts the Qwen3-Embedding-8B shortlist by 9.0 adjudicated points on SkillRet, 24.4 on SRA-Bench, and 19.9 on SkillTraj, outscoring Qwen3-Reranker-8B on the same shortlist by 5.2, 11.2, and 8.6 points, yet stays behind Gavel by 2.9 on SkillRet, 2.2 on SRA-Bench, one query per Eval-Core pool, and 9.1 on SkillTraj.
- The glance's edge goes beyond accuracy: it reads states the agent produces as it decodes so the shortlist costs one sweep of the head over the bank, versus an embedder needing its own forward pass over every task, and the glance climbs with agent size (Section 4.5).
---
## Full-body menu vs metadata menu
**Covers:** Appendix F (pre-F.2 ablation): SkillRet test / SRA-Bench / Eval-Core easy / Eval-Core hard, raw + adj.

Chunk table (column alignment garbled in source; transcribed verbatim):

| variant | SkillRet test raw | SkillRet test adj. | SRA-Bench raw | SRA-Bench adj. | Eval-Core easy raw | Eval-Core easy adj. | Eval-Core hard raw | Eval-Core hard adj. |
|---|---|---|---|---|---|---|---|---|
| Metadata menu | .6526 | .8635 | .5633 | .6434 | .5467 | .9067 | .5467 | .8933 |
| Full-body menu | .6510 | .8417 | .6353 | .7131 | .5867 | .9067 | .5333 | .8667 |
| Gavel | .8459 | .9460 | .8223 | .8734 | .6933 | .9467 | .6933 | .9333 |

Verbatim findings:
> "The bodies help only on SRA-Bench, whose entries are procedural web pages with uninformative titles; there both scores rise by seven points."
> "On SkillRet the adjudicated score falls by 2.2 points, and on Eval-Core the changes amount to one to three queries."
> "Gavel stays 16 adjudicated points ahead on SRA-Bench and 10 on SkillRet."
> "Missing information does not explain the remaining errors: on SkillRet the gold's complete body is in the prompt for 92% of the queries, and the picker chooses another skill in 29% of them."
> "The context cost, meanwhile, is large. The median prompt grows from 1.3K tokens to 28K–52K, and a single pick takes 26 to 124 seconds of prefill."

## F.2 Dropping one verdict signal
**Covers:** Appendix F.2, Table 3 (SkillRet test, SRA-Bench, Eval-Core easy/hard, SkillTraj pooled over 372 trajectories)

Setup: remove one verdict signal at a time from the ruling of Eq. (6), leaving the glance, its shortlist, and the compressed banks as they are, so that `g + αL` rules on the likelihood alone and `g + γV` on the judgment alone; full ablation of Figure 4 commits to `V` alone by removing glance and likelihood together.

| variant | SkillRet test raw | SkillRet test adj. | SRA-Bench raw | SRA-Bench adj. | Eval-Core easy raw | Eval-Core easy adj. | Eval-Core hard raw | Eval-Core hard adj. | SkillTraj raw | SkillTraj adj. |
|---|---|---|---|---|---|---|---|---|---|---|
| Glance alone (g) | .7681 | .8725 | .6272 | .6957 | .6800 | .8933 | .6400 | .8667 | .7043 | .7366 |
| g + αL | .8241 | .9266 | .7758 | .8153 | .7333 | .8400 | .7200 | .8133 | .7769 | .8172 |
| g + γV | .6870 | .8981 | .7561 | .8351 | .6667 | .9067 | .6533 | .8933 | .7769 | .8253 |
| Gavel (g + αL + γV) | .8459 | .9460 | .8223 | .8734 | .6933 | .9467 | .6933 | .9333 | .8253 | .8710 |

Verbatim findings:
> "The full ruling scores highest on every benchmark, ahead of the better single-signal variant by 1.9 adjudicated points on SkillRet, 3.8 on SRA-Bench, 4.6 on SkillTraj, and three queries on each Eval-Core pool."
> "The judgment raises it on every library, whereas the likelihood raises it by 5.4 points on SkillRet, 12.0 on SRA-Bench, and 8.1 on SkillTraj but lowers it by four queries on each Eval-Core pool."
> "The likelihood carries SkillRet, whose queries spell out the task in enough detail for the right skill to anticipate them closely."
> "The judgment instead carries SRA-Bench and SkillTraj, where the question is whether a procedural page or a mid-rollout state calls for the skill, which the model answers better when asked than when made to predict the task's wording."
> "The two signals miss different queries, and the product of experts keeps the union of what each gets right."

## F.3 Replacing the glance with an off-the-shelf embedder
**Covers:** Appendix F.3, Table 4 (SkillRet test, SRA-Bench, Eval-Core easy/hard, SkillTraj pooled over 372 trajectories)

Setup: Qwen3-Embedding-8B, the largest retrieval stage of Figure 3, nominates the twenty candidates and its cosine similarity stands in for `g` in the ruling of Eq. (6), with `(α, γ)` calibrated on the validation split exactly as Gavel's are, while the verdict passes are unchanged; compared against embedder alone, embedder + Qwen3-Reranker-8B (Figure 3), glance alone, and full ruling; embedder given the last message as in Figure 5. The Jina-ColBERT-v2 variant of Figure 4 replaces the glance with a late-interaction retriever and loses on every benchmark.

| variant | SkillRet test raw | SkillRet test adj. | SRA-Bench raw | SRA-Bench adj. | Eval-Core easy raw | Eval-Core easy adj. | Eval-Core hard raw | Eval-Core hard adj. | SkillTraj raw | SkillTraj adj. |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-Emb-8B alone | .6540 | .8273 | .5528 | .6074 | .5600 | .8533 | .5200 | .8000 | .5511 | .5806 |
| + Qwen3-Reranker-8B | .6918 | .8645 | .6458 | .7398 | .6667 | .9200 | .6533 | .9200 | .6774 | .6935 |
| + verdict | .7232 | .9168 | .7956 | .8513 | .6400 | .9333 | .6400 | .9200 | .7339 | .7796 |
| Glance alone (g) | .7681 | .8725 | .6272 | .6957 | .6800 | .8933 | .6400 | .8667 | .7043 | .7366 |
| Gavel | .8459 | .9460 | .8223 | .8734 | .6933 | .9467 | .6933 | .9333 | .8253 | .8710 |

Verbatim findings:
> "The verdict lifts the embedder's shortlist by 9.0 adjudicated points on SkillRet, 24.4 on SRA-Bench, and 19.9 on SkillTraj."
> "On that same shortlist it outscores Qwen3-Reranker-8B on the three larger libraries, by 5.2, 11.2, and 8.6 points, and matches it on Eval-Core."
> "The variant nevertheless stays behind Gavel on every benchmark, by 2.9 adjudicated points on SkillRet, 2.2 on SRA-Bench, one query on each Eval-Core pool, and 9.1 on SkillTraj, where the embedder has to be handed the last message while the glance reads the rollout as it goes."
> "An embedder is a second model that has to run its own forward pass over every task before it can rank anything, whereas the glance reads the states the agent produces as it decodes, so the shortlist costs one sweep of the head over the bank and nothing more."
> "The embedder also stays what it was trained to be, while the glance is read out of the agent and climbs with its size (Section 4.5)."
> "As the agent grows more capable, the glance alone may come to settle the routing, ranking the whole library in passing while the model works on the task, with no verdict behind it."

## G. Prompt templates
**Covers:** Appendix G (pp. 21–23): skill render r(s), task render, verdict continuation, metadata menu, body-in-generation ablation, adjudication prompt

- The skill render `r(s)`: `<|im_start|>user / Here is an agent skill (SKILL.md): / name: {name} / description: {description} / {body} / Here is a user task:` — at installation the glance runs one forward pass over this render and stores a key for every token of the metadata header and body; body enters in full, only truncation is the 30,720-token serving budget.
- The task render: `<|im_start|>user / {task}<|im_end|> / <|im_start|>assistant / <think> / </think>` — on written-task benchmarks the glance reads the task tokens' states from this render; mid-rollout there is no template, the glance reads the live context exactly as the harness renders it.
- The verdict continuation extends `r(s)` token for token: `Here is an agent skill (SKILL.md): / name: {name} / description: {description} / {body} / Here is a user task: {task} / Does this skill provide what that task needs? Answer yes or no:<|im_end|> / <|im_start|>assistant / <think> / </think>` — `L` is the mean log-likelihood over the task span, and `V` is read at the final position with spelling sets Y = {yes, Yes, YES} and N = {no, No, NO}, each spelling with and without a leading space, all single tokens in the backbone's vocabulary.
- Progressive disclosure metadata menu: `{task} / Here is the list of agent skills available to you. Each line is one skill, written as 'index. name: description'. / 1. {name}: {description} / ... / Which one of the skills above should be loaded to do this task? Reply with its index number and nothing else.` Descriptions enter untruncated; written-task arm decodes greedily and commits to first in-range integer, a reply naming no candidate counts as miss; on SkillTraj trajectory context stands in for task, labels widen to zero-padded 01–20, prompt closes with `Answer:`, decoding constrained to label tokens.
- Ablation body-in-generation: `{task} / Here is an agent skill (SKILL.md): / name: {name} / description: {description} / {body} / Does this skill provide what that task needs? Answer yes or no:` — Section 4.2.2 variant reads from this reversed order the mean log-likelihood of the body span and the same yes/no log-odds at the final position.
- Adjudication prompt: `You are judging a skill-routing decision for an AI coding agent...` with `[TASK] {task}`, `[SKILL A] name/description/body`, `[SKILL B] name/description/body`, answering with a single JSON object `{"winner": "A" | "B" | "tie", "reason": "<one sentence>"}`; judge fills A with committed skill and B with gold, then swaps roles, never told which side is which; rules honor hard requirements, capability over topical similarity, FIRST-pick usefulness, and "tie" for equal or near-identical copies. Every template is wrapped in the backbone's chat template in non-thinking mode.
- Placeholders stand in braces; control tokens shown where exact position matters.

## H. Benchmark details and disclosures
**Covers:** Appendix H (p. 23): adjudicated Hit@1, under-annotation, judge-vs-human check, pool recall, SkillTraj construction

- Section 4.2 scores every router by adjudicated Hit@1; appendix shows the under-annotation calling for it, pairs every adjudicated score with its raw one, checks the judge against human labels, reports candidate-pool recall of every retrieval stage, and details SkillTraj construction.
- Eval-Core is scored on both pools its authors ship: the easy pool of 78,361 documents and the hard pool, which adds 780 adversarial distractors to it.
