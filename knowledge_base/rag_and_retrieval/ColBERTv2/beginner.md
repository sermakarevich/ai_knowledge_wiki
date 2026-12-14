> [[index|Wiki]] | [[summary|Summary]]

# ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction — Beginner

## What is this about?

Search means finding a short list of passages that answer a question.
A passage is a small piece of text.
A corpus is a large set of passages.
This work is about a search system called ColBERTv2.
It reads a question.
It reads each passage.
It gives a score to each pair of question and passage.
A high score means a good match.
The system returns the passages with the highest scores.
It stores one list of numbers for each word in a passage.
A list of numbers is called a vector.
A vector stands for the meaning of a word in context.
Context is the words around it.
The system compares word vectors from the question with word vectors from a passage.
It picks the best match for each question word.
Then it adds those best matches into one score.
This way of scoring is called late interaction.
The work also makes storage smaller.
It keeps search quality high while using less space.

## Why does it matter?

Many search systems store one vector for a whole passage.
One vector must hold all the meaning of the passage.
That is hard for long or complex passages.
Word level matching can be more exact.
It checks each question word on its own.
But it needs more storage.
Each passage needs many vectors.
For millions of passages this is a large amount of data.
This work cuts that storage by 6 to 10 times.
It keeps the quality of the results.
It also improves training.
Training is the step that changes the system to make fewer errors.
Better training helps the system find the right passage more often.
It also helps on new topics.
New topics are subjects the system did not see during training.
Good results on new topics matter for real use.
Real collections often have little training data.

## How does it work (in plain steps)?

Step 1: Split text into tokens.
A token is a word or a part of a word.
Step 2: Change each token into a vector.
This step uses a program called BERT.
BERT is a program that reads text and gives a vector to each token.
Step 3: Store the vectors for all passages.
Storage happens once before search.
Step 4: Shrink the stored vectors.
First group similar vectors together.
The center of each group is called a centroid.
Store only the group number for each vector.
Then store the small difference from the center.
That difference is called a residual.
Store the difference with only 1 or 2 bits per number.
A bit is the smallest unit of storage.
This step is called residual compression.
Step 5: Change the question into vectors at search time.
Step 6: Make a short list of possible passages.
Find groups close to each question vector.
Use a list that links each group to its passages.
Score only those passages.
This gives a rough score for each passage.
Keep the passages with the best rough scores.
Step 7: Score the short list with care.
Load the full vectors for those passages.
Use late interaction to give an exact score.
Return the passages with the highest exact scores.
Step 8: Improve training with a teacher.
A teacher is a slow but careful checker program.
A teacher of this kind is called a cross-encoder.
The teacher reads the question and passage together.
The teacher gives a quality score to many pairs.
ColBERTv2 learns to agree with the teacher.
This step is called distillation.
Step 9: Train on hard cases.
A hard negative is a wrong passage that looks almost right.
The system learns from these hard cases.
Then it repeats the search and training once more.

## Where can this be used?

It can be used for web search over many passages.
It can be used for question answering.
Question answering means giving a short answer from a passage.
It can be used for help centers.
A help center is a set of answers about one product.
It can be used for forums.
A forum is a site where people ask and answer questions.
One test used posts from a set of question and answer sites.
That set is called StackExchange.
It can be used for science questions.
It can be used for technology questions.
It can be used for health questions.
It can be used where storage is limited.
Small storage matters for large collections.
It can be used where new topics appear often.

## Conclusions & takeaways

ColBERTv2 matches words between question and passage.
It adds the best word matches into one score.
It learns from a careful teacher program.
It learns from wrong passages that look almost right.
It stores vectors as a group number plus a small difference.
This cuts storage by 6 to 10 times.
Quality stays high.
Tests used a large set of questions and passages.
That set is called MS MARCO.
Tests also used new topics without extra training.
The system gave the best score on most tests.
It was fast enough for real use.
Each question took about 50 to 250 milliseconds.
The main lesson is simple.
Word level matching can be both strong and small.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Retrieval | Finding passages that answer a question. |
| Token | A word or a part of a word used by the system. |
| Vector | A list of numbers that stands for the meaning of a token. |
| Embedding | A vector made by the system for a token. |
| Late interaction | Scoring by matching each question token to the best passage token, then adding the scores. |
| MaxSim | The best match score for one question token against all tokens in a passage. |
| Cross-encoder | A slow checker that reads a question and a passage together and gives one score. |
| Distillation | Training a fast system to agree with the scores of a slow teacher system. |
| Hard negative | A wrong passage that looks almost right and is useful for training. |
| Centroid | The center vector of a group of similar vectors. |
| Residual compression | Storing a vector as its group number plus a small stored difference from the center. |
| Success at 5 | Credit when a right answer is in the top 5 results. |
