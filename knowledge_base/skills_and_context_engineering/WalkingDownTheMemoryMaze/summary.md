# Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading

**Paper:** [Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading](https://arxiv.org/abs/2310.05029) — arXiv (Princeton / Meta AI), 8 Oct 2023

## Human Readable TL;DR

Imagine you have to answer a question about a thick novel, but you can only hold a few pages in your head at once. Instead of cramming pages in or skimming randomly, you first write a short summary for every chapter, then a summary of those summaries, until you have a table of contents with notes. When a question comes, you start at the top note, decide which branch looks most promising, walk down, and read the actual pages only at the end, stepping back if you took a wrong turn. That is MemWalker: a language model that builds this "tree of summaries" and then walks it like a maze, reading only what it needs. It works best on very long texts and only when the model is smart enough to reason about where to go next.

## TL;DR

MemWalker is a two-stage, training-free method for long-document question answering. First, the text is split into segments that fit the context window, each is summarized, and summaries are recursively summarized into a tree. Second, given a query, the LLM navigates from the root by iterative zero-shot prompting: at each node it writes a reason, then picks a child or reverts to the parent, and it keeps a working memory of visited nodes. With Stable Beluga 2 (70B, 4,096-token window) it beats recurrence, retrieval and open long-context models (MPT 13B, LongChat 13B) on QuALITY, SummScreenFD and GovReport, and beats plain truncation on the longer inputs (73.6 / 64.5 / 60.4 on the long subsets). Reasoning only helps strong models, and removing working memory costs 5–13% accuracy.

---

## Problem & Motivation

LLMs read through self-attention, which compares all tokens at once, so the context window is bounded. Real use cases such as querying long documents, analysing legal or scientific papers and managing extended dialogues need far more. The paper reviews three families of fixes and names a weakness in each. Scaling the window (efficient attention, extrapolated or interpolated positional embeddings) needs fine-tuning, which is costly, and attention may weaken at very long lengths because not all positions in a window are equally useful. Recurrence carries information forward through summaries, but loses information at each step and its training does not teach it how to compress for the downstream task. Retrieval picks relevant segments by embedding similarity, but retrieval systems are tuned to separate similar-but-distinct documents, not to read one coherent long text. The authors ask whether a model with a fixed window can instead act as an interactive agent that decides for itself how to read, without any further training.

## Main Original Ideas

1. **Memory tree.** The long text is cut into segments of roughly 1,000–1,200 tokens, each summarized into a leaf node, and groups of nodes (up to 5–8 children) are summarized again, level by level, until a single root. Construction does not depend on the query, so it can be done in advance and reused for many questions.

2. **Navigation as an agent loop.** Given a query, the LLM starts at the root, sees the summaries of the child nodes, writes a natural-language reason, and then chooses an action: enter one of the children, or revert to the parent. At a leaf it either commits to an answer or reverts because the segment is not enough. Everything is done with two zero-shot prompts (a triage prompt for inner nodes and a leaf prompt), with a fixed output format; three unparsable outputs in a row end the run with "no answer".

3. **Revert action for error recovery.** Because the model can step back, a wrong early choice is not fatal. This is the maze metaphor: dead ends are expected and can be backed out of.

4. **Working memory.** While walking, the contents of previously visited nodes are carried into the prompt (truncated to fit the window), so the model does not lose sight of the overall context. Summarizing this memory is mentioned as an unexplored alternative.

5. **Reasoning before acting.** Forcing the model to explain its choice before picking an action is part of the method, and the paper shows it is a capability threshold rather than a free improvement.

## Key Findings

Setup: Stable Beluga 2 (instruction-tuned LLaMA-2 70B) with a 4,096-token window, zero-shot. Datasets are from SCROLLS: QuALITY (187 examples), SummScreenFD (306) and GovReport (101), the latter two turned into question answering. Each is also evaluated on a long subset (above 8,000, 6,000 and 12,000 tokens).

On the original sets MemWalker scores 67.4 / 67.3 / 59.4. Recurrence reaches only 51.3 / 47.7 / 35.6 and retrieval 63.1 / 63.7 / 54.0, so the information-loss and coherent-text criticisms hold up. Full-context truncation is strong on shorter inputs and wins in two cases (keep-right on QuALITY, 70.1, and a tie on GovReport for keep-left), which the authors attribute to positional bias, since the relevant part is often at the start or end. On the long subsets MemWalker beats every baseline on all three tasks: 73.6, 64.5 and 60.4. It also beats LongChat 13B (16k) and MPT 13B (8k). The gain appears only once the text is well beyond 4,096 tokens.

Reasoning matters only for strong models. For Stable Beluga 2 it helps (for example GovReport 59.4 versus 52.5 without). For LLaMA 2 Chat 13B and 70B it hurts, and the 13B model produces valid actions only 69–76% of the time. The authors' reading is that once a model passes a reasoning threshold, errors do not cascade quickly across rounds. Working memory is also needed: removing it drops accuracy by 5–13% (for example QuALITY 67.4 to 62.5, GovReport 59.4 to 46.5).

Recovery and efficiency: 15.0–18.8% of paths contain a revert, and 59.6–79.0% of those still end in a correct answer. Since the model chooses what to read, it needs only about 63–69% of the long text on average (59–64% on successful paths). On tree design, larger segments and more children per node help on QuALITY, but gains plateau; larger segments shrink the tree but lose fidelity, and wider nodes make each choice harder.

## Suggestions & Future Directions

The authors list three limitations that double as directions. Tree construction may not scale to extremely long sequences, since more text means more nodes and coarser summaries trade fidelity for speed. The method needs an LLM that reasons well, in practice instruction-tuned and above 70B parameters, otherwise errors compound. And it uses only zero-shot prompting, so fine-tuning models for interactive reading is open. They expect that as LLMs keep improving at reasoning, methods like MemWalker will become more effective. They also leave summarizing the working memory unexplored. One caveat worth noting: the tree summarizes everything up front, and the evaluation is on three datasets with one base model family.

## Authors & Institutions

Howard Chen (Princeton University; work done during an internship at Meta AI), Ramakanth Pasunuru, Jason Weston and Asli Celikyilmaz (Meta AI). arXiv:2310.05029v1, 8 October 2023.
