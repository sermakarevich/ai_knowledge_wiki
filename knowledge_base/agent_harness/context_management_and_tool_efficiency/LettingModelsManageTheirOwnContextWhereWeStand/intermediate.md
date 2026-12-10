> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Letting Models Manage Their Own Context: Where We Stand — Intermediate
## The problem
Long-running coding and research agents accumulate large histories of tool calls,
model turns, retrieved documents, and execution outputs, and that history eventually
fills the context window. The report calls the resulting degradation context rot,
a term borrowed from Chroma Research (2025): information becomes harder to find and
use, and eventually the next request no longer fits, so something must be dropped
or summarized to make room for further work.
The standard fix in production harnesses today is harness-driven compaction. When
usage crosses a fixed threshold, the harness itself decides when to summarize and
what to summarize, then asks the model only to write the summary text. This is
simple and predictable, but it is also lossy in a way that hurts task performance:
a fixed rule cannot know which evidence the current task still needs, so it can
discard a document passage, an experiment result, or a file location that the agent
was about to reuse.
The paper, an NVIDIA technical report from November 2026 by Alessio Devoto and
colleagues, asks whether the model itself can do this job better if given explicit
controls. Can current models monitor their own usage, choose when to compact, choose
what to keep versus summarize, and retrieve anything they archived by mistake? And
if they can, does that improve accuracy or efficiency, and can the serving layer
turn those edits into cheaper inference rather than wasted recomputation?
## Main ideas
**1. Model-driven compaction through NOOA's context API.** NOOA, NVIDIA's open-source
agent harness used throughout the study, exposes history as a list of addressable
events with a `collapse` call. The model selects a range such as events 3 through 17,
supplies a summary, and the harness replaces that range with the summary while
archiving the originals under retrievable tags. The model can later fetch an archived
event by its original tag, so compaction is reversible in practice if the summary
kept a useful pointer. A live usage indicator, an instruction to consider compacting
only after 85% usage, and an explicit warning as the limit approaches guide the timing.
**2. Context pressure as an experimental lens.** Rather than running only very long
tasks, the authors enforce hard context budgets from 8K to 512K tokens and treat
shrinking the budget as increasing context pressure, defined as the ratio of what the
task needs to what the window holds. A tight budget therefore simulates a much longer
task that forces repeated history management. Over-budget requests fall back to dropping
the oldest events and retrying, and after three failures the run is counted as wrong,
so poor management directly lowers the reported score.
**3. Behavioral characterization of API use.** The same API and instructions are given
to every model, and the study measures how differently they behave: adoption, or share
of tasks with at least one compaction; compression factor, or how much each compaction
shrinks the next request; re-retrieval of archived events as a lower bound on keeping
useful pointers; first-warning resolution paths such as answering immediately versus
reading docs or inspecting history before compacting; and first-compaction timing with
and without the 85% instruction. This reveals patterns the authors call context anxiety,
where models compact far earlier than needed and waste the space they were given.
**4. Suffix KV-cache reuse for cheaper edits.** Standard prefix caching, as used in
engines such as vLLM and SGLang, reuses cached key-value states only up to the first
change in the prompt, so replacing a middle block with a summary invalidates everything
after it even if that suffix did not change. The report prototypes reusing the KV cache
of the unchanged suffix after compaction, which cuts prefill work while preserving
accuracy. The broader point is co-design: harnesses should emit edits that preserve
reusable computation, and engines should serve those edits efficiently and release
cache entries that are no longer needed.
## How it works
The baseline harness-driven strategy triggers at 80% of the context budget. It preserves
the initial task instructions and the 10 most recent events verbatim and summarizes
everything in between, for example keeping the task plus events 3 through 12 while
replacing events 1 and 2 with a generated summary. The model has no say in the timing
or the span; it only produces the summary text when asked.
The model-driven variant instead gives the model three signals and one tool. It sees a
live usage percentage on every turn, it is told to consider compacting only once usage
reaches 85%, and it receives a pressure warning as the limit nears. It can then call
`self.events.collapse("3", "17", summary_text="...")`, which returns a summary tag such
as `3..17`, and later restore evidence with `self.events["9"]` or `.get`. In the
illustrated example the model keeps events 1 to 2 and 10 to 12 untouched, replaces
events 3 to 9 with its own summary, and leaves the archived originals reachable by tag.
Evaluation spans two benchmarks chosen to stress context differently. OfficeQA Pro v2,
from the Databricks AI Research Team, contains 90 questions over U.S. federal receipts
and expenditures backed by a large pre-parsed document corpus, so reading fills context
quickly and the agent must retain evidence across many retrieval steps. MLE-bench Lite,
from OpenAI's Chan et al., contains 22 Kaggle competitions where the agent inspects
datasets, writes and debugs code, evaluates, and submits predictions, which stresses
tracking of experiments and execution feedback over iteration. Four frontier models are
tested under both strategies at each budget: GPT-6.1 Sol from OpenAI, Kimi K3 from the
Kimi Team, DeepSeek V4 Pro from DeepSeek AI, and Claude Opus 5.5 from Anthropic.
On the systems side, the suffix-reuse prototype is evaluated separately with Qwen3.6-27B,
an open model from the Qwen Team, at 32K context in SGLang, the serving engine from
Zheng et al. It compares suffix KV reuse against standard prefix caching under both
model-driven management via NOOA's context API and harness-driven management that
summarizes while keeping the last 10 events. The left metric is reduction in prefilled
input tokens per request, where higher is better, and the right metric is task reward
delta of reuse minus no-reuse with error bars, reported in each benchmark's own units.
## Evidence & results
The headline result is that effective model-driven management pushes the accuracy and
efficiency frontier outward, most strongly where history must be managed repeatedly.
On OfficeQA Pro v2, which scores pass rate over all 90 trials including errors, GPT-6.1
Sol nearly triples its harness-driven score at a tight 32K budget, rising from about 21%
to about 56%. GPT-6.1 Sol and Kimi K3 both beat the harness baseline at small budgets,
DeepSeek V4 Pro improves less, and Claude Opus 5.5 trails the baseline until budgets grow
large enough that the two strategies converge. On MLE-bench Lite, which scores mean
leaderboard percentile over 22 tasks with missing scores counted as zero, the effect is
much smaller and confined to the tightest budgets, likely because those coding tasks
simply need far less context to be retained.
Models use the identical API very differently, and that difference explains much of the
spread. GPT-6.1 Sol, Kimi K3, and DeepSeek V4 Pro call the API in 42%, 45%, and 53% of
tasks respectively when pooled across budgets, while Claude Opus 5.5 edits context in
only 4% of tasks. When they do compact, the median shrink per call, measured as input
tokens of the deciding request divided by input tokens of the next request including the
executed cell's output, is 3.7x for GPT, 2.1x for Kimi, 1.8x for DeepSeek, and 1.5x for
Opus, where 2x means the context was halved. GPT-6.1 Sol also retrieves archived content
after about 19% of compactions, versus about 7% for Kimi and 3% for DeepSeek, which marks
GPT as the most comfortable API user: it compacts decisively yet keeps pointers it actually
reuses. Under pressure at 64K, Opus mostly acknowledges the warning and returns an answer
instead of continuing, while GPT reads the API docs before compacting in 69% of episodes,
DeepSeek inspects event history first in 46%, and Kimi compacts straight away in 49%.
Timing and prompting matter as much as willingness to compact. With the instruction to wait
until 85% usage, most models time their first compaction near that point, but removing the
instruction triggers early compaction the authors label context anxiety. Kimi K3's median
first compaction falls from about 84% to 29% at 128K, DeepSeek V4 Pro's from 83% to 40%
at 256K, and Opus goes from almost never compacting to compacting regularly with a median
of only 16% at 128K. Those no-instruction variants score roughly 8 points below the harness
baseline at 128K and above for Kimi and DeepSeek, which shows that compacting early is not
harmless: it discards context while space remains and forces the model to work from its own
summaries instead of the evidence.
Token efficiency gains are real but do not automatically mean cheaper inference. At 32K on
OfficeQA Pro v2, Kimi K3 processes 41% fewer cumulative input tokens under model-driven
management, 36M versus 62M counted across every turn whether cached or not, while scoring
slightly higher at 43% versus 41%. At 64K it uses about 11% fewer cumulative tokens while
scoring 57% versus 52%, yet GPT shows no comparable saving despite its accuracy lead. The
reason is caching: a shorter prompt still invalidates the KV cache after the edit point,
so the summary and everything after it must be recomputed. The Qwen3.6-27B suffix-reuse
prototype addresses exactly this, cutting prefill tokens per request by 15.1% and 12.6% on
OfficeQA Pro, 5.6% and 5.3% on MLE-bench Lite, and 4.3% and 1.0% on the agentic coding
benchmark DeepSWE from Datacurve, with reward deltas near zero (0.000 on OfficeQA task
score, small hundredths on the other two). Savings are largest on OfficeQA Pro because the
surviving suffix averages about 10K tokens, roughly 60% of the prompt, since retrieved
long documents stay in context after the edit.
## How to apply it
If you run document research or other retrieval-heavy agents, give the model an explicit
compaction tool rather than relying solely on fixed harness rules, and keep the originals
addressable. The practical pattern from NOOA is a range-based collapse that returns a tag
plus a get-by-tag retrieval path, so a bad summary is recoverable as long as the summary
names what was folded. Pair that tool with a live usage signal and a clear timing default
such as consider compacting only after 85%, plus a warning as the limit nears, because the
ablation shows timing guidance is load-bearing: without it several models compact at 16 to
40% of budget and lose about 8 points at large budgets.
Tune aggressiveness per model rather than assuming one policy fits all. In this study GPT
sustains large 3 to 4x compactions and reuses archives often, while Kimi and DeepSeek do
better with moderate 2x steps and Opus rarely compacts at all under the same prompt, so log
adoption rate, median compression factor, re-retrieval rate, and first-compaction usage in
your own traces before widening rollout. Prefer model-driven management first at tight
budgets or long retrieval chains where the harness baseline repeatedly drops evidence; at
very large budgets the strategies converge and the operational cost may not be justified.
Finally, treat token counts and serving cost as separate dashboards. Track cumulative input
tokens per run for the efficiency frontier, but also track prefill tokens per request under
your engine's caching, because edits invalidate post-edit cache under standard prefix
caching. If you control serving, evaluate suffix reuse or related ideas from SideQuest,
Context Language Models with suffix cache reuse, and Cache Engineering for Agents, and
design edits to preserve long stable suffixes such as retrieved documents, which is where
the 10K-token, 60%-of-prompt saving on OfficeQA Pro came from.
## Limitations & open questions
The benchmarks are small for the strength of the claims: 90 questions in OfficeQA Pro v2
and 22 competitions in MLE-bench Lite mean small score differences may not be statistically
significant, and the MLE-bench Lite signal is already weak because those tasks need less
context. The serving result is narrower still, resting on a single open model, Qwen3.6-27B,
in a single engine, SGLang, at 32K context, and it measures prefill compute rather than
end-to-end latency or dollar cost, so it is an approximation to full recomputation rather
than a production saving you can bank.
A deeper open question is training: working inside an auto-compacting harness does not by
itself teach a model when to compact, what to remove, or how to keep useful pointers, and
the authors conjecture that GPT's lead may partly reflect prior training for related
capabilities such as Mainplane-style harness management or Codex's experimental history,
notes, and new-context tool. The existence of such features does not prove how any
evaluated model was trained or whether that training transfers to a new API, which is why
the report calls for direct research into training that makes context management reliable
rather than prompt-dependent. Related efforts to watch include SideQuest, Context Language
Models, and Cache Engineering for Agents on the systems side, alongside evolving harness
APIs that let agents control retention, summarization, and retrieval as first-class actions.
