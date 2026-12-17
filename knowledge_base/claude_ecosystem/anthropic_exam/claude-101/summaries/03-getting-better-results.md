# Lesson 3 — Getting better results

**Video:** [Data analysis with AI](https://www.youtube.com/watch?v=Zzn-g8lvLMA) · 7:10 · [transcript](../transcripts/03-getting-better-results.txt)
[Lesson text](../lessons/03-getting-better-results.md)

## The troubleshooting table

Worth memorising, because these five failures cover most real frustration:

| Symptom | What's really happening | Fix |
|---|---|---|
| **Too generic** | Not enough context about *your* situation | Add audience, role, constraints. Not "write an email about the delay" but "…to our enterprise client, second delay in a row, they've been patient, professional but apologetic" |
| **Too long / too short** | It's guessing at length | Be explicit: "two paragraphs", "under 100 words", "comprehensive, length isn't a concern" |
| **Wrong format** | It understood *what*, not *how to present it* | Show an example, or describe the structure: "bullet points with bold headers" |
| **Confident but wrong** | Hallucination, especially on specific facts and niche topics | Verify independently for high-stakes work; ask for sources or confidence; enable web search |
| **Wrong tone** | It defaults to helpful-and-professional | Describe the tone in plain words, or give a sample of the style you want |

## The iteration mindset

The reframe: **your first prompt is the opening of a conversation, not a one-shot request.** Good
users treat drafts as starting points, give *specific* feedback ("cut the first two paragraphs, make
the conclusion action-oriented" beats "make it shorter"), and know when to abandon a thread and start
a fresh chat.

## The 4Ds, in product terms

This lesson introduces the AI Fluency framework explicitly — and links each competency to what
you've been doing:

- **Delegation** — what work goes to humans, what to AI, and how to split it.
- **Description** — communicating: outputs, process, behaviour. *The Lesson 2 prompt formula lives
  here.*
- **Discernment** — critically evaluating output, process, behaviour, interaction. *The troubleshooting
  table lives here.*
- **Diligence** — responsibility, transparency, accountability.

## Evals: how do you know Claude is good at *your* job?

The most practically useful idea in the lesson. "Evals" sounds like ML engineering; here it's a
afternoon exercise:

1. **Gather 5–10 examples** of a task you do regularly — emails, reports, analyses you've already
   done.
2. **Write test prompts** that would generate similar output, including the context you'd naturally
   have.
3. **Compare** Claude's output to your examples: does it capture the key information? Is the tone
   right? What's missing?
4. **Refine** your prompts, add examples, or conclude that this task needs human review.

## The delegation–diligence loop (video)

The video makes that concrete with Rio, a program director who analyses attendance vs. job-placement
data every quarter:

- He picks the task, then uses **last quarter's data whose answer he already knows** as a test case.
- He asks Claude to reproduce the analysis, then checks the output against his own results and notes
  where the reasoning went wrong.
- First pass: Claude finds the attendance/placement correlation but **misses the combined
  housing-assistance programme** — a context gap, fixed by better description.
- Then he pushes further (cohort analysis by enrolment date) and discovers a real **capability gap**:
  without enrolment dates in the data, Claude will infer them, which he doesn't want.

The generalisable procedure:

> Pick a task → find historical data where you know the right answer → have Claude reproduce it →
> compare product, process and performance → refine or conclude "don't delegate this" → then reuse the
> validated approach on new data with continued diligence.

And if you're not confident enough in the data to spot gaps yourself: use Claude as the analyst, but
keep asking for explanations until you can follow the process.

## If you remember one thing

Test on work where you already know the answer. That's how you earn the right to trust it on work
where you don't.
