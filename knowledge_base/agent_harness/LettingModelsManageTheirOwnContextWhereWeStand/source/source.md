# Letting Models Manage Their Own Context: Where We Stand
Source: https://arxiv.org/pdf/2611.34147
Kind: pdf
Fetched: 2026-12-04T05:47:28.473872+00:00
Tool: pdftotext

                                         Technical Report


                                         Letting Models Manage Their Own Context:
                                         Where We Stand
                                                                   Alessio Devoto    Avinash Vem       Tara Safavi
                                                  Sanjay Kariyappa Yu-Hsuan Tseng Paul Furgale Ricardo Silveira Cabral




                                         Agent harnesses today manage context on the model’s behalf: when the window fills, the harness triggers




arXiv:2611.34147v1 [cs.AI] 25 Nov 2026
                                         a compaction that summarizes the history. We study the alternative, model-driven context management,
                                         in which the model itself decides when and what to compact through a context API. We gave models
                                         control over their own context in NOOA, NVIDIA’s open source agent harness, and compared the two
                                         strategies on document research and machine learning engineering across context budgets from 8K to 512K
                                         tokens. Models that use the context API effectively reach higher accuracy, often with fewer input tokens,
                                         especially at tight budgets: GPT 6.1 nearly triples its score at a 32K budget on OfficeQA Pro v2
                                         (21% → 56%), and Kimi gains with up to 41% fewer input tokens. Models differ widely, however,
                                         in how often they use the API, how aggressively they compact, and when they start compacting, and
                                         prompt changes shift that timing. Finally, we show that inference engines can make model-driven
                                         edits cheaper: by reusing the KV cache of the unchanged suffix after an edit, we cut prefill compute
                                         by up to 15% per request with no measurable change in accuracy. Together, these results point
                                         to a new co-design frontier: models trained to manage their own context, served by inference engines that
                                         support KV cache editing.


                                         1. Introduction
                                         When we released NOOA (Furgale et al., 2026), NVIDIA’s open source agent harness, we built
                                         it around six core ideas. One was to give the model direct control over the harness through APIs,
                                         including context compaction. The motivation was simple: an agent should be able to decide
                                         which parts of its history to keep in context, which to summarize, and which to retrieve when
                                         needed (Cabral and Furgale, 2026).
                                         Interest in model-driven context management has grown since. Research such as SideQuest (Kariyappa
                                         and Suh, 2026) and Context Language Models (Shao et al., 2026) explores the idea directly, and
                                         agent harnesses are starting to let models manage their own context too. Codex, for example, has
                                         introduced an experimental context-management mode (OpenAI Codex, 2026b) that combines
                                         history and notes with a new_context tool for starting a fresh context window.
                                         This raises practical questions: Can current models manage their own context effectively?
                                         Does it improve task performance? And can inference engines turn model-managed
                                         context into cheaper inference?
                                         We compared two context management strategies on document research and machine learning
                                         engineering tasks. In harness-driven context management, the default in today’s harnesses, the
                                         harness triggers compaction when the context window fills. In model-driven context management,
                                         the model decides when and what to compact. Four takeaways stand out:




                                          © 2026 NVIDIA. All rights reserved.                                             NVIDIA Technical Report
                              Letting Models Manage Their Own Context: Where We Stand


Harness-driven
The harness decides when to compact

Before                                                                                                                       usage crosses 80%
              Task     e1        e2       e3       e4       e5       e6       e7       e8     e9    e10   e11      e12
                                                                                                                             → harness asks a model
                                                                                                                             to summarize


After         Task           Summary of e1–e2                e3       e4       e5       e6    e7     e8    e9       e10      e11     e12


                     Initial instructions and the 10 most recent events are kept verbatim.


Model-driven
The model decides when and what to compact

Before        Task     e1        e2       e3       e4       e5       e6       e7       e8     e9    e10   e11      e12       usage indicator: 85%



                                                  model picks e3–e9 and writes a summary



After         Task     e1        e2            Summary of e3–e9                e10      e11   e12         archive (by tag)




Figure 1 | In harness-driven context management (top), the harness triggers compaction when context
usage reaches a threshold. In model-driven context management (bottom), the model edits its own context
along the way.


   • Model-driven context management can push the accuracy-efficiency frontier.
     Models that use NOOA’s context API effectively reach higher accuracy, often with fewer
     input tokens, especially at tight context budgets: GPT 6.1 Sol nearly triples its score at
     a 32K context budget on OfficeQA Pro v2 (21% → 56%; Section 4).
   • Models differ in how they use the API and when they compact. Some barely
     use it, some compact in large, aggressive steps, and some compact earlier than they need
     to. Prompt changes shift when they compact (Sections 5 and 6).
   • Inference engines can make model-driven edits cheaper. Today’s engines reuse
     the KV cache only up to the first change in the prompt (vLLM Team), so every context
     edit forces the engine to recompute everything after it, including text that hasn’t changed.
     By also reusing the KV cache of that unchanged suffix, we cut prefill compute by up to
     15% per request with no measurable change in accuracy (Section 7).
   • This is a new frontier for co-design. Realizing the full promise of model-driven
     context management will require models trained to manage their own context and
     inference engines built to serve it efficiently at scale (Section 10).


