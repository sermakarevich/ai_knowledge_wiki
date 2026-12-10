> [[index|Wiki]] | [[summary|Summary]]

# Context Rot: How Increasing Input Tokens Impacts LLM Performance | Chroma — Digest

## 1. [[wiki/01-context-rot-overview|Context Rot: Overview and Experiment Design]]

**In one sentence:** Chroma argues that the popular Needle in a Haystack benchmark only tests easy lexical retrieval, so it hides the fact that LLM performance degrades, non-uniformly, as input length grows, and it designs controlled experiments that hold task difficulty constant and vary only input length.

## Key points
- Models with context windows in the millions of tokens (Gemini 1.5 Pro 1M, GPT-4.1 1M, Llama 4 10M) score near-perfectly on Needle in a Haystack (NIAH), which leads people to assume long-context performance is uniform.
- NIAH is a simple lexical retrieval task: a known sentence (the "needle") is hidden in unrelated text (the "haystack"), and the model must find it. It does not represent real work such as agent tasks or summarization.
- Most long-context benchmarks get harder as inputs get longer, so you cannot tell whether a drop comes from length or from difficulty; Chroma holds task complexity constant and varies only input length.
- The study covers 18 LLMs (closed-source and open-weights) and reports non-uniform degradation as input grows, even on deliberately simple tasks.
- Four controlled NIAH experiments vary needle-question similarity, distractors, needle-haystack similarity, and haystack structure (original vs shuffled).
- Two further tasks are added: conversational QA with LongMemEval, and a synthetic task where models replicate repeated words.
- Headline findings: performance degrades with length in all experiments; lower needle-question similarity speeds up the degradation; distractors have non-uniform impact; needle-haystack similarity has no uniform effect; haystack structure consistently matters.
- Each combination of needle type, haystack topic and haystack structure is tested across 8 input lengths and 11 needle positions.

## 2. [[wiki/02-needle-question-similarity-and-distractors|Needle-Question Similarity, Distractors and Needle-Haystack Similarity]]

**In one sentence:** Evaluating models across their full context windows, Chroma finds that performance on a needle-in-a-haystack task falls faster with length when the needle is less similar to the question, when distractors are present (unevenly, and with different hallucination habits per model family), and that needle-haystack similarity affects results unevenly.

## Key points
- Each model is run across its maximum context window at temperature=0 (except o3, where it is incompatible, and Qwen "thinking mode", where it is discouraged). Qwen is extended from 32,768 to 131,072 tokens with YaRN. Outputs are graded by an aligned GPT-4.1 judge.
- Refusals were rare: 69 of 194,480 LLM calls (0.035%), e.g. Claude Opus 4 sometimes returns empty output with stop_reason="refusal".
- Lower needle-question similarity makes performance degrade faster as input grows. Needle similarities range 0.445-0.775 (PG essays) and 0.521-0.829 (arXiv), each with <0.1 standard deviation across five embedding models.
- The drop is caused by input length, not by a hard needle-question pair: the pair is held fixed and only irrelevant content varies. Needle position (11 positions tested) made no notable difference.
- Even a single distractor lowers performance versus the needle-only baseline, and four distractors compound it. Distractors are non-uniform: distractor 3 hurts most, and distractors 2 and 3 appear most often in hallucinated answers.
- Claude models hallucinate least and tend to abstain ("no answer can be found"), especially Sonnet 4 and Opus 4. GPT models hallucinate most, giving confident but wrong answers.
- Needle-haystack similarity has a non-uniform effect: in the PG haystack, arXiv needles (less blended) do significantly better than PG needles; in the arXiv haystack the difference is minimal. Two topics are not enough for a general conclusion.

## 3. [[wiki/03-haystack-structure-and-longmemeval|Haystack Structure, LongMemEval and Repeated Words]]

**In one sentence:** Models do better when the haystack is shuffled than when it flows logically, do much worse on a full 113k-token chat history than on a ~300-token focused version of the same question, and even a trivial "repeat this text" task degrades as input and output grow.

## Key points
- Intuition says a needle should stand out more in coherent essays than in shuffled sentences, but the finding is the opposite: "structural coherence consistently hurts model performance."
- The shuffled-haystack advantage holds across all 18 models and all needle-haystack configurations.
- LongMemEval tests chat "memory": the model must retrieve the relevant parts of a history (retrieval) and then use them (reasoning). Irrelevant context forces both at once.
- The LongMemEval set has 306 prompts (38 removed as ambiguous or unanswerable) averaging ~113k tokens. The focused versions average ~300 tokens.
- All models score significantly higher on focused prompts than on full ones. Thinking modes help on both, but a gap remains even for the latest models with full reasoning.
- Claude models show the largest focused-vs-full gap, mostly because they abstain under ambiguity. Opus 4 and Sonnet 4 are the most conservative, and score lower on full prompts than older Claude models.
- In the repeated-words task (1090 variations per word combination, 25 to 10,000 words), performance degrades consistently across all models as length grows.
- Some models do not attempt the task (e.g. GPT-3.5 turbo refused 60.29% of tasks and was excluded; Opus 4 refused 2.89%). Sonnet 3.5 beats newer Claude models up to its 8192 output-token limit.

