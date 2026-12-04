> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Results and Analysis

**In one sentence:** With Stable Beluga 2 limited to a 4,096-token window, MemWalker beats recurrence, retrieval and open long-context models, and beats full-context truncation on long inputs, but only when the base LLM reasons well and the walker keeps a working memory.

## Key points
- On the Long subsets MemWalker beats every baseline on all three tasks: 73.6 on QuALITY, 64.5 on SummScreenFD and 60.4 on GovReport.
- Recurrence loses badly because relevant information is lost after several steps: 51.3 / 47.7 / 35.6 on the original sets, against MemWalker's 67.4 / 67.3 / 59.4.
- Retrieval also trails MemWalker (63.1 / 63.7 / 54.0 on the original sets), even though the segments come from one coherent long story and not from separate documents.
- Full-context baselines do well on the Original setting, which has shorter sequences. MemWalker loses to keep-right on QuALITY (70.1 vs 67.4) and ties keep-left on GovReport (59.4 vs 59.4). The authors blame positional bias, where the relevant segment often sits at the start or end of the text.
- MemWalker's edge appears only once inputs are well beyond the 4,096-token context. It is not better than truncation on short inputs, and it wins on the longer half of every dataset (Figure 2).
- Reasoning only helps strong models. Stable Beluga 2 (70B) gains from it, for example 59.4 vs 52.5 on GovReport. LLaMA 2 Chat 13B and 70B get worse with it, and the 13B model produces valid actions only 69–76% of the time.
- Removing working memory costs 5–13% accuracy, for example 67.4 down to 62.5 on QuALITY and 59.4 down to 46.5 on GovReport.
- Navigation analysis (Table 4): 15.0–18.8% of paths contain a revert (stray) action, and 59.6–79.0% of those stray paths recover and answer correctly.

---

## Setup details (Sections 4.2 and 4.3)

**Model.** The base LLM is Stable Beluga 2 (Mahan et al.). It is an instruction-tuned model built on 70B LLaMA-2, and its fine-tuning does not overlap with the evaluation tasks. Its maximum context is 4,096 tokens. It is used zero-shot, with no further fine-tuning and no in-context examples. Top-p sampling is used for memory tree construction and for generating navigation actions and reasoning.

| Setting | QuALITY | SummScreenFD | GovReport |
|---|---|---|---|
| Max nodes max_t \|M_t\| | 8 | 5 | 8 |
| Segment size \|c\| | 1000 | 1000 | 1200 |

**Baselines.** All use the same Stable Beluga 2:
1. Full context window: uses the 4,096 tokens for both the input text and the generation. Long inputs are truncated from the right (keep left, "least recent") or from the left (keep right, "most recent"), and both are evaluated.
2. Recurrence: carries information forward through summarization (Xu et al., 2022). Each segment is 2,500 tokens and the maximum summary is 500 tokens.
3. Retrieval: Contriever (Izacard et al., 2022) scores segments against the query, and the highest scored are concatenated until the context is full.

## Main results (Table 2)

Test accuracy. "Orig." is the entire dataset and "Long" is the subset of longer sequences. Top: open long-context models. Bottom: baselines and MemWalker, all on Stable Beluga 2 with a 4,096-token context.

| | QuALITY Orig. / Long | SummScreenFD Orig. / Long | GovReport Orig. / Long |
|---|---|---|---|
| MPT 13B (8k) | 44.4 / 47.3 | 65.0 / 63.5 | 44.6 / 43.8 |
| LongChat 13B (16k) | 43.3 / 48.4 | 62.4 / 61.1 | 54.5 / 52.1 |
| Recurrence | 51.3 / 56.0 | 47.7 / 45.4 | 35.6 / 33.8 |
| Retrieval | 63.1 / 64.8 | 63.7 / 62.2 | 54.0 / 52.1 |
| Full Context (keep left) | 56.7 / 64.8 | 62.7 / 62.7 | 59.4 / 56.3 |
| Full Context (keep right) | 70.1 / 72.5 | 64.7 / 63.1 | 50.5 / 50.0 |
| **MemWalker** | 67.4 / 73.6 | 67.3 / 64.5 | 59.4 / 60.4 |

