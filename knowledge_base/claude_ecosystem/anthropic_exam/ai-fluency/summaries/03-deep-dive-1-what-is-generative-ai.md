# Lesson 3 — Deep Dive 1: What is Generative AI?

**Videos:** [What is generative AI?](https://www.youtube.com/watch?v=RyvXxApfHkk) (6:21) ·
[Capabilities & limitations](https://www.youtube.com/watch?v=W5cga7xipRI) (7:20)
**Narrator:** Drew Bent (Anthropic)
**Transcripts:** [03a](../transcripts/03a-generative-ai-fundamentals.txt) · [03b](../transcripts/03b-capabilities-limitations.txt)

## Why a technical lesson in a human-skills course

Because delegation depends on it. You can't sensibly decide what to hand to AI if you don't know
what it can and can't do — and you can't judge an output if you don't know how it was produced.
"Think of this as getting to know a new colleague."

## What "generative" means

Traditional AI **classifies** — spam or not spam, based on patterns in existing data. Generative AI
**creates** — it writes an email that didn't exist before. That's the fundamental shift.

LLMs (like Claude) are generative models trained to predict and generate human language, "large"
because they have **billions of parameters** — the values that shape how the model processes
information, loosely analogous to synaptic connections.

## Three things that had to converge

1. **Architecture** — the **transformer** (2017). It handles long sequences of text while keeping the
   relationships between words, which is what makes understanding language *in context* possible.
2. **Data** — the explosion of digital text: websites, code, books. The raw material.
3. **Compute** — GPUs, TPUs and clusters, making it possible to train on all that data.

Together they produced the **scaling laws**: bigger models, more data, more compute → predictably
better performance. And the surprise: **emergent capabilities** — abilities nobody programmed, like
step-by-step reasoning or adapting to new tasks from a short instruction.

## How training works, in three steps

1. **Pre-training** — show the model enormous amounts of text and ask it to predict what comes next.
   Over many iterations it builds "a complex map of language and knowledge": statistical
   relationships between words, phrases and concepts.
2. **Fine-tuning** — teach it to follow instructions, be helpful, and avoid harmful output, using
   human feedback and reinforcement learning (rewards and penalties) to shape behaviour toward
   helpful, honest and harmless.
3. **Deployment** — you send a prompt; it continues from your text.

The critical sentence for your intuition: **"The model isn't retrieving pre-written answers from a
database. Instead, it's generating new text that statistically follows from what you've written."**

That single fact explains hallucinations, non-determinism and why writing style feels fluent even
when content is wrong.

## The context window

The model's **working memory**: your prompt, its replies and everything else in the conversation. It
is finite. When it fills, the oldest material drops out (first-in, first-out). Even as windows grow,
the model cannot use anything outside the window unless given tools like web search.

## What these systems do well

- Language craft: emails in your voice, summaries of long reports, translation, explanation across
  wildly different fields.
- **Task switching without retraining** — the same system writes a poem and then discusses quantum
  computing.
- **Conversation memory** within the session — refer back to a deadline you mentioned earlier and it
  follows.
- **Tool use** — web search, file processing, other apps — which dramatically expands reach.

## Where they fall short

| Limitation | What it looks like in practice |
|---|---|
| **Knowledge cutoff** | No innate knowledge after its training date; needs tools for recent events |
| **Hallucination** | Confident, plausible, wrong — "a friend who tells a story with absolute confidence only to have the details completely wrong" |
| **Context window** | Forgets what fell outside it; limits long documents and long conversations |
| **Non-determinism** | Same question, different answer. Great for brainstorming, risky when consistency matters. Tunable via *temperature* |
| **Complex reasoning** | Historically weak on multi-step maths/logic; newer extended-thinking models are much better |
| **Missing data/tools** | "A brilliant colleague who can't access your company's internal database" |

Some of these are being reduced (retrieval-augmented generation, tool use, better reasoning). Some
will persist — we just don't know which.

## The conclusion that matters

**Complementary strengths.** Humans bring critical thinking, judgement, creativity and ethical
oversight. AI brings speed, scale, pattern recognition and the ability to process enormous amounts of
information. The best applications combine them — and the balance shifts as the technology moves, so
keep experimenting.

## Exercise

Reflection only: how does knowing about training data and pre-/fine-tuning change how you work with
these systems? What ethical considerations come up now that you know the limitations?

## If you remember one thing

It generates, it doesn't look up. Everything else — hallucinations, variability, the need for
discernment — follows from that.
