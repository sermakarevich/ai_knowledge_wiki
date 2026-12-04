> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Single Assessment Pass Captures the Gain Across Five Open-Weight LLMs
**In one sentence:** Pooled over five open-weight LLMs, one relevance judgment per document reliably improves on unfiltered retrieval on every benchmark, while repeating judgments, adding assessor roles, or voting over answers costs two to three times as many assessment calls with no reliable further gain.
## Key points
- Pooled over the models, one relevance judgment for each document reliably improves on unfiltered retrieval on every benchmark.
- Repeating judgments or adding assessor roles takes two to three times as many assessment calls and brings no reliable further gain.
- Voting over answers without reassessing the documents does not help.
- On open-domain questions, three quality judgments are slightly more accurate than one relevance judgment, but averaging three sampled judgments never reliably improves on a single judgment of the same instruction, so the lead does not come from repetition.
- The benefit of assessment comes chiefly from which documents enter the context: it tends to be largest when few documents fit, and it remains when selected documents are sent in initial order rather than score order.
- A matched comparison in a new retrieval setting still needs answer labels, so the authors add an unlabeled score-entropy pilot that uses relevance scores of a small sample of candidate pools to recommend which recipe to validate first.
- On three primary benchmarks the relevance scores spread over enough levels for the pilot to keep the single relevance judgment; on two held-out benchmarks it recommends three quality judgments, which is the most accurate or nearly tied, though even there repeating the quality judgment adds no reliable gain over a single one.
---
## Main finding
**Covers:** paper introduction tail + contributions list

> "a single assessment pass captures the benefit of assessment."
> "Pooled over the models, one relevance judgment for each document reliably improves on unfiltered retrieval on every benchmark."
> "In contrast, repeating judgments or adding assessor roles takes two to three times as many assessment calls and brings no reliable further gain, and voting over answers without reassessing the documents does not help."
> "On open-domain questions, three quality judgments are slightly more accurate than one relevance judgment, but this lead does not come from the repetition, because averaging three sampled judgments never reliably improves on a single judgment of the same instruction."
> "Furthermore, we show that the benefit of assessment comes chiefly from which documents enter the context. This benefit tends to be largest when few documents fit in the context, and it remains when the selected documents are sent in their initial order rather than in score order."
> "These findings make a single assessment pass a strong default, but a matched comparison in a new retrieval setting still needs answer labels."

Score-entropy pilot:

> "we also examine an unlabeled score-entropy pilot that uses the relevance scores of a small sample of candidate pools to recommend which recipe to validate first. When most candidates share a few score levels, the relevance scores separate them only coarsely, and the pilot recommends a recipe" [sentence continued in next chunk] "that scores them with another instruction. A labeled comparison then makes the final choice."
> "On the three primary benchmarks, the relevance scores spread over enough levels for the pilot to keep the single relevance judgment. On two held-out benchmarks, the pilot instead recommends three quality judgments, and we find that this recipe is the most accurate or nearly tied with the most accurate one. Even on these benchmarks, repeating the quality judgment adds no reliable gain over a single one."

## Contributions
**Covers:** contributions list in chunk

> "Our contributions are as follows."
- "We design a matched protocol that isolates document assessment from the retriever, the answer generator, and the context budget."
- "We show that a single assessment pass, such as one relevance judgment for each document, captures the benefit of assessment across benchmarks and model families, while repeating judgments, adding assessor roles, or voting over answers adds calls without a reliable further gain."
- "We trace this benefit to document selection under a limited context, using budget sweeps and a control that keeps the selected documents in their initial order."
- "We propose a score-entropy pilot that recommends which assessment recipe to validate first for a new retrieval setting without answer labels."

## Related work
**Covers:** §2 Related Work

Assessing retrieved evidence — existing methods assess evidence by changing the generator or pipeline around it:

- Self-RAG learns reflection signals for retrieval and generation (Asai et al., 2024), while RankRAG unifies context ranking and answer generation through instruction tuning (Yu et al., 2024).
- Corrective RAG uses an evaluator to identify retrieval problems (Yan et al., 2024), and MAIN-RAG filters documents using model token probabilities (Chang et al., 2025).
- Robust Fine-Tuning trains a generator to detect retrieval defects and extract useful evidence (Tu et al., 2025), and OpenDecoder incorporates document-quality indicators into learned attention computations (Mo et al., 2026).
- Unlike these methods, this paper holds the retriever and answer generator fixed and compares only how an existing candidate pool is assessed.

Ranking and additional inference:

- Cross-encoders (Nogueira and Cho, 2019) and listwise LLM rankers (Sun et al., 2023) score or order passages before generation.
- Multi-agent methods assign specialized roles or compare interpretations of conflicting evidence (Wang et al., 2025a; Hu et al., 2025; Nguyen et al., 2025), and self-consistency aggregates sampled answers (Wang et al., 2023).
- Closest to this setting, Lee et al. (2026c) find that for weaker answer generators, answering from each document in isolation can match full multi-agent assessment, and they use a label-free perturbation probe to route each model to a treatment.
- This study instead keeps one joint answer context for every recipe and varies only which documents enter it and in what order; while their probe characterizes a model, the pilot here characterizes a candidate-pool construction from the scores of one fixed assessor.

Computation routing — prior routing methods use retrieved-context statistics or short model drafts to decide how much computation a query receives (Wang et al., 2025c,b; Lee et al., 2026b). In contrast, the pilot here recommends one assessment recipe for a whole retrieval setting, computing entropy from integer relevance scores and needing neither token probabilities nor a preliminary answer.

## Document-assessment protocol: shared selection interface
**Covers:** §3–§3.1

> "We compare all recipes through one selection interface, so that assessed recipes differ only in the scores they assign to the same candidates."

- For a question q, let Dq = (d1, …, dN) be its candidate pool in initial order and k the number of documents that fit in the answer context.
- No filtering, denoted NF, sends the first min(k, N) candidates.
- An assessed recipe assigns a score Si to each candidate and selects the min(k, N) highest-scoring ones, breaking ties by initial order.
- Selected documents are presented in descending score order, and assessor scores or explanations never enter the answer prompt.
- Each comparison fixes the questions, candidate texts and initial order, answer generator and prompt, passage truncation, and k; assessment can change the answer only through which documents are selected and their order.
- When all candidates fit, only the order can change; to separate the two, a selection-only control sends the documents chosen by an assessed recipe in their initial order (full procedure in Appendix B).

## Assessment recipes (start)
**Covers:** §3.2, partial — one relevance judgment and repeated judgments

One relevance judgment (RelScore):

- Asks an LLM assessor to rate how relevant each document is to the question on an integer scale from 0 to 5, from irrelevant text to a passage that directly answers the question.
- The returned relevance score ri is the selection score, Si = ri, decoded greedily.
- The assessor also returns a short quote or paraphrase as evidence, which only the role recipe below uses.

Repeated judgments (RepeatScore, partial definition):

- Samples a generic document-quality instruction three times at temperature 0.7 and selects by mean score: Si = (1/3) Σⱼ₌₁³ sᵢ⁽ʲ⁾.
- RepeatScore differs from RelScore in its instruction, its sampled decoding, and its averaging of three judgments; three controls change one factor at a time, starting with RepeatRel (continued in next chunk).
