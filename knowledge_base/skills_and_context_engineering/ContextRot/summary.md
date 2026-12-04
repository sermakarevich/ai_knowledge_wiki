# Context Rot: How Increasing Input Tokens Impacts LLM Performance | Chroma

**Article:** [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot) — Chroma technical report, July 2025

## Human Readable TL;DR

Giving an AI model a longer document is like asking a student to find one fact in a thicker and thicker textbook: even if the question stays exactly the same, they get more tired and more confused as the pile grows. Chroma tested 18 well-known models and found that they all get worse as the input gets longer, even on very easy tasks like "find this sentence" or "copy these words back". The drop is uneven. It depends on how closely the question matches the answer, whether look-alike wrong answers are nearby, and even whether the surrounding text reads smoothly (oddly, a jumbled pile of sentences is easier than a well-written essay). The practical lesson is that stuffing everything into the prompt is not free: what you put in, and how you arrange it, matters as much as whether the right fact is in there at all.

## TL;DR

Chroma (Hong, Troynikov, Huber, 2025) argues that the popular Needle in a Haystack (NIAH) benchmark only measures easy lexical lookup, so near-perfect scores hide a real problem called "context rot": performance degrades non-uniformly as input length grows. They hold task difficulty fixed and vary only input length across 18 LLMs (Anthropic, OpenAI, Google, Qwen). Degradation appears in every experiment. Lower needle-question similarity speeds it up, distractors hurt unevenly with different hallucination habits per model family, needle-haystack similarity has no uniform effect, and shuffled haystacks beat coherent ones. On LongMemEval, models do far better on a ~300-token focused prompt than on the full ~113k-token history. Even a trivial repeat-the-words task breaks down. The authors conclude that context engineering matters, because how information is presented matters more than whether it is present.

---

## Problem & Motivation

Modern models advertise huge context windows: Gemini 1.5 Pro and GPT-4.1 at 1M tokens, Llama 4 at 10M. They score near-perfectly on NIAH, a test where a known sentence (the needle) is hidden in unrelated text (the haystack) and the model must find it. This leads people to assume long-context performance is uniform, so that more context is simply better. The authors point out that NIAH mostly tests direct lexical matching, which does not resemble real work such as agent tasks or summarization.

Other long-context benchmarks have a different flaw: they get harder as inputs get longer, so a score drop could come from length or from added difficulty. Graphwalks, for instance, uses a bigger graph for longer inputs, which confounds the two. Related work such as NoLiMa (non-lexical needle-question matches), AbsenceBench and MRCR already shows drops, but none isolates input length cleanly. Chroma's motivation is to hold task complexity constant and vary only length, so any decline can be blamed on length itself. They also note that their tasks are deliberately simple, so real applications may show even stronger effects.

## Main Original Ideas

1. **Isolating length from difficulty.** Every experiment fixes the task (same needle, same question, same copy instruction) and only adds irrelevant content or more words. Each combination of needle type, haystack topic and structure is run at 8 input lengths and 11 needle positions, so the effect of length is not mixed up with task hardness.

2. **A graded, semantic NIAH extension.** Instead of the lexical-versus-non-lexical split, needle-question pairs are placed on a spectrum using cosine similarity of embeddings, averaged over five embedding models (range 0.445-0.775 for Paul Graham essays, 0.521-0.829 for arXiv). Needles are written by hand to avoid data contamination, and the haystack is checked to confirm the question has no alternative answer, so wrong outputs count as hallucinations.

3. **Targeted distractors.** One easy needle is paired with four hand-written near-miss distractors (for example the right advice from a professor instead of a classmate). Conditions are needle only, one distractor, and four distractors, plus a failure analysis showing which distractor each wrong answer copied.

4. **Testing the haystack itself.** The haystack is normally treated as neutral filler. Chroma varies its similarity to the needle (Paul Graham essays versus arXiv papers) and its structure (original flow versus sentences shuffled randomly).

5. **Focused versus full input on LongMemEval.** The same question is asked with only the relevant ~300 tokens or with the full ~113k-token chat history (306 cleaned prompts). The gap shows the cost of adding a retrieval step on top of reasoning.

6. **Repeated-words task with scaling output.** Models must copy a sequence of 25 to 10,000 repeated words that contains one unique word (1090 variations per word pair). Because output grows with input, this measures reliability of reproduction, scored by normalized Levenshtein distance, plus position accuracy and word-count difference.

## Key Findings

Across all experiments, performance degrades consistently as input length increases, even on simple tasks. In needle-question similarity tests, lower-similarity pairs degrade faster. At short lengths models cope well even with low similarity, and the drop is not due to a harder pair, because the pair is fixed and only irrelevant content varies. Needle position made no notable difference.

Distractors hurt: one lowers performance against the needle-only baseline and four compound it, with the effect growing at longer lengths. The impact is non-uniform, since distractor 3 hurt most and distractors 2 and 3 appeared most in hallucinated answers. Model families behave differently. Claude models hallucinate least and often abstain, saying no answer can be found (Opus 4 and Sonnet 4 most conservative), while GPT models hallucinate most, giving confident but wrong answers.

Needle-haystack similarity has no uniform effect. In the Paul Graham haystack, arXiv needles (which blend in less) do significantly better than Paul Graham needles. In the arXiv haystack the difference is minimal. Two topics are too few for a general conclusion. Surprisingly, structure matters in the opposite direction from intuition: models do better on shuffled haystacks than on logically coherent ones, across all 18 models.

On LongMemEval, all models score significantly higher on focused prompts than on full ones. Thinking modes help on both, but a gap remains even with full reasoning. Claude shows the largest gap, mostly because it abstains under ambiguity, so Opus 4 and Sonnet 4 do worse on full prompts than older Claude models.

On repeated words, all models degrade as length grows, and each family fails differently. Opus 4 comments on discrepancies from around 2500 words and sometimes refuses (2.89%), citing copyright or inconsistencies. GPT-4.1 refuses 2.55% of the time, GPT-3.5 turbo refused 60.29% and was excluded, and GPT-4.1 mini and nano produce stray words. Gemini models emit random words from roughly 500-750 words, and Qwen3-8B does so from around 5000 words (4.21% non-attempts). Models often keep repeating until the output limit, and the unique word is placed most accurately when it is near the start. Sonnet 3.5 beats newer Claude models up to its 8192-token output limit. Refusals in the other experiments were rare (69 of 194,480 calls, 0.035%).

## Suggestions & Future Directions

The authors call for more rigorous long-context evaluation that separates length from intrinsic task difficulty, and for benchmarks that cover needle-haystack similarity and haystack structure, which are currently underexplored. They stress context engineering, meaning careful construction and management of what goes into the context window, because what matters is not just whether relevant information is present but how it is presented. The practical implication from LongMemEval is to give the model only the relevant parts rather than full histories.

They admit limits: the tasks are simple and not exhaustive, real uses such as synthesis and multi-step reasoning are harder (so they expect worse degradation), two haystack topics cannot support a general rule, and no mechanism is explained. They suggest mechanistic interpretability, for example how input structure affects attention, and further study of why random-word outputs start where they do relative to the unique word's position. Code and cleaned datasets are released for replication.

## Authors & Institutions

Kelly Hong, Anton Troynikov and Jeff Huber of Chroma, published as a Chroma technical report in July 2025. A footnote credits Kiran Vodrahalli (Google DeepMind) for Latent List insights and clarifications. The models evaluated come from Anthropic (5), OpenAI (7), Google (3) and Alibaba Qwen (3).
