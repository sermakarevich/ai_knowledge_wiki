> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Context Length Alone Hurts LLM Performance Despite Perfect Retrieval — X post

## Post

A model can copy every needed fact word for word and still answer worse on longer input.

Llama-3.1-8B, 30K tokens: exact recall on 970 of 1000 MMLU quiz questions, yet accuracy 24.2% lower than on short input.

Long context costs quality, not just money. Restart sessions early?

## Long version

A model can copy every needed fact word for word and still answer worse when the input is longer.

Llama-3.1-8B at 30K tokens: exact recall on 970 of 1000 MMLU quiz questions, yet 24.2% less accuracy than on a short input.

My take: long context costs quality, not only money, even when retrieval looks fine.

The authors ruled out the usual excuses:
- blank spaces as filler: Llama still drops 48% on a sum task (VarSum) at 30K
- evidence right before the question: still up to 20% worse
- filler hidden from attention: at least 7.9% worse

Their fix: have the model copy out the needed facts, then answer in a fresh short prompt. Mistral-7B on GSM8K math went from 35.5 to 66.7 at 26K tokens.

Caveat: single runs, mostly small open models. Do you restart sessions early?

## Reply

Source: "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval", arXiv 2025. https://arxiv.org/abs/2510.05381

## Media

none

## Why this angle

Hook is the 970 of 1000 exact recall vs 24.2% accuracy drop: it is the paper's headline and kills the "it just can't find the facts" excuse. Take rests on: "Treat context length as a cost to quality, not only to money, even when retrieval looks fine." Caveat (small open models, single runs) is kept because critical_thinking.md says it changes how to weigh the claim; alternatives: the Retrieve then Solve fix (35.5 to 66.7) as the hook.
