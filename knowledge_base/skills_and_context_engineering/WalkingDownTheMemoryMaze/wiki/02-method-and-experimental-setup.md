> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Method and Experimental Setup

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

## Related work: reasoning agents
Instead of taking the long text as one monolithic input, a model can act as an agent that reads part of the text and takes flexible actions.
- **WebGPT** (Nakano et al., 2021) and **WebShop** (Yao et al., 2022): the model scrolls the internet and searches for the answer or item. Atomic actions allow interactive search, but the models were not designed for long, coherent texts.
- **PEARL** (Sun et al., 2023): generates pseudo APIs to call to focus on the right parts of the text, but operates within the context window.
- **Re3** (Yang et al., 2022) and **RecurrentGPT** (Zhou et al., 2023): iterative prompting to reason and plan for long text generation.
- **Self-Notes** (Lanchantin et al., 2023): interleaves self-generated notes with the input data for better reasoning.
- **Geva & Berant (2018)**: before current LLMs, LSTMs searched through document structure (titles, subsections).
- **Wu et al. (2021)**: recursive tree structure for summarizing long text such as books, but not used for memory navigation.

## 3. MemWalker: an interactive reader
Task: long-context question answering. Given a long text x and a query q, the model generates a response r. MemWalker assumes an underlying LLM; construction and navigation are both done by iterative prompting.

### Memory tree construction
- Tree T(x): each node holds text that summarizes all child nodes below it.
- x is divided into segments (c1, ..., cn). First-level summaries: s_i^(l=1) = LLM(c_i).
- Higher levels: s_j^(l+1) = LLM(s_i^l, ..., s_(i+Mt)^l), where Mt is the number of nodes in the t-th grouping at level l.
- This repeats until the root node sL is made. Prompts are in Appendix A.1.

### Navigation
- Starting at the root sL, the LLM observes the summaries one level below and decides among |Mt| + 1 actions (choose a child or revert to parent).
- At a leaf, two actions: commit and respond, or revert to the parent if the segment ci is insufficient.
- The LLM is asked to first write a natural-language reason, then the action.
- Response is r ~ LLM(r | s, q): (reasoning, action, answer) at a leaf, (reasoning, action) at non-leaf nodes.

### Example trajectory (Table 1, QuALITY)
Question: "Why did Ro change his mind about the people on Mars being backwards?"

| Step | Node | What happens |
|---|---|---|
| 1 | summ 9 (root) | Triage prompt; LLM reasons and replies Action: 0 (enter summ 7) |
| 2 | summ 7 then summ 2 (leaf) | Leaf prompt with working memory carried from summ 7; LLM says the text does not explicitly mention it, Action: -1 (revert) |
| 3 | back to summ 7, then summ 3 (leaf) | Text contains "Last night I thought that we on Mars are backward. Now I'm not so sure."; Action: -2, Answer: (A) |

Leaf actions: -1 = cannot be inferred, revert; -2 = can be inferred, give reasoning and final answer.

### Navigational prompt design
- Zero-shot prompting; two prompt types, triage and leaf.
- Both specify an output format (Reasoning / Action / Answer). Invalid format means an invalid action and regeneration; three consecutive unparsable outputs end navigation with "no answer".

### Working memory
- The LLM generates r ~ LLM(r | s, q, m), where m is empty or made of contents from previously visited nodes (s_i, s_(i+1), ...).
- It is truncated to fit the context window (footnote: summarizing it as it accumulates is an alternative the authors have not explored).
- In Table 1, working memory appears as [WORKING MEMORY] in the prompt.

## 4. Experimental setup

### 4.1 Datasets and evaluation
Three datasets from the SCROLLS benchmark (Shaham et al., 2022); accuracy is reported for all.

| Dataset | Source / type | Examples | Long-subset threshold |
|---|---|---|---|
| QuALITY (Pang et al., 2022) | Multiple-choice QA; Project Gutenberg stories, human-annotated questions | 187 (a subset) | above 8,000 tokens |
| SummScreenFD (Chen et al., 2022) | TV/movie script dialogues, repurposed from summarization into "who" QA | 306 | above 6,000 tokens |
| GovReport (Huang et al., 2021) | Congressional Research Service and GAO documents with expert summaries, repurposed into QA | 101 | above 12,000 tokens |

- SummScreenFD and GovReport questions are generated from the ground-truth summary using Stable Beluga 2; for SummScreenFD, answers are then checked by a human expert (the chunk states GovReport is repurposed "the same way").
- Results are reported on the original dataset and on a longer-sequence subset, to better evaluate memory access in the harder, longer-context case.

**Covers:** Related work paragraph "Reasoning agents", Section 3 (MemWalker: an interactive reader, Table 1), Section 4.1 (datasets and evaluation)