2. From Harness-Driven to Model-Driven Context Management
As an agent works on a task, its history of tool calls, outputs, and model turns keeps growing,
making it harder for the model to find and use relevant information (context rot (Chroma
Research, 2025)) and eventually exceeding the context window.
Most harnesses handle this automatically: when context usage crosses a threshold, the harness
summarizes the history (Figure 1, top), a process commonly referred to as compaction. We
call this harness-driven context management. The harness’ heuristic policy decides when
compaction happens and which parts of the history it covers, while the model only generates


                                                                                                                                                      2
                       Letting Models Manage Their Own Context: Where We Stand



the summary. While simple, this approach can be lossy and lead to loss of key task-relevant
information in the model’s context.
Model-driven context management takes a different approach and lets the model decide
when and what to compact (Figure 1, bottom). In NOOA, the model can inspect its history
and replace a range of events with a summary through its context API (the collapse call).
Compacted events are archived, so the model can retrieve the originals by tag.
Listing 2 shows the two operations it needs: collapsing a range of events into a summary, and
retrieving an archived event by its original tag.

  # Replace events 3..17 with a summary; returns the summary tag "3..17"
  summary_tag = self.events.collapse(
      "3", "17", summary_text="Explored the repo layout; tests live in tests/unit."
  )

  # The originals are archived, not deleted: retrieve any event by its original tag
  original = self.events["9"]
Listing 2 | Collapsing events and retrieving an archived event by its original tag through NOOA’s
context API.




3. Experimental Setup
To test model-driven context management across different kinds of work, we use two benchmarks.
OfficeQA Pro v2 (Databricks AI Research Team, 2026) contains 90 questions about U.S. federal
receipts and expenditures. The agent answers them by searching and reading a large pre-parsed
document corpus. Reading documents fills the context quickly, which makes this a good setting
for studying how agents retain evidence across a research task.
MLE-bench Lite (Chan et al., 2024; OpenAI) contains 22 Kaggle competitions, where the agent
has to inspect datasets, write and debug code, evaluate results, and submit predictions. The
agent has to track experiments, implementation choices, and execution feedback as it iterates.
We compare two context management strategies:

• Harness-driven: at 80% of the context budget, the harness summarizes the earlier history,
  preserving the initial instructions and the 10 most recent events.
• Model-driven: the model receives NOOA’s context API, a live context-usage indicator,
  an instruction to consider compacting only once usage reaches 85%, and a context-pressure
  warning added to the request when the context approaches its limit.

We sweep context budgets from 8K to 512K tokens. Shrinking the budget raises context pressure,
the ratio of what the task needs to what the window holds, and simulates the effect of much
longer tasks. Each budget is a hard limit on request size. If a request exceeds it, a fallback
removes the oldest events and retries; after three failures, the run counts as a wrong answer.
We evaluate four models: We evaluate four models: GPT-6.1 Sol (OpenAI, 2026), Kimi K3 (Kimi
Team, 2026), DeepSeek V4 Pro (DeepSeek AI, 2026), and Claude Opus 5.5 (Anthropic, 2026).




                                                                                                3
                                          Letting Models Manage Their Own Context: Where We Stand


                                                            harness-driven                    model-driven
 GPT-6.1 Sol                                                                 Kimi K3


                                                                                              60
                  60




 Task score (%)                                                              Task score (%)
                                                                                              40
                  40


                                                                                              20
                  20



                  0                                                                            0
                       8K   16K     32K    64K    128K      256K   512K                            8K   16K     32K    64K    128K      256K   512K

                                  Context budget (tokens)                                                     Context budget (tokens)

 DeepSeek V4 Pro                                                             Claude Opus 5.5


                  60
                                                                                              60




 Task score (%)                                                              Task score (%)
                  40
                                                                                              40



                  20                                                                          20



                  0                                                                            0
                       8K   16K     32K    64K    128K      256K   512K                            8K   16K     32K    64K    128K      256K   512K

                                  Context budget (tokens)                                                     Context budget (tokens)


Figure 3 | Score vs. context budget, OfficeQA Pro v2, harness-driven vs. model-driven, by model.
Score is passed tasks over all 90 trials, including errors. Points are equal-weight replicate means; bars
span replicate min–max.