Analysis from the paper:
- MemWalker outperforms recurrence across all tasks "by a large margin", which "shows the limitation of recurrence, where relevant information to the query is lost after several steps".
- It outperforms retrieval, "where the segments are from a coherent long story instead of separate documents".
- Full-context baselines "can perform well in the 'Original' task setting, which can contain relatively shorter sequences, although choosing either left or right truncate for best performance seems to be dataset dependent".
- MemWalker beats the full-context baselines on Original except keep right on QuALITY and keep left on GovReport, "likely due to the positional bias in the dataset where relevant segment often appears at the beginning or the end of the text".
- "However, on the Long version of all three tasks MemWalker outperforms all baselines, that is it shows strong performance when memory access becomes more critical."
- It also outperforms the public models LongChat (Li et al., 2023) and MPT (MosaicML, 2023).

## MemWalker improves performance on long sequences (Figure 2)

Each dataset is split into two equal-sized buckets by token length: QuALITY 0–8000 / 8000+, SummScreenFD 0–6000 / 6000+, GovReport 0–12000 / 12000+. The figure plots MemWalker against Full Context (keep left) and Full Context (keep right) on a 40–80 accuracy axis. The numbers are not given in the text.

- MemWalker is not better than either truncation baseline on short texts.
- It outperforms both truncation types on all tasks for longer sequences.
- "The benefit of interactive reading emerges after the text length is suitably large, i.e. showing better performance once the sequence length is sufficiently larger than the LLM context length of 4,096."

## Reasoning capability is essential (Table 3)

For each navigation decision the prompt makes the LLM first give a natural-language reason and then the action. The ablation removes the line "First provide reasoning ... before you make your decision". "Valid Action" is the percent of generated actions that are valid navigation actions.

| Model | QuALITY Acc. / Valid % | SummScreenFD Acc. / Valid % | GovReport Acc. / Valid % |
|---|---|---|---|
| LLaMA 2 Chat (13B) | 39.6 / 73.2 | 20.9 / 75.5 | 15.8 / 69.0 |
| &nbsp;&nbsp;w/o reasoning | 48.1 / 97.4 | 25.8 / 95.8 | 21.8 / 93.1 |
| LLaMA 2 Chat (70B) | 52.0 / 86.1 | 55.6 / 99.5 | 41.6 / 97.8 |
| &nbsp;&nbsp;w/o reasoning | 59.9 / 100.0 | 58.5 / 100.0 | 42.6 / 100.0 |
| Stable Beluga 2 (70B) | 67.4 / 92.5 | 67.3 / 95.1 | 59.4 / 97.0 |
| &nbsp;&nbsp;w/o reasoning | 66.8 / 100.0 | 64.1 / 90.5 | 52.5 / 98.2 |

- The 13B models lag the 70B models by a large margin "due to its inability to follow instructions". Asking them for reasons lowers performance, "presumably due to their inability to generate and make use of such reasons".
- Stable Beluga 2 beats LLaMA 2 Chat at the same size and "displays heightened reasoning ability". For it, reasoning improves accuracy on all tasks.
- Main characteristic of MemWalker, in the authors' words: "if an LLM passes a critical reasoning ability threshold, it can reason about a long input in multiple rounds without errors cascading quickly across rounds." Weaker LLMs make poor navigation decisions, errors compound, and overall performance suffers.
- The authors expect that "as LLMs will only improve in reasoning ability over the coming years ... methods like MemWalker will become more and more effective."

## Navigating the memory tree requires working memory (Figure 3)

While traversing the tree the model might "lose sight of the overall context", so it carries information from the nodes along its path as working memory, updated as it picks the next path. The ablation lets the LM see only the content of the children nodes of the current node.

| | QuALITY | SummScreenFD | GovReport |
|---|---|---|---|
| MemWalker | 67.4 | 67.3 | 59.4 |
| w/o working memory | 62.5 | 61.4 | 46.5 |

Dropping working memory costs a 5–13% accuracy drop on all tasks, so the component is important.

## Navigation analysis (Table 4 and Figure 4)

Table 4. Stray ratio is the percentage of paths that contain the revert action. Recovery rate is the percentage of stray paths that recover and answer the query correctly.

| | Stray ratio | Recovery rate |
|---|---|---|
| QuALITY | 15.0 | 70.0 |
| SummScreenFD | 18.6 | 59.6 |
| GovReport | 18.8 | 79.0 |

Figure 4 compares the percentage of total tokens processed against the tokens of the original example, for all paths and for successful paths. The values extracted from the figure are 63.1, 63.8, 68.1, 63.1, 59.9 and 58.8. The extraction does not label which value belongs to which dataset and path type, so no assignment is made here.

**Covers:** Section 4.2 (Model), 4.3 (Baselines) and 5 (Results & Analysis): Tables 2–4 and Figures 2–4.
