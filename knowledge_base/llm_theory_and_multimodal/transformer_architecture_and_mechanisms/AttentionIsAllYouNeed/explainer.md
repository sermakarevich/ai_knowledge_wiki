> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Attention Is All You Need — In Plain Language

> Plain-language guide to "Attention Is All You Need" (arXiv:1706.03762),
> the paper that introduced the Transformer. Written only from the digest and wiki pages.

## What is this about?

In short: a new way to translate sentences that throws away the old
step-by-step machinery and looks at the whole sentence at once.

Before this paper, the best translation systems read sentences one word
at a time, left to right, keeping a running memory of what they had seen.

That worked, but it was slow and awkward: you cannot skip ahead, and the
memory gets blurry over long sentences.

The paper proposes the Transformer: a system with no step-by-step reader
and no sliding windows, built only from a mechanism called attention.

Attention lets every word directly check every other word and decide
what is relevant, all at the same time.

The headline results are on translation: 28.4 BLEU on English-to-German
and 41.8 BLEU on English-to-French (WMT 2014), both new records at the time.

The same design also works on a very different job, English grammar parsing,
with almost no retuning — a sign it learned something general.

## Why does it matter?

Three reasons this was a big deal.

First, speed. Step-by-step reading cannot be split across processors easily.
Looking at everything at once can. The base model trained in about 12 hours
on 8 graphics cards; the big model in about 3.5 days — a fraction of what
older record-holders needed.

Second, long-distance connections. In "making...more difficult", the words
belong together but sit far apart. Older systems needed many hops to link
them, and the signal faded. The Transformer links any two positions in a
single step, so distant relationships are as easy to reach as nearby ones.

Third, simplicity and reuse. One architecture handles translation and parsing,
and later turned out to handle much more. The paper even notes that attention
maps are inspectable: different heads visibly track different jobs, such as
following a verb to its distant partner or linking "its" back to "Law".

## How does it work?

Think of translating as two teams: readers (the encoder) that understand
the input sentence, and writers (the decoder) that produce the output
sentence one word at a time.

Both teams are stacks of 6 identical layers. Each layer has two main parts:
an attention step that gathers context from other positions, and a small
per-word processor that refines each position on its own.

The core trick is scaled dot-product attention. For each word, the model asks
a question ("what am I looking for?"), compares it against labels on all
other words, turns the match scores into weights, and mixes the corresponding
contents together. Scores are scaled down by the square root of the size to
keep learning stable.

Instead of one big attention, it runs 8 smaller ones in parallel — called
heads — each only 64 numbers wide. Each head can watch a different kind
of relationship: one follows grammar, another follows meaning, and so on.
The results are glued back together.

Three uses of attention appear: readers attending to readers, writers peeking
only at already-written words (later words are masked out so there is no
cheating), and writers attending to the readers' finished understanding.

Because there is no built-in sense of order anymore, the model adds a
positional code to each word — a mix of sine and cosine waves, one per
dimension — so "dog bites man" and "man bites dog" still look different.
A per-position feed-forward network (512 in, 2048 inside, 512 out) then
does the word-by-word thinking at every layer.

Training used standard ingredients: millions of sentence pairs, batches of
about 25,000 tokens, the Adam optimizer with a 4,000-step warmup, dropout
to prevent memorization, and smoothing of the target answers so the model
stays less overconfident but scores better.

## Where can this be used?

The paper itself demonstrates two uses.

Machine translation is the main one: English-to-German and English-to-French
news translation, where it beat every previous system including large teams
of combined models.

English constituency parsing is the second: turning a sentence into its
grammatical tree. A 4-layer version scored 91.3 F1 on the standard test set
with only 40,000 training sentences, and 92.7 with extra data — better than
everything except one specialized grammar model.

The authors point to the road ahead: other formats such as images, audio,
and video; faster generation that writes more than one word at a time; and
restricted attention that only looks at a neighborhood, for very long inputs.

## Conclusions & takeaways

The takeaway is simple: attention alone is enough. You do not need the
step-by-step reader to understand or generate sentences well.

What made it win was the combination: direct all-to-all links, multiple heads
to recover detail lost by averaging, order supplied as an added code, and
enough depth (6 layers) to build up meaning gradually.

The evidence held up under testing: one head alone is nearly a full BLEU
point worse, tiny key sizes hurt, bigger models help, dropout matters, and
the wave-based position codes match learned ones while possibly stretching
to longer sentences.

It trained faster, scored higher, transferred to a new task with minimal
changes, and its inner workings could be seen and interpreted — which is why
this design became the starting point for so much of what followed.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Transformer | The paper's model: stacked attention plus per-word processing, no step-by-step reading. |
| Attention | Each word scores all other words for relevance, then mixes their contents by those weights. |
| Self-attention | Attention within one sentence: words gathering context from each other. |
| Multi-head attention | Running 8 small attentions in parallel so each can track a different kind of link. |
| Encoder / decoder | The reader stack that understands the input, and the writer stack that produces the output. |
| Positional encoding | Added wave pattern that tells the model where each word sits in the order. |
| BLEU score | Automatic translation quality score; higher means closer to human reference translations. |
| Dropout / label smoothing | Training tricks: randomly silencing parts to avoid memorization, and softening answers to reduce overconfidence. |
| Auto-regressive | Writing one word at a time, where each new word may only use words already written. |
| Anaphora resolution | Figuring out what a word like "its" refers back to, which some attention heads visibly do. |