4. The Promise of Model-Driven Context Management
In our experiments, we found that models that understand and use NOOA’s context API
effectively can reach substantially higher accuracy at the same context budget compared to
harness-driven compaction, without extra training. GPT-6.1 Sol shows the clearest benefit,
improving accuracy by nearly 3× over harness-driven context management at a 32K context
budget on OfficeQA Pro v2 (Figure 3). However, we found that gains are not consistent across
all models: DeepSeek V4 Pro shows less improvement, and Opus 5.5 rarely uses the context API.
The strongest gains are at tight budgets, where the agent has to manage its history repeatedly
to make progress, and they shrink as the budget grows. GPT and Kimi are ahead of the harness
baseline at small budgets, while Opus trails it until the budget is large enough that the strategies
converge. On MLE-bench Lite the effect is much smaller and limited to the tightest budgets
(Figure 4), probably because its tasks need far less context.
This corroborates recent work (Shao et al., 2026; Fan et al., 2026; Kontonis et al., 2026), which
finds that context management helps most when the window is tight relative to the task length.
The differences between models raise a further question: are they making different context-
management decisions, or failing to use the capability at all? To find out, we looked at how each
model used the API.

                                                                                                                                                      4
                                                    Letting Models Manage Their Own Context: Where We Stand




                                                                     harness-driven                                 model-driven
      GPT-6.1 Sol                                                                           Kimi K3
                              100                                                                                   100




Mean leaderboard percentile                                                           Mean leaderboard percentile
                              80                                                                                    80


                              60                                                                                    60


                              40                                                                                    40


                              20                                                                                    20


                               0                                                                                     0
                                    8K   16K      32K      64K      128K   512K                                           8K   16K     32K       64K     128K    256K   512K

                                          Context budget (input tokens)                                                            Context budget (input tokens)

      DeepSeek V4 Pro                                                                       Claude Opus 5.5
                              100                                                                                   100




Mean leaderboard percentile                                                           Mean leaderboard percentile
                              80                                                                                    80


                              60                                                                                    60


                              40                                                                                    40


                              20                                                                                    20


                               0                                                                                     0
                                    8K   16K      32K      64K      128K   512K                                           8K    16K        32K         64K      128K    256K

                                          Context budget (input tokens)                                                            Context budget (input tokens)


Figure 4 | Score vs. context budget, MLE-bench Lite, harness-driven vs. model-driven, by model.
Mean over 22 tasks. Scores are leaderboard percentile (missing scores count as zero). Each point averages
the verified runs at that budget.




                                                                                                                                                                               5
                                                 Letting Models Manage Their Own Context: Where We Stand



                                                 100




                   Tasks with a compaction (%)
                                                 80


                                                 60        53%
                                                                         45%         42%
                                                 40


                                                 20

                                                                                                      4%
                                                  0
                                                       DeepSeek V4 Pro   Kimi K3   GPT-6.1 Sol   Claude Opus 5.5




Figure 5 | Models differ in how often they use the context API. Share of tasks with at least one
compaction call, model-driven runs, all budgets.


5. Some Models Get It More Than Others
All models receive the same context API and instructions, yet they use them very differently.
GPT, Kimi, and DeepSeek call it in 42–53% of tasks. Opus rarely reaches for it: it edits its
context in only 4% of tasks (Figure 5).
The effect of each compaction varies as well. When GPT compacts its context, the request
shrinks by a median of 3.7× (Figure 6, left). The other models shrink it less: the median
is 2.1× for Kimi, 1.8× for DeepSeek, and 1.5× for Opus. Compacting harder is not free, though.
Compacted events are archived, and models sometimes go back for them: GPT retrieves the
archived content again after 19% of its compaction calls, against 7% for Kimi and
3% for DeepSeek (Figure 6, right). Opus is at 14%, but it compacts so rarely that this
estimate is noisy. Taken together, GPT looks like the model most comfortable with the context
API: it knows when to call it, compacts the most per call, and retrieves archived content when it
needs it.
Models also differ in what they do when the context fills up. At a 64K budget, we followed each
model from the first context-pressure warning until the episode ended, either with an accepted
final answer or with a compaction call. Opus mostly acknowledges the warning and wraps up:
it returns an answer in most of its episodes instead of continuing. The other models mostly
compact, and many consult something first: GPT reads the API docs before compacting in 69%
of episodes and DeepSeek inspects the event history first in 46%, while Kimi compacts straight
away in 49% (Figure 7). This is consistent with Opus calling the API so rarely in Figure 5.
This makes training a natural question. Working in a harness that compacts history
automatically does not necessarily teach a model when to compact, what to remove, or how to
keep useful information.
Harnesses such as Mainplane (mai) now offer context management similar to NOOA’s, and
Codex’s experimental mode with history, notes, and a new-context tool (OpenAI Codex, 2026a)
makes it plausible that related capabilities receive attention during GPT development. We
conjecture that training for model-driven context management may contribute to GPT’s stronger
results. The feature’s existence does not tell us how the evaluated model was trained, however,
or whether any such training transfers to NOOA’s interface.
Our results motivate investigating how training can make context management more
reliable and effective.


                                                                                                                   6
                                                                   Letting Models Manage Their Own Context: Where We Stand




                                       Compression factor per compaction                                                                        Compactions later reopened
                                     how many times smaller the request gets, log scale                                                  % of compaction calls, content retrieved again
                                       16x                                                                                                25




 Compression factor (×, log scale)                                                                      Compaction calls reopened (%)
                                        8x                                                                                                20    18.6%


                                        4x                                                                                                15                                           14.1%



                                        2x                                                                                                10
                                                                                                                                                                6.9%

                                        1x                                                                                                 5                               3.5%
                                             no change

                                      0.5x                                                                                                 0
                                               GPT-6.1      Kimi        DeepSeek     Claude                                                     GPT-6.1          Kimi     DeepSeek     Claude
                                                 Sol         K3          V4 Pro     Opus 5.5                                                      Sol             K3       V4 Pro     Opus 5.5




