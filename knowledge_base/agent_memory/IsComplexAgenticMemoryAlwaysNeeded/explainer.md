> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought — In Plain Language

## What is this about?

This paper asks a simple question: do chatbots really need
complicated memory systems to remember long conversations?

Many current systems try to be smart about memory. They rewrite notes,
update facts, delete old facts, build graphs, or learn clever ways
to search. The paper calls these "agentic memory" systems.

The authors test a much simpler alternative called RAW-RAG.
It does not rewrite, summarize, or reorganize anything.
It just keeps the raw chat history and searches it when needed.

Surprisingly, this simple method finishes first in six out of seven
test settings, across four conversation-memory benchmarks:
LoCoMo, LongMemEval, MEME, and MemoryAgentBench.

It beats twelve fancier memory systems by 0.13 to 5.53 points,
depending on the setting.

In short: a plain search over raw history is stronger than we thought,
and the fancy memory machinery may not always be needed.

## Why does it matter?

If you build an AI assistant that chats for weeks or months,
memory is the hard part. People change plans, cancel things,
update preferences, and refer back to old details.

The usual instinct is to add more machinery: extract facts,
keep them current, forget what is deleted, link related ideas.

That machinery has real costs. It needs many extra AI calls,
more tokens, more storage logic, and more places where errors can creep in.
The paper's efficiency test found RAW-RAG needed zero extra AI calls
for memory building, while fact-based variants needed tens of thousands
of calls and tens of millions of tokens.

It also matters for honesty in research. Many earlier papers reported
that plain RAG performed poorly, for example scores around 30 or 60
on LoCoMo. This paper shows those baselines often used chunks that were
too large, retrieved too few passages, or skipped a reranking step.

A fair, well-tuned simple baseline changes the story.
Future memory systems should have to beat it to prove their extra
complexity is worth it.

## How does it work?

Think of RAW-RAG like a careful librarian who never throws anything away.

First, it saves everything. Each conversation is kept with message
timestamps and image captions. Nothing is summarized or replaced.

Second, it cuts the history into small overlapping pieces:
windows of 256 tokens with 32 tokens of overlap.
Each piece is turned into an embedding, a kind of numerical fingerprint
for meaning, and stored in a flat index.

Third, when a question arrives, it works in three steps:

1. Embed the question the same way.
2. Find the 128 closest windows by meaning similarity.
3. Use a second model, a cross-encoder reranker, to carefully
   score each question-plus-window pair and keep the best 15.

Those 15 pieces are handed to a reader AI, along with the question.
The reader sorts out time order and state changes and writes the answer.

Two extra findings explain why this works.
First, RAW-RAG is good at coverage: it supplies enough evidence more often
than rivals, for example 45.29% on MemoryAgentBench and 76.35% on MEME.
That makes up for being slightly less efficient at using evidence once found.

Second, raw text preserves paths, not just answers.
It keeps the dates, the order of events, and the links like
"if the flight changes, the hotel changes too."
On tracking and cascade questions, it keeps the full path 62.34%
of the time when it has the answer, ahead of the next best at 56.70%.

By contrast, systems that compress history into facts often lose
those links. Even when given their entire stored memory, they trail
raw evidence by 4 to 30 points.

## Where can this be used?

This result is most relevant for long-conversation assistants:
customer support bots, personal companions, tutoring systems,
or workplace helpers that must recall what was said weeks ago.

It is a practical starting point. Before building fact extraction,
knowledge graphs, or memory-update rules, start with well-tuned
retrieval over raw history: small windows, enough retrieved passages,
and a reranker. That alone may be enough, and it is cheaper to run.

It also applies to evaluation. If you compare a new memory system,
include a RAW-RAG style baseline with 128 candidates reranked to 15,
matched embeddings, and the same reader. Otherwise you may mistake
weak tuning for a real need for complexity.

The limits matter too. The tests cover offline chats on public benchmarks,
not live agents that must act, trigger reminders, enforce deletions,
protect privacy, or handle images and voice. Raw history also grows
forever and keeps sensitive details, so storage and privacy still need care.
Use the simple method where recall from text is the bottleneck,
not where strict forgetting or real-time action is required.

## Conclusions & takeaways

Complicated memory updates were rare and not helpful in these tests.
One popular system proposed updates or deletions in only about 2 to 4%
of write decisions, with even fewer real changes.
Turning updates into simple additions actually raised accuracy
from 67.36% to 69.42% on LoCoMo.

Simple retrieval wins most of the time here.
RAW-RAG ranked first in six of seven benchmark-model settings,
including about 89 to 94% on LoCoMo and about 87 to 90% on LongMemEval,
depending on reader and embeddings.

The bottleneck is getting the right evidence, not being clever with it.
Systems differ more in whether they find enough evidence
than in whether they answer correctly once they have it.

What you throw away at ingestion is hard to recover later.
Transformed memories, even fully searched, stay well below raw evidence.
Preserving the original wording, order, and dependency links matters most.

So the rule of thumb: keep it simple first, prove complexity helps second.
Any new agentic memory should beat a well-tuned naive RAG baseline
and explain what its extra machinery adds.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Agentic memory | A memory system that actively rewrites, organizes, or decides how to search memories using AI steps |
| RAW-RAG | The paper's simple baseline: search raw chat history with embeddings plus reranking, no rewriting |
| Dense retrieval | Finding passages by meaning similarity using numerical fingerprints, not just matching words |
| Cross-encoder reranking | A careful second pass where an AI reads each question-plus-passage pair and picks the best few |
| Coverage | How often the retrieved passages contain everything needed to answer |
| Utilization | How often the AI answers correctly when it was given enough evidence |
| Dependency path | The chain of linked facts needed to reason, such as a rule plus the event that triggers it |
| Complete-store oracle | A diagnostic that lets a system cheat by picking from its whole stored memory with hints, to test what was lost |
