> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction — In Plain Language

## What is this about?

This paper asks a simple question: what if we stop giving AI search agents a search engine?

Today, most retrieval systems work the same way. Documents are chopped up, turned into numbers, stored in a special index, and then a retriever hands the AI a short list — say, the top 10 most similar passages. Only then does the AI start reasoning.

The authors say that short list is a bottleneck. Think of it like a librarian who only lets you see ten index cards, then locks the library. If the librarian guessed wrong, no amount of clever thinking can recover the lost books.

Their alternative is called Direct Corpus Interaction, or DCI. Instead of asking a retriever for similar documents, the agent opens the library itself. It uses ordinary computer tools — searching for exact words with grep, listing folders, reading files, chaining commands together — with no embedding model, no vector index, and no search API in between.

In other words, retrieval stops being "find me similar things" and becomes "let me look around directly."

The headline result: with the same smart AI underneath (Claude Sonnet 4.6), swapping the usual retriever for DCI raised accuracy on the hard BrowseComp-Plus benchmark from 69.0% to 80.0%, while cutting cost by about 29%.

## Why does it matter?

Modern AI agents are supposed to do research, not just answer trivia. They need to:

- enforce exact requirements ("must contain both X and Y"),
- combine weak clues from different places,
- check the sentence around a match before trusting it,
- change the plan after seeing what is actually in the files.

A fixed top-10 similarity list is bad at all four. It ranks by vague "aboutness," hides the rest of the corpus, and throws away evidence early. Once something is filtered out, the agent never sees it again.

DCI matters because it removes that filter. The agent sees match counts, file paths, surrounding lines, and full local context. It can verify instead of guess.

That shift also matters for cost and upkeep. There is no offline embedding step, no index to rebuild when files change, and no retriever to host. For local, messy, fast-changing folders — the kind real assistants live in — that is a practical win.

The numbers back it up: 83.0 average accuracy on multi-hop QA (+30.7 over the best agent baseline), 68.5 NDCG@10 on ranking tasks (+21.5 over the best reranker), and even a tiny cheap setup reaching 62.9% at only $93 total cost.

## How does it work?

Imagine a researcher with a terminal window open on the document folder.

1. Explore. List folders and files to learn how the corpus is organized.
2. Search broadly. Run a keyword search, like looking for "scoreboard" or "radioiodine."
3. Narrow down. Chain searches: find lines with "director," then filter those for "brother," then for "2023." Combine clues with pipes instead of hoping one query is perfect.
4. Inspect locally. Read just the matching file section, peek above and below the match, count hits, compare two files side by side.
5. Verify and answer. Quote exact lines and document IDs rather than summarizing a vague snippet.

Two versions were tested. DCI-Agent-CC is the full setup built on Claude Code: strong prompting, good memory handling, still no retriever. DCI-Agent-Lite is the minimal version: just bash plus file reading, with simple rules to keep the context window from overflowing.

That memory handling matters on long hunts. Policies called L0 through L4 cap how much text each tool result can keep, throw away old turns, and summarize when the window fills. There is a sweet spot: forgetting selectively helps the agent keep revising hypotheses; forgetting too bluntly hurts.

The key finding is subtle. DCI does not win by finding more of the "right" documents. It often wins when the old retriever already found them. The difference is what happens next: DCI zooms in, checks the exact passage, and squeezes far more value from the same page. The paper calls this "retrieval interface resolution" — a sharper lens, not a bigger net.

Even a very limited lens works. With only "read plus grep" and no full shell, DCI still beat the dense retriever 61% to 45%. Adding full bash commands added another 12 points, but at much higher tool use and latency.

## Where can this be used?

Anywhere an AI must hunt through files it can directly open:

- Deep-research assistants answering multi-clue questions, like identifying a 1990 football match from attendance, cards, substitutions, and a quote, or identifying a book from plot details plus author bio.
- Multi-step question answering over Wikipedia-style corpora, where the answer needs two to four linked documents (HotpotQA, 2Wiki, MuSiQue, Bamboogle).
- Ranking and verification tasks, such as checking a medical claim about thyroid volume against the exact study file, or ranking biology papers about insect light attraction.
- Local enterprise search, code search, log investigation, and personal file search — places where building and refreshing a vector index is annoying and exact matching matters.
- Cheap large-scale QA: the lightweight DCI agent stayed competitive with far stronger models at a fraction of the cost.

It fits best when the corpus fits on a machine the agent can browse, clues are exact or combinable, and verification matters. It fits worst when the corpus is huge and broad: growing from 100K to 400K documents sharply raised tool calls and lowered accuracy, and vague broad queries can still wander and hallucinate.

## Conclusions & takeaways

- Similarity search is a narrow window. For capable agents, the window itself can be the bottleneck, not the agent's reasoning.
- Letting the agent touch the raw corpus with simple tools beats a strong retriever on hard search, QA, and ranking — with lower cost.
- The win comes from sharper local work: composing exact searches, inspecting context, and verifying spans — not from recalling more documents.
- Even "read plus grep" captures most of the gain; a full shell adds the rest at higher cost.
- Memory management needs balance: keep evidence and constraints, but leave room to keep searching.
- Limits are real: very large corpora raise search cost fast, and sloppy broad queries still fail.
- Big picture: design the corpus interface, not just the retriever. Give strong agents better hands, not just better hints.

## Jargon decoder

| Term | What it means in plain language |
| --- | --- |
| Direct Corpus Interaction (DCI) | Letting the agent search raw files directly with computer tools, with no search engine in between. |
| Top-k retrieval | The usual setup: a retriever returns only the k most similar chunks, then hides everything else. |
| Embedding / vector index | A system that turns text into numbers to measure "aboutness," precomputed and stored for fast similarity search. |
| BM25 | A classic keyword ranking formula based on word overlap; strong baseline, no AI embeddings needed. |
| Multi-hop QA | Questions that need combining two or more documents, like following a chain of clues. |
| NDCG@10 | A score for ranking quality: are the best answers near the top of the top-10 list? Higher is better. |
| Coverage | Did the agent's search trail touch the correct documents at all? Measures reach. |
| Localization | Once it reached the right document, did it zoom into the right small passage? Measures precision. |
| Retrieval interface resolution | The paper's term for lens sharpness: how well the interface supports fine local checking and verification. |
| Compaction / truncation | Memory tricks that cut or summarize old tool outputs so a long search still fits in the AI's working memory. |
