---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Context Length Alone Hurts LLM Performance Despite Perfect Retrieval

### Q1. What common belief about long-context failures does the paper challenge, and what range of degradation does it report?

> [!tip]- Answer
> The common belief is that long-context failures come from retrieval failures, so better retrieval should fix them. The paper shows that even with perfect retrieval, performance drops by 13.9%–85% as input grows, well within the models' claimed context lengths. See [[wiki/01-context-length-alone-hurts-performance|Context Length Alone Hurts Performance]].

### Q2. What did Figure 1's 25000 white spaces example show?

> [!tip]- Answer
> The model still extracted all conditions and the question correctly despite the blank padding. It nevertheless reached the wrong answer, so the problem is using the evidence, not finding it. See [[wiki/01-context-length-alone-hurts-performance|Context Length Alone Hurts Performance]].

### Q3. How does the paper measure retrieval, and why is that measure strict?

> [!tip]- Answer
> The model must recite the evidence and question verbatim, and any difference scores zero (exact match). Retrieval is evaluated separately from problem solving, with no recitation before solving. This lets the authors say retrieval is essentially perfect when they measure the length effect. See [[wiki/02-experimental-design|Experimental Design]].

### Q4. What is the benchmark's input form, and what are the three distraction types?

> [!tip]- Answer
> The input is `[Evidence] [Distraction Tokens] [Question]`, with the evidence at the beginning (the easiest position) and the question at the end. The distraction types, from strongest to weakest, are essay tokens, whitespace, and masking all distraction tokens. The four tasks are VarSum, GSM8K, MMLU and HumanEval. See [[wiki/02-experimental-design|Experimental Design]].

### Q5. In the Llama-3.1-8B MMLU headline example, what happens to retrieval versus accuracy at 30k tokens?

> [!tip]- Answer
> The model recites the evidence exactly on 970 of 1000 problems, matching its short-context retrieval. Accuracy still falls 24.2% versus the short-context case. See [[wiki/02-experimental-design|Experimental Design]].

### Q6. On the problem-solving tasks, how does the accuracy drop compare with the retrieval drop, and how do closed-source models fare?

> [!tip]- Answer
> Accuracy drops much more than retrieval on almost all tasks and lengths, and much of the drop happens within 7k tokens. For Llama on VarSum, accuracy falls 59% while retrieval falls only 8%. Closed-source models (GPT-4o, Claude, Gemini-2.0) are more robust, but still degrade, with outliers such as Claude on MMLU. See [[wiki/03-results-on-problem-solving-tasks|Results on Problem-Solving Tasks]].

### Q7. What do the distance-control and masking experiments rule out?

> [!tip]- Answer
> Putting the evidence right before the question still leaves drops of up to 17% (Mistral) and 20% (Llama) at 30K tokens. Masking all distraction tokens from attention still leaves a drop of at least 7.9%, and Llama3 on HumanEval drops 50%. So the cause is neither evidence–question distance nor distraction content; input length alone hurts. See [[wiki/04-gsm8k-analysis-and-appendix|Distance Control, Masking, and the Fix]].

### Q8. How does "Retrieve then Solve" work, and how much does it help?

> [!tip]- Answer
> The model first recites all relevant evidence, then solves from that evidence alone in a new, shorter prompt (like a fresh chat). Mistral-v0.3-7B on synthetic GSM8K improves from 35.5 to 66.7 (up to +31.2%), and GPT-4o on RULER gains up to 4%. See [[wiki/04-gsm8k-analysis-and-appendix|Distance Control, Masking, and the Fix]].

### Q9. What is the structure of the prompt templates, and how does the RULER "Retrieval before Reasoning" prompt work?

> [!tip]- Answer
> Prompts use markdown sections `# Problem Description`, `# Others` (distraction), `# Question` and `# Answer`. For RULER QA1/QA2, step one has the model copy the most relevant documents word by word under `# Document <number>` headers; step two runs the original RULER prompt on only those documents. In the worked example, only Document 2 and Document 20 are kept. See [[wiki/05-appendix-problem-description|Appendix: Problem Description]].

### Q10. What do Tables 6–9 show, including the odd case of Mistral on HumanEval?

> [!tip]- Answer
> Accuracy falls with essay, whitespace and masked filler alike, and masking gives the largest drops (Llama3 VarSum −70.0 at 26,250 tokens). In Table 6, Mistral's HumanEval retrieval rises (+14.8, +16.7, +9.5) while accuracy drops (−17.7 to −34.8). So retrieval can improve while problem solving still gets worse. See [[wiki/06-appendix-document-examples|Appendix: Document Examples and Tables]].

### Q11. Evaluation: You are building a long-context agent on a model whose needle-in-a-haystack retrieval is near perfect. Based on this paper, what would you do, and what caveat applies?

> [!tip]- Answer
> Don't assume good retrieval means good reasoning: keep prompts short, and have the model recite the relevant evidence and then solve in a fresh short prompt, since this recovered much of the loss. The caveat is that the fix needs near-perfect retrieval, which is hard in real tasks, and the study covered only five models and four tasks, so test on your own workload. See [[wiki/04-gsm8k-analysis-and-appendix|Distance Control, Masking, and the Fix]].
