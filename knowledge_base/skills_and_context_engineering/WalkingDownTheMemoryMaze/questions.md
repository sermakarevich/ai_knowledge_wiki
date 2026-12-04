---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading

### Q1. Why does the paper say that simply extending the context window, using recurrence, or using retrieval does not solve long-text reading?
> [!tip]- Answer
> A bigger window still "assumes a fixed size, and not all positions within it hold equivalent significance". Window extension needs costly fine-tuning, recurrence loses information at each step, and retrieval is tuned to separate similar-but-distinct documents, not to read one coherent text. See [[wiki/01-overview-and-memwalker-method|Overview and the MemWalker Method]].

### Q2. What are the two stages of MemWalker, and what does the LLM do at each node during navigation?
> [!tip]- Answer
> Stage 1 builds a tree of summaries: segments become leaf summaries, which are recursively summarized up to a root. Stage 2 starts at the root; at each node the LLM first writes its reasoning about the child summaries, then picks an action (enter a child, or `revert` to the parent). See [[wiki/01-overview-and-memwalker-method|Overview and the MemWalker Method]].

### Q3. Why is memory tree construction described as query-independent, and why does that matter?
> [!tip]- Answer
> The tree is built only from the long text, so it does not depend on the question and can be computed in advance. Only navigation happens after the query arrives. See [[wiki/02-method-and-experimental-setup|Method and Experimental Setup]].

### Q4. What happens in the leaf prompt, and what ends navigation with "no answer"?
> [!tip]- Answer
> At a leaf the model either commits and answers or reverts because the segment lacks enough information. Output must follow a fixed format; if the LLM gives unparsable output three consecutive times, navigation ends and returns "no answer". See [[wiki/02-method-and-experimental-setup|Method and Experimental Setup]].

### Q5. Which model and baselines were used, and how did MemWalker do on the Long subsets?
> [!tip]- Answer
> All methods used zero-shot Stable Beluga 2 (70B LLaMA-2) with a 4,096-token window; baselines were full context (keep left/right), recurrence and Contriever retrieval. MemWalker won all three Long subsets: 73.6 on QuALITY, 64.5 on SummScreenFD and 60.4 on GovReport. See [[wiki/03-results-and-analysis|Results and Analysis]].

### Q6. On which inputs does MemWalker beat plain truncation, and where does it lose?
> [!tip]- Answer
> Its advantage appears only when inputs are well beyond 4,096 tokens, i.e. the longer half of each dataset. On the Original sets it loses to keep-right on QuALITY (70.1 vs 67.4) and ties keep-left on GovReport, which the authors blame on positional bias. See [[wiki/03-results-and-analysis|Results and Analysis]].

### Q7. What do the reasoning and working-memory ablations show?
> [!tip]- Answer
> Reasoning helps only strong models: Stable Beluga 2 gains (59.4 vs 52.5 on GovReport), while LLaMA 2 Chat 13B and 70B get worse. Removing working memory costs 5–13% accuracy, e.g. 59.4 down to 46.5 on GovReport. See [[wiki/03-results-and-analysis|Results and Analysis]].

### Q8. How often does MemWalker take a wrong path, and how much of the text does it read?
> [!tip]- Answer
> About 15–20% of paths include a revert, and 60–80% of those recover and answer correctly. On average only 63–69% of the text (59–64% on successful paths) is read. See [[wiki/04-recovery-ablations-and-conclusion|Recovery, Ablations and Conclusion]].

### Q9. What trade-off exists when building the tree, and what limitations does the paper admit?
> [!tip]- Answer
> Larger segments make the tree shallower but may lose fidelity; more children per parent flatten the tree but make each navigation choice harder, and gains plateau. Limitations: construction may not scale to very long text, it needs a large (70B+) instruction-tuned LLM, and it is zero-shot only. See [[wiki/04-recovery-ablations-and-conclusion|Recovery, Ablations and Conclusion]].

### Q10. What do the appendix prompts look like: which numeric actions exist, and what is the output format?
> [!tip]- Answer
> Non-negative numbers choose a child summary, -1 means the answer cannot be inferred (go back), and -2 means commit to an answer. Outputs follow "Reasoning: ... Action: ..." with "Answer: ..." added at leaves; the leaf prompt also includes working memory. A compression prompt shortens summaries that exceed the length limit. See [[wiki/05-references|References and Appendix A Prompts]].

### Q11. In the example trajectory ("Who invited Michael...?"), how does MemWalker recover from a wrong first choice?
> [!tip]- Answer
> It first picks Summary 2, reads the leaf, replies -1 because the text does not say who invited Michael, and retracts to the first node. It then picks Summary 0, finds Ryan's line about a guest speaker slot, and answers -2 with "Ryan". See [[wiki/06-appendix-navigation-trajectory|Appendix: Example Navigation Trajectory]].

### Q12. Evaluation: Would you use MemWalker for a production Q&A system over long documents with a small 7B model? Why or why not?
> [!tip]- Answer
> Probably not. The paper shows it needs a strong, large (70B+) instruction-tuned model: the 13B models produced valid actions only 69–76% of the time and got worse with reasoning, so errors compound. It also adds tree-building cost and only beats truncation on inputs far beyond the window, so a short-input or small-model setting is better served by simpler methods. See [[wiki/03-results-and-analysis|Results and Analysis]].
