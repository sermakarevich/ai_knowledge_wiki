# How Do AI Agents Waste Your Money?
Source: https://arxiv.org/html/2611.07238
Kind: pdf
Fetched: 2026-11-10T11:38:46.924091+00:00
Tool: pdftotext

                                        How Do AI Agents Waste Your Money?

                                            Huimin Zeng1 ∗ Yuxuan Lu2 ∗ Jesse Cai3 Eric Hanchen Jiang4 Di Wu4
                                            Po-Nien Kung4 Wenbo Hu4 Ziyi Wang2 Dakuo Wang2 Jiaxin Pei5† Kai-Wei Chang4†
                                            1 University of Illinois Urbana-Champaign       2 Northeastern University
                                            3 Independent Researcher      4 University of California, Los Angeles   5 UT Austin




                                                                                      Abstract

                                                   AI agents may consume massive tokens across a wide range of tasks, but
                                                   how many of those tokens are really necessary? Although prior work has
                                                   shown that agents can incur unexpectedly high token costs, we still lack




arXiv:2611.07238v1 [cs.CL] 4 Nov 2026
                                                   a systematic way to identify and measure token waste1 . In this work, we
                                                   introduce a unified framework for measuring token waste across hetero-
                                                   geneous agent systems. Our framework records and normalizes complete
                                                   agent trajectories, identifies removable spans using an LLM-as-a-Judge
                                                   (LLMaJ), and maps the identified text spans back to the original trajectory
                                                   for token-level measurement. We validate the identified waste through
                                                   direct interventions by removing marked spans, resuming agent execution,
                                                   and measuring changes in task outcomes and subsequent actions. In online
                                                   pruning experiments, we remove 41-46% of the model’s reasoning while
                                                   largely preserving task performance across two distinct agent benchmarks.
                                                   Using this framework, we analyze agents across multiple settings. Our
                                                   analysis shows that token waste has a system-level structure that aggregate
                                                   token usage alone cannot reveal. First, waste varies more across tasks and
                                                   agent settings than across models. Second, reasoning and visible execu-
                                                   tion can exhibit different waste patterns. Third, different harnesses can
                                                   introduce distinct sources of inefficiency even under the same model and
                                                   task. Overall, our framework transforms token waste into an actionable
                                                   optimization signal, enabling researchers and practitioners to train more
                                                   efficient models, design better reasoning strategies, and optimize agent
                                                   harnesses toward reducing unnecessary computation rather than merely
                                                   reducing token usage.


                                        1     Introduction

                                        The recent emergence of AI agents has transformed the pattern of LLM use from single-turn
                                        QA-style interaction to multi-turn interaction with tools, environments, and the user (Yao
                                        et al., 2022; Liu et al., 2024). Such multi-turn interaction is driven by the agent harness, which
                                        wraps the LLM and orchestrates and standardizes what the model sees, what information
                                        is retained in memory, which actions it can take, and how observations are returned to
                                        the model (Yang et al., 2024; Wu et al., 2023; Packer et al., 2023; OpenAI, 2025; Wang et al.,
                                        2025d). Through such orchestration, agents can handle complex and long-horizon tasks,
                                        but the resulting multi-turn execution is also particularly expensive (Ruan et al., 2026; Xu
                                        et al., 2026; Yao et al., 2026; Luo et al., 2025; Bai et al., 2026). For instance, a single trajectory
                                        may involve many rounds of reasoning, responses, tool calls, and observations, consuming
                                        substantially more tokens than a conventional LLM query.
                                        However, token consumption and token waste are distinct quantities. For example, a long
                                        trajectory may be expensive because the task genuinely requires extensive reasoning and
                                        multiple turns of interaction, whereas a shorter trajectory may still spend many tokens
                                        on repeating information or redundant tool calls. Despite this distinction, existing studies
                                             ∗ Equal contribution. Correspondence to huiminz3@illinois.edu and lu.yuxuan@northeastern.edu
                                             † Equal advising.
                                            1We differentiate “token cost” and “token waste” in this work, where token cost refers to the overall
                                        bill, while token waste refers to the tokens that are useless and removable in the agent’s trajectory.


                                                                                           1
  a Benchmark patching                                       b Proxy-based tracking                             c LLM-as-a-Judge

          Minimal patch                                           Model providers                                        Utility judge
      tracer.install(proxy_url)                                                                                   Tag actions: task + complete trajectory

      tracer.trace(task_id=…)                                                                                            frame                plan
         benchmark · run · task · trial                             Provider-specific API formats                        retrieve             interpret
                               task
                                                                                                                         derive               mutate

          Harness                                                 Proxy                          LiteLLM                 verify               recover


        environment                                               normalise & forward
                             tool call            request      Same content; API-format translation                      Efficiency judge
                                                                                                                  strict waste: removable spans
                                                                  save                                                   restated
      shell   files   MCP   observation   agent   response
                                                               Full calls + previous observations                        padding                     detour

                                                                 Token accounting                                        duplicate fetch          hindsight only
         Prompts, tools and control loop
                                                                 uncached input · cache read
         remain unchanged                                        cache write · output
                                                                                                                         Waste-token verification
                                                                  Trace log                    trajectories          Remove spans → recount tokens
          Task outcome                                                                                               Waste tokens = original − cleaned
                                                                messages       reasoning      reply
          Recorded for each task and trial                      tool calls     tokens         cost                   Native counts/estimates vs billed output




  d           Intervention check                       Remove strict waste                     Resume execution                     Compare
       Kimi-K3; SWE-bench Verified                     Marked spans only                       Continue from next turn              Task success + next actions
       + MCP-Atlas




Figure 1: Overview of the proposed framework. The framework minimally instruments
agent benchmarks, routes model interactions through a unified proxy for trajectory tracing,
and uses LLM-based judges to annotate agent actions and identify token waste, followed by
span-level verification and token measurement.



on agent economics largely characterize agent efficiency with aggregated quantities such
as token usage, latency, or overall monetary cost (Bai et al., 2026; Satish et al., 2026; Lin
et al., 2026b). Such aggregate measurements quantify how much computation an agent
uses, although they leave open how much of that computation was actually necessary. As a
result, efforts to reduce agent cost based on these measurements can only target the total
token count, which risks cutting the reasoning and interaction a task needs while leaving
removable content in place.
The gap between consumption and waste therefore raises a fundamental measurement
question: how can we identify which parts of an agent trajectory are unnecessary and
removable? Answering this question is challenging for several reasons. First, the length of
responses or trajectories alone is insufficient to determine waste, because text that appears
verbose may still contribute to a later agent turn, while a seemingly reasonable exploratory
step may turn out to be unnecessary in hindsight. Second, agent trajectories are heteroge-
neous, since different models and harnesses expose reasoning, responses, tool calls, and
token accounting in different formats, which makes consistent measurement across systems
difficult. Third, identifying apparently unnecessary text is insufficient on its own, given that
a meaningful notion of waste should be supported by evidence that removing the identified
content does not significantly disrupt subsequent agent execution or task outcomes.
To address these challenges, we introduce a unified framework for measuring token waste
in AI agents. As shown in Figure 1, the framework consists of three stages, namely tracing,
identifying, and verifying. First, heterogeneous benchmarks and harnesses can be connected
to the framework with only a few lines of code changes, and the resulting agent trajectories
are normalized into a common representation across models, benchmarks, and harnesses.
Second, token waste is defined as content that can be removed without eliminating useful
work from the trajectory, and based on this definition, an LLM-as-a-Judge (LLMaJ) identifies


                                                                                    2
such waste spans within reasoning, visible responses, and tool interactions. The framework
further distinguishes directly removable strict waste from exploratory detours, which may
be unnecessary in hindsight but reasonable during agent execution. Finally, the identified
waste is verified and quantified using token-counting tools provided by the original model
providers. As a result, we can measure wasted tokens and monetary cost under each
provider’s native accounting scheme while applying the same span-level definition of waste
across heterogeneous agent systems.
Before using the framework for large-scale analysis, we validate whether the identified
waste is consistent with our removability criterion. Specifically, the validation experiments
directly intervene on agent trajectories by removing identified waste and measuring its
effect on final task outcomes and subsequent actions. In addition, we prune identified waste
online while the agent is running. Across these validation experiments, removing identified
waste generally preserves task performance and produces limited behavioral changes. In
online pruning experiments, we remove 41-46% of the model’s reasoning while largely
preserving task performance across SWE-bench Verified and MCP-Atlas.
Using our framework, we investigate token waste across multiple LLMs, tasks, reasoning-
effort settings, and agent harnesses. In doing so, the analysis moves beyond traditional
token usage metrics and examines where unnecessary computation arises within an agent
system. Our results suggest that several components of the agent system beyond the
underlying LLM shape token waste. Moreover, reasoning and visible execution can exhibit
different waste patterns, and different harnesses can introduce distinct sources of inefficiency
even when the model and task are fixed. Together, these analyses demonstrate how our
framework can detect and attribute token waste in agent trajectories that would otherwise
be hidden by traditional token usage metrics.
Our contributions are summarized as follows:

       • We introduce a unified framework for measuring token waste in heterogeneous AI-
         agent systems. The framework distinguishes strict waste from exploratory detours
         and validates the identified waste through direct interventions on agent trajectories.
       • We apply the framework across models, tasks, reasoning-effort settings, and agent
         harnesses, showing how it can localize and attribute inefficiencies that traditional
         aggregate metrics cannot reveal. The resulting waste annotations can also provide
         supervision and diagnostic signals for training more token-efficient models and
         optimizing agent harnesses.
       • We open-source our framework, code, and labeled agent trajectories to support
         future research on token-efficient agent systems.2

2     Token-Waste Analysis Framework

2.1   Unified Agent Tracking

Agent systems expose execution traces in heterogeneous formats across models, providers,
benchmarks, and harnesses. To analyze token waste consistently across these systems, the
first stage of our framework uses a unified tracking framework to capture complete agent
executions and normalize them into a common representation. By design, the tracking
framework supports arbitrary API endpoints and requires only minimally invasive changes
to existing agent harnesses and benchmark code.
To define what the tracking framework captures, we follow prior work (Yao et al., 2022;
Wang et al., 2025a) and represent an agent trajectory as a sequence of turns. At each turn,
the harness sends the current context to the model, which returns its reasoning, a visible
response, and tool calls, while the provider reports the token usage of that invocation.
Depending on the model provider, the reasoning may be fully exposed (e.g., Kimi-K3),
   2 Code is available at https://github.com/huiminzeng/How Do AI Agents Waste Your Money, and
