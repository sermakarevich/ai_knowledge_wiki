---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Lost in the Middle: How Language Models Use Long Contexts

### Q1. What question does the paper set out to answer, and who wrote it?
> [!tip]- Answer
> Models can now accept long inputs, but little is known about how well they actually use them. The paper is by Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni and Percy Liang (Stanford, UC Berkeley, Samaya AI). See [[wiki/01-overview-and-main-finding|Overview]].

### Q2. How is the multi-document QA task built, and how do the authors change position and length?
> [!tip]- Answer
> Each input has one answer-bearing document plus k − 1 distractors, drawn from 2655 NaturalQuestions-Open queries (passages up to 100 tokens, scored by accuracy). Position is changed by reordering the documents. Length is changed by adding or removing distractors. See [[wiki/02-introduction-and-multi-document-qa|Multi-Document QA Setup]].

### Q3. What is the main finding, and what does the GPT-3.5-Turbo closed-book comparison show?
> [!tip]- Answer
> Accuracy follows a U-shaped curve: best when the relevant passage is first (primacy) or last (recency), and worst in the middle. With the answer in the middle, GPT-3.5-Turbo scores below its closed-book accuracy of 56.1%, so having the documents is worse than having none. See [[wiki/02-introduction-and-multi-document-qa|Multi-Document QA Setup]].

### Q4. Why do Figures 3 and 4 not change the correct answer, and which models were tested?
> [!tip]- Answer
> Figure 3 only reorders documents and Figure 4 only adds documents that lack the answer, so the desired output stays the same. Open models were MPT-30B-Instruct (8K, ALiBi) and LongChat-13B (16K, condensed rotary embeddings). Closed models included GPT-3.5-Turbo, gpt-3.5-turbo-16k, claude-1.3 and claude-1.3-100k. See [[wiki/03-prompt-examples-and-key-value-retrieval|Prompt Examples]].

### Q5. Do extended-context models use long input better than their standard versions?
> [!tip]- Answer
> No. When the input fits both versions (for example 10 and 20 documents for GPT-3.5-Turbo and its 16K version), their position curves are nearly superimposed. A longer window does not mean the input is used better. See [[wiki/04-model-results-and-context-length|Model Results]].

### Q6. Why does the paper use random UUIDs in the key-value retrieval task, and what did it reveal?
> [!tip]- Answer
> UUIDs strip out natural-language meaning that could confound results, leaving a pure exact-match lookup. Claude-1.3 and Claude-1.3 (100K) were near perfect at 75, 140 and 300 pairs, but the other models struggled at 140 and 300 pairs, doing worst when the key was in the middle. See [[wiki/04-model-results-and-context-length|Model Results]].

### Q7. How do encoder-decoder models compare with decoder-only models, and what is the proposed reason?
> [!tip]- Answer
> Flan-UL2 is robust within its 2048-token training window (only a 1.9% gap between best and worst position). Beyond that length it degrades in the middle, and Flan-T5-XXL shows the same trend. The authors suggest a bidirectional encoder can read each document in light of the later ones. See [[wiki/05-why-it-happens-architecture-and-instruction-tuning|Why It Happens]].

### Q8. What is query-aware contextualization, and how well does it work on each task?
> [!tip]- Answer
> The query is placed both before and after the documents, so a decoder-only model reads the data already knowing the question. On key-value retrieval all models become near perfect (worst case before was 45.6%). On multi-document QA it barely changes the curve. See [[wiki/06-query-aware-contextualization|Query-Aware Contextualization]].

### Q9. Does instruction fine-tuning cause the U-shape? What evidence answers this?
> [!tip]- Answer
> No. The base MPT-30B and MPT-30B-Instruct both do best at the start and end of the context. Instruction tuning raises accuracy overall and shrinks the best-vs-worst gap from nearly 10% to around 4%. See [[wiki/07-instruction-tuning-and-open-domain-qa-case-study|Instruction Tuning and Case Study]].

### Q10. What did the open-domain QA case study find about adding more retrieved documents?
> [!tip]- Answer
> Reader accuracy saturates long before retriever recall. Going beyond about 20 documents gains only ~1.5% for GPT-3.5-Turbo and ~1% for Claude-1.3 while raising input length, latency and cost. See [[wiki/07-instruction-tuning-and-open-domain-qa-case-study|Instruction Tuning and Case Study]].

### Q11. What does Figure 12 show, and why was an unambiguous subset used?
> [!tip]- Answer
> Figure 12 plots accuracy against answer position (1st, 5th, 10th, 15th, 20th) for six models on 20 documents. It is used because the 2018 Wikipedia dump can disagree in time with NaturalQuestions annotations. The wiki page for this chunk gives no numbers, mostly bibliography. See [[wiki/08-conclusion-and-references-a|References and Figure 12]].

### Q12. Which robustness checks in the appendix left the U-shape intact, and what did Llama-2 add?
> [!tip]- Answer
> The U-shape survived unambiguous questions, random distractors, shuffled document order, and GPT-4 (8K). In Llama-2, only the 13B and 70B models show both primacy and recency bias, while the 7B models are only recency-biased. So the bias needs sufficiently large models. See [[wiki/09-references-b-and-appendix|Appendix: Robustness Checks]].

### Q13. What do the token statistics and full tables say about prompt size and position effects?
> [!tip]- Answer
> For GPT-3.5-Turbo, prompts average about 1476, 2946 and 4419 tokens for 10, 20 and 30 documents. Key-value prompts are much longer (up to about 21K tokens). With 20 documents GPT-3.5-Turbo falls from 75.8% (first) to 53.8% (index 9), recovering to 63.2% (last). See [[wiki/10-appendix-token-statistics|Token Statistics and Results]].

### Q14. Evaluation: you build a RAG system with 50 retrieved passages in the prompt. Based on this paper, what would you change?
> [!tip]- Answer
> Retrieve fewer passages (truncate the ranked list, around 20 or fewer), since extra ones add cost and latency for ~1% gain. Rerank so the most relevant passages sit at the start or end, and put the query before and after the data when the task is lookup-like. Do not assume a larger context window fixes the problem. See [[wiki/07-instruction-tuning-and-open-domain-qa-case-study|Instruction Tuning and Case Study]].
