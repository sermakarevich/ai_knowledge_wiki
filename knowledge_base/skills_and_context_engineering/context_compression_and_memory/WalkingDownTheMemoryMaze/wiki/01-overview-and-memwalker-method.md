> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview and the MemWalker Method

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

## Abstract

The paper (Howard Chen, Princeton; Ramakanth Pasunuru, Jason Weston, Asli Celikyilmaz, Meta AI; work done during an internship at Meta AI; arXiv:2310.05029v1, 8 Oct 2023) notes that LLMs advanced thanks to self-attention, which "processes and compares all tokens at once", but "the predetermined context window is bound to be limited". Attempts include extrapolating positional embeddings, using recurrence, or selectively retrieving parts of the long sequence; long-text understanding "continues to be a challenge".

The proposal: treat the LLM "as an interactive agent, allowing it to decide how to read the text via iterative prompting". MemWalker "first processes the long context into a tree of summary nodes. Upon receiving a query, the model navigates this tree in search of relevant information, and responds once it gathers sufficient information."

## 1 Introduction

- Demand for long inputs is growing: querying long documents, analyzing legal or scientific papers, and managing extended conversational dialogues.
- Approaches listed: lighter, more efficient attention (Zaheer et al., 2020); fine-tuning with extrapolated or interpolated positional embeddings (Press et al., 2022; Chen et al., 2023); recurrence carrying information from earlier segments forward (Rae et al., 2019; Fan et al., 2020; Xu et al., 2022); retrieving relevant parts (Lewis et al., 2020; Izacard & Grave, 2020).
- Criticisms: a fixed-size window with unequal positions; recurrence "often misses out on retaining information from earlier segments"; retrieval "might be ineffective, given that many retrieval systems are tailored to distinguish similar but distinct documents" (Chen et al., 2017).
- The remedy: treat a finite-context model as an interactive agent "rather than simply processing the entire sequence in one go", reading via iterative LLM prompting.

### Two-stage procedure (Figure 1)

| Stage | What happens |
|---|---|
| 1. Memory tree construction | Long text is split into segments of a predetermined size; each is summarized into a summary node (summ 1 to summ 6 over seg 1 to seg 6 in the figure); summary nodes are recursively summarized into higher-level nodes (e.g. summ9 = LLM(summ7, summ8)) until the root. |
| 2. Navigation | Given a query, the LLM navigates by iterative prompting: reasoning, action = LLM(summ, query). At each node it reasons about the child summaries and picks an action; it can `revert` to the parent (dashed red arrow in the figure) if it chose the wrong path or the segment is irrelevant. |

Figure 1 caption points to Table 1 for a detailed example of the LLM prompts that enable navigation.

### Claims in the introduction

- MemWalker "can go beyond the context limit, efficiently processing texts and localizing the important segments of the long-text, without additional finetuning."
- Evaluated on three long-context QA tasks, with "superior performance against recurrence, retrieval, and vanilla LLM baselines", and it "also outperforms other open long context systems that can take 8,000 to 16,000 tokens."
- Analysis shows it can reason about navigation decisions, incorporate working memory during traversal, and recover from early errors.

## 2 Related Work

| Approach | Description in the paper | Stated limitation |
|---|---|---|
| Context window scaling | Tune pre-trained models with extrapolated positional embeddings (Press et al., 2022; Chen et al., 2023); modified self-attention (Beltagy et al., 2020; Zaheer et al., 2020; Guo et al., 2022; Ainslie et al., 2023), helped by Flash Attention (Dao et al., 2022) which greatly reduces memory footprint | 1) the model must be fine-tuned, a non-negligible cost; 2) attention may become less effective due to positional biases at very long lengths (Liu et al., 2023) |
| Recurrence | From RNNs (Hochreiter & Schmidhuber, 1997; Miller et al., 2016) to Transformer-based models (Dai et al., 2019; Rae et al., 2019; Fan et al., 2020; Xu et al., 2022; Bulatov et al., 2023; Chevalier et al., 2023) | Each step loses information and the training objective does not guide "how to compress" for downstream tasks; recall of older information is weaker than of recent information |
| Retrieval | Select relevant documents from a large pool (Chen et al., 2017; Dinan et al., 2018; Lewis et al., 2020); for long text, embed segments as vectors and retrieve by query instead of feeding the whole sequence, e.g. Fusion-in-Decoder (Izacard & Grave, 2020) or kNN variants attending to external memory such as Memorizing Transformers (Wu et al., 2022) | (Section text in this chunk ends before further discussion; the introduction notes retrieval is tuned for similar-but-distinct documents) |

**Covers:** Abstract, Section 1 (Introduction, Figure 1) and the start of Section 2 (Related Work: context window scaling, recurrence, retrieval).