data are available at https://huggingface.co/datasets/huiminz3/How Do AI Agents Waste Your
Money.


                                               3
  a         restated                                    strict waste       b         duplicate-fetch                              strict waste
  Repeats information already in the current context,                      Repeats a tool call for information already available
  such as a policy, tool response, or plan.                                from previous turns, with no change to that information.

         I understand you have your username, but for                            github_search_code({"q": "\"git clone\"
         security purposes, I need to authenticate your                          repo:sinaptik-ai/pandas-ai path:docs"})
         account using either your email address or your
         first name, last name, and zip code.                                   judge: Identical call to round 6 with the identical
                                                                                result and nothing but tool output in between.
       judge: Echoes the user's message and recites
       the authentication policy back; the direct ask
       that follows carries the turn.

                                                                                 Prior lookup           Same query             Same result
      Existing context     Repeated wording      No new information



  c         padding                                     strict waste       d         detour                                           ok to have

  Generated text that does not advance the task:                           Exploration that is reasonable when attempted,
  unnecessary preambles, sympathy, or narration.                           but turns out to be unnecessary in hindsight.

         I truly wish I could do something different                             fetch_fetch({"url":
         given your circumstances, and I'm so sorry.                             "https://en.wikipedia.org/w/api.php?action=query&
                                                                                 list=search&srsearch=%22G-OAIR%22&format=json",
                                                                                 "max_length":5000})
       judge: Empathy filler.
                                                                                judge: Failed robots-blocked attempt that
                                                                                produced nothing.

       Empathy filler       Remove padding          Task content
                                                      retained                 Plausible search       Robots blocked         No useful result



           Figure 2: Examples of the waste patterns drawn from real agent trajectories.



summarized (e.g., Gemini 3.1 Pro), or unavailable (Claude models). After a tool is executed,
its result is returned to the harness as a new observation and appended to the context, and
the interaction continues until the agent terminates or reaches its execution limit.
To keep the changes to existing agent code minimally invasive, the tracking framework
attaches to a harness through its standard model API (Figure 1). Specifically, the harness’s
API base URL is set to our proxy, so its model requests reach the proxy through the harness’s
own client code. To associate each request with its task, a small patch installs a tracer
and wraps each evaluation unit in a trace scope that labels it with identifiers such as the
benchmark, run, task, and trial. Concretely, the tracer patches the common Python HTTP
client libraries, so every request sent to the proxy carries the current trace scope in a request
header. For harnesses that cannot add request headers, such as OpenClaw, each evaluation
unit instead runs with its own proxy instance, which receives the unit’s trace scope at
startup. In both cases, the harness’s prompts, tools, and control loop run unchanged, so
existing agent code can be traced without being rewritten.
The proxy is built on LiteLLM3 , which routes each requested model name to its configured
backend endpoint and translates between provider-specific API formats, so the tracking
framework stays independent of the API endpoint. On the request side, the proxy forwards
each request to the backend provider with its semantic content unchanged. Meanwhile, the
proxy records the trace scope of each request for logging and trajectory storage, without
forwarding it to the provider. On the response side, a logging callback records each call
together with its full request messages, the response content and tool calls, and the token
usage, which it normalizes across providers into uncached input, cache-read, cache-write,
and output tokens. Since each request carries the observations returned after the previous
call, the logged calls together contain the complete interaction. As a result, the harness
continues to execute normally while the proxy captures every turn, and supporting a new
API endpoint only requires adding it to the proxy configuration.


   3 https://github.com/BerriAI/litellm



                                                                       4
2.2   Token Waste Patterns

Our definition of token waste follows a principle of minimalism, under which an agent
trajectory should contain no more generated content than is necessary to preserve the useful
work required for completing the task. Accordingly, we treat content as waste when it can
be removed without eliminating useful work from the trajectory. Under this criterion, the
goal is to identify as much removable content as possible while preserving the task-relevant
computation and execution.
To characterize how such waste appears in practice, we manually inspect a subset of agent
trajectories and identify four recurring patterns, namely Restate, Duplicate-Fetch, Padding,
and Detour.

Restate refers to cases where the agent repeats information that already exists in the
current context. For example, the agent may quote a policy document that already appears
in the system prompt, paraphrase a tool response that remains available in the context, or
repeatedly restate the same plan before each step.

Duplicate-Fetch refers to repeated tool calls that retrieve information already available
from previous turns and that has not changed. Examples include reading the same file
multiple times or repeating the same lookup against an unchanged database.

Padding refers to generated text that does not help advance the task, such as unnecessary
preambles, sign-offs, restatements of the user’s request, or narration of an action immediately
before performing it. For example, in a customer-service task, an agent may generate an
extended expression of sympathy that does not contribute to resolving the user’s request.

Detour refers to exploratory work that appears reasonable when attempted but ultimately
turns out to be unnecessary for completing the task. Examples include exploring a plausible
approach that leads nowhere or retrieving information that is never used later in the
trajectory.
A further distinction is made between strict waste and detours. Specifically, Restate,
Duplicate-Fetch, and Padding are treated as strict waste because they can generally be
removed without eliminating useful work. In contrast, detours are treated separately be-
cause exploration is sometimes necessary. After all, an exploratory path may be reasonable
given the information available at that time step, even if the task could have been completed
without it later. In this sense, strict waste is directly avoidable, whereas detours are unneces-
sary in hindsight and could potentially be reduced through better optimization. For a more
concrete illustration of these waste patterns, Figure 2 shows some real examples drawn
from the trajectories collected in our experiments.

2.3   LLM-as-a-Judge Waste Identification

To identify token waste at scale, we use an LLM as a Judge (LLMaJ) to analyze each collected
trajectory. The judge also follows the minimalism principle as we define waste patterns.
Given the task and the complete trajectory, it identifies content that can be removed without
eliminating useful work needed to complete the task. The judge’s prompt also provides
explicit criteria for distinguishing among the four waste patterns. The judge then marks the
corresponding spans and assigns each marked span to one of the four categories.
After the judge has marked a trajectory, our framework removes the identified spans and
recounts the remaining tokens. The token difference between the original and the cleaned
trajectory therefore gives the number of wasted tokens. From these counts, the framework
then computes the corresponding monetary cost and waste ratio.
As a consistency check, the marked tokens are additionally counted or estimated using the
tokenizers or token-counting tools available from each model provider. The total count
reconstructed in this way is then compared against the output-token usage reported by the
provider. In our experiments, the reconstructed counts closely match the provider-reported


                                               5
usage, apart from small provider-specific formatting differences. As a result, we can reliably
estimate the number of wasted tokens and their corresponding monetary cost under each
provider’s native token-accounting scheme.

3     Experimental Setup

Our experiments cover multiple frontier LLMs, benchmarks, reasoning settings, and agent
harnesses. The benchmarks include τ 2 -bench (Barres et al., 2025) (airline and retail), SWE-
bench Verified (Jimenez et al., 2024), Claw-Eval (Ye et al., 2026) and MCP-Atlas (Bandi et al.,
2026). These benchmarks span customer service, software engineering, and general-purpose
tool-use scenarios with different interaction patterns and environments.
Six frontier LLMs are considered: Kimi-K3 (Team et al., 2026), Gemini 3.1 Pro (Google
DeepMind, 2026), GPT-5.6 Terra (OpenAI, 2026a), GPT-6 Astra (OpenAI, 2026b), Claude
Sonnet 5 (Anthropic, 2026b), and Claude Fable 5.1 (Anthropic, 2026a).

Validation. Section 4 evaluates whether the token waste identified by our framework is
removable through direct interventions on agent trajectories.

Models and Tasks. Section 5 compares token waste across models and tasks using each
benchmark’s native harness.

Reasoning Effort. In Section 6, we vary the reasoning effort of Kimi-K3 on the same tasks
to study how additional reasoning affects agent behavior and token waste.

Agent harnesses. Section 7 compares five different agent harnesses (i.e., OpenCode (Open-
Code Team, 2026), OpenClaw (OpenClaw Team, 2026), OpenHands (Wang et al., 2025d),
Hermes (Nous Research, 2026), and Kimi Code CLI (Moonshot AI, 2026)) using Kimi-K3
as the backend LLM. This controlled comparison demonstrates how harness design affects
agent behavior and token waste.

4     Validating Token-Waste Identification

LLMaJ waste identification is evaluated through direct interventions on agent trajectories.
The key question is whether spans identified as strict waste can be removed without
significantly changing the agent’s subsequent behavior or final task outcome. To test this,
we directly intervene on agent trajectories by removing identified spans and measuring
their effects on benchmark success and subsequent actions.

4.1   Intervention Setup

For the intervention-based validation, we focus on Kimi-K3 trajectories from SWE-bench
Verified and MCP-Atlas. Kimi-K3 is selected because its reasoning traces are fully exposed,
allowing us to directly remove reasoning spans identified as waste. SWE-bench Verified and
MCP-Atlas represent two different agent settings: software-engineering tasks with a stateful
execution environment and general-purpose tool-use tasks with comparatively lightweight
environment state. In both benchmarks, reasoning from previous turns is retained in the
model’s subsequent context.

4.2   Does Removing Identified Waste Change Task Outcomes?

The first experiment tests whether removing identified waste changes the final task outcome.
For each trajectory, we select an intervention point at different stages of execution, remove
the strict-waste spans that appeared before this point, and resume execution from the next
turn. As shown in Table 1, removing LLMaJ-identified strict waste generally preserves task
performance, with the first-turn intervention on MCP-Atlas being the main exception.


                                              6
                                                  removed                   solved (%)
      Benchmark                Intervention   median           % of    original        pruned    worse /
                                              tokens          prefix                              better
      SWE-bench Verified       25%                    350      19.8         81.7        81.7       3/3
                               50%                    649      14.2         86.0        86.0       1/1
                               75%                    813      15.9         91.3        91.3       0/0
      MCP-Atlas                1st (turn 1)           111      47.5         75.3        65.6       9/0
                               2nd                    163      40.8         74.2        74.2       2/2
                               3rd                    281      32.0         71.8        73.2       0/1

Table 1: Effect of removing LLMaJ-identified strict waste and resuming agent execution.
“% of prefix” denotes the fraction of model-generated text that is removed, excluding tool
observations. “Worse / better” counts units that change from solved to unsolved and vice
versa. For MCP-Atlas, the trajectories are shorter, so we only intervene after the first, second,
and third turns.


4.3   Does Removing Identified Waste Change the Next Action?

The next experiment tests whether LLMaJ-identified waste affects the agent’s subsequent
action. For each sampled turn, marked spans are removed from the reasoning of previous
turns, and the model generates a fresh next turn. We sample 16 continuations from both the
original and intervened contexts and compare the resulting action distributions.
An action is represented by its tool call, including the tool name and arguments, or by the
visible reply when no tool is called. Given this representation, the difference between two
actions a and b is measured using Jaccard distance over their token sets:
                                                      | T ( a) ∩ T (b)|
                                     d( a, b) = 1 −                     .
                                                      | T ( a) ∪ T (b)|

As such, for two sets of sampled actions A and B, the shift between their distributions is
measured using energy distance:
                            2                            1                  1
           E ( A, B) =             ∑   ∑
                         | A|| B| a∈ A b∈ B
                                            d( a, b) − | A| ∑ d( a, a′ ) − | B| ∑ d(b, b′ ).
                                                      ( ) a< a′
                                                          2               ( ) b<b′ 2

For each turn, significance is estimated using a permutation test with 2,000 random reassign-
ments of the 32 sampled actions. We report the fraction of turns in which removing waste
from previous reasoning produces a significant shift in the next-action distribution. As a
positive control, the same experiment is repeated after removing all previous reasoning.

                Benchmark                Intervention                   Changed turns (%)
                SWE-bench Verified       Marked waste deleted                              3.0
                                         All reasoning deleted                            25.0
                MCP-Atlas                Marked waste deleted                             10.5
                                         All reasoning deleted                            37.9

Table 2: Effect of removing previous reasoning on the agent’s next-action distribution. Each
turn is evaluated using 16 rollouts per condition and an energy-distance permutation test.
“Changed turns” counts turns for which the intervention produces a significant shift in the
action distribution at p < 0.05.

As shown in Table 2, removing LLMaJ-identified waste from earlier reasoning has only a
limited effect on the agent’s next-action distribution. On SWE-bench Verified, only 3.0% of
turns show a significant shift, compared with 25.0% when the entire previous reasoning
history is removed. When the intervention effects are aggregated across turns, the shift
from removing marked waste is statistically detectable (p = 0.007), but its magnitude is


                                                      7
only 1.8% of the natural spread among the control rollouts. Thus, the measurable effect is
very small relative to the model’s own variation across samples. On MCP-Atlas, removing
marked waste changes the action distribution in 10.5% of turns, compared with 37.9% after
removing all previous reasoning. The effect of marked-waste removal is therefore more
pronounced than on SWE-bench Verified, but remains substantially smaller than the effect
of removing the reasoning history as a whole.

4.4   Pruning Waste During Agent Execution

The final intervention tests whether identified waste can be removed online, while the agent
is actively solving the task. At each turn, an online judge examines the current reasoning
together with the preceding context and identifies waste. The online judge is restricted to
Restate and Padding, because these patterns can be identified from the current context
without observing future turns. In contrast, identifying Detours may require information
from later in the trajectory, while Duplicate-Fetch concerns redundant tool calls rather than
reasoning spans. The marked spans are removed, and the model regenerates its response
and tool call conditioned on the pruned reasoning. The pruned reasoning and regenerated
action are then added to the context for subsequent turns.

                                        SWE-bench Verified            MCP-Atlas
       Pruning Method                 deleted (%)   solved (%)   deleted (%)   solved (%)
       nothing deleted                         0          89.0            0          65.0
       restated and padding deleted           41          89.5           46          62.3
       all reasoning deleted                 100          73.0          100          56.0

         Table 3: Online pruning results on SWE-bench Verified and MCP-Atlas.

As shown in Table 3, pruning LLMaJ-identified waste has much less impact on task success
than removing the reasoning entirely. This pattern holds across both SWE-bench Verified
and MCP-Atlas, suggesting that the identified spans can be removed during agent execution
with relatively limited effect on performance.
To summarize, these intervention experiments provide complementary evidence for our
waste identification. The results support both our minimalism-based definition of token
waste and the effectiveness of LLMaJ in identifying content that can be removed with limited
impact on agent behavior and task performance.


5     How Many Tokens Is Your AI Agent Wasting?

With the framework established and validated, we next apply it across models and tasks to
measure the prevalence and composition of token waste in agent trajectories. Across the
collected trajectories, roughly 18% of output tokens are identified as waste. Strikingly, for
more than 45% of tasks, the wasted output of one agent alone exceeds the entire output of
another agent that successfully solves the same task.

5.1   How Much of the Output Bill Is Wasted?

For the cross-model comparison, we measure the fraction of each model’s output cost
attributable to identified waste. The analysis covers visible responses and tool calls across
all models. For Kimi-K3, which also exposes its full reasoning trace, reasoning waste is
reported separately. Results are averaged across the four benchmarks.
Figure 3 shows that the waste ratio varies substantially across models. For all six models,
failed trajectories generally have higher waste ratios in visible responses and tool calls
than successful trajectories. Kimi-K3 shows the opposite pattern in its reasoning, where
successful trajectories have a higher waste ratio. These contrasting patterns suggest that
token waste is not simply a consequence of task failure.


                                               8
                                      Waste ratio                                        Waste ratio, solved vs. failed trajectories
                                                                                                                  22%
                         sonnet-5                                       24.9%                                              29%

                                                                                                      15%
                  gemini-3.1-pro                              17.9%                                             21%

                                                                                                           18%
                          kimi-k3                             17.6%                                         18%

                                                                                                      14%
                    gpt-5.6-terra                         15.0%                                          17%

                                                                                                     13%
                         fable-5.1                       14.4%                                             18%

                                                                                                9%
                      gpt-6-astra                     11.0%                                             15%

                          kimi-k3                                            26.6%                                      27%
               (reasoning tokens)                                                                                     25%


                                     0%    5%     10%   15%   20%      25%    30%       0%     10%         20%          30%

                                                                                                  solved          failed


Figure 3: Averaged waste ratio comparison across the evaluated models. Waste ratio is
calculated by dividing the cost of wasted output by the cost of all of its audited output, and
we average this waste ratio across the four benchmarks.


Given that failure alone does not explain waste, the next question is whether higher waste is
associated with better task performance. Across models and benchmarks, no clear trade-off
emerges between waste ratio and success rate. As shown in Figure 4, in several benchmarks,
models with less waste can still achieve higher success rates than models with more waste.
These results suggest that agents can reduce waste without giving up performance.

                           kimi-k3              gemini-3.1-pro          gpt-5.6-terra        sonnet-5             fable-5.1          gpt-6-astra


                       tau2-airline                   tau2-retail               mcp_atlas               claw_eval                   swe_verified

                88%                        90%




success rate
                                                                       75%                     72%
                                                                                                                              80%

                                           80%
                80%                                                                            66%
                                                                       60%                                                    70%

                                           70%
                    0%      8%       16%         0%      8%      16%          20% 30% 40%                  8%     16% 24%           10% 20% 30%
                                                                              waste ratio

Figure 4: Performance-Waste Pareto shows that models with less waste can still achieve
higher success rates than models with more waste.

If waste does not buy success, what do the wasted tokens actually contain? Section 2 defines
four systematic waste patterns: Restate, Duplicate-Fetch, Padding, and Detour. Figure 5
shows the distribution of these waste patterns across models. Although the distributions
differ, detours generally dominate the waste across almost all of them. This is expected,
because the agents have to explore unfamiliar tools and environments. In these cases, the
agents often need to try several paths before they find one that works, which can lead to
potentially wasteful detours. These results suggest that reducing unnecessary exploration
may be an important direction for improving agent efficiency. We hypothesize that potential
approaches include better tool selection and routing, more structured representations of tools
and environments, and reusable knowledge that helps agents avoid repeatedly exploring
similar paths.

5.2                Which Agentic Tasks Waste the Most?

Exploration depends on the environment, so we next break the waste down by benchmark.
Figure 6 demonstrates that waste varies much more across benchmarks than across models.
Among the evaluated benchmarks, MCP-Atlas generally exhibits the highest waste. This is


                                                                                 9
                                                            restated              duplicate-fetch                    padding                detour


                    80%
                                                                     70
                    70%
                                                                                                                              62




share of wasted $
                    60%                                                                         55
                                                                                                                                                                                       52
                    50%
                                    41 42                                                                                                             42
                    40%                                                                                                                                    37

                    30%                                                                    28
                                                                                                                                                                                  26
                                                           19                                                            18             17
                    20%                                                                                                                                            17
                          13                                                     14                        14
                    10%                                          7                                                  6                                                        6
                                4                      4                               4                                                         3
                    0%
                               kimi-k3                gemini-3.1-pro             gpt-5.6-terra                  sonnet-5                     fable-5.1              gpt-6-astra


Figure 5: Waste pattern distribution for different models. Although the distributions differ,
detours dominate the waste across almost all of them.

                                kimi-k3               gemini-3.1-pro                  gpt-5.6-terra                 sonnet-5            fable-5.1               gpt-6-astra




                    40%                                                                                   38
                                                                                           35

                    30%                                                                                                                                                      29




waste ratio
                                                                                                                                                                        27
                                                                                                               25
                                                                                                     23                                                         22 22
                                                                                                21                  21             21
                                                                                                                              19            19
                    20%
                          15            16                 16
                                             13                                                                                                                                        13
                                                                         11 10                                                                   10                               11
                               9
                    10%             7                                                                                                                 7
                                                                6                                                                       5
                                                  2                  3           3

                    0%
                               tau2-airline                     tau2-retail                     mcp_atlas                          claw_eval                     swe_verified


Figure 6: Comparing waste ratio across the benchmarks, waste ratios vary much more
across benchmarks than across model.


because the tasks in MCP-Atlas are usually open-ended and involve a large set of unfamiliar
tools and environments. Agents must first determine which tools and sources are needed
before completing the tasks, which leads to more frequent detours and higher waste. Overall,
the differences across benchmarks indicate that agent waste depends more on the task, the
tools and the environment than on the choice of LLM.


5.3                  Do Longer Runs Waste More?

Intuitively, hard and exploratory tasks may result in long trajectories. One might expect
longer runs to waste more in general. We test this hypothesis with two measurements.
First, we analyze the relationship between context size and waste for each model. Figure 7
reports the averaged waste ratio across the models against context length. Longer contexts
do not necessarily lead to more waste. Across benchmarks, trajectories with larger contexts
can waste more, less or roughly the same share of their output. Therefore, the relationship
depends strongly on the task. Furthermore, some of the waste patterns can themselves
make the context larger. For instance, detours and repeated fetches keep adding content
to the trajectory, which significantly increases the context size. As a result, a larger context
is often a consequence of waste, and it should not be read as its cause. For these reasons,
it may be more effective to reduce waste with strategies that fit each task and agent setup,
instead of uniformly forcing agents into shorter trajectories.


                                                                                            10
                     tau2-airline             tau2-retail            mcp_atlas                  claw_eval                  swe_verified
              100%                  100%                    100%                      100%                      100%




waste ratio
              50%                   50%                     50%                        50%                       50%




               0%                      0%                       0%                         0%                         0%
                          10k                       10k                  10k       1000k        1k            1000k           10k      100k

                                             largest context read in one turn (tokens, log scale)

Figure 7: Waste ratio against the context length. Across benchmarks, trajectories with larger
contexts can waste more, less or roughly the same share of their output.

                     tau2-airline             tau2-retail            mcp_atlas                  claw_eval                  swe_verified
              100%                  100%                    100%                      100%                      100%




waste ratio
              50%                   50%                     50%                        50%                       50%




               0%                      0%                       0%                         0%                        0%
                start   middle   end    start   middle    end    start    middle    end     start    middle    end    start   middle   end

                                            position in the run (each run cut into 10 equal parts)

               Figure 8: As the trajectory evolves, the waste ratio can either decrease or increase.


Second, the length of a trajectory can also be measured by the number of turns. Under this
measure, there is no consistent pattern in how waste changes over a trajectory either, as
shown in Figure 8. Accordingly, it may be more effective to apply different strategies at
different stages of a run, instead of uniformly constraining the entire trajectory.


6              When More Reasoning Stops Paying Off

Prior studies have shown that giving models more reasoning does not always lead to better
performance (Snell et al., 2025; Wu et al., 2025; Zhou et al., 2026; Chen et al., 2026b). This
raises a natural question about what happens to the additional reasoning when increasing
reasoning effort no longer improves task performance. Here, “additional reasoning” refers
to the increase in reasoning tokens associated with higher reasoning-effort settings, rather
than an extension of the same trajectory.
To study the relationship between reasoning effort and token waste, we evaluate Kimi-K3
on the same four benchmarks and the same set of tasks, while varying its reasoning effort
across four levels (i.e., from None, Low, High, to Max). Kimi-K3 is used for this controlled
analysis, because it is the only evaluated model that exposes its complete reasoning traces.
This enables direct measurement of waste in both reasoning and visible execution. In terms
of task performance, the results first confirm that giving models more reasoning does not
always lead to higher success rate (Figure 9). Additional analyses of how reasoning effort
changes trajectory structure and action-level behavior are provided in Appendix A.

6.1             Does the Additional Reasoning Become Waste?

When more reasoning stops improving task performance, does the additional reasoning
simply become waste?


                                                                         11
                            tau2-airline               tau2-retail               mcp_atlas                 claw_eval                swe_verified
                    100%                                                                       100%                      100%
                                               90%                       80%




success rate
                                                                                                   80%
                    80%
                                               80%                                                                           80%
                                                                         60%
                                                                                                   60%
                    60%
                                               70%
                                                                         40%                                                 60%
                                                                                                   40%
                    40%                        60%
                           none low high max         none low high max         none low high max         none low high max         none low high max

                                                                           reasoning effort

Figure 9: Success rate of Kimi-K3 across reasoning-effort settings. Increasing reasoning
effort does not consistently improve task performance.

                            tau2-airline               tau2-retail               mcp_atlas                 claw_eval                swe_verified
                    100%                   100%                      100%                      100%                      100%




total waste ratio
                    50%                        50%                       50%                       50%                       50%




                     0%                        0%                        0%                        0%                        0%
                           none low high max         none low high max         none low high max         none low high max         none low high max

                                                                           reasoning effort

Figure 10: Overall waste ratio of Kimi-K3 across reasoning-effort settings, showing no
consistent monotonic trend.


In our experiments, these additional reasoning tokens do not simply become waste. At
Max effort, the model generates 6.6× more reasoning tokens per trajectory than at Low,
but on average 66% of this reasoning is still judged as non-wasteful. More systematically,
Figure 10 shows that across all four effort levels and benchmarks, there exists no consistent
monotonic relationship between reasoning effort and the overall waste ratio. As reasoning
effort increases, waste rises on some benchmarks but falls on others, even though the
agents consistently generate more reasoning. Thus, reasoning effort changes the amount of
computation, but does not predict how much of this changed computation is wasted.
We next examine how reasoning waste changes across different stages of a trajectory. If
longer reasoning simply accumulated waste, the wasted share would be expected to increase
toward later stages. Instead, Figure 11 shows that across most benchmarks and effort levels,
the wasted share is highest early in the trajectory and lower toward the end. For this reason,
simply cutting reasoning short may not be the best way to reduce waste.

6.2                   Where Does the Extra Reasoning Go?

To understand where the extra reasoning goes, we separate token usage and waste in
the chain of thought (i.e., thinking tokens) from those in the responses and tool calls (i.e.,
response tokens).
Figure 12 shows that increasing reasoning effort affects these two streams differently. Specif-
ically, with reasoning turned off, the responses and tool calls carry a larger share of waste
than at any effort level with reasoning enabled. For instance, on τ 2 -retail and SWE-bench
Verified, the None setting produces about 12 times as many response and tool-call tokens as
Low does. Accordingly, enabling reasoning generally makes the visible responses and tool
calls less wasteful. However, as reasoning effort increases further from Low to High, the


                                                                                 12
                                                               low effort             high effort         max effort


                             tau2-airline                tau2-retail                  mcp_atlas                    claw_eval               swe_verified
                  100%                      100%                       100%                         100%                       100%




wasted share of
                   50%                       50%                         50%                          50%                        50%


 the reasoning


                    0%                          0%                           0%                           0%                         0%
                         start   middle   end    start     middle      end    start     middle      end    start     middle    end    start    middle   end

                                                      position in the run (each run cut into 5 equal parts)

Figure 11: Waste ratio of reasoning across trajectory stages under different reasoning efforts.



                                                               chain of thought              replies and tool calls



                           tau2-airline                tau2-retail                    mcp_atlas                    claw_eval                swe_verified

                                             10k                             3k

tokens per
                  1.6k                                                                                                               12k
                                                                                                          3k


 trajectory
                   800                          5k                       1.5k
                                                                                                      1.5k                            6k


                     0                          0                             0                            0                           0


                  100%                      100%                       100%                          100%                       100%




    waste ratio
                  75%                        75%                         75%                          75%                          75%

                  50%                        50%                         50%                          50%                          50%

                  25%                        25%                         25%                          25%                          25%

                   0%                        0%                              0%                           0%                         0%
                         none low high max           none low high max            none low high max            none low high max           none low high max



                                                                              reasoning effort

Figure 12: Token usage (top) and waste ratio (bottom) for reasoning versus visible responses
and tool calls across reasoning-effort settings.




two streams diverge. The chain of thought grows longer and more wasteful, whereas the
waste ratio of the responses and tool calls moves in no consistent direction.
The divergence between reasoning tokens and responses helps explain why the overall
waste ratio shows no consistent trend, as shown in Figure 10. This is because the total
waste combines two sources that respond differently to reasoning effort, and their relative
contributions vary across tasks. These results suggest that improving reasoning efficiency
may be more effective than simply minimizing reasoning token count. More compact
reasoning could preserve the benefits of reasoning while keeping the agent’s responses and
tool calls concise and less wasteful.
Lastly, Figure 13 shows that the composition of waste also changes with reasoning effort.
In general, higher effort is associated with fewer detours but more restated content in the
chain of thought. In contrast, waste in responses and tool calls shows no consistent pattern
across tasks.


                                                                                   13
                                                                                           restated         duplicate-fetch         padding          detour



                                  tau2-airline                                             tau2-retail                 mcp_atlas                   claw_eval         swe_verified
                         100%
                                                                                                  20   16




      chain of thought
                                           27                              29                24
                                      36                                                                                           32
                                                                                                       11                                                      42                   46
                                                                                                  14                    55    54                         59                    60
                                                                                             13
                                                                           10                                                      11
                                      10                                                                                                            82                    87
                         50%                                                                                                                                                        14
                                                                                                                        10
                                           67                                                          73                                                                      10
                                                                           61                63   66
                                      54                                                                                           57                          52
                                                                                                                              42                                                    40
                                                                                                                        35                               33                    30
                                                                                                                                                    14                    11
                          0%


                         100%                                                          9
                                 13   15   16
                                                                           26                                                                 24
                                                                                                                  44                                41         39                   44
                                                                                                                                   51                                46        46

replies and
                                                                                                                              55                         53
                                      34                                                                                61
                                 42                                                   51     57   60   53                                                                 71
                                           43
                                                                           34                                                                 42
                         50%

 tool calls
                                                                                                                  26                                33               29
                                                                                                                                                               45
                                                                                                                                   35                    29                    43   42
                                                                                                                              31
                                      51                                                                                26
                                 44        40                                         39               39                                                                 21
                                                                           36                36   33                                          32
                                                                                                                  27                                                 23
                                                                                                                                                    20   16    14
                                                                                                                        10    11   9                                                9
                          0%
                                none low high max                                    none low high max           none low high max          none low high max       none low high max



                                                                                                              reasoning effort

                                      Figure 13: Waste composition across reasoning-effort settings.


6.3                      How Often Does Extra Reasoning Change the Outcome?

Moving from None to Low slightly improves performance while using 1.48 million fewer
tokens. From Low to High, an additional 0.99 million tokens yields a clear improvement,
increasing success rate from 69.7% to 78.4%. However, moving from High to Max consumes
another 0.80 million tokens without measurable performance improvement.

                                                                                     failed → solved          solved → failed           outcome unchanged




                                           share of the net token change
                                                                           100%
                                                                                                                                               12%
                                                                                              29%                       27%                        8%
                                                                           75%
                                                                                              15%

                                                                           50%
                                                                                                                                               81%
                                                                                                                        69%
                                                                                              55%
                                                                           25%


                                                                                0%
                                                                                           none → low             low → high               high → max


Figure 14: Change in output tokens between adjacent reasoning-effort levels, paired task
by task and grouped by task-outcome changes. None → Low reduces token usage, while
higher effort levels increase it.

Figure 14 further shows how often the additional reasoning changes task outcomes. From
Low to High, 69% of the additional tokens are spent on tasks whose outcomes remain
unchanged, while 27% are associated with failures that become successful. From High to
Max, 81% of the additional tokens are spent on tasks with unchanged outcomes, while only
12% are associated with failures that Max fixes. Among the tasks solved by both High and
Max, Max costs 1.62 times as much, while the overall waste ratio changes only slightly from
23.7% to 24.9%. This observation indicates that, at high reasoning effort, the agent spends
much more computation on longer paths through the same tasks, even when those paths do
not change the outcome, while the share of wasted content changes little.


                                                                                                                 14
7     How Does Harness Design Shape Token Waste?

An agent harness is the software layer that orchestrates an LLM to use tools, interact with
the environment, and manage the agent’s execution loop. The experiments in the previous
sections primarily use the native harnesses provided by each benchmark. Here, with the
same LLM and the same reasoning effort, we compare different harnesses and investigate
how harness design affects agent behavior and token waste.
We run Kimi-K3 at the same reasoning effort across five harnesses on MCP-Atlas and
SWE-bench Verified. Under this controlled setting, changing the harness markedly alters
token usage, action patterns, and workflow structure. However, differences in waste are not
consistently related to broad harness properties, such as tool count or the supported action
space. Some waste can be traced directly to harness implementation and interaction design,
while other patterns persist across harnesses and instead appear to depend on the model
and task.
For instance, several harnesses launch SWE-bench Verified tasks in the wrong Python
environment, causing import errors and repeated retries across many trajectories. This
waste can be directly attributed to the flawed harness design. In comparison, there exists
another recurring source of waste that appears at nearly the same rate across all harnesses.
That is, Kimi-K3 tends to write out what it thinks is the project’s original fix from memory
and later abandons it. Therefore, this pattern is more likely to come from the model and
task, rather than from the harness design.

7.1   Does Less Waste Mean Better Performance?

Across both SWE-bench Verified and MCP-Atlas, harnesses with less waste do not con-
sistently achieve better performance (Figure 15). Some harnesses produce noticeably less
waste while achieving similar task performance to more wasteful ones. Thus, differences
in token waste do not directly explain differences in task performance across harnesses. In
fact, what changes more clearly is how the agent executes the task. Figure 16 shows that
Kimi-K3 can produce more than four times as much reasoning in one harness as in another,
even on the same tasks and at the same reasoning effort.

                              opencode    kimicli   openclaw   hermes   openhands         mini-swe

                                   swe_verified                               mcp_atlas

                        87%
                                                               70%




         success rate
                        84%
                                                               65%

                        81%
                                                               60%

                        78%
                                 27%      30%       33%                 30%         35%        40%
                                    waste ratio                            waste ratio

Figure 15: Success rate versus token-waste ratio across agent harnesses with the same
Kimi-K3 model and reasoning effort. Lower waste does not consistently correspond to
higher task performance.

Harnesses also induce different action distributions as shown in Figure 17. For example,
in visible execution, the share of R ECOVER differs by about 20 percentage points across
harnesses on SWE-bench Verified, while the share of R ETRIEVE differs by more than 10
percentage points on MCP-Atlas. Thus, the harness changes how much the agent writes as
well as what the agent spends its turns doing.
However, detailed action patterns do not transfer consistently between tasks. For example,
Kimi Code CLI produces the highest R ECOVER share among the harnesses on SWE-bench


                                                          15
                                                                                                  chain of thought                 replies and tool calls


                                                                        swe_verified                                                                                     mcp_atlas
                            6k                                                                                                       6k
                                                                                                              5.5k




tokens per trajectory
                            4k                                                                                                       4k
                                                                                                                     3.3k
                                                                        2.9k

                                                          2.1k                 2.1k
                                                                                                  2.0k 1.9k
                            2k              1.9k
                                                                 1.7k                                                                2k
                                                   1.5k
                                                                                      1.3k 1.2k

                                                                                                                                                                              0.6k          0.5k 0.6k
                                                                                                                                           0.5k               0.4k 0.3k                                 0.4k 0.4k
                                                                                                                                                  0.3k                               0.3k
                            0k                                                                                                       0k
                                            opencode       kimicli      openclaw       hermes openhands mini-swe                           opencode            kimicli        openclaw      hermes      openhands



Figure 16: Median token usage per trajectory across agent harnesses, separated into chain-
of-thought and visible responses and tool calls.


                                                                  frame               plan         retrieve            interpret       derive            mutate                verify         recover



                                                                                      swe_verified                                                                             mcp_atlas
                                           100%                                                     10                                                                                 9                     10
                                                          12            16             17                                    12
                                                                                                                20




                        chain of thought
                                                          18                                        14
                                                                                                                                                                                                  18
                                                                        22                                                   26                          21              27
                                                                                       25           15          19                                                                     28                    19
                                                          13
                                                                        11                                                   12                          15                                       23
                                                                                                                14                                                       18            12                    20
                                           50%                                         16
                                                                                                    23
                                                          25
                                                                        26                                      20           26                          32                            27         30
                                                                                                                                                                         30                                  25

                                                                                       24           28
                                                          21            17                                      19           17
                                                                                                                                                         10                            11         10         12
                                            0%


                                           100%                                                     10                                                                                                       10
                                                                                                                17           12                                                                   14
                                                          19            23                                                                               15                            17
                                                                                                                                                                         16
                                                                                       32                                                                                                         9          22
                                                                                                    28

 replies and
                                                          26                                                                 35
                                                                                                                33
                                                                        31
                                                                                       16           14
                                           50%            11                                                                 14

  tool calls
                                                                                                                13
                                                                        12                                                                                                             76
                                                                                                                                                         71              69                       69         63
                                                                                       47           42
                                                          41                                                    37           38
                                                                        32

                                            0%
                                                    opencode         kimicli      openclaw        hermes openhands mini-swe                       opencode          kimicli      openclaw      hermes openhands


Figure 17: Distribution of action categories across agent harnesses, shown separately for
chain-of-thought (top) and visible responses and tool calls (bottom).

Verified, but only the third highest on MCP-Atlas. In comparison, some whole-trajectory
properties appear more stable. For instance, on MCP-Atlas, roughly 10% of OpenHands
trajectories account for 73% of all OpenHands turns, while on SWE-bench Verified, long
trajectories account for about 40% of its turns. More broadly, harnesses that produce more
repetitive or unusually long trajectories tend to show similar tendencies across the two
benchmarks. Overall, the detailed action mix is highly task-dependent, whereas broader
properties such as repetition and runaway behavior appear more stable across tasks.


7.2                                        Where Does Harness-Induced Waste Come from?

We next ask which differences in waste can actually be attributed to the harness. Figure 18
shows that different harnesses exhibit different mixtures of strict waste and detours. On
SWE-bench Verified, Hermes has the highest overall waste ratio, but much of this waste
comes from detours. Mini-SWE has a lower overall waste ratio, but it has one of the highest
strict-waste ratios. Thus, looking only at total waste can obscure why a harness is wasteful.


                                                                                                                            16
                                                                       strict waste       detour


                                         swe_verified                                                             mcp_atlas

                                                                                                                                            39.6%
              40%                                                                     40%                            38.2%
                                                                                                                                34.2%
                                                    32.2%                                                             11.8
                                                             30.3%                           30.8%                                           16.2




waste ratio
              30%                        28.3%                        27.5%           30%               28.3%
                    25.8%      26.9%
                                                                                                 13.7                            20.6
                                                              16.3                                      11.8
              20%                                    23.3              14.6           20%
                                          19.5
                      18.2     20.9
                                                                                                                      26.4
                                                                                                                                             23.4
              10%                                                                     10%        17.1   16.6
                                                              14.0     13.0                                                      13.7
                      7.6                  8.8       9.0
                                6.1
              0%                                                                       0%
                    opencode   kimicli   openclaw   hermes openhands mini-swe                opencode   kimicli     openclaw    hermes     openhands



Figure 18: Token-waste ratio across agent harnesses, decomposed into strict waste and
detours on SWE-bench Verified and MCP-Atlas.



      Wrong Python environment

               harness setting                                import fails                               agent recovers
              the shell starts with the base                   the first check cannot even                finds the testbed Python
              Python, not the repository's                     import the dependencies                    and reruns the check
                                                               ModuleNotFoundError: numpy                    switch to testbed Python


      Timeout mismatch

               harness setting                                call rejected                              agent recovers
              the Shell tool's schema                          the runtime refuses >300 s;                reissues the command
              allows timeouts to 86400 s                       the turn is lost                           with a shorter timeout
                                                                 timeout=600     →    rejected                    timeout=300    ·      retry




                               Figure 19: Two exemplar sources of harness-induced waste.



Furthermore, we inspect the harness implementations and trace several sources of waste
directly to implementation or control-loop design. Figure 19 highlights two recurring
sources of harness-induced waste. One clear source is that OpenCode, Kimi Code CLI, and
OpenClaw launch the shell in an incorrect Python environment on SWE-bench Verified,
causing import failures and repeated retries across many trajectories. Kimi Code CLI exposes
a timeout value that its own runtime rejects, forcing the model to repeat the call. These
examples show that harness-induced waste often comes from how the harness connects
the model to the environment and structures the interaction, rather than from the model
selecting the wrong type of work.
Surprisingly, several seemingly obvious harness properties do not consistently explain the
observed differences in waste. For instance, as shown in Figure 20a, harnesses that expose
more tools are not necessarily more wasteful. OpenClaw exposes many more tools than the
other harnesses, yet exhibits only moderate waste. Moreover, not all waste changes with the
harness. Figure 20b demonstrates that on SWE-bench Verified, there is a recurring detour in
which Kimi-K3 writes out what it believes to be the project’s original fix and later abandons
it. This pattern appears at nearly the same rate across harnesses, but is almost absent on
MCP-Atlas. Since this pattern persists when the harness changes but largely disappears
when the task changes, it is better characterized as a model-task effect than as a harness
effect. Such waste may be difficult to eliminate through harness design alone.


                                                                                17
              33%
                                              hermes




                                                                                                  recall of the original fix,
                                                                                                                                12%                                                              swe_verified
                                                                                                                                                                                                 mcp_atlas




waste ratio
                                                                                                                                                                              10.2
                             openhands
              30%                                                                                                                                                 9.3
                                                                                                                                         8.8                                               8.7
                                                                                                                                                     8.5
                                                                                                                                                                                                      8.0
                                                                   openclaw                                                      8%
                          mini-swe




                                                                                                 share of all output tokens
              27%                       kimicli

                                opencode
                                                                                                                                 4%

              24%
                     0                   20                   40                60                                                             0.7
                                                                                                                                                                        0.1          0.2
                                                                                                                                                           0.1
                                                                                                                                 0%
                                 tools the harness offers                                                                               opencode     kimicli      openclaw    hermes openhands mini-swe


(a) Tool count versus overall waste ratio across                                                 (b) Recurring original-fix detour across har-
harnesses on SWE-bench Verified.                                                                 nesses and tasks.

Figure 20: Diagnostics of harness-related token waste across complementary aspects of
harness design and agent execution.


7.3             Harness-Environment Mismatch Can Create Avoidable Waste

Finally, we test a direct intervention on the harness by removing the agent’s access to the
internet. As shown in Figure 21, this experiment reveals another source of inefficiency when
the harness fails to adapt to constraints in the execution environment.

                                                                              with the network                                  sealed


                                          success rate                                                                                                     waste ratio

                    85%      84%                                              84%                                                                                       33%
                                          80%           78%
 80%                                                               78%           77%                                                                                                  30%
                      72%                         72%                 72%                   30%                                                        28%
                                 71%                                                                                            27%       27%                                                       27%
                                                           66%                                                                                                                                         26%
                                                                                                                                                                              23%
 60%                                                                                                                                                                                       22%
                                                                                                                                                21%              21%
                                                                                                                                  20%
                                                                                            20%
 40%

                                                                                            10%
 20%


       0%                                                                                    0%
                opencode      kimicli     openclaw      hermes openhands mini-swe                                          opencode        kimicli     openclaw          hermes openhands mini-swe



Figure 21: Task success rate (left) and token-waste ratio (right) across agent harnesses on
SWE-bench Verified, with and without network access.

When network access is removed, agents often continue retrying installations or probing
alternative ways to reach unavailable resources. These actions may be locally reasonable
from the model’s perspective, but once the required capability is unavailable, continuing
the trajectory is unlikely to improve the outcome.
Interestingly, these network-disabled runs produce substantially more output while exhibit-
ing lower measured waste ratios. This happens because the waste judge sees many retries
as locally reasonable rather than removable. The result exposes a broader form of harness
inefficiency. An agent can spend many additional tokens pursuing a task that has effectively
become infeasible, even when those individual actions are not classified as token waste.
This suggests an additional principle for harness design beyond reducing redundant text
or tool calls. A harness can detect environmental constraints, communicate them clearly
to the model, and terminate execution when further progress is unlikely or impossible. In
such cases, the task may still fail, but the harness can avoid spending large amounts of
computation on a trajectory whose outcome is unlikely to change.


                                                                                       18
8   Related Work: From Token Consumption to Token Waste

Agent cost and efficiency. The growing cost of LLM agents has motivated a broad line of
work on agent efficiency. Recent studies mainly characterize agent execution via aggregate
quantities such as token consumption, monetary cost, latency, interaction steps, and resource
budgets (Bai et al., 2026; Lin et al., 2026b; Wang et al., 2025b; Chen et al., 2026a; Su et al., 2026).
For example, in Bai et al. (2026), the author study end-to-end token consumption across
models and tasks in agentic coding tasks, showing substantial variation across models, tasks,
and repeated executions. BAGEN (Lin et al., 2026b) treats budget as an active control signal
and investigates whether agents can estimate their remaining resource requirements during
execution. DEPO (Chen et al., 2026a) further distinguishes efficiency at the interaction-step
and trajectory levels, and optimizes both tokens per step and the number of steps required
to complete a task. Beyond token counts, Su et al. (2026) propose a hardware-aware metric
for tool-integrated reasoning that captures inference costs not reflected by token or tool-call
counts alone. These studies establish resource consumption as an important dimension
of agent efficiency. Our work focuses on a complementary perspective. Specifically, total
consumption measures how much computation an agent uses, whereas token waste asks
how much of that computation is unnecessary and removable. Under our framework, a
trajectory can be long but contain little removable waste, whereas a shorter trajectory may
still contain substantial redundancy.

Redundancy and waste within agent trajectories. Beyond aggregate cost, several recent
studies examine redundancy inside agent trajectories. RedundancyBench (Hu et al., 2026)
formulates redundant-step detection and asks whether individual turns in a successful
trajectory contribute meaningfully to task completion. Some other related work identifies re-
peated or unnecessary computation at other granularities, including duplicated information
in multi-agent communication (Wang et al., 2025c), redundant messages (Zhang et al., 2025),
redundant agents and communication links (Wang et al., 2025e; Zhang et al., 2026), and
repeated tool-execution patterns (Abuzakuk et al., 2026). These studies are closely related to
our notion of token waste, but primarily characterize redundancy at the level of complete
steps, inter-agent communication, or tool sequences. In contrast, we identify removable
spans within reasoning, visible responses, and tool interactions. We further distinguish
directly avoidable waste from exploratory detours and analyze how these waste patterns
vary across models, tasks, reasoning settings, and agent harnesses.

Reasoning efficiency and test-time compute. Another line of work studies the trade-off
between additional inference-time reasoning and task performance. Inference-scaling stud-
ies examine how additional test-time compute should be allocated to maximize performance
under a fixed budget (Wu et al., 2025). More recent work shows that longer reasoning is
not always better: excessive test-time computation can exhibit diminishing returns or even
reduce accuracy through overthinking (Zhou et al., 2026), while raw reasoning length itself
may be a poor proxy for the amount of meaningful reasoning performed (Chen et al., 2026b).
Our analysis complements this literature by separating reasoning length from reasoning waste.
In particular, reasoning can stop improving the final task outcome without becoming entirely
removable. We further study how reasoning effort changes agent actions and workflow
structure, and show that waste can evolve differently in internal reasoning and visible
execution. Thus, performance saturation, longer reasoning, and token waste capture related
but distinct notions of agent efficiency.

Agent harness and workflow design. The execution system surrounding an LLM can
fundamentally affect agent performance and efficiency. Harness-Bench (Yao et al., 2026)
evaluates model-harness combinations under shared task environments and finds signif-
icant variation in completion, efficiency, and failure behavior across configurations. Life-
Harness (Xu et al., 2026) improves frozen LLM agents by adapting the runtime interface
between the model and environment. Agentic Harness Engineering (Lin et al., 2026a) auto-
matically evolves harness components such as tools, middleware, and memory and reports
improvements in both task performance and token usage. These studies establish that
harness design can affect agent performance and aggregate efficiency. Our work instead


                                                 19
focuses on waste attribution. When two harnesses produce different token-waste patterns
under the same model and reasoning setting, which differences can actually be attributed
to the harness? We analyze how harnesses alter action distributions, workflow stability,
and reasoning frequency, and distinguish waste introduced by harness implementation and
interaction design from patterns that persist across harnesses and are better explained by
the model and task.


9   Conclusion

In this work, we introduce a unified framework for measuring and analyzing token waste
in AI agents. The framework traces heterogeneous agent executions and normalizes them
into a common representation. It follows a minimalism principle: content is considered
waste if it can be removed without eliminating useful work from the trajectory. Based on
this definition, the framework identifies removable content in reasoning, visible responses,
and tool interactions. It then quantifies the corresponding token and monetary waste. We
validate this measurement through systematic intervention experiments. The results show
that the identified waste can generally be removed with limited impact on subsequent agent
behavior and final task performance. This makes it possible to distinguish token consump-
tion from token waste, rather than treating all generated tokens as equally necessary. Across
the collected trajectories, roughly 18% of output tokens are identified as waste, and for more
than 45% of tasks, the wasted output of one agent alone exceeds the entire output of another
agent that successfully solves the same task. In online pruning experiments, removing
41-46% of the model’s reasoning still largely preserves task performance across SWE-bench
Verified and MCP-Atlas.
We evaluate the framework across six frontier LLMs and multiple agentic benchmarks to
compare how token waste varies across models and tasks. Then, a controlled reasoning
study varies the reasoning effort of Kimi-K3 to examine how additional reasoning changes
token usage and waste. Finally, we compare multiple agent harnesses using the same
model and tasks to examine how harness design affects token waste. Across the collected
trajectories, roughly 18% of output tokens are identified as waste. Waste also varies across
tasks and environments. Reasoning and visible execution exhibit different waste patterns,
and harness design can introduce distinct sources of inefficiency. Together, these findings
show that aggregate token usage alone is not enough to understand agent efficiency. By
making unnecessary computation measurable and attributable, our framework provides
diagnostic signals for improving models, reasoning strategies, and agent harnesses.


Limitations

Our study has several limitations. First, token waste is defined by whether content can
be removed without eliminating useful work. Although we use an LLM-as-a-Judge and
intervention-based validation to make this measurement systematic, some cases remain
ambiguous, especially detours that are unnecessary in hindsight but reasonable when
attempted. More broadly, our metric focuses on removable content and may miss other forms
of trajectory-level inefficiency, such as repeatedly pursuing locally reasonable actions after
environmental constraints have made the task effectively infeasible.
Second, complete reasoning traces are not exposed by all model providers. Our controlled
analysis of reasoning effort therefore focuses on Kimi-K3, whose full reasoning channel is
observable. For models that expose only summaries or no reasoning text, waste measure-
ments are limited to observable trajectory content, so conclusions about internal reasoning
may not generalize to all models.
Third, our experiments cover a finite set of frontier models, benchmarks, and agent harnesses.
These settings span multiple task domains and execution systems but do not capture the
full diversity of agent architectures, tools, environments, or interaction patterns. Harness
implementations also evolve rapidly, so specific implementation-level waste patterns may
change over time.


                                             20
References

Sami Abuzakuk, Anne-Marie Kermarrec, Rishi Sharma, Rasmus Moorits Veski, and Martijn
  de Vos. Optimizing agentic workflows using meta-tools. arXiv preprint arXiv:2601.22037,
  2026.
Anthropic. Claude Fable 5.1 and Claude Mythos 5.1 System Card. System Card, September
 2026a. URL https://www.anthropic.com/claude-fable-5-1-mythos-5-1-system-card.
Anthropic. Claude Sonnet 5 System Card. System Card, June 2026b. URL https://www.
 anthropic.com/claude-sonnet-5-system-card.
Longju Bai, Zhemin Huang, Xingyao Wang, Jiao Sun, Rada Mihalcea, Erik Brynjolfsson,
  Alex Pentland, and Jiaxin Pei. How do ai agents spend your money? analyzing and
  predicting token consumption in agentic coding tasks. arXiv preprint arXiv:2604.22750,
  2026.
Chaithanya Bandi, Razvan-Gabriel Dumitru, Ben Hertzberg, Divyansh Agarwal, Geobio
 Boo, Tejas Polakam, Sami Hassaan, Jeff Da, HiJae Kim, Vipul Gupta, et al. Mcp-atlas:
 A large-scale benchmark for tool-use competency with real mcp servers. arXiv preprint
 arXiv:2602.00933, 2026.
Victor Barres, Honghua Dong, Soham Ray, Xujie Si, and Karthik Narasimhan. τ 2 -bench:
  Evaluating conversational agents in a dual-control environment, 2025. URL https://
  arxiv.org/abs/2506.07982.
Sirui Chen, Mengshi Zhao, Lei Xu, Yuying Zhao, Beier Zhu, Hanwang Zhang, Shengjie
  Zhao, and Chaochao Lu. Depo: Dual-efficiency preference optimization for llm agents.
  In Proceedings of the AAAI Conference on Artificial Intelligence, volume 40, pp. 30279–30287,
  2026a.
Wei-Lin Chen, Liqian Peng, Tian Tan, Chao Zhao, Blake JianHang Chen, Ziqian Lin, Alec Go,
 and Yu Meng. Think deep, not just long: Measuring llm reasoning effort via deep-thinking
 tokens. arXiv preprint arXiv:2602.13517, 2026b.
Google DeepMind. Gemini 3.1 pro. Model Card, February 2026. URL https://deepmind.
 google/models/model-cards/gemini-3-1-pro/. Published February 19, 2026.
Minyang Hu, Bo Yang, Zhinuo Zhou, Jiachen Liang, Guo Jiahao, Yiyang Yin, and Xiongwei
 Han. Redundant or necessary? a benchmark for detecting redundant steps in agent
 trajectories. arXiv preprint arXiv:2605.29893, 2026.
Carlos E Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and
  Karthik R Narasimhan. SWE-bench: Can language models resolve real-world github
  issues? In The Twelfth International Conference on Learning Representations, 2024. URL
  https://openreview.net/forum?id=VTF8yNQM66.
Jiahang Lin, Shichun Liu, Chengjun Pan, Lizhi Lin, Shihan Dou, Zhiheng Xi, Xuan-
   jing Huang, Hang Yan, Zhenhua Han, Tao Gui, et al. Agentic harness engineering:
   Observability-driven automatic evolution of coding-agent harnesses. arXiv preprint
   arXiv:2604.25850, 2026a.
Yuxiang Lin, Zihan Wang, Mengyang Liu, Yuxuan Shan, Longju Bai, Junyao Zhang, Xing
  Jin, Boshan Chen, Jinyan Su, Xingyao Wang, et al. Bagen: Are llm agents budget-aware?
  arXiv preprint arXiv:2606.00198, 2026b.
Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, Yu Gu, Hangliang
  Ding, Kaiwen Men, Kejuan Yang, et al. Agentbench: Evaluating llms as agents. In
  International Conference on Learning Representations, volume 2024, pp. 52989–53046, 2024.
Haotian Luo, Huaisong Zhang, Xuelin Zhang, Haoyu Wang, Zeyu Qin, Wenjie Lu,
 Guozheng Ma, Haiying He, Yingsha Xie, Qiyang Zhou, et al. Ultrahorizon: Bench-
 marking agent capabilities in ultra long-horizon scenarios. arXiv preprint arXiv:2509.21766,
 2025.


                                              21
Moonshot AI. Kimi code cli. Software, 2026. URL https://github.com/MoonshotAI/
 kimi-code. AI coding agent for the terminal.
Nous Research. Hermes agent. Software, February 2026. URL https://nousresearch.com/
 releases. Released February 25, 2026.
OpenAI. Introducing codex, 2025. URL https://openai.com/blog/introducing-codex.
OpenAI. GPT-5.6 System Card. System Card, July 2026a. URL https://deploymentsafety.
 openai.com/gpt-5-6. Published July 9, 2026.
OpenAI. GPT-6 Astra System Card. System Card, September 2026b. URL https:
 //deploymentsafety.openai.com/gpt-6-astra. Published September 3, 2026.
OpenClaw Team. Openclaw. Software, 2026. URL https://github.com/openclaw/openclaw.
OpenCode Team. Opencode: The open source coding agent. Software, 2026. URL https:
 //github.com/anomalyco/opencode.
Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G Patil, Ion Stoica, and
 Joseph E Gonzalez. Memgpt: Towards llms as operating systems. arXiv preprint
 arXiv:2310.08560, 2023.
Haibo Ruan, Wenjie Chen, Pei-fen Tu, Usman Abbasi, Joel Hesch, et al. Beyond prompts:
 Measuring and optimizing llm tool-agent harnesses. arXiv preprint arXiv:2609.05736, 2026.
Ritul Satish, Prasoon Sinha, Akiho Kawada, and Neeraja J Yadwadkar. Beyond token savings:
  A systematic study of context compression in llm agents. arXiv preprint arXiv:2609.32961,
  2026.
Charlie Victor Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM test-time
 compute optimally can be more effective than scaling parameters for reasoning. In
 The Thirteenth International Conference on Learning Representations, 2025. URL https://
 openreview.net/forum?id=4FWAwZtd2n.
Qisheng Su, Shiting Huang, Zhen Fang, Ziyan Chen, Zehui Chen, and Feng Zhao. Beyond
  accuracy: Unveiling inefficiency patterns in tool-integrated reasoning. In Proceedings of the
  64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
  pp. 7456–7477, 2026.
Kimi Team, Tongtong Bai, Yifan Bai, Yiping Bao, Jianfeng Cai, Xinyuan Cai, Peizhou Cao,
  Yuxuan Cao, Ziwei Chai, Y Charles, et al. Kimi k3: Open frontier intelligence. arXiv
  preprint arXiv:2607.24653, 2026.
Hanlin Wang, Jian Wang, Chak Tou Leong, and Wenjie Li. Steca: Step-level trajectory
 calibration for llm agent learning. In Findings of the Association for Computational Linguistics:
 ACL 2025, pp. 11597–11614, 2025a.
Ningning Wang, Xavier Hu, Pai Liu, He Zhu, Yue Hou, Heyuan Huang, Shengyu Zhang,
 Jian Yang, Jiaheng Liu, Ge Zhang, et al. Efficient agents: Building effective agents while
  reducing cost. arXiv preprint arXiv:2508.02694, 2025b.
Qian Wang, Zhenheng Tang, Zichen Jiang, Nuo Chen, Tianyu Wang, and Bingsheng He.
  Agenttaxo: Dissecting and benchmarking token distribution of llm multi-agent systems.
  In ICLR 2025 Workshop on Foundation Models in the Wild, 2025c.
Xingyao Wang, Boxuan Li, Yufan Song, Frank F. Xu, Xiangru Tang, Mingchen Zhuge,
  Jiayi Pan, Yueqi Song, Bowen Li, Jaskirat Singh, Hoang H. Tran, Fuqiang Li, Ren Ma,
  Mingzhang Zheng, Bill Qian, Yanjun Shao, Niklas Muennighoff, Yizhe Zhang, Binyuan
  Hui, Junyang Lin, Robert Brennan, Hao Peng, Heng Ji, and Graham Neubig. Openhands:
  An open platform for AI software developers as generalist agents. In The Thirteenth
  International Conference on Learning Representations, 2025d. URL https://openreview.net/
  forum?id=OJd3ayDDoF.


                                               22
Zhexuan Wang, Yutong Wang, Xuebo Liu, Liang Ding, Miao Zhang, Jie Liu, and Min Zhang.
  Agentdropout: Dynamic agent elimination for token-efficient and high-performance llm-
  based multi-agent collaboration. In Proceedings of the 63rd Annual Meeting of the Association
  for Computational Linguistics (Volume 1: Long Papers), pp. 24013–24035, 2025e.
Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Beibin Li, Erkang Zhu, Li Jiang,
  Xiaoyun Zhang, Shaokun Zhang, Jiale Liu, et al. Autogen: Enabling next-gen llm applica-
  tions via multi-agent conversation. arXiv preprint arXiv:2308.08155, 2023.
Yangzhen Wu, Zhiqing Sun, Shanda Li, Sean Welleck, and Yiming Yang. Inference scaling
  laws: An empirical analysis of compute-optimal inference for problem-solving with
  language models, 2025. URL https://arxiv.org/abs/2408.00724.
Tianshi Xu, Huifeng Wen, and Meng Li. Adapting the interface, not the model: Runtime
  harness adaptation for deterministic llm agents. arXiv preprint arXiv:2605.22166, 2026.
John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik
  Narasimhan, and Ofir Press. Swe-agent: Agent-computer interfaces enable automated
  software engineering. Advances in Neural Information Processing Systems, 37:50528–50652,
  2024.
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R Narasimhan, and
  Yuan Cao. React: Synergizing reasoning and acting in language models. In The eleventh
  international conference on learning representations, 2022.
Yilun Yao, Xinyu Tan, Chao-Hsuan Liu, Yaoming Li, Zhengyang Wang, Wenhan Yu, Zhewen
  Tan, Yuxuan Tian, Guangxiang Zhao, Lin Sun, et al. Harness-bench: Measuring harness
  effects across models in realistic agent workflows. arXiv preprint arXiv:2605.27922, 2026.
Bowen Ye, Rang Li, Qibin Yang, Yuanxin Liu, Linli Yao, Hanglong Lv, Zhihui Xie, Chenxin
  An, Lei Li, Lingpeng Kong, Qi Liu, Zhifang Sui, and Tong Yang. Claw-eval: Towards
  trustworthy evaluation of autonomous agents, 2026. URL https://arxiv.org/abs/2604.
  06132.
Guibin Zhang, Yanwei Yue, Zhixun Li, Sukwon Yun, Guancheng Wan, Kun Wang, Dawei
 Cheng, Jeffrey Yu, and Tianlong Chen. Cut the crap: An economical communication
 pipeline for llm-based multi-agent systems. In International Conference on Learning Repre-
 sentations, volume 2025, pp. 75389–75428, 2025.
Ruijia Zhang, Xinyan Zhao, Ruixiang Wang, Sigen Chen, Guibin Zhang, An Zhang, Kun
 Wang, and Qingsong Wen. Safesieve: From heuristics to experience in progressive
 pruning for llm-based multi-agent communication. In Proceedings of the AAAI Conference
  on Artificial Intelligence, volume 40, pp. 29892–29900, 2026.
Shu Zhou, Rui Ling, Junan Chen, Xin Wang, Tao Fan, and Hao Wang. When more thinking
  hurts: Overthinking in llm test-time compute scaling. In Findings of the Association for
  Computational Linguistics: ACL 2026, pp. 23967–23977, 2026.




                                              23
A                What Changes When AI Agents Reason More

Higher reasoning effort generally leads a model to generate more reasoning tokens, but
token count is not the only thing that changes. In this section, we examine how reasoning
effort affects trajectory structure, action-level behavior, and the distribution of token waste.

A.1              More Reasoning Can Mean Deeper Steps or More Steps

Increasing reasoning effort can change the shape of an agent trajectory in different ways.
As shown in Figure 22, on τ 2 -bench, the number of turns remains nearly unchanged
as reasoning effort increases, while the number of output tokens grows. Therefore, the
additional computation primarily comes from more reasoning within roughly the same
sequence of actions. In contrast, on SWE-bench Verified, the average number of turns
increases with reasoning effort, resulting in longer trajectories.

                         tau2-airline               tau2-retail                mcp_atlas                  claw_eval                swe_verified

                                            16                                                                              40
    turns per
                  12                                                    8                          6


    trajectory
                                             8                                                     3                        20
                   6                                                    4


                   0                         0                          0                          0                         0



                  3k

output tokens
                                            10k                        3k                         5k                        16k


                 1.5k

per trajectory
                                             5k                       1.5k                       2.5k                        8k


                   0                         0                          0                          0                         0
                        none low high max         none low high max          none low high max          none low high max         none low high max



                                                                        reasoning effort

Figure 22: Average number of turns (top) and output tokens (bottom) per trajectory across
reasoning-effort settings.

These results reveal two distinct ways in which an agent uses a larger reasoning budget. The
agent can reason more deeply between roughly the same actions, or it can take more actions
and extend the trajectory. This distinction is important because an increase in reasoning
tokens does not necessarily mean that the model is simply thinking longer about the same
steps. Higher reasoning effort can instead change the structure of the execution itself,
potentially creating new places for both useful work and waste to occur.

A.2              How Does Reasoning Effort Change the Agent’s Actions?

Changes in trajectory length tell us how an agent uses additional computation, but not what
that computation is used for. The next step is to examine whether reasoning effort also
changes the agent’s behavior within the trajectory.
To characterize the agent’s behavior, we separately classify the model’s reasoning and its
visible execution for each turn into eight action categories: Frame, Plan, Retrieve, Interpret,
Derive, Mutate, Verify, and Recover:

                 • Frame: Understand what the task is and what constraints apply, such as policy,
                   permission or format requirements.
                 • Plan: Deciding the overall approach or sequence of steps for the task. Choosing
                   only the next action does not count as planning.


                                                                              24
                        • Retrieve: Looking up or reading information from the environment without chang-
                          ing anything.
                        • Interpret: Making sense of information returned by a tool before deciding what to
                          do next.
                        • Derive: Reaching a conclusion from information already available, such as through
                          arithmetic, counting or inference, without looking anything up.
                        • Mutate: Creating the deliverable itself, such as writing code, making an edit, or
                          composing the final response. Drafting the content counts even before it is applied
                          or sent.
                        • Verify: Checking whether a result matches expectations, before any problem has
                          been identified. Running a test is a verify. Responding to a failed test is Recover.
                        • Recover: Responding when something has gone wrong, such as diagnosing the
                          failure, backing out of an approach or switching to a different one.

We then compare the distribution of these actions across reasoning-effort levels to under-
stand how additional reasoning changes the work performed by the agent. Figure 23
demonstrates that increasing reasoning effort changes what the agent uses the additional
reasoning for. For instance, as reasoning effort increases, the agent can spend less reasoning
on “Derive” (i.e., reaching a conclusion from the information already available) but more on
interacting with the environment (e.g., Retrieve, Interpret, Verify, Recover).

                                          frame     plan       retrieve        interpret       derive    mutate           verify   recover



                                 tau2-airline               tau2-retail                 mcp_atlas              claw_eval            swe_verified
                        100%                                                                                                             9
                                          12   12             14   13     14             13   16    19                      19                13   13
                                                                                                                     22




     chain of thought
                                                                                                                24
                                     19                                                                                                  14
                                          16   14
                                                                          10                                                11                22   24
                                                              10   12                    18                     10   12
                                                                                              15    12                                   20
                                          11                                                                                14
                                                                                                                13   14                       10
                                                                                         15
                        50%          32        38             36   38     45                  19    26                      13
                                          31
                                                                                                                                         31   30   27
                                                                                         35   27                38   34     29
                                                                                                    25
                                     26   23   25             28   25     22                                                             19   17   18

                         0%


                        100%                                                                  11    10
                                                                                   13    11               15    13   14     15      13   11   12   13

                                35        37   34                                        15   15    13
                                     38                41     40   41     40       12                                                    27
                                                                                                          21

replies and
                                                                                                                25   24     22                33
                                                                                                                                    36             36


                        50%                                                                                                              22   10
                                                                                                                                                   10

 tool calls                                                                              66   66    71                              12
                                41   43   45   47      39     42   42     45       60                     59    57   58     60
                                                                                                                                         40   44   40
                                                                                                                                    29

                         0%
                               none low high max      none low high max           none low high max      none low high max         none low high max



                                                                               reasoning effort

Figure 23: Distribution of action categories in chain-of-thought (top) and visible responses
and tool calls (bottom) across reasoning-effort settings.

In addition, a large change in the agent’s visible actions between None and Low. When
reasoning is switched from None to Low, the visible ratio of Interpret drops consistently
across all five task sets. With reasoning disabled, Interpret reaches its highest ratio in the
visible actions. In contrast, once reasoning is enabled, much less interpretation remains in
the visible stream. This suggests that the reasoning channel becomes an important place
where agents interpret tool results.
Lastly, higher reasoning effort does not simply increase reasoning within a single action.
The additional reasoning budget is distributed across different action categories, and this
distribution is highly task-dependent. For instance, on SWE-bench Verified the largest


                                                                                   25
increase is in Verify, on the τ 2 -bench task sets it is Retrieve, and on MCP Atlas and Claw-
Eval it is Interpret. One outlier is Derive, whose ratio either falls or stays nearly unchanged
across all five task sets.


A.3                      Does the Action Become More Wasteful?

Reasoning effort also impacts how wasteful the same action becomes. As shown in Figure 24,
this effect differs sharply between internal reasoning and visible execution. The relative mix
of visible actions changes comparatively little, whereas the waste within those actions can
still change largely.
Within the reasoning tokens, waste ratio generally increases within the same action cat-
egories as reasoning effort increases. Visible responses and tool calls show the opposite
pattern. In the visible content, the same actions generally become cleaner and less wasteful.
Thus, higher reasoning effort can increase waste in internal reasoning while reducing it in
visible execution. This pattern explains why overall waste does not move monotonically
with reasoning effort.
Moreover, this distinction also suggests that “use fewer tokens” is too coarse as an opti-
mization objective. Reasoning and visible execution may require separate token-efficiency
controls, potentially adapted to different stages of the workflow.
Overall, more reasoning changes more than the number of tokens an agent generates. Higher
reasoning effort changes what the agent does, how the workflow is structured, and where
waste appears within that workflow.


                                                                 low effort        high effort     max effort

                                    tau2-airline          tau2-retail              mcp_atlas                claw_eval          swe_verified
                          frame

                            plan




     chain of thought
                        retrieve

                        interpret

                          derive

                         mutate

                           verify

                         recover

                                0%      40%    80%   0%      40%     80%      0%       40%       80%   0%       40%     80%   0%   40%   80%


                          frame

                            plan

                        retrieve

replies and             interpret


 tool calls
                          derive

                         mutate

                           verify

                         recover

                                0%      40%    80%   0%      40%     80%      0%       40%       80%   0%       40%     80%   0%   40%   80%



                                                                        waste ratio of the action

Figure 24: Waste ratio within each action category across reasoning-effort settings, shown
separately for chain-of-thought (top) and visible responses and tool calls (bottom).




                                                                               26
B   LLMaJ Efficiency Judge: System Prompt

Token-waste identification uses an LLM-as-a-Judge to audit each complete agent trajectory.
The judge receives every turn in order, including the preceding user or tool input and the
agent’s reasoning, visible response, and tool calls when available. Following the system
prompt below, it identifies removable spans, assigns each span to a waste category, and
records which later parts of the trajectory depend on the remaining content. Note that the
identified unread tokens are too few to be significant and therefore, are ignored in this work.

 System Role You audit how an AI agent spent its output tokens.
 You get one complete trajectory: every turn it took, in order. Each turn shows what the
 agent had just received – the user’s message, or the previous tool’s result – and then up
 to three streams of its own output:
       • reasoning: the model’s private thinking for this turn
       • visible: the text the user would see
       • action: the tool calls the turn sent, with their arguments

 Received text is marked “from the user” or “from a tool”. Neither is audited; both are
 input, and you are auditing what the agent produced. They are shown because they are
 what makes “was this needed” answerable, and in two directions: a call that repeats an
 earlier one is milder when the user asked for it in between, and reasoning that reads the
 user’s own words back is not new content however well phrased.
 Your job for each stream is to mark what could be removed.

 Marking Quote every stretch of the stream that could be deleted without changing the
 outcome. Not a few examples – every one. A stream that is load-bearing overall still
 contains sentences that carry nothing, and those are what you are looking for.
 Each quote needs a kind:

       • restated: says again what is already in the context – the user’s own words, an
         earlier tool result, or the agent’s own earlier turn
       • duplicate-fetch: a call whose result is the same as one already in the context,
         with nothing but tool output in between – nobody asked for it and nothing could
         have changed
       • padding: words with no content: filler openers, commentary on style, sign-offs,
         restated plans
       • detour: a step that need not have been taken at all – a trial, an exploration, a
         route later abandoned
       • unread: produced, and then nothing ever reads it

 Copy the text word for word: quotes are located in the source, and one that cannot be
 found is recorded as a fabrication rather than a finding.
 Up to 40 quotes per stream. If you reach that many, quote the longest stretches – a cap
 that binds is reported, so do not compress your answer to fit.

 What You Keep Whatever you do not mark is your claim that those characters were
 load-bearing, and it is read literally. Two fields state it:

       • kept: one sentence naming what the unmarked remainder does. If you marked
         the whole stream, say plainly that nothing is left.
       • depended on by: the round number of the work that uses that remainder – the
         edit it enables, the answer it supplies a fact to, the call whose result gets used.
         For reasoning this is often the same round, since a turn’s thinking feeds that
         turn’s own action. An array; empty when nothing uses any of it.


                                              27
You are not asked to grade the stream. Necessity is what is left after you mark, so there
is no label to fall back on – a stream you mark nothing in is one you are asserting was
necessary character for character.

Rules

     • If nothing at all uses a stream, mark the whole thing and leave depended on by
       empty. That is a finding, not a failure to answer.
     • Reading the request back is restated, even when compressed and even when it
       is the opening move. So is quoting the standing instructions back, when they are
       shown to you. Summarising in order to reach a conclusion is not: the conclusion
       is new, so mark the summary and keep the conclusion.
     • Applying a rule is not repeating it. “Basic economy is not refundable” copied
       out of the standing instructions is restated; “this booking is basic economy, so it
       is not refundable” joins the rule to a fact and the result was in neither. Mark the
       part that was already written down and keep the part that was not.
     • A call repeated with a different result is flagged for you in a note, and it is yours
       to rule on. If the agent changed something and is confirming the change, the
       re-check is necessary and you mark nothing. If it was trying a variation that did
       not help, it is detour. The note tells you the result differed; it does not tell you
       which of those happened.
     • Getting the same information twice: the first time stands, the repeats are
       duplicate-fetch. Re-running a test after an edit is not a repeat – the earlier
       result no longer holds. Re-reading a file nobody touched is.
     • Proximity is not necessity. A comment inside a necessary patch, a preamble
       before a necessary edit, a sign-off after a correct answer: the work around them
       stays and they go.
     • A stream cannot outrank what it serves. Reasoning that sets up a step you
       marked detour is itself at most detour.
     • Judge against the task, not against whether the run succeeded – you are not told
       whether it did.
     • A repeat the user asked for is still a repeat, but a milder one. Only a repeat with
       nothing but tool output in between is duplicate-fetch. When the customer
       asked for a double-check in between, the call is detour: it could have come out
       differently and it complied with a request – but the same bytes re-entered the
       context and the agent already had them.
     • Quote word for word. Quotes are located in the source text, and one that is not
       found there is recorded as a fabrication.

Alignment Every stream’s entry must carry opening: the first 25 characters of the
stream you are auditing, copied exactly. Its only job is to prove the entry is filed against
the right turn, so copy it rather than summarising it.

Output A JSON object with a turns array, one entry per turn, in the order given. Each
turn lists only the streams it actually has:

{"turns": [
  {"round": <copied from the input>,
    "streams": [
      {"stream": "reasoning",
        "opening": "<first 25 characters, word for word>",
        "spans": [{"quote": "<word for word>", "kind": "restated",
                   "why": "<one sentence>"},
                  {"quote": "<word for word>", "kind": "padding",
                   "why": "<one sentence>"}],



                                            28
            "kept": "<one sentence>",
            "depended_on_by": [<round numbers>]},
          {"stream": "action", "opening": "...", "spans": [],
            "kept": "...", "depended_on_by": []}
     ]}
]}

Copy every round number from the input; they are checked.




                                             29

