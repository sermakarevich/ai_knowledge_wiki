> [[index|Wiki]] | [[summary|Summary]]
# A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation — Beginner
## What is this about?
This paper is about computer programs that answer questions.
The program first finds documents that may hold the answer.
Then it reads some of those documents and writes a short answer.
Only a small number of documents fit in the reading space.
So the program must choose which documents to read.
This paper asks a simple question.
How much checking of documents is needed before answering?
The paper tests one simple check.
The program gives each document one score for how useful it is.
Then it keeps the documents with the highest scores.
The paper compares this simple check with heavier checks.
Heavier checks score each document several times.
Or they judge documents in extra ways.
Or they write several answers and vote on them.
The result is clear.
One score per document gives almost all of the improvement.
The heavier checks need two to three times more work.
They do not give answers that are reliably better.
## Why does it matter?
Search results can include wrong or old information.
They can include documents about a different person with the same name.
They can include documents that share words with the question but do not answer it.
Each poor document takes up one place in the reading space.
That place is then lost for a useful document.
So the answer can become wrong.
Checking documents can help.
But each check costs time and computer work.
Many recent systems added more and more checks.
It was hard to know if the extra checks were worth it.
Different systems used different search tools and different answer writers.
This paper keeps everything the same for every method.
Same questions.
Same list of documents in the same order.
Same answer writer and instruction.
Same number of documents read.
Only the checking method changes.
That way the difference in answers comes only from the checking.
The finding helps builders save work.
Start with one check per document.
Add more work only if a fair test shows it helps.
## How does it work (in plain steps)?
1. Start with a question and a fixed list of documents for that question.
2. Decide how many documents fit in the reading space, for example three or five.
3. Baseline method: take the first documents from the list, with no checking.
4. Simple check method: ask the program to rate each document from 0 to 5.
5. A score of 5 means the document directly helps answer the question.
6. A score of 0 means the document is not useful for the question.
7. The program also writes a short quote or short restatement as proof.
8. Rank all documents by score, highest first, with ties kept in list order.
9. Keep only the top documents up to the number that fits.
10. Give those chosen documents to the answer writer.
11. The answer writer writes a short answer using only those documents.
12. Heavier methods tested for comparison: score each document three times and use the average.
13. Or add extra judges for agreement with other documents and for conflicts.
14. Or skip document checks and write three answers from the baseline documents, then take the most common answer.
15. Work is counted in program calls, meaning how many times the program is asked to score or answer.
16. One check needs one call per document plus one answer call.
17. Three checks need three calls per document plus one answer call.
18. The paper tests this on three main question sets: web pages with conflicting claims, names shared by different people, and ordinary web search.
19. It also tests on two held-out sets: multi-step questions and questions with more than one meaning.
20. The simple check improves over no checking on every set.
21. The heavier checks do not improve reliably over the simple check.
22. Most of the benefit comes from which documents are chosen, not their order.
23. For a new document set with no known answers, the paper suggests a small pilot.
24. The pilot looks at how spread out the 0 to 5 scores are over 50 questions.
25. If scores bunch on few levels and it is known that names or claims are mixed, try the other wording first.
26. Otherwise start with the simple relevance check.
27. Then run a test with known answers including no checking, and keep the simplest method within one point of the best.
## Where could this be used?
This can be used in question answering over web search results.
It can be used when search returns conflicting statements with dates.
It can be used when many people or places share the same name.
It can be used in help centers that answer from stored help pages.
It can be used in tools that answer from encyclopedia pages.
It can be used where only three to five documents fit in the reading space.
It can be used to lower cost by avoiding repeated checks.
It can be used to choose a checking method for a new document collection.
A small early check with no known answers can point to which wording to test first.
A later test with known answers can confirm the final choice.
This does not by itself make answers always correct.
It only lowers contact with irrelevant or misleading documents.
## Key terms
| Term | Plain definition |
|---|---|
| Question | What the user asks the program to answer. |
| Document | One piece of text the program can read, such as a web page part. |
| Candidate pool | The full list of documents found for one question before choosing. |
| Reading space | The small number of documents the program actually reads to answer. |
| Budget | The set number of documents allowed in the reading space, such as three or five. |
| Score | A number from 0 to 5 that states how useful a document is for the question. |
| Relevance check | Giving one 0 to 5 score to each document for how directly it helps answer. |
| Baseline | Taking the first documents with no checking, used for comparison. |
| Assessment | The act of scoring or judging documents before answering. |
| Held-out set | Extra questions kept apart to test if the finding still holds. |