Figure 6 | Left: compression factor per compaction call, the input tokens of the request in which
the model decided to compact divided by the input tokens of the next request, which also carries the
executed cell’s output. A factor of 2× means the context was halved; below 1× means it grew. Boxes
span the middle half of calls with the median inside, whiskers span the 5th to 95th percentile, and the
axis is logarithmic. All confirmed compaction calls are pooled across context budgets. Right: share of
compaction calls whose archived events were later retrieved again ( self.events[...] or .get ). This is
a lower bound.




                                     Return an answer          Compact straight away           Read docs, then compact                                          Inspect history, then compact
                                                                                                Other

                                             GPT-6.1 Sol                       Kimi K3                                                  DeepSeek V4 Pro                    Claude Opus 5.5

                                                                                    13%                                                   10%                                12%
                                                      19%
                                                                         27%
                                                                                                                                                          19%




                                                                        10%                                  46%
                                                                                                                                                        17%
                                                                                         49%
                                         69%                                                                                                                                         88%



Figure 7 | What models do under context pressure. Share of first-warning episodes by how they
resolved, 64K context budget. When the context approaches its limit, we send the model a warning and
observe how it responds.




                                                                                                                                                                                                 7
                                                              Letting Models Manage Their Own Context: Where We Stand


                                                                model-driven (85% instruction)                                               no timing instruction
        GPT-6.1 Sol                                                                                       Kimi K3




Context in use at the decision (%)                                                                Context in use at the decision (%)
                                     100                                                                                               100
                                                                                85% instruction                                                                                    85% instruction




                                     50                                                                                                50




                                      0                                                                                                 0
                                           8K   16K     32K    64K    128K      256K     512K                                                8K    16K     32K    64K    128K      256K     512K

                                                      Context budget (tokens)                                                                            Context budget (tokens)

        DeepSeek V4 Pro                                                                                   Claude Opus 5.5




Context in use at the decision (%)                                                                Context in use at the decision (%)
                                     100                                                                                               100
                                                                                85% instruction                                                                                    85% instruction




                                     50                                                                                                50




                                      0                                                                                                 0
                                           8K   16K     32K    64K    128K      256K     512K                                                8K    16K     32K    64K    128K      256K     512K

                                                      Context budget (tokens)                                                                            Context budget (tokens)


Figure 8 | Context in use at the first compaction: median % of the context budget, with and
without the timing instruction. Each point is the median over tasks of the first compaction decision in
that task. It measures when a model starts compacting. A budget with no point means the model never
compacted at that budget.


6. Context Anxiety
Even models that use the API can compact more aggressively than they need to, keeping their
context small while space remains. We call this context anxiety, following prior work (Igbinedion
et al., 2026) on models that misjudge their remaining token budget.
We measure compaction timing as the fraction of the context budget in use when the model makes
its first compaction call in a task. With the instruction to consider compacting only at 85% usage,
most models wait until they are close to that point. Removing the instruction changes the
behavior substantially for some of them (Figure 8).
Kimi and DeepSeek compact much earlier without the instruction. Kimi’s median first compaction
drops from about 84% of the budget to 29% at 128K, and DeepSeek’s from 83% to 40% at 256K.
GPT is less sensitive, which may reflect how it was trained. Opus almost never compacts with
the instruction, but without it, it compacts regularly and early, at a median of 16% of the budget
at 128K.
Kimi K3 shows the effect in token usage too (Figure 9). At a 32K budget, both strategies have
the same maximum context size, yet the model-driven agent processes 41% fewer cumulative


                                                                                                                                                                                                     8
                                       Letting Models Manage Their Own Context: Where We Stand


                                                          harness-driven               model-driven
                                                                                                             256K
                                                                                                              512K512K
                                      32K budget                                                           128K     256K
                                 60                                        64K                      128K
                                      41% fewer input tokens,
                                                                                 64K
                                      score 43% vs. 41%
                                 50
                                                    32K
                                                                   32K




                Task score (%)
                                 40


                                 30


                                 20        16K
                                                  16K

                                 10
                                      8K
                                      8K
                                 0
                                  0                         50M                          100M                    150M

                                                                  Cumulative input tokens per run



