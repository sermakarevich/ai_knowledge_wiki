[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Instruction-Following and Zero-Shot Background
**In one sentence:** HyDE is presented as unsupervised — the only supervision is instruction learning in the backbone LLM — and is positioned against transfer-learned dense retrieval, instruction-following LLMs, and generative retrieval that needs relevance training.
## Key points
- HyDE decomposes retrieval into a generative task done by an instruction-following LM and a document-document similarity task done by a contrastive encoder, so query-document similarity is no longer explicitly modeled or computed.
- The chunk states "HyDE appears unsupervised. No model is trained in HyDE: both the generative model and the contrastive encoder remain intact," with supervision signals only in instruction learning of the backbone LLM.
- Zero-shot retrieval is framed via Thakur et al. (2021) BEIR versus a Transfer Learning setup trained on MS-MARCO, which the paper rejects following Izacard et al. (2021) because such a large supervised collection "can rarely be assumed."
- The paper's setup assumes no access to test query sets, document sets, or relevance judgments for training, and no access to test-time corpora for training, described per Sachan et al. (2022) as roughly "unsupervised."
- Instruction-following LLMs trained on instructions and executions generalize zero-shot to new tasks/instructions (Ouyang et al., 2022; Sanh et al., 2022; Min et al., 2022; Wei et al., 2022), by supervised seq2seq or more effectively with reinforcement learning (Ouyang et al., 2022).
- Unlike concurrent Asai et al. (2022) "Task-aware Retrieval with Instructions," which fine-tunes encoders to encode task instructions prepended to the query, HyDE uses an unsupervised encoder and handles task instructions with the generative LLM.
- Generative retrieval (Metzler et al., 2021; Tay et al., 2022; Bevilacqua et al., 2022; Lee et al., 2022) generates document identifiers via constrained decoding and needs relevance-data training plus special indices, whereas HyDE uses a standard MIPS index, no training data, and generates only an intermediate hypothetical document.
- Zero-shot dense retrieval is formalized as learning `enc_q` and `enc_d` into one space where inner product captures relevance (Equation 1), which is "intractable" without relevance judgments; HyDE circumvents this by searching in a document-only embedding space learned by unsupervised contrastive learning.
---
## Dense retrieval lineage
**Covers:** Section 2, Dense Retrieval paragraph

- Dense retrieval (Lee et al., 2019; Karpukhin et al., 2020) grew after pre-trained Transformers (Devlin et al., 2019).
- Studied problems: training loss (Karpukhin et al., 2020), negative sampling (Xiong et al., 2021; Qu et al., 2021), distillation (Qu et al., 2021; Lin et al., 2021b; Hofstätter et al., 2021).
- Later: second-stage pre-training specifically for retrieval (Izacard et al., 2021; Gao and Callan, 2021; Lu et al., 2021; Gao and Callan, 2022; Liu and Shao, 2022).
- Popularity partly attributed to efficient minimum inner product search (MIPS) at billion scale (Johnson et al., 2017).

## Instruction-following language models
**Covers:** Section 2, Instructions-Following Language Models paragraph

- Verbatim claim: "LLMs trained on data consisting of instructions and their execution can zero-shot generalize to perform new tasks with new instructions (Ouyang et al., 2022; Sanh et al., 2022; Min et al., 2022; Wei et al., 2022)."
- Mechanism: "standard supervised sequence-to-sequence learning or more effectively with reinforcement learning (Ouyang et al., 2022)."
- Concurrent Asai et al. (2022) studied "Task-aware Retrieval with Instructions": "They fine-tuned dense encoders that can also encode task-specific instruction prepended to query."
- Contrast (verbatim): "In comparison, we use an unsupervised encoder and handle different tasks and their instruction with an instruction following generative LLM."

## Zero-shot dense retrieval setup
**Covers:** Section 2, Zero-Shot Dense Retrieval paragraphs

- Tasks "arguably empirically defined by Thakur et al. (2021)" whose BEIR benchmark "consists of diverse retrieval tasks."
- Dominant prior setup: Transfer Learning where the retriever is "first learned using a diverse and richly supervised corpus and query collection, namely MS-MARCO (Thakur et al., 2021; Wang et al., 2022; Yu et al., 2022)."
- Paper's departure, citing Izacard et al. (2021): "such a large collection can rarely be assumed," so it studies "building effective dense retrieval systems without relevance labels."
- Like Izacard et al. (2021), "we also do not assume access to the test time corpora for training," called "a more realistic setup" that "prevents over-engineering on the test corpora."
- Labeling: "By the definition in Sachan et al. (2022), our setup can be roughly considered as 'unsupervised'. Strictly, as with Sachan et al. (2022), the only supervision resides in the LLM, in the processing of learning to follow instructions."

## Generative retrieval contrast
**Covers:** Section 2, Generative Retrieval paragraph

- "Generative search is a new class of retrieval methods that use neural generative models as search indices (Metzler et al., 2021; Tay et al., 2022; Bevilacqua et al., 2022; Lee et al., 2022)."
- Mechanism: "use (constrained) decoding to generate document identifiers, such as id and sub-string, which map directly to real documents."
- Cost: "have to go through special training procedures over relevance data; effective search may also need to use novel forms of search indices (Bevilacqua et al., 2022; Lee et al., 2022)."
- Contrast (verbatim): "In comparison, our method uses the standard MIPS index and requires no training or training data. Our generative model produces an intermediate hypothetical document to be fed into a dense encoder, instead of a real document."

## Preliminaries and HyDE framing in this chunk
**Covers:** Sections 3.1–3.2 as present in chunk (Equations 1–4)

- Similarity: `sim(q, d) = <enc_q(q), enc_d(d)> = <v_q, v_d> (1)` with `d`-dimension vectors `v_q, v_d`.
- Zero-shot formalization: `L` query sets `Q_1...Q_L`, corpora `D_1...D_L`, query `q_ij`; must define `enc_q` and `enc_d` "without access to any query set Q_i, document set D_i, or any relevance judgment r_ij."
- Verbatim difficulty: "it requires learning of two embedding functions (for query and document respectively) into the same embedding space where inner product captures relevance. Without relevance judgments/scores to fit, learning becomes intractable."
- HyDE circumvention: "performing search in document-only embedding space that captures document-document similarity," learnable "using unsupervised contrastive learning (Izacard et al., 2021; Gao et al., 2021; Gao and Callan, 2022)."
- Encoder setting: `f = enc_d = enc_con (2)` and `v_d = f(d) for all d in D_1 ∪ D_2 ∪ ... ∪ D_L (3)`; `f` is shared across corpora.
- Instruction LM: `g(q, INST) = InstructLM(q, INST) (4)`; hypothetical documents sampled with `INST` like "write a paragraph that answers the question."
- Generation properties stated: the document "is not real, can and is likely to be ungrounded factually (Brown et al., 2020; Thoppilan et al., 2022)"; only required to "capture relevance pattern" by "providing examples."
- Offload claim: relevance modeling moves "from representation learning model to an NLG model that generalizes significantly more easily, naturally, and effectively (Brown et al., 2020; Ouyang et al., 2022)," and "Generating examples also replaces explicit modeling of relevance scores."
- HyDE factorization note: "the query-document similarity score is no longer explicitly modeled nor computed. Instead, the retrieval task is cast into two NLU and NLG tasks."
- Reported result fragment in chunk: HyDE with InstructGPT (Ouyang et al., 2022) and Contriever (Izacard et al., 2021) "significantly outperforms the previous state-of-the-art Contriever-only zero-shot no-relevance system on 11 queries" [sentence truncated/garbled in chunk extraction].

**Covers:** Related-works + problem-setup portion of chunk 02 ("to human intent to follow instructions."), i.e. plan Covers "Instruction-following LLMs and zero-shot/transfer retrieval background" plus the Section 3.1–3.2 opening included in this chunk split.
