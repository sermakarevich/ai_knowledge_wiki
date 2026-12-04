---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Context Rot: How Increasing Input Tokens Impacts LLM Performance | Chroma

### Q1. Why does Chroma say the Needle in a Haystack (NIAH) benchmark hides long-context problems, and what design choice do they make instead?
> [!tip]- Answer
> NIAH only tests easy lexical retrieval: find a known sentence in unrelated text. Near-perfect scores make people assume performance is uniform across lengths. Chroma holds task difficulty constant and changes only input length, so any drop is caused by length. See [[wiki/01-context-rot-overview|Overview]].

### Q2. What are the four controlled NIAH experiments, and which two extra tasks does the study add?
> [!tip]- Answer
> The four NIAH experiments vary needle-question similarity, distractors, needle-haystack similarity, and haystack structure (original vs shuffled). The extra tasks are conversational QA with LongMemEval and a synthetic repeated-words replication task. All use 18 LLMs. See [[wiki/01-context-rot-overview|Overview]].

### Q3. What happens to performance as the needle becomes less similar to the question, and how do the authors show this is not just a harder question?
> [!tip]- Answer
> Lower needle-question similarity makes performance fall faster as input grows. The needle-question pair is held fixed and only the amount of irrelevant content changes, so input length is the main factor. Needle position (11 tested) made no notable difference. See [[wiki/02-needle-question-similarity-and-distractors|Similarity and distractors]].

### Q4. How do distractors affect results, and how do Claude and GPT models differ when distractors are present?
> [!tip]- Answer
> Even one distractor lowers performance versus needle-only, and four compound the loss, unevenly (distractor 3 hurts most). Claude models hallucinate least and tend to abstain, saying no answer can be found. GPT models hallucinate most, giving confident but wrong answers. See [[wiki/02-needle-question-similarity-and-distractors|Similarity and distractors]].

### Q5. In the needle-haystack similarity experiment, what was found, and why can't the authors draw a general conclusion?
> [!tip]- Answer
> In the Paul Graham haystack, arXiv needles (which blend in less) did significantly better than PG needles. In the arXiv haystack the difference was minimal. With only two topics, the result shows non-uniform behaviour but not a general rule. See [[wiki/02-needle-question-similarity-and-distractors|Similarity and distractors]].

### Q6. What surprising result did the haystack structure experiment give, and what do the authors guess about the cause?
> [!tip]- Answer
> Models did better on shuffled haystacks than on logically flowing ones, across all 18 models. Coherence consistently hurt performance, the opposite of the intuition that a needle stands out more in coherent text. The authors suggest structure may change how attention is applied, but they do not test it. See [[wiki/03-haystack-structure-and-longmemeval|Structure and LongMemEval]].

### Q7. What does the LongMemEval experiment compare, and why do Claude models show the largest gap?
> [!tip]- Answer
> It compares focused prompts (~300 tokens, only relevant parts) with full prompts (~113k tokens, mostly irrelevant). The full prompt forces retrieval plus reasoning, and every model scores lower on it. Claude shows the biggest gap mainly because it abstains under ambiguity, with Opus 4 and Sonnet 4 the most conservative. See [[wiki/03-haystack-structure-and-longmemeval|Structure and LongMemEval]].

### Q8. How does the repeated-words task work, and why is it a useful test?
> [!tip]- Answer
> The model must copy a sequence of one repeated word that hides a single unique word, from 25 to 10,000 words, with 1090 variations per word pair. It is trivial for a program, so any failure shows a length problem, and here output length grows with input. Scoring uses normalized Levenshtein distance. See [[wiki/03-haystack-structure-and-longmemeval|Structure and LongMemEval]].

### Q9. Name two different ways model families fail on the repeated-words task as length grows.
> [!tip]- Answer
> Opus 4 and GPT-4.1 refuse or comment instead of attempting (Opus 4 often from 2500 words, GPT-4.1 refusing 2.55%). Gemini models produce random words not in the input, typically from 500–750 words. Others over- or under-generate. Accuracy is best when the unique word is near the start. See [[wiki/04-repeated-words-and-model-behaviors|Repeated words behaviors]].

### Q10. How did the authors keep their LLM judge reliable, and which models and embeddings were used?
> [!tip]- Answer
> They tuned the judge prompt by inspecting misalignments with human labels, repeating until the alignment score was above 0.99. They tested 18 models from Anthropic (5), OpenAI (7), Google (3) and Qwen (3), plus five embedding models. Not every model appears in every experiment. See [[wiki/05-appendix-models-and-figures|Appendix]].

### Q11. Evaluation: you are building an assistant that loads a whole chat history into every prompt. Based on this study, what would you change and why?
> [!tip]- Answer
> Don't rely on a huge context window; send only the relevant parts, since focused ~300-token prompts beat full ~113k-token ones for every model. Add retrieval or summarisation, and watch for abstentions or confident wrong answers depending on the model family. The authors' conclusion is that how information is presented matters more than whether it is present. See [[wiki/04-repeated-words-and-model-behaviors|Conclusion and context engineering]].

