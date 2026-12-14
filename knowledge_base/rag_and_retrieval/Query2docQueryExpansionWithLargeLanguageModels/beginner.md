> [[index|Wiki]] | [[summary|Summary]]

# **Query2doc: Query Expansion with Large Language Models** — Beginner

## What is this about?

This paper is about search.
Search means finding pages that answer a question.
A query is the words a person types to search.
Many queries are short.
Short queries often lack detail.
Missing detail makes search hard.
Pages may use different words than the query.
Then the right pages are missed.
The paper presents a method called query2doc.
Query2doc makes the query longer before search.
It uses a large language model.
A large language model is a program trained on very large amounts of text.
It can write a short passage that answers a question.
That passage is added to the query.
The longer query is then used for search.

## Why does it matter?

Short queries are common.
People do not always type full details.
Names can be missing.
Dates can be missing.
Other key words can be missing.
Search systems need those details.
Old word matching search needs shared words.
New learned search needs clear meaning.
Both types fail when the query is too short.
Query2doc adds useful words before search.
The added words include names.
The added words include facts.
The added words include details.
This helps the search find better pages.
It works without changing the search system.
It helps many types of search.

## How does it work (in plain steps)?

Step 1: Take the query from the person.
Step 2: Show the large language model some examples.
An example is a query plus a passage that answers it.
Step 3: Ask the model to write a new passage.
The new passage answers the current query.
Step 4: Keep the first query unchanged.
Step 5: Join the first query with the new passage.
Join means place the two texts together.
Step 6: Repeat the first query several times for word matching search.
This keeps the first words important.
Step 7: Use a separator for learned search.
A separator is a mark placed between the query and the passage.
Step 8: Send the joined text to the search system.
Step 9: The search system returns a list of pages.
Step 10: The list has more correct pages near the top.
Larger models give better passages.
Larger models also take more time.
Passages can contain small errors.
The errors do not stop the search from improving.

## Where can this be used?

It can be used in web search.
It can be used in product search.
It can be used in help pages search.
It can be used in news search.
It can be used in medical pages search.
It can be used in science pages search.
It helps when questions name people.
It helps when questions name places.
It helps when questions name songs.
It helps when questions name events.
It helps when pages use words different from the query.
It helps both old and new search systems.
It is most useful when queries are short.
It is most useful when queries lack context.
Context means background facts needed to understand the query.

## Conclusions & takeaways

Query2doc writes a passage before search.
It adds that passage to the query.
Longer queries find better pages.
The method is simple.
No extra training of the search system is needed for word matching search.
Learned search also gains from the method.
Bigger models help more.
Better passages lead to better search.
Small factual errors can remain in passages.
Search still improves in most cases.
The main cost is extra time.
Writing the passage takes time.
Searching with more words takes more time.
Real use must plan for this delay.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Query | The words a person types to search. |
| Document | One page or passage that search can return. |
| Retrieval | The act of finding pages that answer a query. |
| Large language model | A program trained on very large amounts of text. |
| Pseudo-document | A passage written by the program to help search. |
| Query expansion | Making a query longer with added helpful words. |
| Sparse retrieval | Search that looks for shared words. |
| Dense retrieval | Search that looks for shared meaning with learned numbers. |
| Concatenation | Placing two texts together as one text. |
| Few-shot prompting | Showing a few examples before asking for a new answer. |
