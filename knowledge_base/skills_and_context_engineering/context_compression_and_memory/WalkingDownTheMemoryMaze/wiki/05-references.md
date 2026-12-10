> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References and Appendix A Prompts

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

## References (pp. 10–12)
Entries in this chunk, in order:

| Authors (first) | Title | Venue / year |
|---|---|---|
| Izacard et al. | Unsupervised dense information retrieval with contrastive learning | 2022 |
| Lanchantin et al. | Learning to reason and memorize with self-notes | preprint, 2023 |
| Lewis et al. | Retrieval-augmented generation for knowledge-intensive NLP tasks | NeurIPS 33:9459–9474, 2020 |
| Li et al. | How long can open-source LLMs truly promise on context length? | 2023 (lmsys.org longchat blog) |
| Liu et al. | Lost in the middle: How language models use long contexts | preprint, 2023 |
| Mahan et al. | Stable Beluga models | huggingface.co/stabilityai/StableBeluga2 |
| Miller et al. | Key-value memory networks for directly reading documents | ACL 2016 |
| MosaicML | Introducing MPT-7B | 2023 (accessed 2023-05-05) |
| Nakano et al. | WebGPT: Browser-assisted question-answering with human feedback | preprint, 2021 |
| Pang et al. | QuALITY: Question answering with long input texts, yes! | NAACL 2022 |
| Press, Smith, Lewis | Train short, test long: Attention with linear biases enables input length extrapolation | ICLR 2022 |
| Rae et al. | Compressive transformers for long-range sequence modelling | arXiv:1911.05507, 2019 |
| Shaham et al. | SCROLLS: Standardized comparison over long language sequences | EMNLP 2022 |
| Sun et al. | PEARL: Prompting large language models to plan and execute actions over long documents | preprint, 2023 |
| Touvron et al. | Llama 2: Open foundation and fine-tuned chat models | 2023 |
| Vaswani et al. | Attention is all you need | NeurIPS 30, pp. 5998–6008, 2017 |
| Wu et al. (Jeff) | Recursively summarizing books with human feedback | preprint, 2021 |
| Wu et al. (Yuhuai) | Memorizing transformers | ICLR 2022 |
| Xu, Szlam, Weston | Beyond goldfish memory: Long-term open-domain conversation | ACL 2022 |
| Yang et al. | Re3: Generating longer stories with recursive reprompting and revision | EMNLP 2022 |
| Yao et al. | WebShop: Towards scalable real-world web interaction with grounded language agents | NeurIPS 2022 |
| Zaheer et al. | Big Bird: Transformers for longer sequences | NeurIPS 2020 |
| Zhou et al. | RecurrentGPT: Interactive generation of (arbitrarily) long text | preprint, 2023 |

## A Appendix
### A.1 Prompts
"We provide full prompts for both memory tree construction and navigation described in §3."

#### A.1.1 Memory tree construction prompts
- Two prompts (the construction component of Table 5).
- The first (leaf) instructs the LLM to summarize the text segment into a comprehensive summary.
- After that, segments are grouped and summarized into non-leaf node summaries: the child summaries are grouped and concatenated as the parent node's summary content.
- If the concatenated summaries exceed the predetermined length, the second construction prompt summarizes the text ([SUMMARIES]) for the parent node.

#### A.1.2 Navigation prompts
- Two prompts (triage and leaf), as described in §3; Table 5 shows the general template for the navigation stage.

### A.2 Examples
An extra navigation example is provided in Table 6 (example trajectory from the SummScreenFD dataset). The chunk contains only the caption.

### Table 5: Prompts
Placeholders: for construction, [TEXT OF SEGMENT] is the segment text at leaf nodes and [SUMMARIES] is the concatenated child summaries. For navigation, [QUERY] is the query, [OPTIONS] are multi-choice options (only QuALITY), [CHILD SUMM NODE n] is the n-th child's summary, and [WORKING MEMORY] is information carried from previous nodes.

| Stage | Prompt |
|---|---|
| Construction (leaf) | "[TEXT OF SEGMENT]. Summarize the above text comprehensively into a fluent passage." |
| Construction (non-leaf) | "[SUMMARIES]. Compress each summary into a much shorter summary." |

**Navigation (triage):**
```
The following passage(s) are the summaries of the different parts of a story.
To answer the question: [QUERY]
Which of the following summary is MOST LIKELY to contain information about the answer?
First provide reasoning to compare the summaries before you make the decision.
Summary 0: [CHILD SUMM NODE 0]
Summary 1: [CHILD SUMM NODE 1]
...
Summary N: [CHILD SUMM NODE N]

Reply with the passage number as your action.
You MUST choose one summary number and you should reply with the following format:
Reasoning: ...
Action: 0 / 1 / 2, ...
```
(The paper's original text has the typo "Relpy".)

**Navigation (leaf):**
```
Read the text in triple quotes and answer a question:
Story background information: [WORKING MEMORY]
Main text: [TEXT OF SEGMENT]

[QUERY]
[OPTIONS]

If the answer CAN be inferred from the text above, reply with action -2, and also provide your reasoning, and the final answer.
You are ONLY allowed to reply with action -2 or -1.
Your should reply with the following format:
Reasoning: ...
Action: -2 or -1
Answer: ...
```

**Covers:** pp. 10–14 — end of references, Appendix A.1 (prompts), A.2 (examples), Table 5, and the Table 6 caption.
