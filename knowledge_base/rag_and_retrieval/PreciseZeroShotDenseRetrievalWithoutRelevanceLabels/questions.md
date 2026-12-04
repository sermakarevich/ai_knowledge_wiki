---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Precise Zero-Shot Dense Retrieval without Relevance Labels

### Q1. What is the HyDE two-step retrieval mechanism?
> [!tip]- Answer
> HyDE first zero-shot instructs an instruction-following LM such as InstructGPT to generate a hypothetical document that captures the query's relevance patterns. It then encodes that document with an unsupervised contrastive encoder such as Contriever and retrieves real documents by vector similarity in the corpus embedding space. See [[wiki/01-overview-and-hyde-introduction|Overview and HyDE Introduction]].

### Q2. Why does HyDE tolerate hallucinations in the generated hypothetical document?
> [!tip]- Answer
> The hypothetical document is unreal and may contain false details, but it only needs to exhibit relevance patterns such as answer-like structure and vocabulary. The encoder acts as a lossy dense bottleneck that filters out incorrect details while grounding the vector to the neighborhood of real corpus documents. See [[wiki/01-overview-and-hyde-introduction|Overview and HyDE Introduction]].

### Q3. Why does the paper reject the MS-MARCO transfer-learning setup for zero-shot retrieval?
> [!tip]- Answer
> The transfer setup trains retrievers on the massive judged MS-MARCO collection and evaluates on new tasks, but following Izacard et al. (2021) the paper argues such a large judged collection can rarely be assumed. MS-MARCO also restricts commercial use, so the paper targets fully zero-shot systems requiring no relevance supervision that work out-of-box across tasks. See [[wiki/02-instruction-following-and-zero-shot-background|Instruction-Following and Zero-Shot Background]].

### Q4. How does HyDE differ from generative retrieval methods?
> [!tip]- Answer
> Generative retrieval uses constrained decoding to generate document identifiers that map directly to real documents, requiring relevance-data training and special search indices. HyDE instead uses a standard MIPS index with no training data, and its generative model produces only an intermediate hypothetical document fed into a dense encoder. See [[wiki/02-instruction-following-and-zero-shot-background|Instruction-Following and Zero-Shot Background]].

### Q5. How is retrieval computed in HyDE once the hypothetical vector exists?
> [!tip]- Answer
> HyDE computes the inner product between the hypothetical-query vector and the set of all corpus document vectors produced by the shared encoder function f. The most similar documents are returned, with f serving as a lossy compressor that grounds the hypothetical vector to actual corpus documents. See [[wiki/03-hyde-methodology-and-query-encoding|HyDE Methodology and Query Encoding]].

### Q6. What do the DL19/20 and BEIR results show about HyDE versus Contriever and BM25?
> [!tip]- Answer
> On TREC DL19 HyDE reaches nDCG@10 61.3 versus 44.5 for Contriever and 50.6 for BM25, with similar margins on DL20, remaining competitive with fine-tuned DPR, ANCE, and ContrieverFT. On BEIR low-resource tasks HyDE improves Contriever across the board and loses to BM25 on only TREC-Covid by a tiny 0.2 margin, where plain Contriever underperforms by more than 50%. See [[wiki/03-hyde-methodology-and-query-encoding|HyDE Methodology and Query Encoding]].

### Q7. How does the choice of generative LM affect HyDE on DL19/20?
> [!tip]- Answer
> All tested instruction LMs — InstructGPT (175B), the 52B Cohere model, and 11B FLAN-T5-xxl — improve unsupervised Contriever, with larger models bringing larger improvements. The Cohere model was still experimental with undisclosed details, so the paper only tentatively hypothesizes training techniques contributed to performance differences. See [[wiki/04-experiments-and-analysis-on-dl19-20|Experiments and Analysis on DL19/20]].

### Q8. What happens when HyDE is combined with an already fine-tuned encoder?
> [!tip]- Answer
> HyDE with a fine-tuned encoder is not the intended usage since HyDE is irreplaceable when few relevance labels exist, but the ablation shows weaker instruction LMs slightly degrade in-domain ContrieverFT while InstructGPT further raises it, especially on DL19. The InstructGPT gain suggests certain relevance factors are captured only by the generative model and not by the fine-tuned encoder. See [[wiki/04-experiments-and-analysis-on-dl19-20|Experiments and Analysis on DL19/20]].

### Q9. What are the Appendix A.1 generation instructions for Web Search, SciFact, and ArguAna?
> [!tip]- Answer
> Web Search uses "Please write a passage to answer the question / Question: [QUESTION] / Passage:", while SciFact uses "Please write a scientific paper passage to support/refute the claim / Claim: [Claim] / Passage:". ArguAna instead asks for a counter argument via "Please write a counter argument for the passage / Passage: [PASSAGE] / Counter Argument:", and Mr. TyDi localizes the passage request into Swahili, Korean, Japanese, or Bengali. See [[wiki/05-references-and-authorship|References and Authorship]].

### Q10. Should a new search system deploy HyDE permanently or as a staged fallback, and why?
> [!tip]- Answer
> Deploy HyDE at system start since it matches fine-tuned-model performance with no relevance labels, which no other relevance-free model offers, then gradually roll out a supervised dense retriever as search logs grow. Keep HyDE as the backend for less common and emerging queries once the supervised retriever handles the head distribution. See [[wiki/04-experiments-and-analysis-on-dl19-20|Experiments and Analysis on DL19/20]].
