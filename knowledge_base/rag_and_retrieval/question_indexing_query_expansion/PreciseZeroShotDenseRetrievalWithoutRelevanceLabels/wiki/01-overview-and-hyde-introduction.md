> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Precise Zero-Shot Dense Retrieval without Relevance Labels — Overview and HyDE Introduction
**In one sentence:** The paper proposes Hypothetical Document Embeddings (HyDE), a fully zero-shot dense retrieval method that instructs an instruction-following LM to generate a hypothetical document and then uses an unsupervised contrastive encoder to ground that document into the corpus embedding space, outperforming Contriever and matching fine-tuned retrievers without any relevance labels or model training.
## Key points
- Fully zero-shot goal: build dense retrieval systems that require no relevance supervision, work out-of-box, and generalize across tasks.
- HyDE two-step mechanism: (1) zero-shot instruct an instruction-following language model (e.g. InstructGPT) to generate a hypothetical document for the query; (2) encode it with an unsupervised contrastively learned encoder (e.g. Contriever) into an embedding vector for vector-similarity retrieval.
- Generated documents capture relevance patterns but are unreal and may contain false details; the encoder's dense bottleneck filters incorrect details by grounding to the actual corpus neighborhood.
- Reported result: HyDE significantly outperforms the state-of-the-art unsupervised dense retriever Contriever and shows strong performance comparable to fine-tuned retrievers across web search, QA, fact verification and languages including sw, ko, ja.
- No models were trained or fine-tuned in making the preprint; open-source code is at https://github.com/texttron/hyde.
- Supervised dense retrieval improvements cited (negative mining, distillation, task-specific pre-training) still assume judged data, while the common transfer setup trains on MS-MARCO — a massive judged collection that cannot always be assumed and restricts commercial use.
- Self-supervised foundation: token-level generative LLMs provide NLU/NLG capabilities, document-level contrastive encoders encode document-document similarity into inner-product, and instruction-tuned LLMs (e.g. Ouyang et al., 2022 aligning GPT-3 with a small amount of data) zero-shot generalize to diverse unseen instructions.
---
## Abstract
**Covers:** Title, authors, affiliations, abstract claims

Paper: "Precise Zero-Shot Dense Retrieval without Relevance Labels" by Luyu Gao, Xueguang Ma, Jimmy Lin, Jamie Callan (Language Technologies Institute, Carnegie Mellon University; David R. Cheriton School of Computer Science, University of Waterloo). Contact: {luyug, callan}@cs.cmu.edu, {x93ma, jimmylin}@uwaterloo.ca. arXiv:2212.10496v1 [cs.IR] 20 Dec 2022.

Verbatim problem statement:

> "While dense retrieval has been shown effective and efficient across tasks and languages, it remains difficult to create effective fully zero-shot dense retrieval systems when no relevance label is available."

Verbatim proposal:

> "we recognize the difficulty of zero-shot learning and encoding relevance. Instead, we propose to pivot through Hypothetical Document Embeddings (HyDE)."

HyDE steps as stated in abstract:

| Step | Action per chunk |
|---|---|
| 1. Generate | "Given a query, HyDE first zero-shot instructs an instruction-following language model (e.g. InstructGPT) to generate a hypothetical document. The document captures relevance patterns but is unreal and may contain false details." |
| 2. Ground | "Then, an unsupervised contrastively learned encoder (e.g. Contriever) encodes the document into an embedding vector. This vector identifies a neighborhood in the corpus embedding space, where similar real documents are retrieved based on vector similarity." |

Grounding claim:

> "This second step ground[s] the generated document to the actual corpus, with the encoder's dense bottleneck filtering out the incorrect details."

Performance claim:

> "Our experiments show that HyDE significantly outperforms the state-of-the-art unsupervised dense retriever Contriever and shows strong performance comparable to fine-tuned retrievers, across various tasks (e.g. web search, QA, fact verification) and languages (e.g. sw, ko, ja)."

Footnote: "No models were trained or fine-tuned in making this preprint. Our open source code is available at https://github.com/texttron/hyde."

## Introduction — supervised vs. zero-shot setup
**Covers:** Dense retrieval definition, supervised improvements, transfer-learning limitation

