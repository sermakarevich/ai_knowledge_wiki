> [[index|Wiki]] | [[summary|Summary]]

# SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval — Beginner

## What is this about?

- A passage is a short piece of text.
- Some questions need facts from several passages.
- A complete answer needs all of the required passages.
- Missing one required passage makes the answer incomplete.
- A search system returns only a limited number of results.
- Many search systems turn the whole question into one list of numbers.
- The system also turns each passage into one list of numbers.
- It returns the passages whose lists are closest to the question list.
- The needed passages may be about very different topics.
- One list cannot be close to all of those passages at the same time.
- This paper measures how different the needed passages are from each other.
- That measure is called evidence spread.
- Evidence spread is the smallest angle that one direction must reach to include all required passages.
- A correct required passage is called a gold passage in the paper.
- Other passages that are not required are called distractors.
- Distractors can take places in the limited results.
- The paper also provides a fixed set of questions and passages for measuring systems.
- That fixed set is called SpreadRAG.
- Systems are measured on the same fixed set each time.

## Why does it matter?

- One overall score can hide failures on hard questions.
- Hard questions need passages that are very different from each other.
- Those questions fail more often than easy questions.
- The failure stays when the number of required passages is the same.
- The number of required passages alone does not explain the failure.
- The failure becomes worse when the searched set contains more passages.
- A small test set can therefore make a system look better than it is.
- A missing required passage often leads to a missing fact in the answer.
- The answer then leaves out content that the question required.
- Scores should be reported separately for easy and hard cases.
- A single overall score is not enough.

## How does it work (in plain steps)?

1. The authors selected sets of two to seven passages.
2. Each set came from different Wikipedia articles.
3. Selection used the meanings of the passages, not search results.
4. Sets included both close passages and far-apart passages.
5. This gave a wide range of evidence spread for each passage count.
6. The selected sets ranged from about two degrees to sixty-four degrees.
7. About twenty-five degrees of spread variation existed within each count.
8. A text-writing computer program then wrote one natural question for each set.
9. Each question required all passages in its set.
10. Checkers then removed questions with incorrect markings.
11. A marking is incorrect when a listed passage does not support the question.
12. An error also occurred when another passage validly supported the question but was not listed.
13. Bad questions were removed.
14. They were not changed and saved.
15. The final test set contains 31,089 questions.
16. The searched set contains 369,281 passages.
17. The authors tested one-list search on the whole question.
18. In that method, the question and each passage each become one list of numbers.
19. That method is called dense single-vector search in the paper.
20. The authors also tested word-matching search.
21. Word-matching search is the plain meaning of sparse search.
22. Sparse search matches individual words or word parts.
23. Sparse search does not reduce the whole question to one list.
24. The authors tested putting the first search results in a new order.
25. Putting first results in a new order is called reranking.
26. The authors also tested further training of the search model.
27. Further training is called fine-tuning.
28. The authors also tested splitting the question into smaller questions.
29. Each smaller question was searched separately.
30. Splitting the question into smaller searches is called query decomposition.
31. More smaller searches helped the hardest questions most.
32. Reranking could not recover a required passage that was never returned first.
33. Further training gave only small gains.

## Where can this be used?

- It can be used to test search systems for questions needing several passages.
- It can be used to report results separately for easy and hard questions.
- It can be used to test systems on a large set of passages.
- It can show whether splitting a question into smaller searches helps.
- It can show whether reranking is enough for a hard question.
- It can guide when to run several smaller searches.
- It can help researchers study failures caused by missing passages.
- It can support the design of search systems that must find several facts.
- It is most useful when required passages cover different topics.

## Conclusions & takeaways

- Search success is lower as evidence spread rises.
- This lower success occurs at every required passage count from two to seven.
- The decrease is larger for dense single-vector search.
- Dense search fell by 0.48 to 0.70 on the fraction found in the first twenty results.
- One dense model fell from 0.931 to 0.228.
- Sparse search fell by only 0.22 to 0.26.
- One sparse model fell from 0.755 to 0.492.
- Sparse search scored higher than dense search on the hardest cases.
- Growing the searched set from 20,000 to 369,281 passages made hard cases much worse.
- The relative loss rose from five percent to fifty-two percent.
- Splitting the question into seven smaller searches raised hard-case success to 0.628.
- One-list search reached only 0.236 on hard cases.
- Splitting lowered success on easy cases a little.
- Splitting also required seven searches of the full set.
- Reranking changed hard-case success only from 0.236 to 0.246.
- Further training raised mean success only from 0.527 to 0.560.
- Further training made twenty-two to twenty-six percent of questions worse.
- A required fact was stated in only 1.5 to 1.8 percent of answers when its passage was missing.
- The same fact was stated in 83.6 to 85.2 percent of answers when its passage was present.
- Most failures were missing facts, not unsupported facts.
- Evidence spread should be reported as its own difficulty measure.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Passage | A short piece of text from a longer document. |
| Query | The question or text given to the search system. |
| Gold passage | A correct passage that the question requires. |
| Vector | A list of numbers that represents text for a computer. |
| Evidence spread | The smallest angle needed for one direction to include all gold passages. |
| Dense single-vector search | Search that represents the whole query with one list of numbers. |
| Sparse search | Search that matches individual words or word parts. |
| Distractor | A passage that is not required but can appear in the results. |
| Recall@K | The fraction of gold passages found in the first K results. |
| Reranking | Putting the first search results in a new order. |
| Fine-tuning | Further training a model on a specific task. |
| Query decomposition | Splitting one question into smaller questions and searching for each one. |