## 4. [[wiki/04-repeated-words-and-model-behaviors|Repeated Words and Model Behaviors]]

**In one sentence:** On the repeated-words task, every model family fails in its own way as input grows (refusals, random words, over- or under-generation), and the authors conclude that LLM performance is non-uniform across input lengths and that context engineering matters.

## Key points
- Opus 4 often makes an observation before deciding whether to proceed, then attempts or does not attempt; this typically starts from 2500 words. It sometimes refuses, citing copyright risk or inconsistencies in the repeated sequence.
- Position accuracy (is the unique word in the right place) is highest when the unique word is near the beginning of the sequence, especially as input length increases. GPT models show the same trend.
- As context grows, models often repeat the word until they hit the output token limit. This is measured as input minus output word count: positive = under-generated, negative = over-generated.
- GPT-4.1 has a 2.55% refusal rate, typically starting around 2500 words ("I'm sorry, but I can't help with that"). GPT-4 turbo has a local peak near 500 words: it over-generates at 50–250 words, is more accurate at 500, then under-generates.
- GPT-4.1 mini attempts all tasks but sometimes produces random words (e.g. "Golden Golden", "Gate Gate") on the "Golden Gate Bridge"/"Golden Gate Park" pair; GPT-4.1 nano occasionally outputs lowercase "san"s on "San Francisco"/"sf". GPT-4 Turbo has the most variable outputs in its family.
- Gemini models (all except 2.5 Flash on "apples"/"apple") generate random words not in the input, typically from 500–750 words. Variability: 2.5 Pro greatest, then 2.0 Flash, then 2.5 Flash.
- Qwen3-8B is the only Qwen model with non-attempts (4.21% of tasks), with random outputs from around 5000 words.
- The authors' limits: the task is simple, real use is harder (they expect even more degradation); they do not explain mechanisms. Conclusion: not just whether information is present matters, but how it is presented.

## 5. [[wiki/05-appendix-models-and-figures|Appendix: Models, Embeddings and Figure Index]]

**In one sentence:** This closing chunk is an appendix, not a conclusion: it states how an LLM judge prompt was tuned until it matched humans (alignment score > 0.99), lists the 18 models and 5 embedding models used, and indexes the result figures for needle-question similarity, distractors and repeated words.

## Key points
- The judge's alignment score is the proportion of human-model aligned judgements.
- The judge prompt is iterated on by manually inspecting misalignments; steps 2-4 repeat until the alignment score is above 0.99.
- 18 models were tested in total, but not every model is in every experiment because of context window or thinking_budget constraints.
- The models come from four vendors: Anthropic (5), OpenAI (7), Google (3) and Alibaba Qwen (3).
- Five embedding models were used, including jina-embeddings-v3 with input_type='text-matching' and voyage-3-large with input_type=None.
- Thinking and non-thinking modes of the same model are treated as separate entries in the needle-question similarity figures.
- One needle-haystack combination (PG essay haystack with arXiv needles) is the only case where models perform exceptionally well. The authors say this uniformity does not hold across the rest of the experiments.
- The chunk has no conclusion or citation text. It ends with site footer boilerplate (Product, Follow, Company, Legal links).

## The argument in five moves
1. Near-perfect Needle in a Haystack scores on million-token models suggest long context is solved, but NIAH only tests easy lexical retrieval, so Chroma designs controlled experiments that vary input length while holding task difficulty constant.
2. Even on these deliberately simple tasks, 18 models degrade as input grows, and they degrade faster when the needle is less similar to the question.
3. Distractors and needle-haystack similarity add non-uniform damage, and model families fail differently: Claude abstains, GPT hallucinates confidently.
4. Structure matters in a surprising way: shuffled haystacks beat coherent ones, and a full 113k-token chat history scores far below a ~300-token focused version of the same question.
5. Even blindly copying repeated words breaks down at length, with refusals, random words and over- or under-generation that differ by model family.
6. The authors conclude that performance is not uniform across input lengths, that how information is presented matters more than whether it is present, and that context engineering is needed.
7. The appendix backs this with a human-calibrated GPT-4.1 judge (alignment > 0.99), a roster of 18 models and 5 embedding models, and an index of the result figures.
