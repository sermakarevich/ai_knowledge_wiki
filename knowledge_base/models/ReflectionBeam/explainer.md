> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Introducing Beam: Reflection’s 501B open-weight model — Reflection — In Plain Language

## What is this about?

Reflection, an AI lab, has announced **Beam**, its first "open-weight" model. Open-weight means the trained model files will be shared, so others can download, run and adapt it.

- Beam is very large: 501 billion internal settings (parameters). But for each word it produces, it only uses 23 billion of them.
- It is built mainly for writing code, step-by-step reasoning and "agentic" work, where the AI uses tools and carries out multi-step tasks on its own.
- It is not the top open model. Reflection says it is competitive with GLM 5.2, close to Qwen 3.8-Max on coding and agent tasks, and behind Kimi K3 on raw ability.
- Its selling point is efficiency. On hard reasoning tests it scores about the same as GLM-5.2 while using 3–4 times less computing at answer time.
- The weights, a technical report and a model card are promised "later this month". Right now the model is in final safety testing and there is an early-access waitlist.

## Why does it matter?

- **Cheaper to run.** Most of the cost of an AI product is paying for answers. A model that reaches similar quality with far less computing is a cheaper "workhorse" for companies.
- **Open and permissive.** The weights are planned under the Apache 2.0 license, which allows broad commercial use. Reflection also says it will open-source its internal safety tests, so others can check the model against the same standard.
- **A Western open-weight option.** Reflection frames Beam as pushing the Western open-weight frontier, where several strong open models come from other places.
- **A recipe, not just a model.** The post describes in unusual detail how the model was trained. That helps others judge how real the claims are, and learn from them.
- **A caution.** These are the lab's own numbers, announced before the weights are out. The efficiency comparison is a rough estimate (active parameters times average tokens generated). It leaves out costs like reading the prompt and running the servers. Independent checks will matter once the weights are public.

## How does it work?

Think of it in four layers, from the bottom up.

**1. Pretraining: learning from a huge library.**
- Beam read 23.8 trillion pieces of text ("tokens"), from the web, public sources and licensed data.
- About 95% of raw internet text was thrown away as low quality or duplicated. Code and technical documents got special care.
- It ran on 6,144 top-end NVIDIA GPUs in under four weeks. The team reports no big instabilities, and 92.3% of the time was spent on useful training.
- The model is a "Mixture of Experts" (MoE): many small specialist blocks, with only a few switched on for each token. The team kept the load even, so the busiest expert did only 1.04 times the average work.

**2. Midtraining: getting ready for practice.**
- A middle stage taught knowledge, reasoning and tool use, and stretched the usable memory to 1 million tokens. It used code repositories, long tasks and long documents.
- The goal was to give the next stage a strong starting point.

**3. Reinforcement learning (RL): learning by doing.**
- RL means the model tries tasks, gets a score for the result, and improves. Beam did more than 100 million attempts on about one million practice environments (coding, terminal use, math and science, web search, tools).
- The team says progress did not flatten out. They also say that sloppy or broken tasks did cause plateaus, so they filtered tasks hard for difficulty and quality.
- The training system was "fully asynchronous". Attempts, scoring and learning all run at once without waiting for each other. It handled about 110,000 attempts at a time. New model versions reached the fleet in about 12 seconds. Server failures cost only 0.02% of capacity.
- Because attempts are long, some are based on an older version of the model, in one case 107 versions behind. New algorithms keep learning stable anyway.
- Checks guard against cheating. Independent judges re-screen passing answers to catch tricks that fool the automatic grader.

**4. Efficient reasoning and safety.**
- A length penalty first taught Beam to solve tasks with fewer words, and later to spend more words where it pays off. Users get a "reasoning effort" dial: low for short answers, high for hard problems.
- Skills spread beyond what was trained. Browsing got better with no browsing tasks in training, and Beam learned on its own to ask other AI models for help and to use OCR to read documents.
- For safety, a second model was trained just on the principles Beam should follow. Then the two models were merged into one by a method called multi-teacher on-policy distillation.
- The principles come in three tiers: rules never to break, qualities to keep up (accuracy, honesty about uncertainty), and a default style (direct, thorough, proactive).
- Safety training was adversarial: attackers' prompts that worked were fed back into the next round of training. The aim was to cut both harmful answers and needless refusals.

## Where can this be used?

- **Coding assistants and software agents.** Fixing bugs in real code bases, working in a terminal, and writing and running programs. Beam scored 80.9 on SWE-Bench Verified and 80.1 on Terminal-Bench 2.1.
- **Enterprise workhorse jobs.** Many daily tasks where a lower per-answer cost matters more than the very top score.
- **Tool and web agents.** Calling tools, searching and browsing, though the tables show it trails the leaders on several of these tests.
- **Self-hosting and tuning.** Companies that want a model they control can run and fine-tune it. In one demo it wrote a notebook that raised a small Gemma model's held-out accuracy on a text-to-SQL task by 66.5%.
- **Demos shown.** A 3D browser game, a live New York subway map built from public data, and a world-map task where it scored 95.5%.
- **Limits.** Beam is text-only, although it can use other kinds of data when they are turned into text.

## Conclusions & takeaways

- Beam is a strong, efficient open model. It is not the strongest. Its pitch is more intelligence per token, not the top score.
- Much of the result comes from scale and plumbing: huge numbers of high-quality practice tasks, fast and fault-tolerant training systems, and careful data cleaning.
- Task quality mattered more than quantity. Reflection says compromises there caused plateaus.
- RL on a few skills spilled over into others, such as browsing. This is a useful sign for people building agents.
- Safety is built in through training. The team also claims it can forecast RL gains in advance (correlation 0.79, against 0.46 for a simpler method), which speeds up tuning.
- Most claims cannot be checked yet. Wait for the weights, the report and independent tests before relying on it.
- Reflection calls Beam the first in a series, with more models already in training.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Open-weight | The trained model files are shared so anyone can run them. The training data and code may not be. |
| Parameters (501B / 23B active) | The model's adjustable settings. Total is its size, and active is how many are used for each token. |
| Mixture of Experts (MoE) | A design with many specialist blocks, where only a few work on each token. This saves computing. |
| Token | A small piece of text, roughly a word or part of a word. |
| Reinforcement learning (RL) | Learning by trying tasks and being scored, instead of copying examples. |
| Rollout | One full attempt at a task, which is scored afterwards. |
| Sandbox | A safe, isolated computer where the model can run code and tools without risk. |
| Asynchronous training | Generating attempts and learning from them at the same time, without waiting for each other. |
| Inference compute | The computing spent when the model answers a question, as opposed to training it. |
| Reasoning effort | A user setting that trades answer length and cost against depth of thought. |
| Distillation (MOPD) | Merging what several "teacher" models know into one model. |
| Deliberative alignment | Teaching a model to think through its safety rules while reasoning. |
