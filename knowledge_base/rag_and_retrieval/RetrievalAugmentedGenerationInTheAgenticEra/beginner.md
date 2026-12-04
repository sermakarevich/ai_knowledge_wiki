> [[index|Wiki]] | [[summary|Summary]]

# Retrieval-Augmented Generation in the Agentic Era: Tradition, Present, and Prospect — Beginner

## What is this about?

This paper is a review of a way to make computer programs that answer questions give better answers.
The program it studies has two parts: one part writes answers in full sentences, and one part looks up written documents before the answer is written.
The written documents are used when the answer is made.
The review covers work from about 2020 to 2026.
It groups older fixed methods and newer methods together.
In older fixed methods, a person decides in advance which steps run and in which order.
In newer methods, the program itself decides during the task whether to look up more documents and what to look up.
The review uses the same five steps to describe every method.
That makes it possible to compare an old method and a new method at the same step.
The five steps are: prepare documents in advance, prepare the question, find matching documents, select what to pass on, and decide the order of steps.
The review only covers written text.
It does not cover pictures, sound, video, or tables in databases, and it does not cover how to run such a system as a product for many users.

## Why does it matter?

A program that writes answers learns from text before it is given to users.
After that learning ends, what it knows does not change.
So it can give an answer that is wrong, incomplete, or old, and it can fail on new documents such as client files, product lists, or yesterday's news.
Teaching it again with new text is often not possible or not wanted.
For some programs, the inner settings are not open for change.
Even when change is possible, teaching again takes much time and can make earlier skills worse.
Also, such a program can write an answer that sounds right but is not supported by any document, and it can fail to name the document that supports a correct answer.
Looking up documents at the time of the question helps with these problems.
The answer can use fresh written material, and the answer can point to the document it came from.
The field has many separate methods and many separate reviews.
Older reviews describe only fixed methods, and newer reviews describe only methods where the program decides the steps, which makes comparison hard.
This review puts both groups on the same list of steps.
It also looks at how testing should change when the program decides for itself when to search.

## How does it work (in plain steps)?

The process has an early part done once, and a later part done for each question.
Step 1: Prepare the documents in advance.
1. Split long documents into short pieces so each piece holds one clear point.
2. Sometimes add extra words to a document so a later question can find it more easily.
3. Sometimes record links between pieces, for example when pieces share names, facts, or topics.
4. Save the pieces and the links so they can be used for many questions.
Step 2: Prepare the question.
1. Read what the user asked.
2. Decide if outside documents are needed at all.
3. If needed, rewrite the question into one or more clearer search requests.
4. Send the right request to the right set of documents.
Step 3: Find matching documents.
1. Look for pieces that share exact words with the request.
2. Look for pieces that share meaning with the request even when the words differ.
3. Often use both ways together, because one way finds what the other way misses.
4. Return a list of pieces that may help.
Step 4: Select what to pass on.
1. Order the found pieces from most useful to least useful.
2. Remove pieces that are not useful or that repeat the same point.
3. Shorten long pieces to the sentences that matter.
4. Combine the kept pieces into text the answer-writing part can read.
Step 5: Write the answer.
1. Read the question together with the selected pieces.
2. Write an answer that follows those pieces.
3. Name the pieces that support each claim where possible.
Step 6: Decide the order of steps.
1. In a fixed method, the order is set in advance: look up once, then write once.
2. In a longer fixed method, the same steps repeat in a set order, for example look up, write a draft, look up again, then write the final answer.
3. In a newer method, the program decides the order while it works: it can search, read, search again with better requests, or stop when the pieces are enough.
4. Newer methods can also split the work between parts, where one part searches and another part checks or writes.

## Where could this be used?

This way of answering can be used where the answer should follow outside documents.
It can be used to answer general questions with documents from the web or from Wikipedia.
It can be used to answer questions in a conversation where earlier questions give background.
It can be used to give answers shaped by a person's past questions and stated needs.
It can be used to answer medical questions using medical papers and guides.
It can be used to answer money questions using reports and filings, and to answer legal questions using laws and past decisions.
It can be used to write summaries of long documents from several sources.
It can be used to draft research reports that collect sources first and then write.
It can be used to check claims in a text and change claims that have no support.
It can be used to help write computer code by finding other files in the same project that define names used in the current file.

## Key terms

| Term | Plain definition |
| --- | --- |
| Language model | A program that writes text in response to text |
| Question | The text a user sends when asking for an answer |
| Document | A written text that can be read to help answer |
| Retrieval | Finding documents that relate to the question |
| Generation | Writing the final answer in full sentences |
| Index | Prepared pieces of documents saved for later search |
| Chunk | One short piece cut from a longer document |
| Query | A search request sent to find documents |
| Dense retrieval | Search by shared meaning, not only shared words |
| Sparse retrieval | Search by shared exact words |
| Reranking | Ordering found documents from most useful to least useful |
| Agent | A program that decides its own next step while it works |
