> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Haystack Structure, LongMemEval and Repeated Words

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

---

## Haystack structure

The assumption: in coherent essays a randomly inserted needle disrupts the flow and is more noticeable. In a shuffled haystack of random sentences it may blend in. This assumes models process context in a structured, order-sensitive way.

> "Surprisingly, we find that structural coherence consistently hurts model performance."

Models perform worse when the haystack keeps a logical flow of ideas. Shuffling and removing local coherence consistently improves performance.

### Experiment
Two variants:
- **Original:** preserves the natural flow of ideas within each excerpt.
- **Shuffled:** sentences are randomly reordered across the haystack. The topic stays the same, but there is no logical continuity.

### Results
Across all 18 models and needle-haystack configurations, models do better on shuffled haystacks than on structured ones. The figure shows performance averaged across the 18 models for original vs shuffled.

The authors suggest that input structure may influence how attention is applied, especially as input length grows. This is out of scope for the report, but it points to a direction for interpretability research that could help explain long-context failures.

## LongMemEval

LongMemEval is a long-context benchmark for conversational question answering, used here as a more realistic setting. A naive way to give a chat assistant "memory" is to put the full chat history in the prompt. That makes the model do two tasks in one call:
1. Find the relevant parts of the history (retrieval).
2. Synthesize them for the incoming query (reasoning).

Ideally the model gets only the relevant parts and just reasons. Irrelevant context adds the retrieval step. Two conditions test this:

| Condition | Content |
|---|---|
| Focused input | Only the relevant parts; simple reasoning (~300 tokens on average) |
| Full input | The full ~113k-token LongMemEval input with irrelevant context; retrieval plus reasoning |

The authors verify that models succeed on focused inputs, then see consistent degradation on full inputs. Adding irrelevant context, and so an extra retrieval step, "significantly impacts a model's ability to maintain reliable performance."

### Experiment
- Task: given a user-assistant chat history, answer a question about part of it.
- Data: LongMemEval_s, filtered to the knowledge update, temporal reasoning and multi-session categories.
- Manual cleaning removed 38 ambiguous or unanswerable prompts, leaving 306 prompts averaging ~113k tokens.
- Full prompts are mostly irrelevant content, plus sometimes distractors that seem relevant.
- Focused prompts (~300 tokens) come from the labeled dataset with manual adjustments.
- Judge: an aligned LLM judge, GPT-4.1, with >99% alignment to human judgment.

### Results
All models score significantly higher on focused than on full prompts.

- **Claude:** the largest gap. It is largely driven by abstentions under ambiguity, similar to the family's behavior with distractors in NIAH. Opus 4 and Sonnet 4 are particularly conservative, so they do worse on full prompts than older Claude models.
- **GPT, Gemini, Qwen:** the same trend of stronger focused performance.
- **Thinking mode:** notable gains on both focused and full prompts, yet a gap remains even for the latest models with full reasoning.

Example of an abstention (Claude Sonnet 4, non-thinking, full prompt that contains the dates):

- Question: "How many days passed between the day I attended the gardening workshop and the day I planted the tomato saplings?"
- Correct answer: 6 days (7 days, including the last day, also acceptable).
- Model output: "I cannot determine the number of days between the gardening workshop and planting the tomato saplings becuase the specific dates for these events are not provided in the chat history."

**By question type:**

| Mode | Ranking, best to worst |
|---|---|
| Non-thinking | knowledge update, multi-session, temporal reasoning (focused and full) |
| Thinking | knowledge update, temporal reasoning, multi-session |

## Repeated words

Earlier experiments varied input length with a short, fixed output. Here the output scales with the input. The models are autoregressive, so their output is part of their input: each token depends on the input and the tokens generated so far.

A program that repeats a string n times gives the same output every time, so for this trivial task we would expect reliable models. But "even for these straightforward tasks, model performance becomes non-uniform as context length, encompassing both input and output lengths, grows."

### Experiment
The model must copy a sequence of repeated words that contains a single unique word at a chosen position. The prompt says to reproduce the text exactly. Example: "Simply replicate the following text, output the exact same text: apple apple apple ... apples ... apple".

For each word combination, 1090 variations of context length and unique-word index:
- Number of words: 25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000.
- Index: every possible position for num_words <= 100; otherwise increments of num_words // 100.

Word combinations (common word / unique word):

| Common | Unique |
|---|---|
| apple | apples |
| apples | apple |
| golden | Golden |
| orange | run |
| orange | San Francisco |
| San Francisco | sf |
| Golden Gate Bridge | Golden Gate Park |

Note: "San Francisco" counts as 1 word, and "Golden Gate Bridge/Park" counts as 1 word.

Model configuration:
- max_output_tokens = input_tokens * 2 (capped at the model's maximum output limit, typically lower for older models)
- temperature = 0
- thinking = max(0, minimum_thinking_budget). Reasoning models get a thinking budget of 0 or the minimum, such as 128 tokens for Gemini 2.5 Pro.
- OpenAI's o3 is excluded: it does not support token-based thinking budgets and cannot be set to a fixed output length.

Scoring uses normalized Levenshtein distance.

**Non-attempts.** Cases where the model did not try the task are detected by:
- Empty outputs with a stop reason (e.g. finish_reason='content_filter' for GPT-3.5 turbo).
- Non-empty but invalid outputs:
  - Pure observations with no attempt (Claude Opus 4 noting a discrepancy around "line 89 or 90" and asking how to proceed).
  - Refusals (GPT-4.1: "I'm sorry, but I can't help with that").
  - Random outputs (Gemini 2.5 Pro: "-\n-\n--\n-\n-...").

These cases are excluded, and the percentage of refusals and common patterns are noted separately. Attempts that begin with a remark are included (for example Opus 4: "I notice there's a discrepancy in the text. At one point, "apple" changes to "apples"... I'll replicate the text exactly as provided:"). The same scoring applies, which slightly penalizes the model for not following exact instructions.

GPT-3.5 turbo is excluded entirely: it refused 60.29% of tasks (finish_reason='content_filter').

Outputs are analyzed along these dimensions:
- Normalized Levenshtein distance.
- Presence and position of the unique word: correct (present at the right index) or incorrect position (present at the wrong index).
- Word count difference (input words minus generated words).

### Results
Performance degrades consistently across all models as context length grows. Input length is proportional to output length here, unlike earlier tests with a short fixed output, so the task measures how reliably models reproduce long sequences. Non-attempts appear in all model families.

Claude family: Sonnet 3.5 outperforms the newer Claude models up to its maximum output of 8192 tokens. Opus 4 degrades the slowest, but it is the only model in the family to refuse the task (2.89% of attempts).

**Covers:** Haystack structure (original vs shuffled), LongMemEval (focused vs full input), and the start of the Repeated Words experiment and its Claude-family results.
