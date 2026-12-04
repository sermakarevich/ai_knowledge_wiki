> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Context Rot: How Increasing Input Tokens Impacts LLM Performance | Chroma — In Plain Language

## What is this about?

Modern AI models can now read a million tokens at once. That is roughly several long books in one request. Vendors prove this with a famous test called "Needle in a Haystack": hide one sentence in a huge pile of unrelated text and ask the model to find it. Models score almost perfectly.

Chroma (a vector database company) says this test is too easy. It only checks whether the model can spot an exact matching phrase. Real work, such as answering questions, summarizing, or running an agent, is harder than that.

So the researchers built a fairer test. They kept the task equally hard and changed only one thing: how much text surrounds it. They tested 18 models from Anthropic, OpenAI, Google and Alibaba (Qwen).

Their finding: **the longer the input, the worse the answers get, even on very simple tasks.** They call this "context rot".

## Why does it matter?

- Many people assume "a bigger context window means I can paste everything in." This study says that is risky.
- A model that scores 100% on a benchmark may still fail on your real task once the prompt is long.
- If you build chatbots with memory, agents, or search-based assistants (RAG), you decide what goes into the prompt. This is a quality problem, and also a cost problem, because longer prompts cost more.
- The authors expect real tasks to be harder than their simple ones, so the damage in practice may be larger.

## How does it work?

**The idea.** Take a simple task, keep it fixed, and grow only the amount of unrelated text around it. Any drop in accuracy is then caused by length, not by a harder question.

**The experiments:**

1. **Needle and question similarity.** If the hidden fact is worded very differently from the question (it needs a little reasoning to connect), accuracy falls faster as text grows. The position of the needle did not matter much.
2. **Distractors.** These are sentences on the same topic that do not quite answer the question. Even one distractor lowers accuracy, and four make it worse. Some distractors hurt more than others.
3. **Needle and haystack similarity.** Whether the needle "blends in" with the surrounding text had no consistent effect. Two topics were tested, which is too few for firm conclusions.
4. **Haystack structure.** The surprise: models did *better* when the surrounding sentences were shuffled randomly than when they formed a logical essay. Coherent text hurt.
5. **Chat memory (LongMemEval).** The same question was asked two ways: with only the relevant ~300 tokens, or buried in a ~113,000-token chat history. All models did much worse on the long version. Turning on "thinking" modes helped, but a gap remained.
6. **Repeated words.** The task was just to copy a long list of repeated words with one different word in it. Models still broke down as length grew.

**Models fail in different ways:**

| Family | Typical failure |
|---|---|
| Claude | Most cautious. It often says "I can't find an answer" instead of guessing |
| GPT | Confident but wrong answers; some refusals (GPT-4.1 refused about 2.55% of repeated-word tasks) |
| Gemini | Starts producing random words that were not in the input |
| Qwen | Mostly fine, but Qwen3-8B produced random output at long lengths |

**How answers were graded.** A GPT-4.1 judge was tuned until it agreed with human graders more than 99% of the time. Refusals were rare overall (69 of 194,480 calls).

**Caveat.** The authors do not explain *why* this happens inside the model. They only measure it.

## Where can this be used?

- **Prompt and RAG design:** retrieve and send only the few passages that matter, not the whole document set.
- **Chat assistants with memory:** store and look up memories, rather than replaying the whole history every turn.
- **Agents:** trim or summarize old tool output and old steps so the working context stays small.
- **Model evaluation:** test your own task at several input lengths, rather than trusting a single-length benchmark or NIAH score.
- **Choosing a model:** check how it behaves when unsure. A model that abstains and a model that bluffs need different safeguards.
- **Cost control:** shorter, cleaner prompts are cheaper and may give better answers.

## Conclusions & takeaways

1. A large context window is not the same as reliable use of that window.
2. Accuracy drops as input grows, on all 18 models tested, even for easy tasks.
3. What you put in matters as much as whether the answer is in there. Distractors and structure change results.
4. Focused input beats full input: about 300 relevant tokens beat 113,000 mixed tokens on the same question.
5. Each model family fails in its own style, so test the model you actually use.
6. The practical lesson is "context engineering": decide carefully what the model sees.
7. Limits: simple synthetic tasks, no mechanism explained, and some results (like needle-haystack similarity) are inconclusive.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context window | The maximum amount of text a model can read in one request |
| Token | A small chunk of text, about three-quarters of a word |
| Context rot | Answers getting worse as the input gets longer |
| Needle in a Haystack (NIAH) | A test that hides one fact in a lot of filler and asks the model to find it |
| Distractor | Text on the same topic that looks relevant but does not answer the question |
| Hallucination | A confident answer that is made up or wrong |
| Abstention | The model declining to answer, for example "no answer can be found" |
| Embedding / cosine similarity | A way to turn text into numbers and score how close two pieces of text are in meaning |
| LLM judge | An AI model used to grade other models' answers |
| Context engineering | Choosing, trimming and ordering what goes into the prompt |
| RAG | Retrieval-augmented generation: fetch relevant documents first, then give them to the model |
