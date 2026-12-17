# AI Fluency: Framework & Foundations — course summary

*Two pages. Everything else in this folder is detail.*

---

## The idea

Most AI training teaches **tactics**: the ten best prompts, which button to press, which model to
use. Tactics rot — the models change and last month's magic prompt stops working.

This course teaches **competencies** instead: four durable skills that hold up as the technology
moves. The authors are Prof. Rick Dakan (Ringling College of Art and Design) and Prof. Joseph
Feller (University College Cork), working with Anthropic. They call the result the **AI Fluency
Framework**.

> **AI fluency** = the ability to engage with AI systems in ways that are **effective, efficient,
> ethical, and safe**.

Notice what is *not* in the definition: knowing how AI works, being able to code, or being a power
user. Fluency is about the quality of the collaboration, not the sophistication of the operator.

## Three ways we work with AI

Before the four competencies, the course names three modes of interaction. They are not a ladder —
none is "better", and a single project can use all three.

| Mode | What happens | Example | Good when |
|---|---|---|---|
| **Automation** | AI executes a specific task on your instruction | "Summarise this document", "draft this email", "make this image" | You know exactly what the finished thing looks like |
| **Augmentation** | You and AI think and work *together* | Bouncing ideas for a character, working through an architecture problem | The answer isn't obvious and you need to explore |
| **Agency** | AI acts on your behalf, independently | An assistant that triages your inbox and drafts replies; a dynamic game character | You're setting a vision and letting it operate within it |

The mental shift: **AI is not just a tool**. It can be a tool, a medium, a partner, a co-creator —
sometimes all at once. The course argues that **augmentation and agency** are where AI's unique
value shows up; most people stop at automation and never find out.

## The 4Ds

### 1. Delegation — *what work, by whom*
Deciding what you do yourself, what AI does, and what you do together. Three parts:

- **Problem awareness** — you can state your goal and see what work it actually takes.
- **Platform awareness** — you know what your AI options can and cannot do.
- **Task delegation** — you split the work deliberately.

> The cornerstone of delegation isn't about AI at all — it's **your own expertise**. If you can't
> define what "good" looks like, no model will get you there. "The most effective AI collaborators
> are experts in their fields first and AI delegators second."

### 2. Description — *how you ask*
Communicating intent well enough that the AI can act on it. Three parts:

- **Product description** — *what* you want: output, format, length, audience, style.
- **Process description** — *how* to approach it: methods, steps, order, sources, "the way I'd do it".
- **Performance description** — *how to behave while working*: terse or thorough, challenge me or
  follow me, explain your reasoning or just give the answer.

Description is not "prompt engineering". It is closer to briefing a capable new colleague: the
prompt is one move inside an ongoing conversation. **AI can't read your mind** — anything you would
normally let a human infer, you have to say out loud.

### 3. Discernment — *how you judge what comes back*
Your quality control. The mirror image of description. Three parts:

- **Product discernment** — is the output accurate, appropriate, coherent, useful?
- **Process discernment** — did it reason well? Logical errors, tunnel vision on one detail,
  circular reasoning, quietly reintroducing ideas you already rejected?
- **Performance discernment** — is the *interaction* working? Too many questions, too terse, ignoring
  your feedback, inefficient?

Discernment requires **domain expertise plus knowledge of AI's failure modes**. It is also not just
judging — it is **feeding back**: name the problem, say why it's a problem, propose a fix, revise
your description. Sometimes the real answer is that your *delegation* was wrong: wrong tool, wrong
approach.

### 4. Diligence — *how you stay responsible*
The ethical and safety layer — the one the other three don't cover. Three parts:

- **Creation diligence** — being deliberate about which system you use and what you put into it:
  how is it trained, who sees my data, does my organisation allow this, does it fit my values?
- **Transparency diligence** — being open about AI's role with everyone who needs to know.
- **Deployment diligence** — owning the output. You, not the model, are answerable for accuracy,
  bias, rights and appropriateness.

The course's analogy: driving isn't only about getting from A to B efficiently; you also follow the
rules and watch how you affect everyone else on the road.

## The loop

Description and discernment are not steps, they are a **cycle**: describe → judge → refine the
description → judge again. Most real work with AI is many small turns of this loop. Quality comes
from the loop, not from a perfect opening prompt.

The course pushes this further with the **project arc**: plan a real project and delegate its tasks
(Lesson 5) → execute it through description–discernment loops (Lesson 9) → write a diligence
statement about it (Lesson 10) → build a personal AI policy (Lesson 11). By the end you have done
the whole framework on something you actually care about, not on a toy example.

## Technical grounding (Deep Dive 1)

Enough to reason about *why* the 4Ds exist:

- **Generative** AI creates new content; older AI mostly classified or predicted.
- LLMs are "large" because of billions of parameters, and "language" because they are trained to
  predict text. Three things converged: the **transformer** architecture (2017), **vast data**, and
  **massive compute** — producing **scaling laws**, where bigger models got predictably better and
  started showing **emergent** abilities nobody programmed.
- **Pre-training** learns statistical patterns in text; **fine-tuning** (with human feedback and
  reinforcement learning) makes the model helpful, honest and harmless.
- It is **not** a database lookup. It generates what statistically follows from your prompt.

**Strengths:** language craft, summarising, translating, explaining across domains, switching tasks
without retraining, holding a conversation thread, and (with tools) searching the web or reading
files.

**Limitations:** a **knowledge cutoff**; **hallucination** (confident, plausible, wrong); a finite
**context window** (working memory, oldest content falls out first); **non-determinism** (same
question, different answer — tunable via *temperature*); historical weakness in multi-step reasoning
(partly addressed by newer extended-thinking models); and no access to data or tools it hasn't been
given.

The honest conclusion: **combine complementary strengths.** Humans bring judgement, creativity,
ethics and accountability; AI brings speed, scale, pattern recognition and tireless processing.

## Six prompting techniques (Deep Dive 2)

Practical form of description — useful, but explicitly *not* the point of the course:

1. **Give context** — what you want, *why*, who you are, how you'll use it.
2. **Show examples** — one or a few examples of "good" (few-shot prompting); cover the range.
3. **Specify output constraints** — format, length, language, structure.
4. **Break complex tasks into steps** — chain-of-thought style; more important the more the "right
   way" depends on your expertise.
5. **Ask it to think first** — before answering, not as an explanation afterwards.
6. **Define role, style or tone** — "explain like an experienced science teacher talking to a
   curious 10-year-old".

Plus the highest-leverage move: **ask the AI to improve your prompt**. And when a conversation has
gone bad, don't patch it — **start fresh**.

## What the course is really saying

- Your expertise is the foundation, not the thing AI replaces.
- The bottleneck is usually communication and judgement, not model capability.
- Do not automate too early: do the work *with* AI first, learn the shape of it, then hand it over.
- Transparency and accountability are not paperwork; they are what keeps the collaboration
  trustworthy.
- Fluency is a practice, not a certificate. "The goal isn't perfection" — it's awareness, commitment
  and intentionality.

## Where to go next in this folder

- `summaries/4d-quick-reference.md` — the definitions and distinctions, on one page.
- `summaries/01-…` to `11-…` — per-lesson summaries with the examples and exercises.
- `summaries/final-assessment-answers.md` — the course's own 10 questions, answered and explained.
- `transcripts/` and `lessons/` — the raw material if you want the detail.
