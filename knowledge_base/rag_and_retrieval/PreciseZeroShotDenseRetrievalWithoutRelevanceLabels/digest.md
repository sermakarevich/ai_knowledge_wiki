> [[index|Wiki]] | [[summary|Summary]]
# Precise Zero-Shot Dense Retrieval without Relevance Labels — Digest

## 1. [[wiki/01-overview-and-hyde-introduction|Precise Zero-Shot Dense Retrieval without Relevance Labels — Overview and HyDE Introduction]]
**In one sentence:** The paper proposes Hypothetical Document Embeddings (HyDE), a fully zero-shot dense retrieval method that instructs an instruction-following LM to generate a hypothetical document and then uses an unsupervised contrastive encoder to ground that document into the corpus embedding space, outperforming Contriever and matching fine-tuned retrievers without any relevance labels or model training.
- Fully zero-shot goal: build dense retrieval systems that require no relevance supervision, work out-of-box, and generalize across tasks.
- HyDE two-step mechanism: (1) zero-shot instruct an instruction-following language model (e.g. InstructGPT) to generate a hypothetical document for the query; (2) encode it with an unsupervised contrastively learned encoder (e.g. Contriever) into an embedding vector for vector-similarity retrieval.
- Generated documents capture relevance patterns but are unreal and may contain false details; the encoder's dense bottleneck filters incorrect details by grounding to the actual corpus neighborhood.
- Reported result: HyDE significantly outperforms the state-of-the-art unsupervised dense retriever Contriever and shows strong performance comparable to fine-tuned retrievers across web search, QA, fact verification and languages including sw, ko, ja.
- No models were trained or fine-tuned in making the preprint; open-source code is at https://github.com/texttron/hyde.
- Supervised dense retrieval improvements cited (negative mining, distillation, task-specific pre-training) still assume judged data, while the common transfer setup trains on MS-MARCO — a massive judged collection that cannot always be assumed and restricts commercial use.
- Self-supervised foundation: token-level generative LLMs provide NLU/NLG capabilities, document-level contrastive encoders encode document-document similarity into inner-product, and instruction-tuned LLMs (e.g. Ouyang et al., 2022 aligning GPT-3 with a small amount of data) zero-shot generalize to diverse unseen instructions.

## 2. [[wiki/02-instruction-following-and-zero-shot-background|Instruction-Following and Zero-Shot Background]]
**In one sentence:** HyDE is presented as unsupervised — the only supervision is instruction learning in the backbone LLM — and is positioned against transfer-learned dense retrieval, instruction-following LLMs, and generative retrieval that needs relevance training.
- HyDE decomposes retrieval into a generative task done by an instruction-following LM and a document-document similarity task done by a contrastive encoder, so query-document similarity is no longer explicitly modeled or computed.
- The chunk states "HyDE appears unsupervised. No model is trained in HyDE: both the generative model and the contrastive encoder remain intact," with supervision signals only in instruction learning of the backbone LLM.
- Zero-shot retrieval is framed via Thakur et al. (2021) BEIR versus a Transfer Learning setup trained on MS-MARCO, which the paper rejects following Izacard et al. (2021) because such a large supervised collection "can rarely be assumed."
- The paper's setup assumes no access to test query sets, document sets, or relevance judgments for training, and no access to test-time corpora for training, described per Sachan et al. (2022) as roughly "unsupervised."
- Instruction-following LLMs trained on instructions and executions generalize zero-shot to new tasks/instructions (Ouyang et al., 2022; Sanh et al., 2022; Min et al., 2022; Wei et al., 2022), by supervised seq2seq or more effectively with reinforcement learning (Ouyang et al., 2022).
- Unlike concurrent Asai et al. (2022) "Task-aware Retrieval with Instructions," which fine-tunes encoders to encode task instructions prepended to the query, HyDE uses an unsupervised encoder and handles task instructions with the generative LLM.
- Generative retrieval (Metzler et al., 2021; Tay et al., 2022; Bevilacqua et al., 2022; Lee et al., 2022) generates document identifiers via constrained decoding and needs relevance-data training plus special indices, whereas HyDE uses a standard MIPS index, no training data, and generates only an intermediate hypothetical document.
- Zero-shot dense retrieval is formalized as learning `enc_q` and `enc_d` into one space where inner product captures relevance (Equation 1), which is "intractable" without relevance judgments; HyDE circumvents this by searching in a document-only embedding space learned by unsupervised contrastive learning.

## 3. [[wiki/03-hyde-methodology-and-query-encoding|HyDE Methodology and Query Encoding]]
**In one sentence:** HyDE retrieves by inner-product between a hypothetical-query vector and all corpus document vectors from lossy encoder `f`, and implemented with InstructGPT plus Contriever it substantially improves zero-shot retrieval over Contriever/BM25 and rivals supervised fine-tuned models.
- Retrieval computes inner product between `v̂qij` and the set of all document vectors `{f(d)|d ∈ Di}`, returning the most similar documents.
- The encoder function `f` serves as a lossy compressor outputting dense vectors where extra details are filtered and left out from the vector.
- This step grounds the hypothetical vector to the actual corpus and the real documents; the full HyDE system is illustrated in Figure 1.
- Implementation uses InstructGPT, a GPT-3 model from the instruct series (`text-davinci-003`; Ouyang et al. (2022)) and Contriever models (Izacard et al., 2021).
- Transfer baselines ContrieverFT and mContrieverFT are Contriever/mContriever fine-tuned on MS-MARCO via second-stage retrieval-specific pre-training (Lee et al., 2019) and rounds of fine-tuning (Qu et al., 2021), and should be considered empirical upper bounds.
- On web search (Table 1), HyDE reaches DL19 map 41.8 / nDCG@10 61.3 / recall@1k 88.0 and DL20 38.2 / 57.9 / 84.4, versus Contriever 24.0 / 44.5 / 74.6 and 24.0 / 42.1 / 75.4.
- On BEIR low-resource tasks (Table 2), HyDE improves Contriever across the board and loses to BM25 on only one dataset, TREC-Covid, by a tiny 0.2 margin, while underlying Contriever underperforms by more than 50% there.
- On Mr.Tydi MRR@100 (Table 3), HyDE scores Swahili 41.7 / Korean 30.6 / Japanese 30.7 / Bengali 41.3, best without relevance judgments except Bengali where BM25 scores 41.8.

