# Lesson 7 — Deep Dive 2: Effective prompting techniques

**Video:** [Effective prompting techniques](https://www.youtube.com/watch?v=2YCaBqP8muw) · 11:54
**Transcript:** [07-prompting-techniques.txt](../transcripts/07-prompting-techniques.txt)

## Framing

The longest video in the course, and the most practical — but note where it sits: **prompting is how
you apply description in practice**, not a separate discipline. "Clearly communicating what we want,
how we want it done, and how we want to interact with our assistant throughout the entire process."

Mental model: explaining a task to **a helpful new colleague who is eager to assist but needs clear
directions and expectation setting**.

Prompt engineering = designing effective instructions. It blends ordinary human communication skills
(be clear, give context, give examples) with a few AI-specific adjustments: being **more explicit**
about things a human would infer, respecting the **context window**, and sometimes using format the
machine processes easily.

## The six techniques

### 1. Give context
Be specific about **what** you want, **why**, and **who you are**.

- Weak: *"Tell me about climate change."*
- Better: *"Explain three major impacts of climate change on agriculture in tropical regions, with
  examples from the past decade."*
- Best: add the situation — *"I'm preparing for a job interview at an agricultural research lab in
  Indonesia. I have a degree in ecology but no specific knowledge of climate change. Write a summary
  of key concepts that would help me speak intelligently in the interview."*

The "why" and "who you are" are what people forget, and they change the answer more than the topic
wording does.

### 2. Show examples of what good looks like
Few-shot / n-shot prompting, in plain language: show the pattern you want.

```
Original: The quantum algorithm exhibits quadratic speedup.
Plain:    The new method solves problems roughly twice as fast as previous methods.

Original: The interface leverages intuitive design paradigms.
Plain:    The design is easy to understand and use.

Now convert this technical manual to plain language.
```

Two practical notes: **try without examples first** (modern models are often good enough), and make
your examples **cover the range** of cases you care about, not just one.

### 3. Specify output constraints
Format, length, language of code, even the colour of the buttons. Detailed example from the video: a
spec for a single-page portfolio site listing the sections, sticky responsive nav with hamburger menu,
sunset palette, dark/light toggle.

### 4. Break complex tasks into steps
Chain-of-thought prompting. Instead of "analyse this quarterly sales data", say: look through records
and identify top performers → compare with previous quarter → highlight unusual trends → suggest
reasons.

When is this needed? The course gives a good rule: **the more variance there is in how to do the task
well, and the more good execution depends on your domain experience, the more you should spell it
out.** Modern reasoning models often do this themselves; you can still steer it.

### 5. Ask it to think first
Give space to work through the problem *before* answering: *"Before answering, please think through
this problem carefully. Consider the different factors involved, potential constraints, and various
approaches before recommending the best solution."*

Important distinction: **think before acting**, not explain afterwards. Thinking first improves the
output; explaining afterwards only helps you audit it. (Though that audit value is real — you can see
where it went astray and fix your description.)

### 6. Define role, style or tone
*"Explain how rainbows form from the perspective of an experienced science teacher speaking to a
bright 10-year-old who's interested in science."* Or *"As a UX design expert, review this wireframe
and suggest three improvements focusing on navigation and accessibility."*

Useful for brainstorming and critique as well as output shaping.

## The secret weapon

**Ask the AI to improve your prompt.** When you don't know how to ask: *"I'm trying to get you to
help me with [goal]. I'm not sure how to phrase my request to get the best results. Can you help me
craft an effective prompt for this?"*

## Iteration is the method

Effective prompting is **iterative and experimental**. When a response isn't right:

- add specificity or context,
- supply examples of the desired output,
- break the task smaller,
- try a different technique or combination,
- ask for **variations** ("give me three different versions"),
- ask for a different **format** (e.g. an interactive artifact instead of a paragraph),
- **check confidence** ("how confident are you about this answer?"),
- or **reset the conversation** — sometimes a fresh start beats patching a derailed one.

## Patterns that consistently work

Start with a clear **task overview statement**; include format specs and examples; set explicit
constraints; give rich, relevant background; and state common mistakes to avoid.

## Common mistakes

- Assuming it can read your mind.
- Overloading one prompt or conversation with unrelated tasks.
- Being vague about what success looks like.
- Not giving feedback on previous responses.

## Exercise

Reflection: which of the six techniques would most improve your current work? Which would have saved
a recent disappointing interaction? How do these map onto the description competency? Optionally
re-run **Bad Prompt Makeover** from Lesson 6 with the six techniques armed.

## If you remember one thing

Prompt engineering changes; **good communication doesn't**. The six techniques are description in
work clothes — and the seventh is asking the model to write the prompt for you.