Figure 9 | Kimi K3: score vs. cumulative input tokens on OfficeQA Pro v2, each point labelled
with its context budget. Cumulative input counts all input tokens, cached or not, at every turn.


input tokens (36M vs. 62M) and scores slightly higher (43% vs. 41%). The same budget
does not mean the same use of it.
Keeping less context can come at a cost. At budgets of 128K and above, the variants without
the timing instruction score about 8 points below the harness baseline for Kimi and DeepSeek.
GPT and Opus show no comparable change in accuracy.
Why do some models compact early? Many models are trained to keep their context short. Kimi
K3, for example, is trained with RL penalties for overly long rollouts (Kimi Team, 2026), which
may teach it to economize on tokens even when space remains.


7. From Fewer Tokens to Cheaper Inference
Context management pays off most when a model reaches equal or better accuracy with fewer
input tokens. Model-driven context management can do exactly that: at a 64K budget, Kimi
uses about 11% fewer cumulative input tokens than its harness baseline while scoring
higher (57% vs. 52%). The effect varies by model: GPT shows no comparable saving, and the
other models fall in between (Figures 10 and 11).
However, input-token counts tell only part of the story. Inference engines avoid reprocessing
the prompt on every turn by reusing cached computation (the KV cache) for the prefix of
the prompt that hasn’t changed (Zheng et al., 2024; vLLM Team). Editing the context, for
example replacing part of the history with a summary, keeps that cache valid up to the edit but
invalidates everything after it, even text that didn’t change (Figure 12), so a shorter context isn’t
automatically cheaper. It also depends on how much the engine has to recompute after each edit.
To address this, recent papers such as SideQuest (Kariyappa and Suh, 2026) from NVIDIA,
Context Language Models (Shao et al., 2026), and Cache Engineering for Agents (Fu et al., 2026)
propose to reuse the KV cache of unchanged suffix text after an edit instead of recomputing
it, which is an approximation aimed at preserving useful model state while reducing serving
compute work. We paired NOOA’s context API with a suffix KV reuse prototype implemented
in the SGLang serving engine (Zheng et al., 2024), using Qwen3.6-27B (Qwen Team, 2026). On


                                                                                                                           9
                                                  Letting Models Manage Their Own Context: Where We Stand




                                                                     harness-driven                    model-driven
GPT-6.1 Sol                                                                           Kimi K3

                                                               64K
                                                              64K                                                                           64K
                                                                                                       60
                                                                                                                                               64K
                  60                              32K




 Task score (%)                                                                       Task score (%)
                                                                                                                         32K         32K
                                                                                                       40
                  40


                                           32K                                                                    16K
                                                                                                       20
                  20           16K                                                                                      16K

                            16K                                                                              8K
                       8K                                                                                    8K
                  0                                                                                     0
                   0                   20M                     40M            60M                        0                     50M                   100M                150M

                                  Cumulative input tokens per run                                                         Cumulative input tokens per run

DeepSeek V4 Pro                                                                       Claude Opus 5.5


                  60                                                                                                                                         32K   64K
                                                              64K                                      60                                               64K
                                                        64K




 Task score (%)                                                                       Task score (%)
                                                                                                                                      32K        16K
                  40
                                                                                                       40
                                     32K    32K


                                                                                                                              16K
                  20                                                                                   20

                        16K
                         16K                                                                                  8K          8K
                   8K
                   8K
                  0                                                                                     0
                   0                 100M                200M          300M                              0                          10M                     20M

                                  Cumulative input tokens per run                                                         Cumulative input tokens per run


Figure 10 | Score vs. token usage, OfficeQA Pro v2, harness-driven vs. model-driven, by model.
Cumulative input tokens; points at 8K–64K are labelled with their context budget. Cumulative input
counts all input tokens, cached or not, at every turn. Points are ordered by tokens, so labels may not
ascend. Runs below 95% trace coverage are excluded.




                                                                                                                                                                                10
                                                               Letting Models Manage Their Own Context: Where We Stand




                                                                                        harness-driven                                   model-driven
      GPT-6.1 Sol                                                                                                Kimi K3
                              100                    32K         64K128K 128K                  512K                                      100
                                                                      64K




Mean leaderboard percentile                                                                                Mean leaderboard percentile
                                                                                   512K
                              80                           32K                                                                           80


                              60            16K                                                                                          60


                              40                   16K                                                                                   40


                              20                                                                                                         20
                                8K

                               0     8K                                                                                                   0
                               0M           20M                40M                60M          80M                                        0M        20M         40M           60M         80M

                                           Total tokens per run, input + output                                                                     Total tokens per run, input + output

      DeepSeek V4 Pro                                                                                            Claude Opus 5.5
                              100                                                                                                        100                                               256K 128K
                                                                                                                                                                              32K
                                                                              128K128K (80%)   512K




