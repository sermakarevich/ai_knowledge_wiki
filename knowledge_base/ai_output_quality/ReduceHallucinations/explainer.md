> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Reduce hallucinations - Claude Platform Docs — In Plain Language

## What is this about?

AI models like Claude sometimes say things that are not true. They can state a wrong fact with full confidence, or write something that does not match the document you gave them. This is called a **hallucination**.

This page from the Claude Platform Docs is a short how-to guide. It gives you a set of habits and prompt tricks that make Claude invent less. The guide splits them into two groups:

- **Basic strategies** that are cheap and work in almost any prompt.
- **Advanced techniques** that you add when an answer still looks wrong.

Think of it like working with a very eager new colleague. They want to be helpful, so they sometimes fill gaps with a guess. The guide shows how to manage that.

## Why does it matter?

- A confident wrong answer is worse than "I'm not sure". People act on it.
- The guide says hallucinations can hurt the reliability of AI solutions, **even in the most advanced models**. A better model does not remove the need for these habits.
- Many real jobs depend on facts: reviewing a merger report, checking a privacy policy, writing a press release. One invented number or claim can cause legal, financial or reputation damage.
- Most of the fixes cost almost nothing. They are a few extra sentences in a prompt. The payoff is large compared with the effort.

## How does it work?

### Basic strategies

**1. Give permission to say "I don't know."**
By default a model feels pushed to answer. If you tell it that "I don't have enough information to confidently assess this" is an acceptable reply, it can admit a gap instead of filling it. The guide says this can drastically reduce false information.

**2. Quote first, then answer (for long documents).**
For documents longer than about 20,000 tokens (roughly 15,000 words), ask Claude to do two steps:
1. Copy out the exact word-for-word quotes that matter for the task. If there are none, it says "No relevant quotes found."
2. Write the analysis using only those quotes, referring to them by number.

This works because Claude is looking at real text on the page, not at its memory of what the document probably said.

**3. Make every claim checkable.**
Ask Claude to attach a quote or source to each claim. You can also run a second pass: for each claim, find a supporting quote. If none exists, **remove the claim** and mark the gap with empty `[]` brackets. Unsupported statements get cut instead of slipping through.

### Advanced techniques

| Technique | Plain idea |
|---|---|
| Review the thinking | Turn on thinking with `display: "summarized"`. When an answer looks wrong, read the reasoning to find the faulty step or assumption. |
| Best-of-N | Ask the same question several times. If the answers disagree, treat the disputed parts with suspicion. |
| Iterative refinement | Feed an answer back in and ask Claude to verify or expand its earlier statements. Contradictions show up. |
| Restrict outside knowledge | Tell Claude to use only the documents you provided, not what it learned in training. |

### The logic in one line

Let the model admit gaps, tie it to real text, check its work, and shut the door on guessing from memory.

## Where can this be used?

The guide gives three worked examples. They map well to everyday jobs:

| Situation | What the prompt does |
|---|---|
| **Merger and acquisition report review.** Claude acts as an advisor looking at financial projections, integration risks and regulatory hurdles. | Allows "I don't have enough information" when the report is silent. |
| **Data privacy policy audit (GDPR and CCPA).** Claude acts as a Data Protection Officer. | Extracts exact quotes first, then judges compliance using only those quotes. |
| **Press release for a product launch.** | Uses only the supplied product briefs and market reports. Each claim must have a supporting quote, or it is deleted. |

Other places the same ideas fit:

- Summarizing contracts, reports or research papers.
- Answering customer questions from a company knowledge base.
- Any workflow where a person later needs to audit where each statement came from.
- Quality checks on important outputs, using best-of-N to spot shaky answers.

## Conclusions & takeaways

- Hallucination means text that is wrong or does not match the given context. It can happen with any model.
- The cheapest fix is permission: allow "I don't know".
- For long documents, pull out quotes first and analyze only those.
- Require a quote or source for each claim, and retract claims with no support.
- If an answer still looks off, read the summarized thinking, compare several runs, or refine in rounds.
- Tell Claude to rely only on the documents you supplied when outside knowledge is not wanted.
- These steps lower the risk. They do not make it zero, so keep a human check for high-stakes work.

A useful starting point: copy the "allow I don't know" sentence and the "quote first" pattern into your next document-analysis prompt, and see how the answers change.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Hallucination | The model states something false or unsupported by the provided text, often sounding sure of itself. |
| Grounding | Tying an answer to real source text so it is not made up from memory. |
| Token | A small chunk of text (about three-quarters of a word) that models use to measure length. |
| Direct quote | An exact, word-for-word copy from the source document. |
| Citation | A pointer showing which quote or source supports a claim. |
| Retract | Take back a claim, here by deleting it when no support is found. |
| Chain-of-thought | The step-by-step reasoning the model writes while working toward an answer. |
| Thinking (`display: "summarized"`) | A setting that shows a short summary of the model's reasoning so you can review it. |
| Best-of-N | Running the same prompt N times and comparing the answers for disagreements. |
| Iterative refinement | Improving an answer in rounds by feeding it back with follow-up prompts. |
| External knowledge | Facts the model learned in training rather than from your documents. |
