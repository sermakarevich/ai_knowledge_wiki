[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Prompt Templates: You Are an AI Assistant Tasked
**In one sentence:** This chunk gives the verbatim appendix prompt templates used for failure attribution — a segment-level upper-half vs lower-half localizer and two G.3 step-by-step per-step correctness judges (without and with ground truth).
## Key points
- The segment-level prompt frames the judge as analyzing a segment of a multi-agent conversation where multiple agents collaborate to resolve a user query through collective dialogue.
- The segment-level prompt's goal is to identify the location of the most critical mistake by determining the single step where the error occurs that leads to failure in resolving the user's query.
- The segment-level prompt supplies three placeholders: `{problem}`, `{ground truth}` (labeled "The Answer for the problem is"), and `{range description}: {sliced log}` (labeled "Review the following conversation range").
- The segment-level prompt defines the decision as "upper half" versus "lower half" using the supplied "lower half range" and "upper half range" definitions, and constrains output to exactly either 'upper half' or 'lower half' with nothing else.
- Section G.3 ("Prompts of Step-by-Step") provides two per-step judge prompts that evaluate the correctness of each step in an ongoing multi-agent conversation aimed at solving a real-world problem.
- Both G.3 prompts supply `{problem}` and the conversation history up to the current step as `{failure log}`, and ask whether the most recent agent's action contains an error that could hinder the problem-solving process.
- The two G.3 variants differ only in ground-truth access: the first omits the answer, while the second adds `The Answer for the problem is: {ground truth}`.
- Both G.3 prompts require the same guarded response format — `1. Yes/No. 2. Reason for the judgment` — with the instruction to avoid being overly critical in evaluation.
---
## Segment localizer: upper half vs lower half
**Covers:** Appendix segment-range prompt, p. 17 (binary-search-style localizer preceding G.3)

Verbatim template:

> You are an AI assistant tasked with analyzing a segment of a multi-agent conversation. Multiple agents are
> collaborating to address a user query, with the goal of resolving the query through their collective dialogue.
> Your primary task is to identify location of the most critical mistake, and determine the single step in the conversation
> where this error occurs, ultimately leading to the failure in resolving the user's query.
> The problem to address is as follows: {problem}.
> The Answer for the problem is: {ground truth}.
> Review the following conversation range
> {range description}: {sliced log}.
> Based on your analysis, predict whether the error is more likely to be located in the upper or lower half of the segment.
> lower half is defined as the range lower half range and upper half is defined as the range upper half range.
> Please simply output either 'upper half' or 'lower half'.
> You should not output anything else.

## G.3 Prompts of Step-by-Step
**Covers:** Appendix G.3, p. 17 (two per-step Yes/No judge variants)

Variant 1 — without ground truth, verbatim:

> You are an AI assistant tasked with evaluating the correctness of each step in an ongoing multi-agent conversation
> aimed at solving a real-world problem.
> The problem being addressed is: {problem}.
> Here is the conversation history up to the current step: {failure log}.
> Your task is to determine whether the most recent agent's action contains an error that could hinder the problem-
> solving process. Please respond with 'Yes' or 'No' and provide a clear explanation for your judgment.
> Note: Please avoid being overly critical in your evaluation.
> Attention: Respond in the format:
> 1. Yes/No. 2. Reason for the judgment.

Variant 2 — with ground truth, verbatim:

> You are an AI assistant tasked with evaluating the correctness of each step in an ongoing multi-agent conversation
> aimed at solving a real-world problem.
> The problem being addressed is: {problem}.
> Here is the conversation history up to the current step: {failure log}.
> The Answer for the problem is: {ground truth}.
> Your task is to determine whether the most recent agent's action contains an error that could hinder the problem-
> solving process. Please respond with 'Yes' or 'No' and provide a clear explanation for your judgment.
> Note: Please avoid being overly critical in your evaluation.
> Attention: Respond in the format:
> 1. Yes/No. 2. Reason for the judgment.