Mean leaderboard percentile                                                                                Mean leaderboard percentile
                                                                                                                                                                       32K                   64K 256K
                              80                                            64K                                                          80                                          128K 64K

                                                                                            512K
                                                         32K                64K
                              60                                                                                                         60
                                                                32K
                              40                                                                                                         40
                                                                                                                                                                        16K
                              20                                                                                                         20
                                           16K
                                8K                                                                                                             8K
                                                   16K                                                                                                                16K
                               0 8K                                                                                                       0 8K
                               0M                    50M                           100M                                                   0M               5M                       10M

                                           Total tokens per run, input + output                                                                     Total tokens per run, input + output


Figure 11 | Score vs. token usage, MLE-bench Lite, harness-driven vs. model-driven, by model.
Total input + output tokens, points labelled with their context budget. Token usage is the total recorded
input and output tokens per run, including repeated prompts. Lines join increasing budgets and may
turn back in token usage. Kimi K3 points combine several context budgets using equal-weight averages.




                                     Before edit                        A · cached                               B · cached                                     C · cached



                                     After compacting B               A · still cached               Summary                              C · recomputed


                                                                        prefix reused              fresh computation: summary + everything after the edit


                                                                  reused from KV cache                    needs fresh computation

Figure 12 | Compacting B shortens the prompt, but the summary and everything after it must be
computed again.




                                                                                                                                                                                                        11
                              Letting Models Manage Their Own Context: Where We Stand


              Model-driven (NOOA’s context API)                 Harness-driven (summarize, keep last 10 events)
        Reduction in prefill tokens per request                                            Task reward delta
          % vs. standard prefix caching, higher is better                   suffix KV reuse minus no KV reuse, with ± error

                                                                                                         task score

                          +15.1% ± 0.8                                                                   +0.000 ± 0.02
        OﬃceQA Pro
                              +12.6% ± 0.7                                                               +0.000 ± 0.02
                                                                                                         mean leaderboard %ile

                                                                                                         −0.011 ± 0.03
                                          +5.6% ± 1.1
      MLE-bench Lite
                                                                                                         +0.081 ± 0.05
                                          +5.3% ± 1.2
                                                                                                         fail-to-pass rate

                                                                                                         +0.013 ± 0.02
                                             +4.3% ± 0.3
           DeepSWE                                                                                       −0.043 ± 0.04
                                                   +1.0% ± 0.2

                                                                             −0.2   −0.1     0.0   0.1     0.2
                  30%            20%             10%              0%
                                                                                    Task reward delta vs no KV reuse
                          Reduction in preﬁll tok/request (%)



Figure 13 | Suffix KV reuse versus standard prefix caching, Qwen3.6-27B at 32K context, under
model-driven (NOOA’s context API) and harness-driven (summarize, keep the last 10 events) context
management. Left: reduction in prefilled input tokens per request. Right: change in reward, measured in
each benchmark’s own metric (DeepSWE: fail-to-pass rate; MLE-bench Lite: mean leaderboard percentile;
OfficeQA Pro: task score).


MLE-bench Lite, OfficeQA Pro and the agentic coding benchmark DeepSWE (Datacurve, 2026),
it cut prefill compute by 4–15% per request compared with standard prefix caching,
with no measurable impact on task accuracy (Figure 13). Savings are largest on OfficeQA
Pro because the suffix text that survives an edit is large, about 10K tokens or roughly 60% of
the prompt on average, because the agent’s tool calls retrieve long documents that remain in
context.
These results suggest that model-driven context management opens up a new design
space for agentic systems. When models actively shape their own context, the harness and
the inference engine no longer just carry out their own roles. They become partners in deciding
what to keep and how to serve it efficiently. We are actively exploring this co-design of model,
harness and inference engine to push the accuracy-efficiency frontier for agentic workloads.


8. Limitations
Our results should be read with the following caveats.

• Small benchmarks. OfficeQA Pro v2 has 90 questions and MLE-bench Lite has 22
  competitions, so small differences between strategies or models may not be significant.
• Simulated context pressure. We shrink the context budget to emulate longer tasks. This
  is a proxy: it does not capture every property of genuinely long-horizon work, and the fallback
  that drops the oldest events at the limit can itself affect scores.
• Four models, unknown training. We evaluate four models and do not know how they
  were trained. Our explanation for GPT’s stronger results is a conjecture, not a tested claim.
• Single open model for KV reuse. The suffix KV-reuse prototype was evaluated with one
  open model (Qwen3.6-27B) in one serving engine. It is an approximation to full recomputation,

                                                                                                                                 12
                        Letting Models Manage Their Own Context: Where We Stand



   and we measured prefill compute, not end-to-end latency or cost.


