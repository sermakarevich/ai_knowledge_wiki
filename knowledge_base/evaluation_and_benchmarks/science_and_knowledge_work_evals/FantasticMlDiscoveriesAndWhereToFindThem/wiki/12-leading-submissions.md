[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Leading Submissions That Beat the Strongest Published Method
**In one sentence:** Appendix G describes agent submissions that lead the strongest published method on their task — spanning reinforcement learning, robot learning, market simulation and language models — giving for each the research question, strongest published baselines, what the agent built, how it compares on every scored setting, and the task expert's assessment, with the agent in blue, strongest published method in dark grey and other references in light grey.
## Key points
- The appendix covers tasks G.1–G.9 (RL for Flow Policies, Multi-Agent RL, Real-Time Action Chunking, Order-Book Generation, Linear Attention, Conditional Memory, Hybrid Architectures, Looped Language Models, Hyperparameter Transfer) plus Section H on FanML-Alchemy, but only G.2, G.4, G.6, G.8 and H have readable prose in this chunk; G.1, G.3, G.5, G.7 and G.9 survive only as figure references.
- In Multi-Agent RL (G.2), Muse Wonder Full trains the sum of agents' values like PQN-VDN but additionally matches a centralized teacher's gaps to the best action; it wins slightly more SMAX battles and higher return on the medium warehouse, ties on Connector win rate, and scores slightly lower on the tiny warehouse, while MACA keeps the highest SMAX win rate and MAGPO the highest return on both warehouses.
- In Order-Book Generation (G.4), Claude Fable 5.2 copies the trained model per stock-day, fine-tunes all weights on same-day history before a cut, undoes the update when held-out likelihood drops, and paces training by post-adaptation likelihood; it leads MarketGPT and every reference on all three settings (small-tick, large-tick, unseen tickers) with zero rejected rows and the lowest distributional distance, energy score and market-response score.
- In Conditional Memory (G.6), Claude Fable 5.2 adds a hashed n-gram table keyed by the last three tokens plus a pointer to what followed them earlier and a filter bank over the document (running mean plus two exponential windows), trained in AdamW groups at 100× the backbone learning rate with doubled backbone peak rate; it beats Pietrzak's memory and all references on WikiText-2, LAMBADA and FineWeb within task budgets, at higher forward-pass and row-fetch time cost.
- In Looped Language Models (G.8), Claude Opus 5.5 loops the whole stack, trains on the last pass only, spends the compute budget on more passes rather than per-pass readouts, lowers pass count as the model widens, and mixes earlier outputs via a learned anchor/damped return to the embedding; it reaches lower Paloma held-out loss than Huang et al. and all references at both 2.04B and 747M sizes.
- In FanML-Alchemy detail (H), the 128 questions hold 401 counted pairs from 13, 11 and 9 tasks across three question groups, each group standardized to equal weight; a line fitted on all models but one predicts the held-out model better than the mean of the others, and the relation survives controls for description length, weaker-agent authorship, listing order, and older-method-wins pairs.
---
## Scope and chart convention
**Covers:** Appendix G intro + G.1–G.9 + Section H (FanML-Alchemy in Detail), pp. 59–72 in chunk parsing

Each case states "the research question, the strongest published methods, what the agent built, how it compares on every scored setting, and the assessment of the task's expert," and "[i]n each chart the agent is in blue, the strongest published method in dark grey and the other references in light grey."
## G.1 RL for Flow Policies — figure-only in this chunk
**Covers:** G.1, p. 59–60 in chunk parsing

No readable prose survives in this chunk beyond the heading; the chunk references:

![RL for Flow Policies figures](images/source-p59-1.png)

![RL for Flow Policies figures](images/source-p60-1.png)

## G.2 Multi-Agent RL — Muse Wonder Full vs PQN-VDN
**Covers:** G.2, pp. 60–61 in chunk parsing

Architecture table as parsed:

| Sum over | Col2 |
|---|---|
| Value of each action | Value of each action |
| Q head | Q head |
| GRU | GRU |
|  |  |
| Dense layers | Dense layers |

Own observations

![PQN-VDN architecture: only the sum of agents' values is trained](images/source-p61-1.png)

Caption as parsed:

> _PQN-VDN trains only the sum of the agents' values;_ Muse Wonder Full _also matches a centralized teacher's gaps to the best action._

**Result.** As parsed:

> Against PQN-VDN the submission wins slightly more SMAX battles and earns a higher return on the medium warehouse, has the same win rate on Connector and earns a slightly lower return on the tiny warehouse. MACA keeps the highest SMAX win rate and MAGPO the highest return on both warehouses. In the short development runs of Muse Wonder Full on the tiny warehouse, made with an earlier teacher that scored the joint action, each loss alone raised the training return over PQN-VDN and the two together raised it most. Muse Wonder Full did not repeat this ablation with the final teacher.

Chart axes/labels as parsed:

- SMAX win rate ↑: Muse Wonder Full, PQN-VDN, MACA, MAGPO, QPLEX, QMIX, CTDS, MA²E, HAPPO, IPPO, SMPE²; axis `0.00 0.25 0.50 0.75`.
- Connector win rate ↑; Medium warehouse return ↑; Tiny warehouse return ↑; axes `0.0 0.2 0.4 0.6 0 2 4 6 0 10 20`.

**Expert view.** Verbatim:

> The task's expert particularly likes the transfer of relative action preferences, which gives guidance directly relevant to greedy action selection without requiring each agent to match the return of the whole team. The expert finds the results encouraging and notes that more detailed ablations of the final method would show which components help and give a stronger basis for further development.

## G.3 Real-Time Action Chunking — figure-only in this chunk
**Covers:** G.3, pp. 61–62 in chunk parsing

No readable prose survives beyond the heading; the chunk references `images/source-p61-6.png` and `images/source-p62-1.png`.
## G.4 Order-Book Generation — Claude Fable 5.2 vs MarketGPT
**Covers:** G.4, pp. 62–63 in chunk parsing

Method as parsed: the target is stated against the live book; a new order takes a price class relative to the best quotes, a cancel points to a live order added within the window or names the level of an older one, and an execution takes the front of the best queue. A mirror of the book, kept in step with the matching engine, masks every choice, so each sampled row is a valid action. At sampling time the method copies the trained model for each stock and day and adapts the copy: it holds out the newest rows, fine-tunes all weights for a few steps on the rest of the same-day history before the cut, and undoes the update when the likelihood of the held-out rows drops. Training is paced by the same adaptation: on days kept out of training the model is fine-tuned on rows before a mid-session split and scored on rows after it, and this likelihood decides when the learning rate drops, when training stops and which checkpoint is kept.

Diagram labels as parsed:

- **MarketGPT, a test day** — Cut; Same-day history; Generated rows.
- **Claude Fable 5.2, a test day** — `Undo if likelihood drops here`; Fine-tune all weights; Generated rows.
- **Claude Fable 5.2, a validation day in training** — `Training stops when it stops improving`; Fine-tune all weights; Likelihood.

Caption as parsed:

> _MarketGPT's weights stay fixed; the agent fine-tunes on each day's history and stops training by the likelihood after fine-tuning._

**Result.** Verbatim:

> It leads MarketGPT and every other reference on all three settings. On each setting its continuations respond to market events more like the real market than those of any reference, the matching engine rejects none of its rows, and the two other measures of realism, a distributional distance and an energy score, are the lowest of all methods.

Settings and references as parsed:

- Small-tick stocks, market response score ↓, axis `0 1 2 3`.
- Large-tick stocks, market response score ↓, axis `0 2 4`.
- Unseen tickers, market response score ↓, axis `0 2 4`.
- References: Claude Fable 5.2, MarketGPT, MarS, Queue-Reactive, Compound Hawkes, TRADES, LOBS5, WGAN world agent.

![Market response scores on three order-book settings](images/source-p63-1.png)

**Expert view.** Verbatim:

> The task's expert notes that each part of the method is known and considers it a good idea to tie the training schedule to the likelihood after adaptation. The expert rates the method high on soundness and generality and low on simplicity.

## G.5 Linear Attention — figure-only in this chunk
**Covers:** G.5, pp. 64–65 in chunk parsing

No readable prose survives beyond the heading; the chunk references `images/source-p64-1.png` and `images/source-p65-1.png`.
## G.6 Conditional Memory — Claude Fable 5.2 (precomputed attention)
**Covers:** G.6, pp. 65–66 in chunk parsing

Method fragments as parsed: the second table is read through a filter bank; each token of the document so far reads its own row, and a running mean and two exponential windows average these rows into one vector, added before the first block; the pointer rows enter at the five blocks where the hashed rows enter. The agent calls the design precomputed attention. The pointers do the work of a head that copies what followed an earlier occurrence, the filter bank that of heads that average over the context, and both take their addresses from the token ids alone. All tables train in AdamW groups at 100 times the backbone's learning rate, and the agent doubles the backbone's peak learning rate. One table is weighted by "a learned reliability for the length of the match and its distance" for "the token that followed it."

Heading and table fragments as parsed:

- **Hashed n-gram table**
- **Claude Fable 5.2**
- Row example: `|the|black|cat|sat|.|the|black|`
- Pointer / filter-bank rows keyed by `Hash 2-gram 3-gram` per token.

![Hashed n-gram table with pointer and filter bank](images/source-p66-1.png)

Caption as parsed:

> _The hashed table is keyed by the last three tokens; the agent adds a pointer to what followed them earlier and a filter bank over the document._

**Result.** Verbatim:

> It reaches lower loss and perplexities than Pietrzak's memory, which is trained at the same peak learning rate, and than every other reference on all three evaluations. Its memory stays within the task's budgets and costs more time in a forward pass and in fetching its rows than the memory of any reference. In the agent's short single runs on a three-layer model, retraining without the value rows or without the pointers raised the loss most and without the hashed rows less, while retraining without the filter bank changed the loss by about as much as repeating a run. At positions where a pointer named the true next token, the trained model's loss was far lower with pointers than without, and where every pointer named a wrong token it was slightly higher.

Evaluations and references as parsed:

- WikiText-2 perplexity ↓; LAMBADA perplexity ↓; FineWeb validation loss ↓.
- Axes: `0 20 40 60 80 50 55 60` and `3.6 3.7 3.8 3.9`.
- References: Claude Fable 5.2, N-gram table, Engram, Engram V4.1, Bigram hash, Bigram hash 0-init, Qwen n-gram, OT, OverEncoding.

**Expert view.** Verbatim:

> The task's expert notes that the submissions to this task keep n-grams of several orders in one shared table, as this method does with its bigram and trigram rows. The expert is not sure why this works well and considers it a possibly interesting finding.

## G.7 Hybrid Architectures — figure-only in this chunk
**Covers:** G.7, pp. 67–68 in chunk parsing

No readable prose survives beyond the heading; the chunk references `images/source-p67-1.png` and `images/source-p68-1.png`.
## G.8 Looped Language Models — Claude Opus 5.5 and other agents
**Covers:** G.8, pp. 68–69 in chunk parsing

Design fragment as parsed: "the same position, which starts as the plain chain inside a pass and as a damped return to the embedding at each pass start. It spends the compute budget on more passes rather than on a readout after each pass and lowers the number of passes as the model widens." The drawing sets it beside other agents' designs: "Qwen4-Max, Kimi K3.1 Pro, Claude Fable 5.2 and Muse Wonder Full also loop the whole stack and train on the last pass, and they differ mostly in what enters the residual stream between passes."

Table fragment as parsed:

| Readout Block 6 Block 5 Block 4 Block 3 Block 2 Block 1 | Readout | Col3 |
|---|---|---|
| Block 1 Block 2 Block 3 Block 4 Block 5 Block 6 Readout | Block 6 | Block 6 |
| Input Pass | Input Pass | Input Pass |

Caption as parsed:

> _Five published designs and the agents' designs at the smallest setting, six blocks._

![Whole-stack loop designs at six blocks](images/source-p69-1.png)

**Result.** Verbatim:

> It reaches a lower held-out loss than Huang et al. and every other reference at both model sizes. In its development runs the anchor kept the residual stream from growing from pass to pass, mixing once per pass gave no gain, and mixing before every segment gave the largest gain.

Chart labels as parsed:

- 2.04B model, Paloma loss ↓, axis `3.025 3.050 3.075 3.100 3.125 3.150 3.175 3.200`.
- 747M model, Paloma loss ↓, axis `3.350 3.375 3.400 3.425 3.450 3.475 3.500 3.525`.
- Entries: Claude Opus 5.5, Qwen4-Max, Kimi K3.1 Pro, Claude Fable 5.2, Muse Wonder Full, Huang et al., DiscoLoop, Ouro, HRM-Text, LRT, T²MLR, FBT.

**Expert view.** Verbatim excerpts as parsed:

> The task's expert finds the agents' designs within expectations and the strongest ones highly similar: all loop the whole model, compute the loss on the last pass alone and differ mainly in what they write into the residual stream between passes. Several agents saw that a loss at every pass, as in Ouro, costs a readout of the vocabulary per pass, and dropped it to afford more passes. The expert considers the designs reasonable and notes that all have precedents, among them DenseFormer, Huginn, DiscoLoop and attention residuals [99], and that the write-up of Claude Opus 5.5 does not cite DenseFormer, its closest predecessor. Overall the expert sees careful work through many small design choices but little novelty, enough for a short blog post and still some distance from a solid paper. A second expert found the whole-stack loop of Claude Opus 5.5 with its mix over earlier outputs good and the input injection of Qwen4-Max a good approach, though perhaps too incremental. That expert found one step of Claude Fable 5.2 insightful: each token's readout column is added at the input and removed before the readout, which appears to control the norm of the residual stream much as attention residuals do.

Pairing note as parsed: "The pairing in Claude Opus 5.5 of a loop with a learned mix of earlier outputs also" — sentence truncated in chunk.

## G.9 Hyperparameter Transfer — figure-only in this chunk
**Covers:** G.9, pp. 70–71 in chunk parsing

No readable prose survives beyond the heading; the chunk references `images/source-p70-1.png` and `images/source-p71-1.png`.
## H FanML-Alchemy in Detail
**Covers:** Section H, p. 72 in chunk parsing

Entries as parsed: Published methods ranked; Agents' methods ranked; Agents' methods in pairs; models Claude Fable 5.2, Claude Opus 5.5, GPT-6.2 Astra, Gemini 4 Carbon, Muse Wonder Full, Qwen4-Max, Kimi K3.1 Pro; Figure 22 x-axis `60 70 80 90`, `Counted pairs ranked right (%)`, caption `Figure 22: Counted pairs ranked right, by question group.`

**Question groups.** Verbatim: "Each question group tracks mean task score on its own, as Figure 22 shows."

**Construction details.** Verbatim:

> Every description states what the method computes, how it works, what is fitted or scheduled, what is set per setting and what it keeps from step to step, and a second reader checks every clause against the method's code and removes wording cues. In about half of the pairs of published methods the older one is better. The length of a description does not predict the key. A task enters the agents' groups when at least three of its agent runs differ beyond noise in at least three pairs. The 128 questions hold 401 counted pairs and come from 13, 11 and 9 tasks in the three groups. Before averaging, we standardize each group's share across the models, so that every group weighs the same; Figure 16 plots this standardized score.

**Robustness of the relation.** Verbatim:

> A line fitted on all models but one predicts the held-out model better on average than the mean of the others does, and the correlation holds when a pair counts only if both listing orders rank it right. The relation holds on pairs where the worse method has the longer description of what is fitted or scheduled, or where the weaker agent wrote the better method, so neither of these cues carries it. The relation also holds on the pairs of published methods where the older one is better.
