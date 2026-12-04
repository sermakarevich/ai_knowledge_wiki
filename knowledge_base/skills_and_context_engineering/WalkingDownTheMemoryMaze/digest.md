> [[index|Wiki]] | [[summary|Summary]]

# Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading — Digest

## 1. [[wiki/01-overview-and-memwalker-method|Overview and the MemWalker Method]]

**In one sentence:** Because a fixed context window (and window-extension, recurrence and retrieval fixes) cannot read long text well, MemWalker instead turns the text into a tree of summaries and lets the LLM act as an interactive agent that navigates the tree, reasoning at each node, until it has enough information to answer.

## Key points

- Self-attention's memory use grows with sequence length, so the context window is bounded; the paper argues that no matter how far it is extended it "assumes a fixed size, and not all positions within it hold equivalent significance" (Liu et al., 2023).
- Existing fixes are each limited by design: efficient attention and extrapolated/interpolated positional embeddings require fine-tuning (a non-negligible cost) and attention may weaken at very long lengths; recurrence loses information at each step; retrieval is tuned to separate similar-but-distinct documents, not to read coherent long text.
- MemWalker works in two stages: (1) memory tree construction, where the long text is split into segments that fit the context window, each segment is summarized into a leaf summary node, and summary nodes are recursively summarized into higher-level nodes up to a root; (2) navigation, where the LLM starts at the root and traverses the tree to find the segment that answers the query.
- At each node the LLM first reasons about the child summaries and then picks an action, sampled from LLM(reasoning, action | summ, query); a `revert` action returns to the parent node if the path was wrong or the segment is irrelevant.
- The method goes beyond the context limit "without additional finetuning", processing text and localizing important segments efficiently.
- It is evaluated on three long-context question answering tasks and is reported to beat recurrence, retrieval and vanilla LLM baselines, and also other open long-context systems that take 8,000 to 16,000 tokens.
- Beyond accuracy, it improves explainability by showing the reasoning steps and pinpointing the relevant text segments for a query.
- The analysis claims MemWalker can reason about navigation decisions, use working memory during traversal, and recover from errors made in early navigation steps.

---

## 2. [[wiki/02-method-and-experimental-setup|Method and Experimental Setup]]

**In one sentence:** After contrasting itself with earlier agent and iterative-prompting work, the paper defines MemWalker as a two-step method (build a query-independent tree of summaries, then let the LLM navigate it by zero-shot prompting with working memory) and evaluates it on QuALITY, SummScreenFD and GovReport, plus subsets of longer examples.

## Key points

- Related "reasoning agent" work (WebGPT, WebShop) lets models scroll and search the web, but those models were not designed to understand long, coherent texts.
- PEARL prompts the model to generate pseudo APIs to focus on parts of a long text, but it works inside the LLM's context window, so it is not a memory-access approach that goes beyond the context limit.
- MemWalker has two steps: (1) memory tree construction, which does not depend on the query and can be computed in advance; (2) navigation, where the model walks the tree after receiving a query. Both use iterative LLM prompting.
- Tree construction: the long text x is split into segments (c1..cn); each is summarized into a level-1 node, and groups of nodes are summarized into higher-level nodes until a root node sL is produced.
- At a non-leaf node the LLM sees the summaries of the child nodes and picks among |Mt| + 1 actions: enter one child or revert to the parent. At a leaf it either commits and answers, or reverts if the segment lacks enough information.
- Two zero-shot prompts are used: a triage prompt (query, child summaries, instructions) at non-leaf nodes, and a leaf prompt (segment content, query and options, instructions) at leaves. Output must follow a set format; if the LLM gives unparsable output three consecutive times, navigation ends and returns "no answer".
- Working memory carries contents of previously visited nodes into the context, truncated to fit the LLM's context window. Further summarizing it is left unexplored.
- Three SCROLLS datasets are used, with accuracy as the metric: QuALITY (187 examples), SummScreenFD (306), GovReport (101). Long-sequence subsets use thresholds of above 8,000, 6,000 and 12,000 tokens respectively.

---

## 3. [[wiki/03-results-and-analysis|Results and Analysis]]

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

## 4. [[wiki/04-recovery-ablations-and-conclusion|Recovery, Efficient Reading, Tree Trade-offs, Conclusion and Limitations]]

**In one sentence:** MemWalker can back out of wrong paths (reverting in ~15–20% of examples and then answering correctly 60–80% of the time), reads only about 63–69% of the text, performs best with larger summarized segments and more children per node (with a plateau), and is limited by tree-building cost, the need for a large (70B+) instruction-tuned LLM, and zero-shot-only prompting.

## Key points

