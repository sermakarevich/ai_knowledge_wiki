# Context Length Alone Hurts LLM Performance Despite Perfect Retrieval

**Paper:** [Context Length Alone Hurts LLM Performance Despite Perfect Retrieval](https://arxiv.org/abs/2510.05381)

## Human Readable TL;DR

Language models are often said to do badly on long inputs because they cannot find the right information in all that text. This paper shows that is not the whole story. Even when the model copies out every needed fact word for word, it still gets worse answers as the input grows longer, even if the extra text is only blank spaces. The loss ranged from about 14% to 85% depending on model and task. A simple workaround is to have the model first copy out the relevant facts, then answer in a fresh, short prompt that contains only those facts.

## TL;DR

The paper tests whether perfect retrieval is enough for a model to perform as well on long inputs as on short ones, and finds that it is not. Across five open and closed models on math, multiple-choice QA and coding, accuracy falls 13.9%–85% as input length grows, even when the model recites all evidence with exact match. The drop persists when filler text is replaced by whitespace, when the evidence sits right before the question, and when all filler tokens are masked from attention. The proposed fix, "Retrieve then Solve", recites the evidence and then solves in a new short prompt. It lifts Mistral-7B on synthetic GSM8K from 35.5 to 66.7 at 26K tokens and gives GPT-4o up to +4% on RULER QA2.

---

## Problem & Motivation

Modern models accept 100K tokens or more, and some claim millions, yet performance on long-context tasks does not scale with that capacity. The usual explanation splits long-context work into two steps: first retrieve the relevant information, then use it to solve the task. Under this view, a model that retrieves perfectly should do as well on a long input as on a short one. Failures are therefore blamed on retrieval, and benchmarks such as needle-in-a-haystack and passkey tests treat better retrieval as direct progress. Some work also blames distraction from irrelevant tokens or evidence buried in the middle of the input.

The authors point out that earlier studies cannot rule out retrieval failure as the cause. Many measure retrieval and problem solving on different tasks, or involve aggregating several scattered pieces of evidence. This paper asks what stops a model from solving a problem when it already has perfect access to everything it needs. To answer it, the authors measure retrieval on the exact evidence of the problem being solved, so the effect of sheer input length can be separated from retrieval failure and distraction.

## Main Original Ideas

1. **Controlled benchmark with perfect retrieval as an upper bound.** Each problem is split into evidence and question, and filler is inserted between them in the form `[Evidence] [Distraction Tokens] [Question]`. Evidence is one consecutive chunk at the beginning, the easiest position, and the question comes last. The four tasks are VarSum (a synthetic sum of 3 of 50 integer variables), GSM8K, MMLU and HumanEval, all chosen because models do well on them in short context.

2. **Strict exact-match retrieval measurement.** The model is asked to recite evidence and question verbatim, and any difference scores zero. Retrieval is scored separately from problem solving, which has no recitation step. This rules out retrieval failure as an explanation for wrong answers on the same problems.

3. **Three levels of removing distraction.** Distraction is reduced step by step: natural essay text (Paul Graham essays), then plain whitespace, then masking all filler tokens in attention so the model attends only to evidence and question. The last setting is identical to short context except for the added distance.

4. **Distance control.** Evidence is moved to the end of the input, right before the question, so the evidence–question gap no longer grows with length. This tests whether length matters separately from position effects such as "lost in the middle".

5. **Retrieve then Solve.** The model first recites all relevant information. That recitation is joined with the question into a new, shorter prompt, like opening a fresh chat. This turns a long-context task into a short-context one. It is model-agnostic and needs no training, but it assumes accurate retrieval.

## Key Findings

With essay filler, retrieval (exact match) degrades only marginally up to about 30K tokens. Under 15K tokens, both Llama-3.1-8B and Mistral-7B extract the problem description except for at most 8.2% of problems. Accuracy drops much more than retrieval on almost all tasks and lengths, and much of the drop happens within 7K tokens, well below the point where retrieval weakens. On VarSum, Llama falls 59% from a 96% baseline and Mistral 44% from 68%, while retrieval falls only 8% and 2%. On HumanEval, Mistral's retrieval even rises with length while accuracy keeps falling. A headline example is Llama-3.1-8B on MMLU extended to 30K tokens: it recites all evidence exactly on 970 of 1000 problems, yet accuracy is 24.2% below the short-context case.

Replacing essays with whitespace helps but does not remove the problem. Both open models still lose at least 7% on every task at 30K whitespace tokens, with a 48% drop for Llama on VarSum and 30% for Mistral on GSM8K. Closed models (GPT-4o, Claude, Gemini-2.0) are more robust. GPT-4o and Gemini stay perfect on VarSum, but most model and task pairs still degrade, with outliers such as Claude on MMLU (−41.7 at 7,500 tokens and −67.6 at 30,000). Gemini on GSM8K is the one case that improves (+6 to +9). In the source table the Claude HumanEval row repeats the VarSum numbers and the model is labelled Claude-3.5 while the text says Claude-3.7-Sonnet, so those rows may contain transcription errors.

Putting the evidence right before the question still costs up to 17% for Mistral and 20% for Llama at 30K whitespace tokens, so position is not the cause. Masking all distraction tokens still leaves a consistent drop of at least 7.9% at 30K masked tokens. Llama-3 loses 50% on HumanEval and 50% on VarSum with masking, versus 19.4% on HumanEval with whitespace. The authors conclude that input length by itself is a decisive factor, independent of retrieval quality and distraction.

Retrieve then Solve recovers much of the loss. On synthetic GSM8K with essay filler, Mistral-7B goes from 35.5 to 66.7 at 26,250 tokens (up to +31.2%), staying within about 10% of its short-context level. On RULER with GPT-4o, QA1 improves from 90.4% to 92.2% at 4K, and QA2 gains up to 4% at 32K (68.4 to 72.4). Gains appear at every length tested.

## Suggestions & Future Directions

Practically, users should keep inputs short: summarise or recite the relevant evidence and re-ask in a fresh context rather than relying on a very long conversation. The same finding fits earlier reports that RAG saturates or degrades when too many documents are added, and that overly long chains of thought can hurt reasoning models. The authors argue that benchmarks which isolate retrieval may overstate progress, and that the retrieval-plus-solving decomposition is inconclusive, since a model can fail despite excelling at both. They call for more holistic, fine-grained evaluation of each failure mode, and for model design and training that account for length itself, noting that earlier work links such drops to a position bias from training.

The authors list several limitations. Only two open and three closed models and four tasks were tested, and some combinations were not run, for example retrieval on closed models, which sometimes refuse to recite long inputs. The fix requires near-perfect retrieval, which is hard on real tasks, and open models were not reported on RULER because retrieval failures alone lower their scores. The paper does not explain the mechanism behind the length effect, which is left open. Aggregation of scattered evidence is also not studied.

## Authors & Institutions

The wiki pages do not include the author list or affiliations. The acknowledgments thank the Amazon-Illinois Center on AI for Interactive Conversational Experiences (AICE), NSF grants, Argonne National Laboratory (LDRD), the U.S. DOE INCITE program, and computing resources at Argonne, Oak Ridge, DeltaAI and Delta. The authors also declare that OpenAI's Codex, GPT-4o, o3 and ChatGPT 5 were used for coding help, grammar checking and rephrasing.