## 4. [[wiki/04-experiments-and-analysis-on-dl19-20|Experiments and Analysis on DL19/20: Generative Models, Fine-tuned Encoders, and Conclusions]]
**In one sentence:** Analysis on TREC DL19/20 shows all tested instruction LMs improve unsupervised Contriever with larger models helping more, weaker LMs slightly hurt a fine-tuned encoder while InstructGPT still helps, and the paper concludes HyDE delegates relevance modeling to generation so no relevance labels are needed.
- Table 4 reports NDCG@10 on TREC DL19/20 for HyDE with different instruction LMs and with a fine-tuned encoder, marking best relevance-free and overall models bold.
- Section 5 studies the HyDE backbone — the generative LLM and contrastive encoder — by varying smaller language models and fine-tuned encoders on TREC DL19/20.
- HyDE was tested with a 52-billion Cohere model (command-xlarge-20221108) and an 11-billion FLAN model (FLAN-T5-xxl), and all models improve unsupervised Contriever with larger models bringing larger improvements.
- The Cohere model is described as still experimental without much detail disclosed, so the chunk only tentatively hypothesizes that training techniques may have played a role in performance differences.
- HyDE with a fine-tuned encoder is explicitly not the intended usage, since HyDE is more powerful and irreplaceable when few relevance labels are present.
- Less powerful instruction LMs can negatively impact the fine-tuned retriever ContrieverFT (in-domain supervisedly fine-tuned for TREC DL19/20), but degradations remain small, while InstructGPT can further raise performance especially on DL19.
- The InstructGPT gain suggests certain factors are not captured by the fine-tuned encoder but only by the generative model.
- For deployment, HyDE matches a fine-tuned model at system start with no other relevance-free model able to offer that, then a supervised retriever is gradually rolled out as logs grow, leaving only less common and emerging queries to HyDE.

## 5. [[wiki/05-references-and-authorship|References and Authorship]]
**In one sentence:** This chunk contains one reference entry (Zhang et al. 2021, Mr. TyDi) and the Appendix A.1 verbatim generation instructions for eight retrieval tasks.
- The chunk cites exactly one work: Xinyu Zhang, Xueguang Ma, Peng Shi, and Jimmy Lin, 2021, "Mr. TyDi: A multi-lingual benchmark for dense retrieval," arXiv:2108.08787.
- Appendix A.1 collects the verbatim prompts used to generate hypothetical documents, one per task (A.1.1–A.1.8).
- The Web Search prompt (A.1.1) is: "Please write a passage to answer the question / Question: [QUESTION] / Passage:".
- The SciFact prompt (A.1.2) is: "Please write a scientific paper passage to support/refute the claim / Claim: [Claim] / Passage:".
- The ArguAna prompt (A.1.3) is: "Please write a counter argument for the passage / Passage: [PASSAGE] / Counter Argument:".
- The TREC-COVID prompt (A.1.4) asks for a scientific paper passage to answer the question, while the FiQA prompt (A.1.5) asks for a financial article passage to answer the question.
- The DBPedia-Entity prompt (A.1.6) asks for a passage to answer the question, and the TREC-NEWS prompt (A.1.7) asks for a news passage about the topic ("Topic: [TOPIC]").
- The Mr. TyDi prompt (A.1.8) asks for a passage in Swahili/Korean/Japanese/Bengali to answer the question in detail.

## The argument in five moves
1. Fully zero-shot dense retrieval without relevance labels is the goal because supervised gains and MS-MARCO transfer cannot always be assumed, so the paper pivots through Hypothetical Document Embeddings (HyDE).
2. HyDE decomposes retrieval so an instruction-following LM generates an unreal hypothetical document capturing relevance patterns and an unsupervised contrastive encoder grounds it via a lossy dense bottleneck into the corpus neighborhood, without explicitly modeling query-document similarity.
3. Implemented with InstructGPT (text-davinci-003) plus Contriever/mContriever and standard MIPS, HyDE is framed as unsupervised with no training and positioned against transfer-learned retrievers and generative retrieval that require relevance data and special indices.
4. Empirically HyDE substantially improves Contriever across web search (DL19/DL20), BEIR low-resource tasks, and multilingual Mr.TyDi, beating BM25 nearly everywhere and rivaling fine-tuned DPR/ANCE/ContrieverFT.
5. Ablations show all instruction LMs help unsupervised Contriever with larger models helping more, while only InstructGPT further lifts an already fine-tuned ContrieverFT, supporting deployment as a start-of-system retriever for uncommon and emerging queries.
6. The paper concludes relevance modeling can be delegated from numerical relevance-score learning to NLG generation, removing the need for relevance labels, operationalized by eight task-specific Appendix A.1 prompts.