9. Related Work
Models that manage their own context. A growing line of work gives models explicit control
over the information available to them. MemGPT (Packer et al., 2023) introduces hierarchical
memory management, while Recursive Language Models (Zhang et al., 2025) place long inputs
in an external programming environment that the model can inspect and process through
recursive calls. More directly concerned with the evolving reasoning or interaction context,
MEMENTO (Kontonis et al., 2026), AgentFold (Ye et al., 2025), and Context-Folding (Sun et al.,
2025) develop learned mechanisms for retaining, condensing, or restructuring past computation.
SelfCompact (Li et al., 2026) studies model-triggered compaction with a prompting rubric and
no fine-tuning. Context Language Models (Shao et al., 2026) expose the live context as an
editable file, evaluating both existing models and learned context-management strategies, while
SideQuest (Kariyappa and Suh, 2026) uses an auxiliary reasoning task to select KV cache content
for removal. Our work provides a complementary empirical study of current models under a
shared context-management API, focusing on how their behavior and task performance change
with context pressure and how these changes interact with serving efficiency.
Efficient serving of edited contexts. Standard prefix caching reuses cached states only for a
matching prefix, so edits within the history can require re-prefilling the retained suffix. For agent
context management, Context Language Models (Shao et al., 2026) introduce Suffix Cache Reuse
to retain cached states beyond the matching prefix. A related approach operates directly on the
active KV cache: SideQuest (Kariyappa and Suh, 2026) removes selected cache content, and
Cache Engineering for Agents (Fu et al., 2026) co-designs cache operations and a serving engine
to avoid re-prefilling retained context. We pair a prototype supporting suffix cache reuse with a
model-driven context API and measure its effect on prefill compute and accuracy (Section 7).


10. Discussion and Conclusion
We compared harness-driven and model-driven context management across four models and
two benchmarks. Giving models control over their own context can improve accuracy and often
reduces input tokens, especially at tight budgets, but the benefit depends heavily on the model:
models differ in how often they use the API, how aggressively they compact, and when they
start. Inference engines can make the resulting edits cheaper by reusing the KV cache of the
unchanged suffix.
We expect model-driven context management to become a standard capability of frontier models.
Getting there takes two things: training that teaches models when and what to compact, and
inference engines that make context edits cheap. This points to two directions:

• Improve the underlying capability. Some models already use context APIs they were
  never trained on, and GPT gains substantially from it at tight budgets. We believe training
  models to use these APIs correctly and effectively will make the capability reliable across
  models.
• Connect the harness to the inference engine. Design serving so that context edits
  preserve reusable computation and release KV cache entries that are no longer needed.




                                                                                                   13
                       Letting Models Manage Their Own Context: Where We Stand



References
Mainplane. GitHub repository. URL https://github.com/mainplane-ai/mainplane. Accessed
 November 25, 2026.

Anthropic. Introducing Claude Opus 5.5, September 2026. URL https://www.anthropic.com/
 claude-opus-5-5.

Ricardo Silveira Cabral and Paul Furgale. Six agent harness capabilities for higher model
  performance. NVIDIA Technical Blog, July 2026. URL https://developer.nvidia.com/blo
  g/six-agent-harness-capabilities-for-higher-model-performance/.

Jun Shern Chan, Neil Chowdhury, Oliver Jaffe, James Aung, Dane Sherburn, Evan Mays, Giulio
  Starace, Kevin Liu, Leon Maksin, Tejal Patwardhan, Lilian Weng, and Aleksander Mądry.
  MLE-bench: Evaluating machine learning agents on machine learning engineering, 2024. URL
  https://arxiv.org/abs/2410.07095.

Chroma Research. Context rot. Chroma Research, 2025. URL https://research.trychroma.c
  om/context-rot.

Databricks AI Research Team. Introducing OfficeQA Pro V2: A new benchmark for enterprise
 grounded-reasoning. Databricks Blog, August 2026. URL https://www.databricks.com/blo
 g/introducing-officeqa-pro-v2-new-benchmark-enterprise-grounded-reasoning.

Datacurve. DeepSWE, 2026. URL https://deepswe.datacurve.ai/.

DeepSeek AI. DeepSeek V4: Technical documentation, April 2026. URL https://fe-static.de
  epseek.com/chat/transparency/deepseek-V4-model-card-EN.pdf.

Run-Ze Fan, Zihao Zhang, Simin Ma, Yebowen Hu, Shouju Wang, Kaiqiang Song, Fei Liu, Hamed
  Zamani, and Xiaoyang Wang. An empirical study of harness design for coding agents. arXiv
  preprint arXiv:2609.20804, 2026. URL https://arxiv.org/abs/2609.20804.

Tianyu Fu, Ruoxi Wang, Zihan Min, Zhongqi Ren, Zhihao Li, Tengxuan Liu, Shengxu Mu,
  Hanling Zhang, and Yu Wang. Cache engineering for agents. arXiv preprint arXiv:2610.28577,
  2026. URL https://arxiv.org/abs/2610.28577.

