> [[index|Wiki]] | [[summary|Summary]]

# Dense Passage Retrieval for Open-Domain Question Answering — Beginner

## What is this about?

Open-domain question answering means answering a fact question.
The system can use a very large set of texts.
Here the large set is English Wikipedia.
A passage is a short piece of text.
Wikipedia is cut into short passages.
Each passage has about 100 words.
A question is a request for a fact.
An answer is a short span of words in one passage.
A retriever is a part that finds passages.
A reader is a part that reads passages and picks the answer.
This work is about a new retriever.
The new retriever is called Dense Passage Retrieval.
Short name for it is DPR.
DPR finds passages by meaning.
Older methods find passages by shared words.
Shared words means the same words appear in both texts.
DPR does better when wording is different.
One example is bad guy in the question.
Villain in the passage means the same thing.
A word match method can miss this.
DPR can still find it.

## Why does it matter?

Many questions cannot be answered from one given text.
The system must first search millions of passages.
This first search step decides success.
If the right passage is missing, the answer will be wrong.
Older word match search misses many right passages.
The miss is large when words differ.
Better search gives more correct answers.
DPR raised correct search results by 9 to 19 points.
The test used top 20 passages.
Top 20 means the first 20 results.
The gain held on several public tests.
Better search also raised final correct answers.
Final score reached a new best on several tests.
The result used only known question and passage pairs.
No extra pre-training step was needed.
Pre-training means early learning on a helper task.

## How does it work (in plain steps)?

Step 1: Cut Wikipedia into passages.
Step 2: Add the article title to each passage.
Step 3: Turn every passage into a list of numbers.
A list of numbers is called a vector.
A vector can place texts with close meaning near each other.
An encoder is a tool that turns text into a vector.
DPR uses two encoders.
One encoder handles questions.
One encoder handles passages.
Each encoder is based on a language tool called BERT.
BERT is a program that was trained on large text before.
Step 4: Turn the user question into a vector.
Step 5: Compare the question vector with all passage vectors.
Comparison uses a dot product.
A dot product is a score for how close two vectors are.
Higher score means closer meaning.
Step 6: Keep the passages with the highest scores.
Often the system keeps the top 20 to 100.
Step 7: Give these passages to the reader.
Step 8: The reader picks the best answer span.
Training means adjusting the encoders to improve scores.
A positive passage is a passage with the answer.
A negative passage is a passage without the answer.
Training shows one positive and many negatives.
The goal is a high score for the positive.
The goal is a low score for each negative.
Negatives come from two sources.
Some negatives are correct passages for other questions.
Some negatives are hard word match results.
Hard means many shared words but no answer.
This mix teaches meaning and care with words.
All passage vectors are stored before use.
A search tool called FAISS finds top scores fast.
FAISS is a program for fast search in vectors.

## Where can this be used?

Search over help pages can use this.
Search over news texts can use this.
Search over science texts can use this.
Any task with fact questions can use this.
Any task with a large text set can use this.
It helps when users phrase questions in own words.
It helps when passages use different words.
It can be paired with different readers.
It can be paired with word match search.
Combined search can help in some cases.

## Conclusions & takeaways

Meaning based search can beat word match search.
Careful training matters more than a complex design.
A simple two encoder design is enough.
Only a small set of examples can already beat word match.
One thousand examples already beat the older method.
More examples give steady gains.
Good search leads to more correct final answers.
Training the finder and the reader apart works well.
Joint training did not do better here.
Some cases still favor word match.
Rare names are one such case.
A mix of both methods can cover more cases.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Passage | A short piece of text with about 100 words |
| Retriever | The part that finds passages that may hold the answer |
| Reader | The part that reads found passages and picks the answer |
| Vector | A list of numbers that stands for a text |
| Encoder | A tool that turns text into a vector |
| Dense | Stored as a short list of numbers for meaning |
| Sparse | Stored as a long list with mostly zeros for words |
| BM25 | An older method that ranks by shared words |
| FAISS | A program for fast search over many vectors |
| Training | Adjusting the tool using known examples |
| Positive passage | A passage that holds the answer |
| Negative passage | A passage that does not hold the answer |