- MemWalker executes a revert navigation action (and so changes path) for around 15%–20% of examples.
- Of those revert examples, it recovers and answers correctly about 70% of the time on QuALITY, ~60% on SummScreenFD and ~80% on GovReport (Table 4).
- Because it chooses what to read, only 63%–69% of the long text on average (including tree node content) needs to be read to answer a question (Figure 4); among successful paths this drops to 59%–64%.
- Tree construction trade-off: summarizing larger segments shrinks tree depth but risks losing fidelity; connecting more children to a parent flattens the tree but makes navigation harder at each node.
- On QuALITY (Figure 5), summarizing larger (1,000-token vs 500-token) segments and connecting more children is generally better, but performance plateaus as the maximum number of nodes grows.
- Limitation 1: tree construction may not scale to extremely long sequences, since more length means more nodes; coarser summaries trade fidelity for speed, but scaling remains a limit.
- Limitation 2: it only works when the LLM reasons well enough — in the experiments, large (over 70B) and instruction-tuned — otherwise errors compound and the method fails.
- Limitation 3: it uses only zero-shot prompting, with no fine-tuning for interactive reading.

---

## 5. [[wiki/05-references|References and Appendix A Prompts]]

**In one sentence:** This chunk holds the tail of the paper's reference list (Izacard to Zhou) plus the start of Appendix A, which explains and lists the two memory-tree construction prompts and two navigation prompts (triage and leaf) that MemWalker uses.

## Key points

- The reference list (pages 10–12 of the paper) covers retrieval (Contriever, RAG), long-context models (Lost in the Middle, LongChat, MPT-7B, Llama 2, Stable Beluga, ALiBi, BigBird), and memory/agent work (Memorizing Transformers, Compressive Transformers, WebGPT, WebShop, Self-Notes, PEARL, RecurrentGPT, Re3).
- Benchmarks cited include QuALITY (Pang et al., NAACL 2022) and SCROLLS (Shaham et al., EMNLP 2022).
- Memory tree construction uses two prompts: a leaf prompt that summarizes a text segment "comprehensively into a fluent passage", and a non-leaf prompt that compresses summaries.
- For non-leaf nodes, child summaries ([CHILD SUMM NODE 0..N]) are grouped and concatenated as the parent's summary; if the concatenation exceeds the predetermined length, the second prompt ("Compress each summary into a much shorter summary") is applied.
- Navigation uses two prompts, triage and leaf. The triage prompt shows child summaries and asks which is "MOST LIKELY to contain information about the answer", requiring reasoning first and then an action (a passage number).
- The leaf prompt gives the model the working memory ("Story background information") plus the segment text and query (and options, only for QuALITY). The model may only reply with action -2 (answer can be inferred; give reasoning and final answer) or -1 (the other allowed action; its meaning is not spelled out in this chunk).
- Both navigation prompts force a fixed output format: "Reasoning: ..." then "Action: ...", with "Answer: ..." added in the leaf prompt.
- Appendix A.2 points to an extra navigation example (Table 6, from the SummScreenFD dataset); its content falls outside this chunk.

---

## 6. [[wiki/06-appendix-navigation-trajectory|Appendix: Example Navigation Trajectory]]

**In one sentence:** The appendix shows a three-node MemWalker trajectory in which the model picks a summary, finds the leaf text insufficient, retracts to the first node, picks a different summary, and then finds the answer ("Ryan") in the second leaf.

## Key points

- The example question is "Who invited Michael to his business school as a guest speaker?", asked over a story stored as a tree of summaries.
- Node 1 is a non-leaf prompt that shows five summaries (0–4) and asks the model to reason first, then reply with a passage number as its action.
- At Node 1 the model first chooses Summary 2 (Michael Scott presenting to business students), reasoning it is the most relevant, which is the wrong branch.
- Node 2 is a leaf prompt: the model reads the passage text and must reply with action -1 (answer cannot be inferred) or -2 (answer can be inferred, with reasoning and answer).
- At Node 2 the model replies "-1" because the text does not explicitly say who invited Michael, which triggers a retraction to the first node.
- Back at Node 1 (the prompt is elided as "[...]"), the model now chooses Summary 0 (Michael, Ryan and Kevin on their way to give a speech at a business school).
- At Node 3 the leaf text contains Ryan saying "You will be a guest speaker... in my Emerging Enterprises class", so the model replies action -2 with Answer: Ryan.
- Actions are numeric: non-negative numbers choose a child summary, -1 means go back, -2 means commit to an answer; the output format is "Reasoning: ... Action: ... Answer: (A) ...".

---

## The argument in five moves

1. A fixed context window, and the usual fixes (window extension, recurrence, retrieval), cannot read long text well, so the paper proposes a different approach: MemWalker.
2. MemWalker builds a tree of summaries over the long text, then lets the LLM navigate it as an interactive agent, reasoning at each node and reverting when a path is wrong.
3. The method is tested on long-document question-answering benchmarks with a 4,096-token-window Stable Beluga 2, against recurrence, retrieval and long-context baselines.
4. Results show MemWalker wins, especially on long inputs, and the analysis shows that reasoning and working memory are essential to navigation.
5. It can recover from stray paths and reads only part of the text, but tree construction has trade-offs and the paper states its limitations.
