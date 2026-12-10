> [[index|Wiki]] | [[summary|Summary]]

# Not Every Token Deserves Softmax — Beginner

## What is this about?

A language model is a computer program.
It reads text.
It writes text.
A token is a small piece of text.
One word can be one token.
Part of a word can be one token.
The program must remember earlier tokens.
It uses them to answer later questions.
A KV cache is a list.
It stores full details for single tokens.
A recurrent state is a short summary.
It merges many tokens into one fixed size.
This paper describes a method called Ark.
Ark sorts each token into one of two places.
One place is the KV cache.
One place is the recurrent state.
Every new question reads both places.
The goal is good answers with less storage.

## Why does it matter?

Softmax attention is one way to compare tokens.
It stores every token in full.
Storage grows with text length.
Long texts need very large storage.
Long texts run slowly.
Linear attention is another way to compare tokens.
It stores only a short summary.
Storage stays small.
Detail answers get worse.
Old systems choose one way for many tokens at once.
A layer is one reading step in the program.
Old systems set the same way for a whole layer.
Only a few tokens need full details.
Ark stores full details only for those tokens.
Tests keep about one in ten tokens in full.
Storage falls to about one tenth.
Speed rises on long texts.
At 64 thousand tokens answers come up to 3.8 times faster.

## How does it work (in plain steps)?

A router is a small decision rule.
It chooses storage for each token.
A KV group is a set of readers.
Readers in one group share stored tokens.
A decay is a number.
It lowers the weight of older tokens.
Training is learning from many texts.
The steps are below.
Step 1: Read one token at a time.
Step 2: Look only at the present token.
Step 3: Give it a score between zero and one.
Step 4: Put high scores in the KV cache.
Step 5: Add all other tokens to the summary.
Step 6: Apply the same decay in both places.
Step 7: Compare a new question to the KV cache in full.
Step 8: Compare the same question to the summary.
Step 9: Join the two results by total weight.
Step 10: During training check ten sample questions per text.
Step 11: Keep the result close to full exact comparison.
Step 12: Send at least 90 percent of tokens to the summary.
Step 13: Use hard choices when reading new text.

## Where can this be used?

Long texts with many pages.
Question answering over documents.
Recall of names from earlier text.
Recall of numbers from earlier text.
Recall of facts from earlier text.
List extraction from web pages.
Form filling from records.
Common sense writing tasks.
Long chat that must stay fast.
Systems with small storage limits.

## Conclusions & takeaways

Full details matter for only a few tokens.
A summary is enough for most tokens.
Per token choice saves storage.
Answers stay close to full storage systems.
Storage is about one tenth of full storage.
Speed improves as texts get longer.
Learned choice beats fixed choice.
Learned choice beats random choice.
Content matters more than count alone.
Both memories are needed for best recall.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Token | A small piece of text used as one unit |
| Language model | A computer program that reads text and writes text |
| Softmax attention | Comparison that stores every token in full |
| Linear attention | Comparison that stores only a merged summary |
| KV cache | A list that stores full details for single tokens |
| Recurrent state | A short summary that merges many tokens |
| Router | A small rule that chooses storage for each token |
| Layer | One reading step in the program |
| KV group | A set of readers that share stored tokens |
| Decay | A number that lowers the weight of older tokens |