Paul Furgale, Severin Klingler, James Nolan, Matt Staats, Gaia Di Lorenzo, Elisa Martinez Abad,
  Christian Schüller, Razvan Dinu, Alessio Devoto, Pascal Berard, Gal Kaplun, Elad Sarafian,
  Riccardo Roveri, Leon Derczynski, and Ricardo Silveira Cabral. NVIDIA-labs OO agents:
  Native python object-oriented agents. arXiv preprint arXiv:2607.20709, 2026. doi: 10.48550/a
  rXiv.2607.20709. URL https://arxiv.org/abs/2607.20709.

Ifueko Igbinedion, Jillian Ross, Etienne Ricardez, Sertac Karaman, and Eric So. Lost in context:
   Addressing context anxiety in large language models. arXiv preprint arXiv:2607.21616, 2026.
   URL https://arxiv.org/abs/2607.21616.

Sanjay Kariyappa and G. Edward Suh. SideQuest: Model-driven KV cache management
  for long-horizon agentic reasoning. arXiv preprint arXiv:2602.22603, 2026. URL https:
  //arxiv.org/abs/2602.22603.

Kimi Team. Kimi K3: Open frontier intelligence. arXiv preprint arXiv:2607.24653, 2026. URL
  https://arxiv.org/abs/2607.24653. See “Reasoning Effort RL”: trajectories exceeding a
  per-problem token budget receive a reward of −1.


                                                                                             14
                       Letting Models Manage Their Own Context: Where We Stand



Vasilis Kontonis, Yuchen Zeng, Shivam Garg, Lingjiao Chen, Hao Tang, Ziyan Wang, Ahmed
  Awadallah, Eric Horvitz, John Langford, and Dimitris Papailiopoulos. MEMENTO: Teaching
  LLMs to manage their own context. arXiv preprint arXiv:2604.09852, 2026. URL https:
  //arxiv.org/abs/2604.09852.

Tianjian Li, Jingyu Zhang, William Jurayj, Xi Wang, Chuanyang Jin, Mehrdad Farajtabar,
  Eric Nalisnick, and Daniel Khashabi. Self-compacting language model agents. arXiv preprint
  arXiv:2606.23525, 2026. URL https://arxiv.org/abs/2606.23525.

OpenAI. MLE-bench: Lite evaluation. GitHub repository. URL https://github.com/openai/
 mle-bench#lite-evaluation. Accessed November 25, 2026.

OpenAI. Introducing GPT-6.1 Sol, 2026. URL https://openai.com/index/introducing-gpt-6
 -1-sol/.

OpenAI Codex. Add experimental context management activation. GitHub pull request #42385,
 2026a. URL https://github.com/openai/codex/pull/42385.

OpenAI Codex. Codex rust-v0.153.0 release notes. GitHub release, 2026b. URL https:
 //github.com/openai/codex/releases/tag/rust-v0.153.0.

Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E.
  Gonzalez. MemGPT: Towards LLMs as operating systems. arXiv preprint arXiv:2310.08560,
 2023. URL https://arxiv.org/abs/2310.08560.

Qwen Team. Qwen3.6-27B: Flagship-level coding in a 27B dense model, April 2026. URL
 https://qwen.ai/blog?id=qwen3.6-27b.

Rulin Shao, Shannon Zejiang Shen, Junjie Oscar Yin, Yuetai Li, Minheng Wang, Hamish Ivison,
  Radha Poovendran, Nathan Lambert, Teng Xiao, Mike Lewis, Wen-tau Yih, Luke Zettlemoyer,
  and Pang Wei Koh. Context language models. arXiv preprint arXiv:2609.37725, 2026. URL
  https://arxiv.org/abs/2609.37725.

Weiwei Sun, Miao Lu, Zhan Ling, Kang Liu, Xuesong Yao, Yiming Yang, and Jiecao Chen.
 Scaling long-horizon LLM agent via context-folding. arXiv preprint arXiv:2510.11967, 2025.
 URL https://arxiv.org/abs/2510.11967.

vLLM Team. Automatic prefix caching. vLLM documentation. URL https://docs.vllm.ai/e
  n/latest/design/prefix_caching/. Accessed November 25, 2026.

Rui Ye, Zhongwang Zhang, Kuan Li, Huifeng Yin, Zhengwei Tao, Yida Zhao, Liangcai Su, Liwen
  Zhang, Zile Qiao, Xinyu Wang, Pengjun Xie, Fei Huang, Siheng Chen, Jingren Zhou, and
 Yong Jiang. AgentFold: Long-horizon web agents with proactive context management. arXiv
  preprint arXiv:2510.24699, 2025. URL https://arxiv.org/abs/2510.24699.

Alex L. Zhang, Tim Kraska, and Omar Khattab. Recursive language models. arXiv preprint
  arXiv:2512.24601, 2025. URL https://arxiv.org/abs/2512.24601.

Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi
  Cao, Christos Kozyrakis, Ion Stoica, Joseph E. Gonzalez, Clark Barrett, and Ying Sheng.
  SGLang: Efficient execution of structured language model programs. In Advances in Neural
  Information Processing Systems, volume 37, 2024. URL https://arxiv.org/abs/2312.07104.




                                                                                               15

