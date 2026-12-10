> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Logging Traces

**In one sentence:** Log your LLM traces, remove all friction from reading and labeling them (ideally with a small custom viewer), align an LLM judge with human labels, and then reuse the same eval infrastructure for A/B tests, fine-tuning data and debugging.

## Key points
- A trace is a logical grouping of logs (a user session or a request flow); for LLMs it usually means a conversation: user message, AI response, next user message.
- Rechat used LangSmith (fed automatically by LangChain) to log and read traces; whatever tool you pick must do searching, filtering and reading traces well, and some tools get these basics wrong.
- Remove all friction from looking at data: build a domain-specific viewer (Gradio, Streamlit, Panel or Shiny, under a day) that puts tool/scenario, synthetic-vs-real origin, filters and CRM/trace links on one screen.
- Label examples as good/bad (binary) first; scores and granular ratings are more onerous to manage. Start by reading traces from ALL test cases plus user traces, and sample less over time ("no free lunch").
- LLM-based evaluation must be aligned with a human: track model-human correlation, collect critiques, and iterate on the judge mainly by prompt engineering. Use the most powerful model you can afford, and keep a mini-eval system for the judge.
- Raw agreement is only OK on balanced data (about 50% failures in the example); in general measure precision and recall separately.
- Level 3 is A/B testing, suitable for mature products. Evaluating RAG sub-components is out of scope (see Jason Liu).
- An eval system gives fine-tuning data and debugging for free: filter synthetic data with Level 1/2 tests and the critique model, and reuse the trace database, assertions and log search to find root causes.

---

## Logging Traces
- A trace has long existed in software engineering as a log of a sequence of events, "a logical grouping of logs". In LLM work it often means a conversation.
- Solutions exist (footnote: arize, human loop, openllmetry, honeyhive). Rechat uses LangSmith: human-readable traces plus an interactive playground to iterate on prompts. Sometimes code needs instrumenting; Rechat used LangChain, which logs to LangSmith automatically.
- The author likes LangSmith: it does not require LangChain and is intuitive. "Searching, filtering, and reading traces are essential features for whatever solution you pick."

## Looking At Your Traces
"You must remove all friction from the process of looking at data." Render traces in domain-specific ways; often build your own viewing and labeling tool. For Lucy, information was spread across the trace log and the CRM. Rechat's tool added:

| Feature | Purpose |
|---|---|
| Tool (feature) and scenario | Know what is being evaluated |
| Synthetic vs real user input | Know the trace's origin |
| Filters | Navigate tool/scenario combinations |
| Links to CRM and trace system | Reach the current record |

- Sometimes another application is embedded to see the user interaction. The Rechat tool was built with Shiny for Python.
- Lucy-specific choice: many failures were small mistakes in the final output (format, content), so the final output was made human-editable to curate and fix fine-tuning data.
- Lightweight frameworks (Gradio, Streamlit, Panel, Shiny) build such tools in under a day. Lilac uses AI to search and filter data semantically, handy for finding similar data points.
- Start by labeling good or bad; binary is easier than scores. Advanced techniques (active learning, consensus voting) exist but start simple. Like unit tests, analyze human-eval results to see progress over time.
- Labeled examples measure quality, validate automated evaluation, and curate synthetic fine-tuning data.

### How much data should you look at?
"When starting, you should examine as much data as possible." Read traces from ALL test cases and user-generated traces at a minimum. "You can never stop looking at data—no free lunch exists", but sampling can increase over time. Footnote heuristic: keep reading logs until you feel you are not learning anything new.

## Automated Evaluation w/ LLMs
- Vendors claim to remove the human; the author advises humans periodically evaluate at least a sample. "Correctness" is subjective, so align the model with a human.
- Track the correlation between model and human evaluation to decide how far to trust automation. Labeler critiques let you align the evaluator by prompt engineering or fine-tuning; the author favors prompt engineering.
- Low-tech approach: an Excel spreadsheet sent to colleague Phillip every few days (natural language query generator use case):

| Column | Meaning |
|---|---|
| model response | The LLM's prediction |
| model critique | Critique by a (usually more powerful) LLM |
| model outcome | Binary "good"/"bad" label from the critique model |
| phillip_ critique, outcome, desired response | Phillip's version, for 25-50 examples at a time |

- This let the author iterate the critique-model prompt until aligned with Phillip; attempts were tracked in the spreadsheet.

General tips:
- Use the most powerful model you can afford; a slower, stronger model for critiques than in production is fine.
- Model-based evaluation is "a meta-problem within your larger problem"; keep a mini-evaluation system for its quality. Sometimes fine-tuned, but the author tries not to.
- After alignment, keep doing periodic checks of model-human agreement.

**Warning, agreement as a metric:** agreement was used because the dataset was roughly balanced (about 50% failures). Raw agreement "is generally not recommended and can be misleading when classes are imbalanced"; measure precision and recall separately.

Critiques also help curate high-quality synthetic data.

## Level 3: A/B Testing
Check that the product drives desired user behaviors or outcomes. A/B testing for LLMs is not very different from other products; the author recommends the Eppo blog. It is okay to postpone until convinced the product is ready for real users; usually for more mature products.

## Evaluating RAG
RAG sub-components can be evaluated separately; beyond this post's scope, see Jason Liu's post.

## Eval Systems Unlock Superpowers For Free
Besides fast iteration, eval systems unlock fine-tuning and debugging.

### Fine-Tuning
- Rechat fixed many failure modes by fine-tuning that prompt engineering could not. Fine-tuning suits syntax, style and rules; RAG supplies context or up-to-date facts.
- "99% of the labor involved with fine-tuning is assembling high-quality data". A solid eval system is already a data generation and curation engine.

### Data Synthesis & Curation
For the listing finder, prompt an LLM: "Imagine if Zillow was able to parse natural language. Come up with 50 different ways users would be able to search listings there. Use real names for cities and neighborhoods." with parameters (omitted for confidentiality) and JSON-array output, e.g. `"Homes under $500k in New York"`. This is almost the same as producing test cases. Then filter out data failing Level 1 and Level 2 tests or judged wrong by the critique model, and use existing human tools to curate traces for the fine-tuning set.

### Debugging
A robust eval system already provides: a searchable trace database; assertions and tests that flag errors; log search and navigation to find root cause (RAG, code bug, or poor model); and the ability to change and quickly test the fix. "There is an incredibly large overlap between the infrastructure needed for evaluation and that for debugging."

## Conclusion
Eval systems create a flywheel for fast iteration, and are where people most often get stuck. Takeaways:
- Remove ALL friction from looking at data.
- Keep it simple; do not buy fancy LLM tools, use what you have first.
- "You are doing it wrong if you aren't looking at lots of data."
- Do not rely on generic evaluation frameworks; build a problem-specific system.
- Write lots of tests and update them often.
- Use LLMs to unblock eval creation: generate test cases and assertions, synthetic data, critique and label data.
- Reuse eval infrastructure for debugging and fine-tuning.

The author also teaches an AI Evals course with Shreya Shankar. The article adapts a conversation with Emil Sedgh and Hugo Browne-Anderson on the Vanishing Gradients podcast.

**Covers:** "Logging Traces" through "Conclusion" and footnotes (end of article)