- Definition: "Dense retrieval (Lee et al., 2019; Karpukhin et al., 2020), the method of retrieving documents using semantic embedding similarities, has been shown successful across tasks like web search, question answering, and fact verification."
- Supervised improvements: "A variety of methods such as negative mining (Xiong et al., 2021; Qu et al., 2021), distillation (Qu et al., 2021; Lin et al., 2021b; Hofstätter et al., 2021) and task-specific pre-training (Izacard et al., 2021; Gao and Callan, 2021; Lu et al., 2021; Gao and Callan, 2022; Liu and Shao, 2022) have been proposed to improve the effectiveness of supervised dense retrieval models."
- Zero-shot difficulty: "On the other hand, zero-shot dense retrieval still remains difficult."
- Transfer-learning setup: "Many recent works consider the alternative transfer learning setup, where the dense retrievers are trained on a high-resource dataset and then evaluated on queries from new tasks."
- MS-MARCO role and limits: "The MS-MARCO collection (Bajaj et al., 2016), a massive judged dataset with a large number of judged query-document pairs, is arguably the most commonly used. As argued by Izacard et al. (2021), in practice, however, the existence of such a large dataset cannot always be assumed. Even MS-MARCO restricts commercial use and cannot be adopted in a variety of real-world search scenarios."
- Goal: "In this paper, we aim to build effective fully zero-shot dense retrieval systems that require no relevance supervision, work out-of-box and generalize across tasks."

## Self-supervised building blocks
**Covers:** Token-level LLMs, document-level contrastive encoders, instruction following

- Starting point: "As supervision is not available, we start by examining self-supervised representation learning methods."
- Two algorithms: "Modern deep learning enables two distinct learning algorithms. At the token level, generative large language models (LLM) pre-trained on large corpus have demonstrated strong natural language understanding (NLU) and generation (NLG) capabilities (Brown et al., 2020; Chen et al., 2021; Rae et al., 2021; Hoffmann et al., 2022; Thoppilan et al., 2022; Chowdhery et al., 2022). At the document level, text (chunk) encoders pre-trained with contrastive objectives learn to encode document-document similarity into inner-product (Izacard et al., 2021; Gao and Callan, 2022)."
- Instruction insight: "On top of these, one extra insight into LLM is borrowed: the LLMs further trained to follow instructions can zero-shot generalize to diverse unseen instructions (Ouyang et al., 2022; Sanh et al., 2022; Min et al., 2022; Wei et al., 2022)."
- Alignment note: "Ouyang et al. (2022) show that with a small amount of data, GPT-3 (Brown et al., 2020) models can be aligned" [chunk truncates here].

## Figure 1 — HyDE illustration
**Covers:** Figure 1 caption and example flow: instruction + query → generated document → real document

Caption per chunk:

> "Figure 1: An illustration of the HyDE model. Documents snippets are shown. HyDE serves all types of queries without changing the underlying GPT-3 and Contriever/mContriever models."

Flow columns: `instruction | query | generated document | real document`.

Examples shown in figure (snippets):

| Task | Query | HyDE generated snippet | Real document snippet |
|---|---|---|---|
| Wisdom-teeth question | "how long does it take to remove wisdom tooth" with instruction "write a passage to answer the question" | "It usually takes between 30 minutes and two hours to remove a wisdom tooth..." / "How wisdom teeth are removed..." | "Some ... a few minutes, whereas others can take 20 minutes or longer...." |
| COVID-19 mental health | "How has the COVID-19 pandemic impacted mental health?" with instruction "write a scientific paper passage to answer the question" | "...depression and anxiety had increased by 20% since the start of the pandemic..." | "... two studies investigating COVID-19 patients ... significantly higher level of depressive ..." (labeled Contriever) / GPT-labeled passage |
| Korean | "인간은 언제 불을 사용했는가?" ("when did humans use fire?") with instruction "write a passage in Korean to answer the question in detail" | "인간이 불을 사용한 기록은 약 800만년 전부터 나타난다..." | "... 불을 처음 사용한 시기는 호모에렉투스가 살았던 142만 년 전으로 거슬러간다..." |

**Covers:** Abstract through Introduction opening and Figure 1 (chunk 1/5)
