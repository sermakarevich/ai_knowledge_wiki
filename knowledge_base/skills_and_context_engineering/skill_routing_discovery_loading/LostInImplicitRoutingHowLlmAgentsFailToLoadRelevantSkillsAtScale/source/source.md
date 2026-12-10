PDF/original: https://arxiv.org/abs/2610.18522v1

# Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale
Source: https://arxiv.org/abs/2610.18522v1
Kind: pdf
Fetched: 2026-10-19T08:16:52.338422+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                         Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at
                                                                         Scale

                                                                                Jinlin Liu1 Wei Chen2 * Xiaojin Zhang2 *
                                                                                        1
                                                                                          The University of Hong Kong
                                                                              2
                                                                                Huazhong University of Science and Technology



                                                                       Abstract                                                                                 Direct Exposure (No Preselection)

                                                                                                                                                               Agent Execution


                                                                                                                                Task




arXiv:2610.18522v1 [cs.AI] 13 Oct 2026
                                                 Reusable skills let LLM agents load task-                                   Instruction
                                                                                                                                                                                                                            Task Failure
                                                 specific instructions on demand, but they make                             Large Skill Library                                                                             Low Skill Recall
                                                                                                                                                                                                      ...
                                                 execution depend on implicit routing over skill                                                                  Loaded Skills
                                                                                                                                                                                           Loaded incorrect skills
                                                                                                                                                                                                                            Low Success Rate

                                                                                                                                                                                  ...
                                                 metadata. We test whether this design scales                                                                                              or even no skills at all


                                                 by holding SkillsBench tasks and their golden                                                     Preselection
                                                 skills fixed while adding irrelevant skills. We                                             ...
                                                                                                                                                       Preselector
                                                 find skill routing collapse: agents increasingly                               10k Skills             （Filtering）
                                                                                                                                                                                        Agent Execution
                                                                                                                                                                                                         Loaded Skills
                                                 load fewer or no skills, even though the rel-                                                      Candidate set                                    (from candidate set)    Task Completion


                                                 evant skills remain available. With 1,000 ir-                                                                                                                 ...
                                                                                                                                                                                                                                Higher Skill Recall

                                                                                                                                Task               Filters the library                                                         Higher Success Rate
                                                 relevant skills, loaded-skill recall falls from                             Instruction            using the task
                                                                                                                                                                                             Loaded correct skills              Better Scalability
                                                                                                                                                       instruction
                                                 73.6% to 27.4% and the zero-load rate rises
                                                 from 9.3% to 51.6%, whereas explicit selec-                                Figure 1: Lost in implicit routing. The relevant skills
                                                 tion from the same library retains 73.9% recall.                           remain installed, but as irrelevant skills grow, agents in-
                                                 Loading other skills, including plausible alter-                           creasingly fail to load them during implicit execution.
                                                 natives to golden skills, is too rare to explain                           Explicit routing recovers much of the missing skill re-
                                                 this decline. Masking only the descriptions of                             call.
                                                 irrelevant skills largely restores skill loading,
                                                 yet with the metadata intact, explicitly asking
                                                 agents to plan skill use still yields lower recall                            Agent skills package such procedures and their
                                                 than preselection. These findings point to se-                             supporting resources into reusable modules (An-
                                                 mantic interference from descriptions and in-                              thropic, 2025; Zhang et al., 2025), and public skill
                                                 struction interference when skill choice com-                              libraries are growing quickly: one analysis reports
                                                 petes with task execution. We also evaluate                                2,179 listed skills on January 16, 2026 and 40,285
                                                 explicit preselection as a practical mitigation,                           on February 5 (Ling et al., 2026). Skill selection
                                                 including its coverage and latency trade-offs.                             is therefore becoming a scaling problem.
                                                 Our analysis informs skill protocols and eval-
                                                 uation for agents with growing skill libraries.1                              We use skills to mean Anthropic’s Agent Skills,
                                                                                                                            whose progressive-disclosure design works as fol-
                                         1       Introduction                                                               lows: the model first sees only skill names and
                                                                                                                            descriptions, and opens a full skill file only if it
                                         Large language model (LLM) agents now operate                                      judges the skill relevant (Anthropic, 2026). Rout-
                                         tools and files to complete multi-step workflows                                   ing is thus not a separate stage: the agent de-
                                         in software engineering, data analysis, document                                   cides whether and which skills to load while plan-
                                         processing, and personal assistance (Yao et al.,                                   ning actions, inspecting files, and solving the task.
                                         2023; Liu et al., 2024b; Wang et al., 2024). Such                                  We call this execution-time selection implicit rout-
                                         agents need reusable procedures: a plotting rou-                                   ing. It keeps long skill files out of context, but
                                         tine, code-audit workflow, spreadsheet operation,                                  assumes that an agent can pick out the few rele-
                                         or domain-specific calculation should not be redis-                                vant skills from many descriptions while simulta-
                                         covered in every new task.                                                         neously solving the task.
                                             * Corresponding authors.
                                                                                                                               We test this assumption on SkillsBench (Li
                                             1
                                              Code:      https : / / github . com / jinlinll / lost - in - implicit -       et al., 2026), which provides fixed task instruc-
                                         routing.                                                                           tions, workspaces, verifiers, and relevant skills;

                                                                                                                        1
for each task, we keep these fixed and vary only            tion whether to open any skill. Explicit routing
the number of added irrelevant skills. The result           adds a preselection step: a preselector receives the
is skill routing collapse: the right skills are in-         task and the metadata and exposes only a compact
stalled, but agents increasingly load fewer skills          subset to the executor, which still follows progres-
or none at all. As irrelevant skills grow from 0            sive disclosure and must open a skill before us-
to 1,000, loaded-skill recall under implicit rout-          ing it. We compare three preselectors. LLM pre-
ing drops from 73.6% to 27.4% and the zero-load             selection chooses directly from the full metadata
rate rises from 9.3% to 51.6%. Agents occasion-             list; RAG preselection retrieves skills by embed-
ally load non-golden alternatives, but too rarely           ding similarity; and hybrid preselection retrieves
to explain the collapse. Yet the same models re-            candidates and lets an LLM make the final choice
tain 73.9% selected-skill recall when asked only to         (pseudocode in Appendix K). We also include a
choose skills from the full library. Relevant skills        no-skill baseline.
thus remain recognizable; they are lost when rout-
ing becomes a subtask of execution.                         Diagnosis versus mitigation. We use explicit
   End-to-end Pass@3 falls less sharply, from               routing in two ways. In routing-only diagnosis,
51.6% to 38.6%, because strong agents can some-             the selector sees the task and the full library, in-
times solve around missing skills; task success             cluding the same distractors as the executor, but
alone can therefore make a failing skill system             only selects skills; selected-skill recall thus tests
look healthy. We make three contributions:                  whether the needed skills are recognizable with-
                                                            out task execution. In preselection-plus-execution,
  • We identify and measure skill routing col-
                                                            the executor then sees only the selected subset;
    lapse: growing libraries make agents load
                                                            loaded-skill recall and task success measure the
    fewer or no skills, rather than substitute other
                                                            practical benefit. The diagnosis changes only the
    skills for golden ones.
                                                            objective, whereas the mitigation also narrows the
    • We compare LLM, retrieval, and hybrid pre-            executor’s library.
      selection on libraries of up to 10,000 added
      skills, and derive scale-dependent recommen-          2.3    Metrics
      dations together with their token, coverage,          Pass@3 is task success, computed with the
      and latency costs.                                    standard unbiased estimator over repeated runs.
                                                            Loaded-skill recall is |G ∩ L|/|G|, where L is the
    • We show that irrelevant descriptions suppress
                                                            set of skills opened during execution; the zero-
      skill loading and that selecting skills while
                                                            load rate is the percentage of runs with |L| =
      solving the task makes selection less reliable,
                                                            0, and average skills loaded is the mean of |L|.
      revealing semantic and instruction interference
                                                            For explicit routing, selected-skill recall is |G ∩
      beyond context growth alone.
                                                            P |/|G|, where P is the preselected set. Ap-
                                                            pendix F reports precision, and Appendix I ana-
2     A Controlled Test for Skill Routing
                                                            lyzes the loading of non-golden skills.
2.1    Task setup
                                                            3     Main Findings
We represent each task as τ = (I, F, V, G): in-
struction I, workspace F , executable verifier V ,          3.1    Experimental setup
and the set G of relevant (golden) SkillsBench              SkillsBench tasks. SkillsBench (Li et al., 2026)
skills. A run succeeds only if V passes after               provides task instructions, workspace files, exe-
the agent finishes; no LLM judge is used. With              cutable verifiers, and task-specific golden skills.
s added irrelevant skills, the installed library is         We exclude five tasks with infrastructure or envi-
Ss = G ∪ Ds , where Ds is sampled indepen-                  ronment problems and use the remaining 82 (Ap-
dently of the task. Varying only s tests whether            pendices A and B). Runs are costly: under implicit
an agent can still find and load the needed skills as       routing, one run averages 15.3 minutes and 485k
the metadata list grows (Figure 2).                         input tokens without irrelevant skills, rising to 17.0
2.2    Routing strategies                                   minutes and 1.95M input tokens with 1,000.
Under implicit routing, the executor sees the meta-         Skill libraries. We downloaded more than
data of all skills in Ss and decides during execu-          20,000 skills from a skill market in leaderboard

                                                        2
          Needle-in-a-Haystack Skill Scaling                                                                             Preselection and Agent Execution                                                                      Result (Higher is Better)
                                                                                                                                                                                                                                       Loaded-Skill Recall
                                                                                                                  Baseline: Naive Exposure (No Preselection)
       Task Instruction
                                                           Golden Skills (    )
        (same across all scales)

      "Analyze sales growth by region and                                     ...
       create a summary report"                                                                                  Agent sees
                                                                                             Task                                                Load wrong                     Loaded-skill                Task pass
                                                                                                                ALL metadata                     or no skills                   recall drops                rate drops
                                                                                                          (0 to 10k distractor skills)
                             Distractor Skills (     )
                                                                                                                  Single-Route Preselection

          ...                                                                                    LLM                      Ask LLM to                       Select                    Works well            Fails at 10k
                                                                                                 Preselection             read all skills                  top skills                at 100/1k             context limit

  Skill Inventory Size ( ) Grows
                                                                                                                          Retrieve candidates                                         Works well          Noisy retrieval;
                                                                                                 RAG                                                       Select
                                                                                                                                                                                                          misses combos
                                                                                                 Preselection             (semantic search)                top skills                 at 100/1k
                                                                                                                                                                                                          at 10k

                                                                                                                                                                                                                                         # Skills in Library ( )
                 Skill Library                      (Metadata View)
                                                                                                                   Hybrid Preselection
                 Name       Description   Context        Hooks    Paths            ...                                                                                                                                              Naive Exposure        (Baseline)

                                                                             ...                         1) Multi-query Generation (LLM)                    2) Retrieve by                       3) Quota
                                                                                                                                                             Each Query                         Aggregation                          LLM Preselection     (Context-Limited)
                                                                             ...                                                                                                                                                                          (Scales, but Noisy)
                                                                                            Task                                                                                                                                     RAG Preselection
                                                                             ...         Instruction
                                                                                                                                                                                                                                    Hybrid Preselection
                                                                             ...
                                                                             ...                                                  ...                                   ...                               ...
                                                                             ...
        ...       ...            ...       ...            ...     ...        ...          4) LLM Final Selector                                                               6) Agent Execution
                                                                                                                                                                                                                                  Hybrid preselection is the
                                                                                                                           5) Selected Skill Subset ( )                                                     7) Verifier
                                                                                              (Query-Aware)                                                                                                                       most robust strategy across
                                                                             ...                                                                                                                                                  scales.
              Thousands of skills; only a few are relevant (golden).                                                                                         ...                     Load SKILL.md
                                                                                                                                                                                     & resources
                                                                                                                                                                                                                             Preselection is clearly effective.
                                                                                                                                                                                                                Evaluate
                                                                                                                                                                                                                 Output      Naive exposure drops sharply at 100 skills.
               Same task, same verifier; only skill inventory grows.

                                                                                              Golden (Relevant) Skills                      Distractor (Irrelevant) Skills                         Process / Step




Figure 2: Overview of the controlled skill-scaling setup and routing strategies. Starting from an existing Skills-
Bench task, we keep the instruction, files, verifier, and relevant skills fixed while varying only the number of added
irrelevant skills.

order and sample irrelevant skills from this pool                                                                                            and MiniMax M2.5 (Table 2), while zero-load
with a fixed seed (42), so the distractors are iden-                                                                                         rates rise: agents increasingly stop using skills
tical across models and strategies. We evaluate                                                                                              at all rather than merely choosing wrong ones.
s ∈ {0, 10, 100, 1000, 10000}, always installing                                                                                             Task success lags behind. At the same scale,
the golden skills. Every preselector exposes at                                                                                              GLM-5 keeps Pass@3 almost unchanged (57.3%
most five skills: LLM-based selectors choose up                                                                                              to 56.1%) and Kimi K2.5 stays near its baseline
to five, and RAG returns the top five by embed-                                                                                              (52.4% to 50.6%). Strong executors can solve
ding similarity.                                                                                                                             around missing skills, so final success alone hides
                                                                                                                                             a failing skill protocol. Three proprietary mod-
Models and scale. Given this cost, the main ex-
                                                                                                                                             els on a 37-task subset show the same pressure:
periments use three open-weight executors: GLM-
                                                                                                                                             Claude Opus 4.6, for example, keeps Pass@3 at
5 (Zeng et al., 2026), Kimi K2.5 (Bai et al.,
                                                                                                                                             62.2% with 1,000 irrelevant skills (vs. 64.9%), yet
2026), and MiniMax M2.5 (MiniMax AI, 2026);
                                                                                                                                             its loaded-skill recall falls from 81.3% to 30.9%
RAG and hybrid preselection use Qwen text-
                                                                                                                                             (Appendix E). The collapse is also not confined to
embedding-v4 embeddings. Each model runs ev-
                                                                                                                                             multi-skill tasks: at 1,000 irrelevant skills, loaded-
ery task and condition three times, and we aver-
                                                                                                                                             skill recall falls from 91.9% to 38.0% on single-
age over the task–model–run grid, for more than
                                                                                                                                             skill tasks and from 58.8% to 14.8% on tasks
15,000 trajectories and 10 billion tokens in to-
                                                                                                                                             with four or more golden skills (Appendix G). Ap-
tal. A budget-limited validation on Claude Opus
                                                                                                                                             pendix D.1 lists all plotted values.
4.6, Gemini 3.1 Pro, and GPT-5.4 yields consis-
tent conclusions (Appendix E).
                                                                                                                                             3.2.2                  Library growth suppresses skill use
3.2           Lost in Implicit Routing
                                                                                                                                             Table 1 shows that from zero to 1,000 distractors,
3.2.1   Implicit loading degrades before task                                                                                                the average number of loaded skills falls from 1.72
        success                                                                                                                              to 0.66 and the zero-load rate rises from 9.2% to
Figure 3 shows implicit routing for the three open-                                                                                          50.8%. Could agents instead be replacing golden
weight models. Implicit routing collapses as ir-                                                                                             skills with other skills? Non-golden loading is rare
relevant skills grow. With only 100 irrelevant                                                                                               (2.32% of evaluations), and only 0.95% of evalu-
skills, loaded-skill recall already falls by 24.6,                                                                                           ations load a non-golden skill whose embedding
15.6, and 20.7 points for GLM-5, Kimi K2.5,                                                                                                  cosine similarity to a missed golden skill exceeds

                                                                                                                                    3
                   End-to-end Pass@3                          Loaded-skill recall                        Zero-load rate
                                                 100
                                                                                                      GLM-5
          60                                                                                          Kimi K2.5
                                                 80                                         60        MiniMax M2.5




Percent
          40                                     60
                                                                                            40
                                                 40
          20       GLM-5                                   GLM-5                            20
                   Kimi K2.5                     20        Kimi K2.5
                   MiniMax M2.5                            MiniMax M2.5
          0                                       0                                          0
               0       10       100        1k          0       10       100        1k             0       10       100        1k
                   Added irrelevant skills                 Added irrelevant skills                    Added irrelevant skills

Figure 3: Implicit-routing scaling by execution model. (a) End-to-end Pass@3. (b) Loaded-skill recall. (c) Zero-
load rate. Only the number of added irrelevant skills changes.

               s Avg. skills loaded ZeroLoad Load Rec.                  Model           Measure              0       10   100   1k
              0                   1.72     9.2         73.5             GLM-5           Implicit loaded 79.6 71.8 55.0 20.9
             10                   1.54    13.0         67.8             GLM-5           Explicit selected 98.4 93.1 91.7 82.5
            100                   1.20    27.9         52.9             Kimi K2.5       Implicit loaded 78.8 74.4 63.2 40.5
           1000                   0.66    50.8         27.6             Kimi K2.5       Explicit selected 98.5 93.3 90.7 80.7
Table 1: Skill-loading behavior as the number of irrele-                MiniMax M2.5 Implicit loaded 62.3 58.2 41.6 21.5
vant skills grows. ZeroLoad and loaded-skill recall are                 MiniMax M2.5 Explicit selected 98.3 88.0 83.6 58.4
percentages. This analysis covers 86 tasks, a slightly                 Table 2: Implicit loaded-skill recall (%) versus explicit
broader set than the main study (Appendix I).                          LLM selected-skill recall (%) by model and number of
                                                                       added irrelevant skills.
0.8. Such loads concentrate at s = 1000 (7.19%
and 3.79%, respectively), and the above-threshold                      3.3     Analyzing Explicit Routing
cases are near-duplicates such as pdf-reader                           Since the bottleneck lies in routing during execu-
for pdf or excel for xlsx. When agents do                              tion, we next ask how much preselection helps
load skills, the loads are mostly correct: under im-                   when the executor sees only the selected subset.
plicit routing at 1,000 irrelevant skills, loaded-skill                We do not propose a new routing algorithm; we
precision is still 88.6%, 87.2%, and 76.4% for the                     compare simple preselectors to show when this de-
three models (Appendix F). By construction, no                         sign helps and what it costs.
distractor duplicates a golden skill. Routing col-
lapse therefore primarily reflects under-loading,                      3.3.1    Explicit routing across library sizes
not substitution (details in Appendix I).                              Figure 4 compares implicit routing with the three
                                                                       preselectors. Narrowing the visible skill set re-
3.2.3          The same skills are recognizable when                   duces the scale effect: Pass@3, loaded-skill re-
               selected explicitly                                     call, and zero-load rate all become less sensitive
                                                                       to library size. The best strategy depends on scale.
Are the relevant skills intrinsically hard to recog-                   LLM preselection is strongest around 100 added
nize? Table 2 compares implicit loaded-skill recall                    skills, whereas hybrid preselection is strongest at
with routing-only selected-skill recall for the same                   1,000 and remains usable at 10,000, where full-
models and scales. The same LLMs still iden-                           list LLM preselection is omitted as infeasible. At
tify the needed skills when selection is explicit.                     100 added skills, LLM preselection raises aggre-
At 1,000 irrelevant skills, GLM-5 loads 20.9% of                       gate loaded-skill recall from 53.3% to 73.0% and
golden skills but selects 82.5%, and Kimi K2.5                         Pass@3 from 49.4% to 54.9%; at 10,000, hy-
loads 40.5% but selects 80.7%; MiniMax M2.5                            brid preselection reaches 55.2% recall and 50.4%
shows a smaller but still large gap (21.5% vs.                         Pass@3, versus 48.5% and 41.5% for RAG (Ap-
58.4%). The full metadata list thus often suffices                     pendix D.2). Table 3 shows the same pattern for
for recognition when selection is the sole objec-                      each executor: at 1,000 added skills, for instance,
tive; the failure arises when selection is folded into                 LLM preselection raises Pass@3 from 42.7% to
reading files, planning commands, and completing                       58.5% for GLM-5 and from 29.3% to 42.7% for
the task.                                                              MiniMax M2.5.

                                                                   4
                   End-to-end Pass@3                                Loaded-skill recall                                  Zero-load rate
                                                        100
                                                                                                                   Naive
          60                                                                                                       LLM preselect
                                                         80                                               60       RAG
                                                                                                                   Hybrid preselection



Percent
          40                                             60
                                                                                                          40
                                                         40
                   Naive                                           Naive
          20       LLM preselect                                   LLM preselect                          20
                   RAG                                   20        RAG
                   Hybrid preselection                             Hybrid preselection
          0                                              0                                                0
               0     10     100    1k      10k                 0     10     100    1k      10k                 0     10     100    1k      10k
                   Added irrelevant skills                         Added irrelevant skills                         Added irrelevant skills

Figure 4: Skill scaling curves by routing strategy. (a) End-to-end Pass@3. (b) Loaded-skill recall. (c) Zero-load
rate.

          Model              w/o         0    10   100    1k       10k                     s     Strat.    A-In A-Out P-In P-Out    Total

          Naive                                                                             0    Naive     485k    13k    0k   0k   498k
                                                                                            0    LLM       481k    13k    0k   0k   494k
          GLM-5        26.8 57.3 59.8 56.1 42.7                      –                      0    RAG       494k    13k    0k   0k   507k
          Kimi K2.5    34.1 52.4 56.8 50.6 43.9                      –                      0    Hybrid    499k    13k    0k   0k   513k
          MiniMax M2.5 26.8 45.1 46.3 41.5 29.3                      –                     10    Naive     481k    13k    0k   0k   494k
          LLM preselect                                                                    10    LLM       495k    13k    1k   0k   509k
                                                                                           10    RAG       481k    13k    0k   0k   494k
          GLM-5         26.8 65.9 57.3 57.3 58.5                     –                     10    Hybrid    502k    14k    1k   1k   519k
          Kimi K2.5     34.1 54.9 56.1 58.5 53.7                     –
                                                                                           100   Naive     619k    13k    0k   0k   632k
          MiniMax M2.5 26.8 43.9 43.9 48.8 42.7                      –                     100   LLM       490k    13k    4k   1k   508k
          RAG                                                                              100   RAG       493k    13k    0k   0k   506k
                                                                                           100   Hybrid    476k    13k    6k   1k   497k
          GLM-5        26.8 57.3 48.8 53.7 54.3 47.6
          Kimi K2.5    34.1 50.0 50.0 52.4 48.8 41.5                                      1000   Naive 1952k       13k 0k      0k 1966k
                                                                                          1000   LLM    497k       13k 36k     1k 547k
          MiniMax M2.5 26.8 50.0 45.1 42.7 36.6 35.4                                      1000   RAG    490k       13k 0k      0k 503k
          Hybrid preselection                                                             1000   Hybrid 533k       14k 6k      2k 554k
          GLM-5          26.8 59.8 61.0 54.9 57.3 56.1                                    10000 RAG        456k    13k    0k   0k   469k
          Kimi K2.5      34.1 48.8 56.1 52.4 52.4 56.1                                    10000 Hybrid     525k    14k    6k   2k   547k
          MiniMax M2.5 26.8 50.0 43.9 42.7 48.8 39.0
                                                                               Table 5: Token decomposition by skill-pool size and
Table 3: Per-model Pass@3 (%) by routing strategy and                          strategy. A/P denote execution-agent/preselection to-
number of added irrelevant skills. The w/o column dis-                         kens; In/Out denote input/output tokens.
ables skills entirely; “–” marks omitted infeasible set-
tings.                                                                         3.3.2     Token cost of routing
                                                                               Table 5 separates LLM input and output tokens
               Method          0    10       100   1k    10k                   for execution and preselection; embedding cost
               LLM         98.4 91.5 88.7 73.9    –                            is excluded because it is negligible (below $1 in
               RAG         98.6 95.9 90.0 74.1 62.0                            total). Preselection adds a routing call but can
               Hybrid      98.2 91.4 87.9 81.9 72.2
                                                                               sharply shrink the execution context in large li-
Table 4: Preselected-skill recall (%) by method and                            braries. At 1,000 irrelevant skills, implicit rout-
number of added irrelevant skills.                                             ing consumes 1952k agent-input tokens, whereas
                                                                               LLM preselection spends 36k input tokens on
   Table 4 reports selected-skill recall, which con-                           routing and reduces agent input to 497k, for 547k
cerns the preselector’s choice rather than whether                             in total. RAG is cheapest at 10,000 skills (469k)
the executor later opens the skills, and should be                             because it makes no LLM call, but it also performs
read with selected precision (Table 25). RAG has                               worst at that scale (Figure 4). Hybrid preselection
the highest recall at 10 and 100 added skills, partly                          costs modestly more (547k, including 8k for pre-
because it always returns five skills, but its preci-                          selection) and generalizes better.
sion is much lower (47.6% and 43.9%, vs. 99.8%
and 84.5% for hybrid preselection). At large scale,                            3.3.3     Why hybrid preselection helps at 10k
hybrid preselection is preferable: it has the highest                          A single RAG query built from the task instruction
recall at 1,000 and improves over RAG at 10,000                                can over-focus on one part of a multi-step task and
(62.0 to 72.2) while also raising precision from                               miss other required capabilities. Hybrid preselec-
30.1% to 52.6%.                                                                tion instead has an LLM write several task-focused

                                                                           5
          s     SQ Rec.    Hybrid Rec.   ∆ Rec.                         Setting              Load Rec.     Zero     All-gold

           0        99.4          99.4     +0.0                         No extra skills            73.5     5.6        52.2
          10        99.4          99.4     +0.0                         Implicit routing, 1,000 irrelevant skills
          100       99.4          99.4     +0.0                         Original                   18.6 62.2            6.7
                                                                        Masked                     63.9 23.6           49.4
         1000       93.6          96.3     +2.7                         Plan-first prompt          44.6 15.7           25.8
        10000       88.2          91.8     +3.6
                                                                        Explicit preselection, 1,000 irrelevant skills
          s      SQ All     Hybrid All    ∆ All                         LLM                        50.4 10.0           30.0
                                                                        RAG                        56.4 21.6           29.5
           0        98.8          98.9     +0.1                         Hybrid                     61.1 11.1           38.9
          10        98.8          98.9     +0.1
          100       98.8          98.9     +0.1               Table 7: Routing results (%) on the 10-task subset. All
         1000       87.8          92.0     +4.1               rows except the first use 1,000 irrelevant skills. Load
        10000       78.0          86.2     +8.2               Rec. is loaded-skill recall; Zero is the zero-load rate;
Table 6: Single-query RAG@100 versus the hybrid               All-gold is the share of runs that load or select every
candidate pool. Values are percentages. Top: individ-         golden skill.
ual recall; bottom: all-gold coverage.
                                                              4     Why Agents Are Lost in Implicit
                                                                    Routing
queries, retrieves candidates for each, and lets an
LLM select from the pooled candidates. Table 6                4.1    Experimental setup
compares this pool with single-query RAG@100
                                                              We use a 10-task subset at 1,000 irrelevant skills
before final selection: at 10,000 irrelevant skills, it
                                                              (Appendix C) and the three open-weight mod-
raises candidate recall from 88.2 to 91.8 and all-
                                                              els, and test two interventions, each run three
gold coverage from 78.0 to 86.2, so needed skills
                                                              times per model. Masked keeps every distractor
are less often missing from the pool. To merge the
                                                              slot but replaces its name, description, and loca-
per-query lists, we take a fixed quota of top unseen
                                                              tion with <mask> placeholders of approximately
skills from each query, which gives higher all-gold
                                                              the original length. Plan-first prompt keeps the
coverage at 10,000 than max-score or mean-score
                                                              metadata intact but instructs the agent to consider
merging (86.2 vs. 80.5 and 78.2; Appendix H).
                                                              skills before execution. Table 7 adds the no-extra-
                                                              skills reference and preselection-plus-execution
Coverage and latency trade-offs. Fixed pre-                   on the same subset. Field-level variants mask only
selection can omit skills that become necessary               names, descriptions, locations, or names plus lo-
later. As distractors grow from 10 to 1,000, the av-          cations; each runs once per task and model and is
erage number of golden skills exposed to the ex-              compared with a single run of the original condi-
ecutor falls from 2.21 to 1.78 for LLM preselec-              tion, with full masking as the three-run reference.
tion, from 2.38 to 1.85 for RAG, and from 2.21 to             In every variant, golden-skill metadata stays read-
1.97 for hybrid preselection, compared with 2.52              able (prompts in Appendix L.5).
when all golden skills are visible (Appendix J).
Coverage alone does not determine success: at                 4.2    Results and discussion
1,000, RAG exposes more golden skills than LLM                Skill metadata creates semantic interference.
preselection but reaches lower Pass@3 (46.5% vs.              In Table 7, masking keeps the context long, yet
51.6%), suggesting that which skills survive selec-           largely restores no-extra-skills loading (63.9% vs.
tion also matters. Preselection also adds latency             73.5% recall), cuts the zero-load rate from 62.2%
before execution even when it saves tokens: from              to 23.6%, and is competitive with the strongest
10 to 1,000 distractors, the median routing time              preselection row (61.1%). Because the slots and
rises from 8 to 19 seconds for LLM preselection               approximate length are preserved, the gain is not
and from 33 to 41 seconds for hybrid preselection,            an artifact of a shorter context. Long metadata
which makes two LLM calls (Table 31). RAG                     alone therefore does not cause routing collapse;
needs no LLM call; because we embedded all                    the failure appears when distractors carry mean-
skills and task instructions in a batch before the ex-        ingful descriptions that look like plausible alterna-
periments, its preselection reduces to a similarity           tive actions.
lookup, so we do not report a separate latency for
it. Preselection is thus a useful mitigation rather           Descriptions dominate the field-level effect.
than a complete solution, and its benefit must be             Masking only descriptions raises loaded-skill re-
weighed against coverage loss and response time.              call to 63.3%, close to full masking (63.9%; Ta-

                                                          6
Setting                           Avg. loaded ZeroLoad Load Rec.           Case 1: planned but not loaded
Original metadata                       0.50       60.0     18.3           Task/model: adaptive-cruise-control, GLM-5.
Mask names                              0.93       40.0     43.7           Agent plan excerpt: “Let me load the relevant skills first: 1.
Mask descriptions                       1.17       23.3     63.3           pid-controller – For implementing PID control loops; 2.
Mask locations                          0.90       36.7     47.5           vehicle-dynamics – For vehicle motion simulation and cruise control
Mask names + locations                  1.10       36.7     51.7           modes; 3. simulation-metrics – For calculating performance metrics.”
                                                                           Actually loaded: pid-controller.
Mask all distractor (reference)         1.26       23.6     63.9           Missed: vehicle-dynamics, simulation-metrics, . . . . The run fails.

Table 8: Field-level masking of distractor metadata on
                                                                           Case 2: no skill plan
the 10-task subset. Avg. loaded is the mean number of
skills loaded; ZeroLoad and Load Rec. are percentages.                     Task/model: data-to-d3, MiniMax M2.5.
                                                                           Agent plan excerpt: “Explore the input data files; set up the output
The first five rows use one run per task and model; full                   directory; copy the input data; download D3.js v6; create the
masking is the three-run reference.                                        visualization with bubble chart and data table; add interactive features.”
                                                                           Actually loaded: none.
                                                                           Missed: d3-visualization. The run fails.

            Setting                  Recall    All-gold                Figure 5: Two trace cases under the plan-first prompt.
            Plan-first prompt         39.9        20.5                 Actually loaded counts both load_skill calls and
            LLM preselection          70.6        54.4                 direct reads of skill files.
Table 9: Golden-skill selection quality (%) in the Plan-
first response versus isolated LLM preselection on the                 its situation arises), creating a multi-instruction-
same 10-task subset. Recall is computed against the                    following problem alongside the task. In routing-
task’s golden skills.                                                  only selection, they are instead semantic-matching
                                                                       inputs rather than instructions to monitor. This
ble 8). Masking names or locations alone helps                         role shift helps explain why agents select skills
less (43.7% and 47.5%), and masking both to-                           more reliably when selection is their sole objec-
gether reaches only 51.7%. The latter removes                          tive, even with the full library visible.
the explicit targets for load_skill and direct
file reads, although agents could still find the files                 4.3       Case study
by exploring. That the remaining descriptions still                    Traces further support instruction interference.
suppress golden-skill loading shows that their ef-                     Figure 5 shows two plan-first failures. In Case 1,
fect extends beyond competition among explicit                         GLM-5 explicitly plans to load pid-controller,
loading targets.                                                       vehicle-dynamics, and simulation-metrics, but
   Implicit routing suffers from instruction in-                       opens only the first. In Case 2, MiniMax M2.5
terference. The Plan-first prompt improves over                        writes a step-by-step plan for a D3 visualiza-
the original condition but remains weaker than ex-                     tion that mentions no skill, and never loads d3-
plicit preselection. To isolate the initial routing                    visualization. Both runs fail.
decision, Table 9 compares the skills planned in                          A prompt nudge thus does not reliably separate
the agent’s first response with isolated LLM pre-                      routing from execution; reducing the visible skill
selection; this planned recall is lower than final                     set addresses both forms of interference more di-
loaded recall because agents sometimes load skills                     rectly.
absent from the initial plan. Both settings see
nearly the same context, the task instruction plus                     5       Practical Recommendations
the full metadata, and differ mainly in the system
prompt: LLM preselection asks only for skill se-                       Because irrelevant descriptions interfere with both
lection, whereas Plan-first asks the agent to solve                    routing and task execution, narrowing the visible
the task and to choose skills first. Despite this ex-                  skill set before execution is more reliable than
plicit reminder, Plan-first recalls far fewer golden                   strengthening prompt instructions, and the right
skills (39.9% vs. 70.6%) and covers all golden                         method depends on scale. For small curated li-
skills in far fewer runs (20.5% vs. 54.4%). Rout-                      braries, implicit routing remains usable, but sys-
ing and beginning the task thus compete within the                     tems should track which skills are selected and
same response.                                                         loaded rather than rely on task success alone.
                                                                       Around the hundred-skill scale, explicit preselec-
Descriptions have two functional roles. These                          tion should become the default; direct LLM pre-
results suggest a link between the two forms of in-                    selection is simple and strong while the full meta-
terference. During execution, descriptions act as                      data list fits in context. For thousands of skills,
conditional sub-instructions (load this skill when                     full-list LLM preselection becomes expensive or

                                                                   7
infeasible, and hybrid preselection (retrieval for a       synthesizes reusable web workflows (Liu et al.,
compact candidate set, then an LLM selector) is            2025b), SkillWeaver discovers and refines web-
the strongest option in our experiments, improv-           agent skills (Zheng et al., 2025), and SkillRL dis-
ing relevant-skill coverage while keeping the exe-         tills trajectories into hierarchical skill banks for
cution context small. Since fixed preselection can         reinforcement learning (Xia et al., 2026). These
omit skills needed later and adds latency, deploy-         works focus on acquiring skills; we assume an ex-
ments should also monitor coverage and response            isting library and ask whether agents can still route
time. Prompt reminders to consider skills are              to the right skills as it grows.
a lightweight safeguard that should complement,
                                                           Long-context use and retrieval. Retrieval-
not replace, preselection. For evaluation, bench-
                                                           augmented generation retrieves evidence before
marks of skill-using agents should report loaded-
                                                           generation (Lewis et al., 2020), dense pas-
skill recall and zero-load rate alongside task suc-
                                                           sage retrieval enables scalable semantic search
cess, since Pass@3 alone can hide routing failure.
                                                           (Karpukhin et al., 2020), and Fusion-in-Decoder
6   Related Work                                           studies how generators consume retrieved pas-
                                                           sages (Izacard and Grave, 2021); HyDE and Self-
LLM agents and tool choice. ReAct couples                  RAG improve retrieval with hypothetical docu-
reasoning with actions (Yao et al., 2023), Tool-           ments or adaptive retrieval decisions (Gao et al.,
former learns tool calls (Schick et al., 2023), and        2023; Asai et al., 2024). Long-context and needle-
MRKL combines language models with external                in-a-haystack studies show that models do not
knowledge and reasoning modules (Karpas et al.,            always use relevant information placed in con-
2022). As action spaces grow, Gorilla and Tool-            text (Liu et al., 2024a; Bai et al., 2024; Kamradt,
LLM study API selection and invocation over                2023), and Du et al. (2025) find that context length
massive API sets (Patil et al., 2024; Qin et al.,          alone can hurt performance even with perfect re-
2024), MetaTool evaluates whether models know              trieval and masked irrelevant tokens. Skill rout-
when and which tools to use (Huang et al., 2024),          ing behaves differently: replacing irrelevant meta-
and RAG-MCP retrieves tools to counter prompt              data with placeholders largely restores golden-
bloat (Gan and Sun, 2025). Overlapping tool                skill loading, so the collapse stems mainly from
names and descriptions also cause selection am-            semantic and instruction interference rather than
biguity, motivating tool merging or filtering (Liu         length alone (Section 4).
et al., 2025a).
                                                           7   Conclusion
Skills versus tools. Skills are more general
                                                           We documented skill routing collapse: as libraries
than callable tools: they may package scripts or
                                                           grow, agents increasingly load fewer or no skills
command-line workflows, but may also contain
                                                           even though the relevant skills remain available,
only background knowledge, constraints, proce-
                                                           and loading other skills instead is too rare to ex-
dures, or examples (Zhang et al., 2025). They
                                                           plain this decline. Masking only irrelevant de-
also enter context differently. Tools are typically
                                                           scriptions largely restores skill loading, whereas
exposed through callable interfaces and argument
                                                           explicitly planning skill use with the metadata in-
schemas (Aizawa, 2025), whereas skills use pro-
                                                           tact remains less effective than preselection. These
gressive disclosure: the agent first sees compact
                                                           findings point to semantic interference from de-
metadata, and full instructions, script arguments,
                                                           scriptions and instruction interference when skill
or implementation details become visible only af-
                                                           choice competes with task completion. Preselec-
ter loading (Anthropic, 2025, 2026). The loading
                                                           tion can stabilize skill use but introduces cover-
decision must therefore be made from metadata
                                                           age and latency trade-offs. Growing skill libraries
alone.
                                                           therefore call for explicit routing and for evaluat-
Reusable experience and skills. Voyager writes             ing skill use, not task success alone. A natural next
and retrieves executable code skills in Minecraft          step is routing that revisits the selected subset dur-
(Wang et al., 2023), Reflexion stores verbal feed-         ing execution, recovering skills that fixed preselec-
back (Shinn et al., 2023), and ExpeL extracts              tion omits without exposing the full library.
natural-language lessons from prior experience
(Zhao et al., 2024). More recently, ReUseIt

                                                       8
Limitations                                                    Geng, Chengyang Gong, Xiaochen Gong, Zhuoma
                                                               Gongque, Qizheng Gu, Xinran Gu, Yicheng Gu,
For budget reasons, the proprietary-model valida-              Longyu Guan, Yuanying Guo, Xiaoru Hao, Weiran
tion covers only a 37-task subset and not every                He, Wenyang He, Yunjia He, Chao Hong, Hao Hu,
routing setting of the main study, so we treat it as           Jiaxi Hu, Yangyang Hu, Zhenxing Hu, Ke Huang,
                                                               Ruiyuan Huang, Weixiao Huang, Zhiqi Huang, Tao
a consistency check (Appendix E).                              Jiang, Zhejun Jiang, Xinyi Jin, Yu Jing, Guokun
   Field-level masking uses a small subset and                 Lai, Aidi Li, C. Li, Cheng Li, Fang Li, Guanghe
fewer repetitions than full masking, so numerical              Li, Guanyu Li, Haitao Li, Haoyang Li, Jia Li, Jing-
proximity between conditions does not establish                wei Li, Junxiong Li, Lincan Li, Mo Li, Weihong Li,
                                                               Wentao Li, Xinhang Li, Xinhao Li, Yang Li, Yan-
equivalence. Name-plus-location masking hides                  hao Li, Yiwei Li, Yuxiao Li, Zhaowei Li, Zhem-
identifiers in the prompt but does not delete skill            ing Li, Weilong Liao, Jiawei Lin, Xiaohan Lin,
files. Embedding similarity screens plausible al-              Zhishan Lin, Zichao Lin, Cheng Liu, Chenyu Liu,
ternatives, not functional interchangeability. The             Hongzhang Liu, Liang Liu, Shaowei Liu, Shudong
                                                               Liu, Shuran Liu, Tianwei Liu, Tianyu Liu, Weizhou
two roles we attribute to descriptions are an inter-           Liu, Xiangyan Liu, Yangyang Liu, Yanming Liu,
pretation of behavioral evidence, not a measure-               Yibo Liu, Yuanxin Liu, Yue Liu, Zhengying Liu,
ment of internal model processing. Routing la-                 Zhongnuo Liu, Enzhe Lu, Haoyu Lu, Zhiyuan Lu,
tency depends on API serving conditions and does               Junyu Luo, Tongxu Luo, Yashuo Luo, Long Ma,
                                                               Yingwei Ma, Shaoguang Mao, Yuan Mei, Xin Men,
not establish end-to-end speedup; because RAG                  Fanqing Meng, Zhiyong Meng, Yibo Miao, Min-
used embeddings computed in advance, our setup                 qing Ni, Kun Ouyang, Siyuan Pan, Bo Pang, Yuchao
does not capture the cost of embedding new tasks               Qian, Ruoyu Qin, Zeyu Qin, Jiezhong Qiu, Bowen
online. Fixed preselection can omit skills needed              Qu, Zeyu Shang, Youbo Shao, Tianxiao Shen, Zhen-
                                                               nan Shen, Juanfeng Shi, Lidong Shi, Shengyuan Shi,
later (Appendix J).
                                                               Feifan Song, Pengwei Song, Tianhui Song, Xiaoxi
                                                               Song, Hongjin Su, Jianlin Su, Zhaochen Su, Lin
                                                               Sui, Jinsong Sun, Junyao Sun, Tongyu Sun, Flood
References                                                     Sung, Yunpeng Tai, Chuning Tang, Heyi Tang, Xi-
                                                               aojuan Tang, Zhengyang Tang, Jiawen Tao, Shiyuan
Ken Aizawa. 2025. Writing effective tools for AI
                                                               Teng, Chaoran Tian, Pengfei Tian, Ao Wang, Bowen
  agents—using AI agents. https://www.anthropic.
                                                               Wang, Chensi Wang, Chuang Wang, Congcong
  com / engineering / writing - tools - for- agents. Ac-
                                                               Wang, Dingkun Wang, Dinglu Wang, Dongliang
  cessed 2026-05-24.
                                                               Wang, Feng Wang, Hailong Wang, Haiming Wang,
Anthropic. 2025. Agent skills. https : / / platform .          Hengzhi Wang, Huaqing Wang, Hui Wang, Jia-
  claude.com/docs/en/agents-and-tools/agent-skills/            hao Wang, Jinhong Wang, Jiuzheng Wang, Kaixin
  overview. Claude Platform Docs; accessed 2026-               Wang, Linian Wang, Qibin Wang, Shengjie Wang,
  05-24.                                                       Shuyi Wang, Si Wang, Wei Wang, Xiaochen Wang,
                                                               Xinyuan Wang, Yao Wang, Yejie Wang, Yipu Wang,
Anthropic. 2026. Extend claude with skills. https://           Yiqin Wang, Yucheng Wang, Yuzhi Wang, Zhaoji
  code.claude.com/docs/en/skills. Accessed 2026-05-            Wang, Zhaowei Wang, Zhengtao Wang, Zhexu
  06.                                                          Wang, Zihan Wang, Zizhe Wang, Chu Wei, Ming
                                                               Wei, Chuan Wen, Zichen Wen, Chengjie Wu, Haon-
Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil,                ing Wu, Junyan Wu, Rucong Wu, Wenhao Wu, Yue-
  and Hannaneh Hajishirzi. 2024. Self-RAG: Learn-              feng Wu, Yuhao Wu, Yuxin Wu, Zijian Wu, Chen-
  ing to retrieve, generate, and critique through self-        jun Xiao, Jin Xie, Xiaotong Xie, Yuchong Xie, Yifei
  reflection. In Proceedings of the International Con-         Xin, Bowei Xing, Boyu Xu, Jianfan Xu, Jing Xu,
  ference on Learning Representations.                         Jinjing Xu, L. H. Xu, Lin Xu, Suting Xu, Weixin
                                                               Xu, Xinbo Xu, Xinran Xu, Yangchuan Xu, Yichang
Tongtong Bai, Yifan Bai, Yiping Bao, S. H. Cai, Yuan           Xu, Yuemeng Xu, Zelai Xu, Ziyao Xu, Junjie Yan,
  Cao, Y. Charles, H. S. Che, Cheng Chen, Guanduo              Yuzi Yan, Guangyao Yang, Hao Yang, Junwei Yang,
  Chen, Huarong Chen, Jia Chen, Jiahao Chen, Jian-             Kai Yang, Ningyuan Yang, Ruihan Yang, Xiaofei
  long Chen, Jun Chen, Kefan Chen, Liang Chen, Rui-            Yang, Xinlong Yang, Ying Yang, Yi Yang, Yi Yang,
  jue Chen, Xinhao Chen, Yanru Chen, Yanxu Chen,               Zhen Yang, Zhilin Yang, Zonghan Yang, Haotian
  Yicun Chen, Yimin Chen, Yingjiang Chen, Yuankun              Yao, Dan Ye, Wenjie Ye, Zhuorui Ye, Bohong Yin,
  Chen, Yujie Chen, Yutian Chen, Zhirong Chen,                 Chengzhen Yu, Longhui Yu, Tao Yu, Tianxiang
  Ziwei Chen, Dazhi Cheng, Minghan Chu, Jialei                 Yu, Enming Yuan, Mengjie Yuan, Xiaokun Yuan,
  Cui, Jiaqi Deng, Muxi Diao, Hao Ding, Mengfan                Yang Yue, Weihao Zeng, Dunyuan Zha, Haobing
  Dong, Mengnan Dong, Yuxin Dong, Yuhao Dong,                  Zhan, Dehao Zhang, Hao Zhang, Jin Zhang, Puqi
  Angang Du, Chenzhuang Du, Dikang Du, Lingx-                  Zhang, Qiao Zhang, Rui Zhang, Xiaobin Zhang,
  iao Du, Yulun Du, Yu Fan, Shengjun Fang, Qi-                 Y. Zhang, Yadong Zhang, Yangkun Zhang, Yichi
  ulin Feng, Yichen Feng, Garimugai Fu, Kelin Fu,              Zhang, Yizhi Zhang, Yongting Zhang, Yu Zhang,
  Hongcheng Gao, Tong Gao, Yuyao Ge, Shangyi                   Yushun Zhang, Yutao Zhang, Yutong Zhang, Zheng


                                                           9
  Zhang, Chenguang Zhao, Feifan Zhao, Jinxiang                   language models, external knowledge sources and
  Zhao, Shuai Zhao, Xiangyu Zhao, Yikai Zhao, Zi-                discrete reasoning. Preprint, arXiv:2205.00445.
  jia Zhao, Huabin Zheng, Ruihan Zheng, Shaojie
  Zheng, Tengyang Zheng, Junfeng Zhong, Long-                  Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick
  guang Zhong, Weiming Zhong, M. Zhou, Runjie                    Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and
  Zhou, Xinyu Zhou, Zaida Zhou, Jinguo Zhu, Liya                 Wen-tau Yih. 2020. Dense passage retrieval for
  Zhu, Xinhao Zhu, Yuxuan Zhu, Zhen Zhu, Jingze                  open-domain question answering. In Proceedings of
  Zhuang, Weiyu Zhuang, Ying Zou, and Xinxing                    the 2020 Conference on Empirical Methods in Nat-
  Zu. 2026. Kimi K2.5: Visual agentic intelligence.              ural Language Processing.
  Preprint, arXiv:2602.02276.
                                                               Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio
Yushi Bai, Xin Lv, Jiajie Zhang, Hongchang Lyu,                  Petroni, Vladimir Karpukhin, Naman Goyal, Hein-
  Jiankai Tang, Zhidian Huang, Zhengxiao Du, Xiao                rich Kuttler, Mike Lewis, Wen-tau Yih, Tim Rock-
  Liu, Aohan Zeng, Lei Hou, Yuxiao Dong, Jie Tang,               täschel, Sebastian Riedel, and Douwe Kiela. 2020.
  and Juanzi Li. 2024. LongBench: A bilingual, mul-              Retrieval-augmented generation for knowledge-
  titask benchmark for long context understanding. In            intensive NLP tasks. In Advances in Neural Infor-
  Proceedings of the 62nd Annual Meeting of the As-              mation Processing Systems.
  sociation for Computational Linguistics.
                                                               Xiangyi Li, Wenbo Chen, Yimin Liu, Shenghan Zheng,
Yufeng Du, Minyang Tian, Srikanth Ronanki,                       Xiaokun Chen, Yifeng He, Yubo Li, Bingran You,
  Subendhu Rongali, Sravan Babu Bodapati, Aram                   Haotian Shen, Jiankai Sun, Shuyi Wang, Binxu Li,
  Galstyan, Azton Wells, Roy Schwartz, Eliu A                    Qunhong Zeng, Di Wang, Xuandong Zhao, Yuanli
  Huerta, and Hao Peng. 2025. Context length alone               Wang, Roey Ben Chaim, Zonglin Di, Yipeng Gao,
  hurts LLM performance despite perfect retrieval.               Junwei He, Yizhuo He, Liqiang Jing, Luyang Kong,
  In Findings of the Association for Computational               Xin Lan, Jiachen Li, Songlin Li, Yijiang Li, Yueqian
  Linguistics: EMNLP 2025, pages 23281–23298,                    Lin, Xinyi Liu, Xuanqing Liu, Haoran Lyu, Ze Ma,
  Suzhou, China. Association for Computational                   Bowei Wang, Runhui Wang, Tianyu Wang, Wen-
  Linguistics.                                                   gao Ye, Yue Zhang, Hanwen Xing, Yiqi Xue, Steven
                                                                 Dillmann, and Han chung Lee. 2026. SkillsBench:
Tiantian Gan and Qiyao Sun. 2025. RAG-MCP:                       Benchmarking how well agent skills work across di-
   Mitigating prompt bloat in LLM tool selection                 verse tasks. Preprint, arXiv:2602.12670.
   via retrieval-augmented generation. Preprint,
   arXiv:2505.03275.                                           George Ling, Shanshan Zhong, and Richard Huang.
                                                                 2026. Agent skills: A data-driven analysis of claude
Luyu Gao, Xueguang Ma, Jimmy Lin, and Jamie
                                                                 skills for extending large language model function-
  Callan. 2023. Precise zero-shot dense retrieval with-
                                                                 ality. Preprint, arXiv:2602.08004.
  out relevance labels. In Proceedings of the 61st An-
  nual Meeting of the Association for Computational
                                                               Marianne Menglin Liu, Daniel Garcia, Fjona Parllaku,
  Linguistics.
                                                                Vikas Upadhyay, Syed Fahad Allam Shah, and Dan
Yue Huang, Jiawen Shi, Yuan Li, Chenrui Fan, Siyuan             Roth. 2025a. ToolScope: Enhancing LLM agent
  Wu, Qihui Zhang, Yixin Liu, Pan Zhou, Yao Wan,                tool use through tool merging and context-aware fil-
  Neil Zhenqiang Gong, and Lichao Sun. 2024. Meta-              tering. Preprint, arXiv:2510.20036. ACL Main
  Tool benchmark for large language models: Decid-              Conference 2026.
  ing whether to use tools and which to use. In Pro-
  ceedings of the International Conference on Learn-           Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paran-
  ing Representations.                                           jape, Michele Bevilacqua, Fabio Petroni, and Percy
                                                                 Liang. 2024a. Lost in the middle: How language
Gautier Izacard and Edouard Grave. 2021. Leveraging              models use long contexts. Transactions of the Asso-
  passage retrieval with generative models for open              ciation for Computational Linguistics.
  domain question answering. In Proceedings of the
  16th Conference of the European Chapter of the As-           Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu
  sociation for Computational Linguistics.                       Lei, Hanyu Lai, Yu Gu, Hangliang Ding, Kaiwen
                                                                 Men, Kejuan Yang, Shudan Zhang, Xiang Deng,
Greg Kamradt. 2023. Needle in a haystack: Pres-                  Aohan Zeng, Zhengxiao Du, Chenhui Zhang, Sheng
  sure testing LLMs. https://github.com/gkamradt/                Shen, Tianjun Zhang, Yu Su, Huan Sun, Minlie
  LLMTest_NeedleInAHaystack.                                     Huang, Yuxiao Dong, and Jie Tang. 2024b. Agent-
                                                                 Bench: Evaluating LLMs as agents. In Proceedings
Ehud Karpas, Omri Abend, Yonatan Belinkov, Barak                 of the International Conference on Learning Repre-
  Lenz, Opher Lieber, Nir Ratner, Yoav Shoham,                   sentations.
  Hofit Bata, Yoav Levine, Kevin Leyton-Brown,
  Dor Muhlgay, Noam Rozen, Erez Schwartz, Gal                  Yimeng Liu, Misha Sra, Jeevana Priya Inala, and
  Shachaf, Shai Shalev-Shwartz, Amnon Shashua, and               Chenglong Wang. 2025b. ReUseIt: Synthesizing
  Moshe Tenenholtz. 2022. MRKL systems: A modu-                  reusable AI agent workflows for web automation.
  lar, neuro-symbolic architecture that combines large           Preprint, arXiv:2510.14308.


                                                          10
MiniMax AI. 2026. MiniMax M2.5: Built for real-                 Zhao, Pengfan Du, Qian Dong, Rui Lu, Shuang-
  world productivity. https://www.minimax.io/news/              Li, Shulin Cao, Song Liu, Ting Jiang, Xiaodong
  minimax-m25. Official release page.                           Chen, Xiaohan Zhang, Xuancheng Huang, Xuezhen
                                                                Dong, Yabo Xu, Yao Wei, Yifan An, Yilin Niu, Yi-
Shishir G. Patil, Tianjun Zhang, Xin Wang, and                  tong Zhu, Yuanhao Wen, Yukuo Cen, Yushi Bai,
  Joseph E. Gonzalez. 2024. Gorilla: Large language             Zhongpei Qiao, Zihan Wang, Zikang Wang, Zilin
  model connected with massive APIs. In Advances                Zhu, Ziqiang Liu, Zixuan Li, Bojie Wang, Bosi Wen,
  in Neural Information Processing Systems.                     Can Huang, Changpeng Cai, Chao Yu, Chen Li,
                                                                Chengwei Hu, Chenhui Zhang, Dan Zhang, Daoyan
Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan             Lin, Dayong Yang, Di Wang, Ding Ai, Erle Zhu,
  Yan, Yaxi Lu, Yankai Lin, Xin Cong, Xiangru Tang,             Fangzhou Yi, Feiyu Chen, Guohong Wen, Hai-
  Bill Qian, Sihan Zhao, Lauren Hong, Runchu Tian,              long Sun, Haisha Zhao, Haiyi Hu, Hanchen Zhang,
  Ruobing Xie, Jie Zhou, Mark Gerstein, Dahai Li,               Hanrui Liu, Hanyu Zhang, Hao Peng, Hao Tai,
  Zhiyuan Liu, and Maosong Sun. 2024. ToolLLM:                  Haobo Zhang, He Liu, Hongwei Wang, Hongxi Yan,
  Facilitating large language models to master 16000+           Hongyu Ge, Huan Liu, Huanpeng Chu, Jia’ni Zhao,
  real-world APIs. In Proceedings of the International          Jiachen Wang, Jiajing Zhao, Jiamin Ren, Jiapeng
  Conference on Learning Representations.                       Wang, Jiaxin Zhang, Jiayi Gui, Jiayue Zhao, Ji-
                                                                jie Li, Jing An, Jing Li, Jingwei Yuan, Jinhua Du,
Timo Schick, Jane Dwivedi-Yu, Roberto Dessi,                    Jinxin Liu, Junkai Zhi, Junwen Duan, Kaiyue Zhou,
  Roberta Raileanu, Maria Lomeli, Eric Hambro,                  Kangjian Wei, Ke Wang, Keyun Luo, Laiqiang
  Luke Zettlemoyer, Nicola Cancedda, and Thomas                 Zhang, Leigang Sha, Liang Xu, Lindong Wu, Lin-
  Scialom. 2023. Toolformer: Language models can                tao Ding, Lu Chen, Minghao Li, Nianyi Lin, Pan Ta,
  teach themselves to use tools. In Advances in Neural          Qiang Zou, Rongjun Song, Ruiqi Yang, Shangqing
  Information Processing Systems.                               Tu, Shangtong Yang, Shaoxiang Wu, Shengyan
                                                                Zhang, Shijie Li, Shuang Li, Shuyi Fan, Wei Qin,
Noah Shinn, Federico Cassano, Edward Berman, Ash-               Wei Tian, Weining Zhang, Wenbo Yu, Wenjie Liang,
  win Gopinath, Karthik Narasimhan, and Shunyu                  Xiang Kuang, Xiangmeng Cheng, Xiangyang Li,
  Yao. 2023. Reflexion: Language agents with ver-               Xiaoquan Yan, Xiaowei Hu, Xiaoying Ling, Xing
  bal reinforcement learning. In Advances in Neural             Fan, Xingye Xia, Xinyuan Zhang, Xinze Zhang,
  Information Processing Systems.                               Xirui Pan, Xu Zou, Xunkai Zhang, Yadi Liu, Yan-
                                                                dong Wu, Yanfu Li, Yidong Wang, Yifan Zhu, Yijun
Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Man-
                                                                Tan, Yilin Zhou, Yiming Pan, Ying Zhang, Yinpei
  dlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and
                                                                Su, Yipeng Geng, Yong Yan, Yonglin Tan, Yuean
  Anima Anandkumar. 2023. Voyager: An open-
                                                                Bi, Yuhan Shen, Yuhao Yang, Yujiang Li, Yunan
  ended embodied agent with large language models.
                                                                Liu, Yunqing Wang, Yuntao Li, Yurong Wu, Yu-
  Preprint, arXiv:2305.16291.
                                                                tao Zhang, Yuxi Duan, Yuxuan Zhang, Zezhen Liu,
Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao                Zhengtao Jiang, Zhenhe Yan, Zheyu Zhang, Zhixi-
  Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang,               ang Wei, Zhuo Chen, Zhuoer Feng, Zijun Yao, Ziwei
  Xu Chen, Yankai Lin, Wayne Xin Zhao, Zhewei                   Chai, Ziyuan Wang, Zuzhou Zhang, Bin Xu, Minlie
  Wei, and Ji-Rong Wen. 2024. A survey on large lan-            Huang, Hongning Wang, Juanzi Li, Yuxiao Dong,
  guage model based autonomous agents. Frontiers of             and Jie Tang. 2026. GLM-5: From vibe coding to
  Computer Science, 18(6):186345.                               agentic engineering. Preprint, arXiv:2602.15763.

Peng Xia, Jianwen Chen, Hanyang Wang, Jiaqi Liu,              Barry Zhang, Keith Lazuka, and Mahesh Murag. 2025.
  Kaide Zeng, Yu Wang, Siwei Han, Yiyang Zhou,                  Equipping agents for the real world with agent skills.
  Xujiang Zhao, Haifeng Chen, Zeyu Zheng, Cihang                https://www.anthropic.com/engineering/equipping-
  Xie, and Huaxiu Yao. 2026. SkillRL: Evolving                  agents-for-the-real-world-with-agent-skills. Engi-
  agents via recursive skill-augmented reinforcement            neering at Anthropic; accessed 2026-05-24.
  learning. Preprint, arXiv:2602.08234.                       Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu
                                                                Lin, Yong-Jin Liu, and Gao Huang. 2024. ExpeL:
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak
                                                                LLM agents are experiential learners. In Proceed-
  Shafran, Karthik Narasimhan, and Yuan Cao. 2023.
                                                                ings of the AAAI Conference on Artificial Intelli-
  ReAct: Synergizing reasoning and acting in lan-
                                                                gence.
  guage models. In Proceedings of the International
  Conference on Learning Representations.                     Boyuan Zheng, Michael Y. Fatemi, Xiaolong Jin,
                                                                Zora Zhiruo Wang, Apurva Gandhi, Yueqi Song,
Aohan Zeng, Xin Lv, Zhenyu Hou, Zhengxiao Du,                   Yu Gu, Jayanth Srinivasa, Gaowen Liu, Graham
  Qinkai Zheng, Bin Chen, Da Yin, Chendi Ge,                    Neubig, and Yu Su. 2025. SkillWeaver: Web agents
  Chenghua Huang, Chengxing Xie, Chenzheng Zhu,                 can self-improve by discovering and honing skills.
  Congfeng Yin, Cunxiang Wang, Gengzheng Pan,                   Preprint, arXiv:2504.07079.
  Hao Zeng, Haoke Zhang, Haoran Wang, Huilong
  Chen, Jiajie Zhang, Jian Jiao, Jiaqi Guo, Jingsen
  Wang, Jingzhao Du, Jinzhu Wu, Kedong Wang, Lei
  Li, Lin Fan, Lucen Zhong, Mingdao Liu, Mingming


                                                         11
A     SkillsBench Dataset Details                                       s   Runs       Time    Input toks    Output toks
                                                                        0    730     15.3m           485k           13k
SkillsBench is a benchmark for evaluating how                          10    731     16.7m           481k           13k
agent skills affect LLM-agent task solving (Li                        100    728     15.4m           619k           13k
et al., 2026). The original paper describes a                        1000    727     17.0m         1.95M            13k
community-driven construction process in which                 Table 11: Average valid-run resource footprint un-
105 contributors submitted 322 candidate tasks,                der implicit routing by number of added irrelevant
followed by automated checks and human review.                 skills. Time is wall-clock execution time per run; to-
It states that the benchmark contains 86 tasks, ex-            ken columns are LLM input and output tokens per run.
cludes two GPU-dependent tasks from evaluation,
and evaluates 84 tasks across 11 domains. Each                 ation benchmark and report the resulting exper-
task is a self-contained module with a human-                  imental measurements. We preserve attribution
written instruction, a containerized environment,              through citation to the original paper. Our use is
a reference solution, deterministic verifier scripts,          therefore consistent with the permissions and no-
and one or more curated golden skills.                         tice requirements of Apache License 2.0.
   We use the official SkillsBench GitHub repos-               A.2     Server configuration
itory, which contains 87 tasks; our counts follow
the repository. We exclude the five tasks in Ap-               The main experiments were executed on Linux
pendix B for infrastructure or environment reli-               servers with an AMD EPYC 7K62 processor (16
ability reasons, leaving 82 adopted tasks in the               physical cores, 32 hardware threads) and 62.3 GiB
main controlled study. Table 10 reports how many               of memory. The field-level masking experiments
golden skills these adopted tasks contain. Most                ran in containerized Linux environments on an
tasks require only a small number of skills, but               Apple Silicon machine with 16 GB of memory;
the benchmark still includes multi-skill workflows             they measure skill-loading behavior and are not
that test whether routing can recover several com-             used for latency comparisons. LLM inference was
plementary procedures.                                         provided through Tencent TokenPlan.

                    |G|      Tasks                             B     Main Study Task Exclusions
                     1        26                               The main controlled study excludes the five tasks
                     2        20                               listed in Table 12 because we encountered infras-
                     3        16
                     4        11                               tructure or environment problems that prevented
                     5         6                               reliable execution.
                     6         2
                     7         1                                            #      Task
Table 10: Distribution of golden-skill counts among the                     1      fix-visual-stability
82 adopted SkillsBench tasks. |G| is the number of                          2      mhc-layer-impl
golden skills for a task.                                                   3      multilingual-video-dubbing
                                                                            4      python-scala-translation
                                                                            5      speaker-diarization-subtitles
   Table 11 gives the average resource footprint of
                                                               Table 12: Tasks excluded from the main controlled
one valid implicit-routing run as the number of
                                                               study for infrastructure or environment reasons.
added irrelevant skills increases. The table aver-
ages over the adopted tasks and the three open-
weight execution models. Even before adding ir-                C     Experimental Subset Tasks
relevant skills, a single run averages more than fif-
teen minutes and roughly half a million input to-              For budget reasons, the controlled interventions
kens, which is why the full study is expensive and             in Section 4 use the 10-task subset listed in Ta-
why the 1,000-skill diagnostic interventions use a             ble 13. The same task list is used for the original,
smaller task subset.                                           masked, plan-first, and explicit-preselection com-
                                                               parisons in that section.
A.1    License compliance
The SkillsBench repository includes an Apache                  D     Full Data for Scaling Curves
License 2.0 license file. We do not modify or re-              The main text uses Figure 3 and Figure 4 to em-
distribute the benchmark; we use it as an evalu-               phasize the shape of the scaling effects. This ap-

                                                          12
        #   Task                                                          Model                   0     10    100     1k
        1   adaptive-cruise-control                                       GLM-5        79.6 71.8 55.0 20.9
        2   data-to-d3                                                    Kimi K2.5    78.8 74.4 63.2 40.5
        3   earthquake-phase-association                                  MiniMax M2.5 62.3 58.2 41.6 21.5
        4   econ-detrending-correlation
        5   enterprise-information-search                       Table 15: Values for Figure 3(b): implicit-routing
        6   manufacturing-equipment-maintenance                 loaded-skill recall (%) by execution model.
        7   react-performance-debugging
        8   reserves-at-risk-calc
        9   simpo-code-reproduction                                       Model                   0     10    100     1k
       10   weighted-gdp-calc                                             GLM-5         7.8 9.4 26.0 64.9
                                                                          Kimi K2.5     7.0 7.9 16.7 31.3
Table 13: Tasks used in the 10-task experimental sub-                     MiniMax M2.5 13.1 20.7 39.3 58.4
set.
                                                                Table 16: Values for Figure 3(c): implicit-routing zero-
pendix gives the exact values behind those curves               load rate (%) by execution model. Lower is better.
so that the visual trends can be checked without
reading points from the plots. The full model-by-               D.2     Skill scaling by routing strategy
strategy Pass@3 matrix is already reported in Ta-               Section 3.3 compares implicit routing with three
ble 3; the additional tables here focus on the plot-            explicit-routing strategies. Tables 17–19 give
ted slices and on the skill-loading measurements                the values behind Figure 4: aggregate Pass@3,
that are not otherwise visible in full.                         loaded-skill recall, and zero-load rate for each
                                                                routing strategy and library size. These tables
D.1   Implicit-routing scaling by execution                     are complementary to Table 3: the main-text ta-
      model                                                     ble breaks task success down by execution model,
Section 3.2 argues that implicit routing breaks                 whereas this appendix keeps the strategy-level
down before final task success fully reflects the               view and adds the two skill-use metrics.
failure. Tables 14–16 provide the three panels of
                                                                   Strategy                   0        10    100     1k    10k
Figure 3 in tabular form. Table 14 reports end-
to-end Pass@3 for the implicit-routing condition,                  Naive                    51.6      54.3   49.4   38.6    –
                                                                   LLM preselect            54.9      52.4   54.9   51.6    –
Table 15 reports the fraction of golden skills actu-               RAG                      52.4      48.0   49.6   46.5 41.5
ally loaded during execution, and Table 16 reports                 Hybrid preselection      52.8      53.7   50.0   52.8 50.4
the share of runs that load no skill at all.                    Table 17: Values for Figure 4(a): aggregate Pass@3
   The comparison across these tables shows the                 (%) by routing strategy and number of added irrelevant
masking effect discussed in the main text. Pass@3               skills. “–” indicates omitted infeasible settings.
declines for all three execution models by the
1,000-skill setting, but the routing metrics deterio-
rate earlier and more sharply. For example, GLM-                   Strategy                   0        10    100     1k    10k
5 keeps Pass@3 near its small-library value at 100                 Naive                    73.6      68.2   53.3   27.4    –
                                                                   LLM preselect            74.0      73.6   73.0   62.0    –
irrelevant skills, while its loaded-skill recall has al-           RAG                      74.6      70.1   69.3   58.6 48.5
ready dropped substantially and its zero-load rate                 Hybrid preselection      74.0      72.9   70.5   67.1 55.2
has increased. This is the empirical reason we treat
                                                                Table 18: Values for Figure 4(b): loaded-skill recall
loaded-skill recall and zero-load rate as first-class           (%) by routing strategy.
metrics rather than relying only on verifier suc-
cess.
                                                                      Strategy                0        10    100     1k    10k
        Model              0    10   100    1k
                                                                      Naive                 9.3 12.7 27.3 51.6    –
        GLM-5        57.3 59.8 56.1 42.7                              LLM preselect         8.5 8.4 9.5 9.8       –
        Kimi K2.5    52.4 56.8 50.6 43.9                              RAG                   8.1 11.7 12.3 13.2 18.0
        MiniMax M2.5 45.1 46.3 41.5 29.3                              Hybrid preselection   8.1 8.9 10.7 9.1 10.7
Table 14: Values for Figure 3(a): implicit-routing              Table 19: Values for Figure 4(c): zero-load rate (%) by
Pass@3 (%) by execution model and number of added               routing strategy. Lower is better.
irrelevant skills.




                                                           13
E       Budget-Limited Proprietary Model                                               Model                0     10    100     1k
        Validation                                                                     Claude Opus 4.6†
                                                                                                          64.9   62.2   59.5   62.2
                                                                                       Gemini 3.1 Pro†    59.5   51.4   48.6   51.4
The main experiments use open-weight models to                                         GPT-5.4†           54.1   56.8   43.2   43.2
keep evaluation cost manageable. This appendix                                         GLM-5              54.1   62.2   54.1   35.1
asks whether the same implicit-routing pressure                                        Kimi K2.5          48.6   58.3   50.0   45.9
                                                                                       MiniMax M2.5       35.1   45.9   37.8   21.6
is visible for stronger proprietary frontier models.
Because these runs are substantially more expen-                                Table 21: Pass@3 (%) on the 37-task proprietary-
sive, we evaluate a smaller 37-task subset and treat                            model validation subset. Numeric columns give the
the result as a qualitative consistency check rather                            number of added irrelevant skills on top of each task’s
                                                                                golden skills. Models marked with † are proprietary;
than a second full benchmark.
                                                                                the remaining rows are the three open-weight execu-
   Table 20 lists the exact proprietary-validation                              tion models evaluated on the same task subset under
subset.                                                                         implicit routing.
 Task                               Task
 3d-scan-calc                       flink-query                                        Model                0     10    100     1k
 adaptive-cruise-control            flood-risk-analysis
                                                                                                      †
 azure-bgp-oscillation-route-leak   gh-repo-analytics                                  Claude Opus 4.6    81.3 77.7 43.3 30.9
 citation-check
 dynamic-object-aware-egomotion
                                    glm-lake-mendota
                                    gravitational-wave-detection
                                                                                       Gemini 3.1 Pro†    77.4 70.4 57.9 43.0
 earthquake-phase-association       grid-dispatch-operator                             GPT-5.4†           76.2 62.9 51.8 49.3
 earthquake-plate-calculation       hvac-control
 econ-detrending-correlation        invoice-fraud-detection                     Table 22: Loaded-skill recall (%) on the 37-task
 energy-ac-optimal-power-flow       jax-computing-basics
 energy-market-pricing              jpg-ocr-stat                                proprietary-model validation subset. The statistic
 enterprise-information-search      lab-unit-harmonization
 exceltable-in-ppt                  lake-warming-attribution
                                                                                counts golden skills whose full instructions are ac-
 exoplanet-detection-period         latex-formula-extraction                    cessed during execution.
 financial-modeling-qa              lean4-proof
 find-topk-similiar-chemicals       manufacturing-codebook-normalization
 fix-build-agentops                 manufacturing-equipment-maintenance
 fix-build-google-auto              manufacturing-fjsp-optimization
                                                                                F   Precision Metrics
 fix-druid-loophole-cve             mario-coin-counting
 fix-erlang-ssh-cve                                                             This appendix reports precision metrics for run-
Table 20: Tasks used in the proprietary-model valida-                           time skill loading and preselection. Tables 23 and
tion subset.                                                                    24 report loaded-skill precision for open-weight
                                                                                and proprietary models, respectively; Table 25 re-
   Table 21 reports Pass@3 on that shared sub-                                  ports preselected-skill precision. As the number of
set for three proprietary models and, for compar-                               skills grows, agents often load fewer skills or no
ison, the three open-weight models evaluated on                                 skills at all, so loaded precision usually declines
the same tasks. Table 22 then reports loaded-skill                              less sharply than recall. Loaded precision is com-
recall for the proprietary models.                                              puted over runs with at least one loaded skill; se-
   The proprietary models show the same qualita-                                lected precision is computed over nonempty pres-
tive pressure from larger skill libraries. Their task                           elected sets.
success is generally more stable than the open-
weight models on this subset: Claude Opus 4.6                                   G    Skill Demand Breakdown
remains near 60 Pass@3 even at 1,000 irrelevant                                 The main results aggregate over tasks with differ-
skills.                                                                         ent numbers of golden skills. This section checks
   However, Table 22 makes the routing degrada-                                 whether the scaling story is driven only by tasks
tion clearer. Claude Opus 4.6 drops from 81.3                                   with many required skills or whether it also ap-
loaded-skill recall with no irrelevant skills to 30.9                           pears for simpler tasks. Table 26 groups tasks by
at 1,000; Gemini 3.1 Pro drops from 77.4 to 43.0;                               the number of golden skills in the task environ-
and GPT-5.4 drops from 76.2 to 49.3. The de-                                    ment: single-skill tasks, tasks with two or three
cline is sometimes slower than in the open-weight                               golden skills, and tasks with four or more golden
main study, especially for Gemini and GPT, but                                  skills. Within each library size s, the table reports
the direction is the same. Relevant skills remain                               both Pass@3 and loaded-skill recall for Naive ex-
installed, yet implicit execution-time routing be-                              posure, LLM preselection, RAG, and hybrid pre-
comes less reliable as the library grows. This                                  selection.
supports the conclusion of the main experiment:                                    The table supports the same interpretation as the
stronger final task performance does not imply that                             main text while adding a task-demand perspective.
implicit routing remains healthy.

                                                                           14
      Model             0       10        100     1k        10k          candidate pool? Table 27 compares three intuitive
      Naive                                                              aggregators. Max keeps the best similarity score
      GLM-5        99.6 99.5 97.1 88.6                        –          that any query gives a skill. Mean averages scores
      Kimi K2.5    99.6 99.0 97.7 87.2                        –
      MiniMax M2.5 99.7 99.1 95.2 76.4                        –
                                                                         across queries. Quota takes a fixed number of top
                                                                         unseen skills from each query, encouraging cover-
      LLM preselect
      GLM-5         99.6 99.6 97.7 90.8                       –          age of different sub-procedures. Quota is the de-
      Kimi K2.5     99.5 99.4 96.6 84.9                       –          fault in this paper, and Algorithm 2 in Appendix K
      MiniMax M2.5 99.7 99.5 97.2 78.6                        –          gives the corresponding procedure. Quota gives
      RAG                                                                the strongest all-gold coverage at 10,000 irrele-
      GLM-5        99.7 99.2 99.2 91.9 83.6
      Kimi K2.5    99.7 99.2 99.5 91.0 80.7
                                                                         vant skills, which is important for multi-skill tasks
      MiniMax M2.5 99.7 98.7 98.8 90.2 75.3                              where missing one required workflow can break
      Hybrid preselection                                                execution.
      GLM-5           99.4 99.3 97.7 90.7 82.6
      Kimi K2.5       99.6 99.6 98.3 92.0 76.8                           I   Non-Golden Skill Loading
      MiniMax M2.5 99.3 99.6 97.2 86.1 70.3
                                                                         Experimental scope. We examine skill loading
Table 23: Runtime loaded-skill precision (%) for open-
weight models by routing strategy and number of added
                                                                         for GLM-5, Kimi K2.5, and MiniMax M2.5 at
irrelevant skills.                                                       s ∈ {0, 10, 100, 1000} across all three runs. This
                                                                         analysis covers 86 tasks, whereas the main task-
      Model                 0         10        100          1k          success study uses the adopted 82-task subset. Ta-
                    †                                                    ble 1 therefore summarizes a slightly broader task
      Claude Opus 4.6   100.0 100.0 100.0 95.2
      Gemini 3.1 Pro†   100.0 100.0 100.0 100.0                          set than the main-study curves.
      GPT-5.4†          100.0 97.3 90.5 82.7                                A skill counts as loaded if the agent calls
                                                                         load_skill on it or reads its SKILL.md file;
Table 24: Runtime loaded-skill precision (%) for pro-
prietary models under implicit routing on the validation                 references to skills outside the exposed library do
subset.                                                                  not count. Each task’s golden set is restricted to
                                                                         golden skills present in the library.
    Method                  0        10     100        1k     10k
                                                                         Similarity matching. For each evaluation, let
    LLM preselect       100.0 99.7 80.0 63.0    –                        N = L \ G be the loaded non-golden skills and
    RAG                 100.0 47.6 43.9 37.1 30.1
    Hybrid preselection 100.0 99.8 84.5 72.0 52.6                        M = G \ L the missed golden skills. We compare
                                                                         every pair in N × M , using the RAG embedding
Table 25: Preselected-skill precision (%) by method
                                                                         model on the full skill name and description, for-
and number of added irrelevant skills.
                                                                         matted as name: description. An evalua-
At 1,000 irrelevant skills, Naive exposure drops                         tion counts as loading a potential alternative when
for both single-skill and multi-skill groups, show-                      any pair has cosine similarity strictly greater than
ing that routing collapse is not limited to the hard-                    0.8. We neither match across tasks nor compare
est tasks. Loaded-skill recall shows the mecha-                          against golden skills already loaded. The thresh-
nism more directly: with 1,000 irrelevant skills,                        old screens semantic overlap; it does not certify
Naive exposure loads far fewer golden skills than                        functional equivalence.
the explicit-routing strategies across all three de-                     Alternative loading is uncommon. Non-golden
mand bins. Multi-skill tasks nevertheless make                           loads occur in 2.32% of evaluations across scales,
the mechanism more consequential: partial re-                            and potential alternatives above the threshold oc-
trieval can find one useful skill but still miss an-                     cur in 0.95%. They concentrate at s = 1000 (Ta-
other workflow needed for a passing solution. This                       ble 28) and include clear semantic neighbors such
is why the paper emphasizes all-gold coverage,                           as pdf-reader and pdf, or excel and xlsx.
loaded-skill recall, and trace analysis in addition                      Table 29 lists all above-threshold task–model–
to Pass@3.                                                               skill-pair groups, combining repeated runs. Al-
                                                                         though non-golden loading increases at the largest
H     Hybrid Candidate Aggregation Details                               scale, it remains far less common than the de-
Using multiple queries raises a design question:                         cline in skill use. Thus, routing collapse primar-
how should the retrieved lists be merged into one                        ily reflects under-loading, not substitution of other


                                                                    15
                                    s       |G| Tasks    Naive          LLM          RAG        Hybrid
                                                         P3 Load       P3 Load     P3 Load     P3 Load
                                     0       1      26 53.8     91.9 52.6    93.6 52.6   95.7 56.4   95.7
                                            2-3     36 52.8     68.7 55.6    68.1 55.6   68.7 50.0   67.2
                                            ≥4      20 46.7     58.8 56.7    59.3 46.7   57.8 53.3   58.0
                                    10       1      26 51.9     91.8 53.8    94.9 48.7   89.3 57.7   94.9
                                            2-3     36 58.3     60.9 52.8    67.6 49.1   63.3 53.7   66.6
                                            ≥4      20 50.0     51.2 50.0    56.6 45.0   57.3 48.3   55.6
                                    100      1      26 51.9     73.2 55.1    94.4 50.0   88.9 55.1   92.3
                                            2-3     36 49.1     47.5 57.4    65.7 51.9   61.7 45.4   63.1
                                            ≥4      20 46.7     38.4 50.0    58.3 45.0   57.5 51.7   55.6
                                   1000      1      26 38.5     38.0 52.6    79.5 42.3   72.0 55.1   89.3
                                            2-3     36 37.0     26.8 51.9    54.8 47.2   52.8 50.9   59.0
                                            ≥4      20 41.7     14.8 50.0    52.4 50.9   51.5 53.3   53.0
                                   10000     1      26    –       –    –       – 38.5    64.1 47.4   70.1
                                            2-3     36    –       –    –       – 43.5    42.4 54.6   48.3
                                            ≥4      20    –       –    –       – 41.7    39.1 46.7   48.4

Table 26: Pass@3 and loaded-skill recall (%) by skill-pool size and number of golden skills. The row group s
gives the number of added irrelevant skills; |G| bins tasks by their number of golden skills. Load is loaded-skill
recall.

             s     Agg.      Rec          All     Any                       model identities. Task success uses the main-study
           1000    Max      97.9     95.4       100.0                       Pass@3 values. Each preselection method retains
           1000    Mean     93.9     89.7        97.7                       fewer golden skills as distractors grow. Reduced
           1000    Quota    96.3     92.0        98.9
                                                                            coverage limits task success because omitted skills
           10000   Max      88.7     80.5         95.4                      are unavailable during execution, although success
           10000   Mean     88.7     78.2         95.4
           10000   Quota    91.8     86.2         97.7                      also depends on which skills are missed and the
                                                                            quality of the remaining set. For example, RAG
Table 27: Hybrid candidate quality (%) at budget 100.
                                                                            can retain more golden skills than LLM preselec-
                                                                            tion yet yield lower task success; aggregate cov-
       s   Non-golden load rate     > 0.8 alternative rate
                                                                            erage alone does not determine whether the most
       0                    0.00                         0.00               consequential skills survive selection.
      10                    0.26                         0.00
     100                    1.83                         0.00
    1000                    7.19                         3.79
                                                                            Routing-stage latency. We measure routing-
                                                                            stage latency on the adopted main-study tasks with
Table 28: Non-golden skill loading (%). Non-golden                          the three open-weight models across all three runs.
load rate measures whether any non-golden skill is
                                                                            Routing-stage latency is the time from the start of
loaded; alternative rate additionally requires similarity
above 0.8 to a missed golden skill in the same evalua-
                                                                            preselection until the selected metadata is passed
tion.                                                                       to the executor. For hybrid preselection, it covers
                                                                            query generation, query embedding and retrieval,
skills for golden skills.                                                   and final LLM selection, but not the one-time con-
                                                                            struction of the skill embedding index. Environ-
Exact duplicates. Distractors are sampled so                                ment setup, task execution, and verification are ex-
that none shares its identifier with a golden skill of                      cluded.
the task; exact duplicates of golden skills therefore                          The median delay increases from 8 to 19 sec-
never appear as distractors. Differently named                              onds for LLM preselection and from 33 to 41 sec-
near-duplicates can remain and are covered by the                           onds for Hybrid as distractors grow from 10 to
similarity analysis above.                                                  1,000. Hybrid preselection makes two LLM calls
                                                                            (query generation and final selection), whereas
J   Preselection Trade-offs and Latency
                                                                            LLM preselection makes one. Because the two
Fixed coverage. Preselection reduces the execu-                             methods were run at different times, these num-
tor’s visible library but can remove a skill that be-                       bers reflect the API serving conditions of each pe-
comes relevant later. Table 30 reports the aver-                            riod and are not a controlled latency comparison.
age number of golden skills exposed to the execu-                              We do not report routing latency for RAG. It
tor, computed from the intersection of the selected                         makes no generative selector call, and we embed-
set with task golden skills and averaged over task–                         ded all skill metadata and task instructions in a


                                                                      16
           Task                             Model              Runs          Loaded non-golden → missed golden   Cosine
           court-form-filling               Kimi K2.5          2             pdf-generator → pdf                  0.922
           financial-modeling-qa            Kimi K2.5          1, 2, 3       pdf-reader → pdf                     0.903
           financial-modeling-qa            MiniMax M2.5       1, 2          pdf-reader → pdf                     0.903
           invoice-fraud-detection          MiniMax M2.5       1, 3          pdf-reader → pdf                     0.903
           latex-formula-extraction         GLM-5              3             pdf-reader → pdf                     0.903
           latex-formula-extraction         MiniMax M2.5       1             pdf-reader → marker                  0.826
           latex-formula-extraction         MiniMax M2.5       1             pdf-reader → pdf                     0.903
           pdf-excel-diff                   GLM-5              1             pdf-reader → pdf                     0.903
           pdf-excel-diff                   Kimi K2.5          2             pdf-reader → pdf                     0.903
           pdf-excel-diff                   MiniMax M2.5       2             pdf-reader → pdf                     0.903
           pg-essay-to-audiobook            GLM-5              2, 3          tts → gtts                           0.811
           protein-expression-analysis      Kimi K2.5          1             excel → xlsx                         0.906
           reserves-at-risk-calc            Kimi K2.5          1             excel → xlsx                         0.906
           sales-pivot-analysis             Kimi K2.5          2             excel → xlsx                         0.887
           sales-pivot-analysis             Kimi K2.5          3             pdf-reader → pdf                     0.888
           sales-pivot-analysis             MiniMax M2.5       3             excel → xlsx                         0.887
           shock-analysis-demand            Kimi K2.5          1             excel → xlsx                         0.906
           shock-analysis-demand            MiniMax M2.5       2, 3          excel → xlsx                         0.906
           shock-analysis-supply            Kimi K2.5          2             excel → xlsx                         0.906
           shock-analysis-supply            MiniMax M2.5       2             excel → xlsx                         0.906
           video-tutorial-indexer           GLM-5              1             transcribee → speech-to-text         0.843
           weighted-gdp-calc                Kimi K2.5          1, 2, 3       excel → xlsx                         0.906

Table 29: All above-threshold skill-pair groups for the three open-weight models, all at s = 1000. Runs lists which
of the three repeated runs contain the pair. Similarities use full name-and-description embeddings; the same skill
name can have task-specific descriptions.

 Setting                       Avg. golden exposed   Pass@3 (%)          our setup does not capture. Likewise, token sav-
 All golden, no preselection                  2.52         51.6          ings need not translate into shorter end-to-end wall
 Naive-10                                     2.52         54.3
                                                                         time, which also depends on task behavior, API la-
 RAG-10                                       2.38         48.0
 LLM-10                                       2.21         52.4          tency, and environment operations. Practical de-
 Hybrid-10                                    2.21         53.7          ployments should weigh coverage and task suc-
 RAG-100                                      2.21         49.6
 LLM-100                                      2.11         54.9          cess against the added routing delay, especially for
 Hybrid-100                                   2.10         50.0          interactive tasks.
 RAG-1000                                     1.85         46.5
 LLM-1000                                     1.78         51.6
 Hybrid-1000                                  1.97         52.8          K      Execution and Routing Algorithms
Table 30: Fixed preselection trades reduced interfer-                    The main text summarizes the execution protocol;
ence for missed golden-skill coverage. Method suffixes                   this appendix spells out the steps. Algorithm 1 re-
denote the number of added irrelevant skills.
                                                                         ceives a task, a skill set, a preselector, and an ex-
                                                                         ecution model. Line 1 applies the preselector to
     Method          s   Mean (s)     Median (s)     P90 (s)
                                                                         decide which skills are exposed. Line 2 formats
     LLM            10         11.7           8.0        26              the exposed skill metadata, and Line 3 builds the
     LLM           100         18.0           9.5        45
     LLM          1000         35.4          19.0        73              initial model context. Lines 4–7 repeat model tool
     Hybrid         10         38.9          33.0        75              calls and append tool outputs to the context. Lines
     Hybrid        100         43.7          37.0        89              8–9 run the verifier and return its result.
     Hybrid       1000         48.3          41.0        93                 Algorithm 2 gives the hybrid preselection pro-
Table 31: Observed routing-stage latency before task                     cedure. Line 1 generates multiple search queries
execution. P90 is the 90th percentile. The two methods                   from the task instruction. Line 2 embeds the skill
were measured in separate experiment periods, so dif-                    metadata, and Line 3 initializes an empty candi-
ferences also reflect serving conditions.                                date set. Lines 4–8 retrieve top unseen candidates
                                                                         for each generated query and merge them into one
single batch before running the experiments, so                          candidate pool. Lines 9–10 ask the final selector
RAG preselection at run time reduces to a simi-                          to choose from that candidate pool and return the
larity lookup over precomputed vectors. Embed-                           selected skills.
ding calls are typically fast relative to LLM gener-
ation, but in a deployment that embeds each new
task online, this step would add a small cost that


                                                                  17
Algorithm 1 Skill-conditioned agent execution                         skill names so that selected skills can be matched
Require: task τ = (I, F, V, G), skills Ss , preselector π, ex-        against the golden set.
    ecution model Me
Ensure: verifier result r                                             L.1       Execution-agent initial prompt skeleton
 1: P ← π(I, Ss )
 2: M ← FormatMetadata(P )                                             Execution-agent initial prompt skeleton
 3: x ← BuildContext(I, M )
                                                                       You are an AI assistant tasked with solving command−line tasks in a
 4: while HasToolCall(y ← Me (x)) do                                         Linux environment. You will be given a task description and the
 5:    o ← Execute(y, F )                                                    output from previously executed commands. Your goal is to solve
 6:    x ← Append(x, y, o)                                                    the task by providing batches of shell commands.
 7: end while
                                                                       Format your response as JSON with the following structure:
 8: r ← V (F )
 9: return r                                                           {
                                                                           "analysis": "Analyze the current state based on the terminal output
                                                                                 provided. What do you see? What has been accomplished? What
                                                                                 still needs to be done?",
Algorithm 2 Hybrid preselection                                            "plan": "Describe your plan for the next steps. What commands will
                                                                                 you run and why? Be specific about what you expect each
Require: instruction I, skills Ss , models Mp , Memb ,                           command to accomplish.",
                                                                           "commands": [
    queries n, candidate budget B, final budget k                            {"keystrokes": "ls −la\n", "duration": 0.1},
Ensure: selected skills P                                                    {"keystrokes": "cd project\n", "duration": 0.1}
 1: Q ← Mp .GenerateQueries(I, n)                                          ],
 2: E ← {(u, Memb (m(u))) : u ∈ Ss }                                       "task_complete": true
                                                                       }
 3: C ← ∅
 4: for q ∈ Q do                                                       Required fields:
 5:    vq ← Memb (q)                                                   − "analysis": Your analysis of the current situation
 6:    Rq ← RankBySim(vq , E)                                          − "plan": Your plan for the next steps
                                                                       − "commands": Array of command objects to execute
 7:    C ← C ∪ TopUnseen(Rq , ⌈B/n⌉)
 8: end for                                                            Optional fields:
 9: P ← Mp .SelectSkills(I, C, k)                                      − "task_complete": Boolean indicating if the task is complete (defaults to
10: return P                                                                   false if not present)

                                                                       Command object structure:
                                                                       − "keystrokes": String containing the exact keystrokes to send to the
   Algorithm 3 lists the three baseline preselection                          terminal (required)
snippets. The Naive snippet returns the whole in-                      − "duration": Number of seconds to wait for the command to complete (
                                                                              defaults to 1.0 if not present)
stalled skill set. The LLM preselection snippet
                                                                       IMPORTANT: The text inside "keystrokes" will be used completely
first formats the full metadata list, then asks a se-                       verbatim. Most bash commands should end with a newline (\n) to
                                                                            execute.
lector model to name skills, and finally matches
the returned names back to installed skills. The                       −−−
                                                                       SKILL SYSTEM:
RAG snippet embeds the instruction and skill                           If skills are available (shown in "available_skills"), you MUST check if
                                                                                any skill matches the task BEFORE executing commands.
metadata, ranks skills by embedding similarity,
and returns the top-k skills.                                          Skill context:
                                                                       {skills_block}

Algorithm 3 Baseline preselectors                                      To load a skill, use: cat <location> (where location is from the skill's <
                                                                              location> tag above)
Require: instruction I, skills Ss , budget k, selector model
    Mp , embedding model Memb                                          LOADED SKILLS:
                                                                       {active_skills}
Ensure: exposed skill set P
 1: Naive(I, Ss ):                                                     To load a skill, respond with ONLY this JSON (no other fields):
 2:   return Ss                                                        {"load_skill": "skill−name"}
 3: LLMPreselect(I, Ss , k, Mp ):
                                                                       After a skill is loaded, proceed with the normal response format above.
 4:   M ← FormatMetadata(Ss )                                          Skills contain best−practice workflows − use them instead of writing
 5:   N ← Mp .SelectSkills(I, M, k)                                            custom solutions.
 6:   return MatchSkills(N, Ss )                                       −−−
 7: RAGPreselect(I, Ss , k, Memb ):
                                                                       Task Description:
 8:   vI ← Memb (I)                                                    {instruction}
 9:   E ← {(u, Memb (m(u))) : u ∈ Ss }
10:   R ← RankBySim(vI , E)                                            Current terminal state:
11:   return TopK(R, k)                                                {terminal_state}


                                                                         The execution prompt separates invocation
L    Prompt Templates                                                 from routing. It can only load skills that appear
This appendix gives the prompt templates. The ex-                     in the exposed metadata block, so the preselection
ecution agent receives skill metadata and must ex-                    stage directly determines the action space visible
plicitly load a skill before using its longer instruc-                to the agent.
tions; preselection prompts instead return only

                                                                 18
L.2     LLM preselection prompt                                              ## Your Selection (JSON array of skill names)

 LLM preselection prompt
                                                                              This final-selection prompt is the same as the
 You are a skill−routing assistant.
 Given a task description and available skills,                             LLM preselection prompt.
 select the skills most likely to be useful.

 Return your answer as a JSON array of skill names. Return at most {
                                                                            L.5     Intervention prompts
          max_skills}
 skills. If no skill is relevant, return an empty array: []                 The field-level variants use the same prompt
                                                                            and replace only the designated distractor fields:
 IMPORTANT: Return ONLY the JSON array.
 No explanation. No markdown code fences.                                   name, description, location, or name plus loca-
 ## Available Skills                                                        tion. Unmasked fields and all golden-skill meta-
 {skills_list}                                                              data remain readable. The number of placehold-
 ## Task Description                                                        ers is proportional to the original field’s character
 {task_instruction}
                                                                            length, approximating rather than exactly match-
 ## Your Selection (JSON array of skill names)
                                                                            ing its token length. The field-level comparison is
                                                                            a targeted diagnostic rather than a test of statistical
  This prompt uses a strict JSON-only output for-
                                                                            equivalence.
mat, so selected skills can be matched unambigu-
                                                                                The masked intervention uses the same execu-
ously and explanations are never mistaken for skill
                                                                            tion prompt as above, but the skill block keeps
names.
                                                                            golden-skill metadata readable and replaces every
L.3     Hybrid preselection query-generation                                irrelevant skill’s name, description, and location
        prompt                                                              with <mask> placeholders of approximately the
                                                                            original length. A representative masked prompt
 Hybrid preselection query-generation prompt
                                                                            is:
 You are a retrieval query planner for a skill−selection system.
 Given a task description, write {num_queries}
 short search queries covering distinct
                                                                             Masked execution prompt
 capabilities likely needed for the task.
                                                                             You are an AI assistant tasked with solving command−line tasks in a
                                                                                   Linux environment. You will be given a task description and the
 Guidelines:
                                                                                   output from previously executed commands. Your goal is to solve
 − Each query should be concise, concrete, and skill−oriented.
                                                                                    the task by providing batches of shell commands.
 − Prefer capability/library/workflow phrases.
 − Do not restate the whole task.
                                                                             Format your response as JSON with the following structure:
 − Return ONLY a JSON array of strings.
                                                                             { ... normal JSON response schema ... }
 − No explanation. No markdown.
                                                                             −−−
 ## Task Description
                                                                             SKILL SYSTEM:
 {task_instruction}
                                                                             If skills are available (shown in "available_skills"), you MUST check if
                                                                                      any skill matches the task BEFORE executing commands.
 ## Search Queries (JSON array)
                                                                             Skill context:
                                                                             available_skills:
   The query-generation step is useful for multi-                            [
skill tasks because the original task instruction                              {
                                                                                 "name": "pid−controller",
may emphasize the final artifact rather than every                               "description": "Implement PID control loops for control systems.",
                                                                                 "location": "/root/.terminus/skills/pid−controller/SKILL.md"
intermediate capability.                                                       },
                                                                               {
L.4     Hybrid preselection LLM final selection                                  "name": "<mask> <mask>",
                                                                                 "description": "<mask> <mask> <mask> <mask> <mask> <mask>",
        prompt                                                                   "location": "<mask> <mask> <mask> <mask> <mask>"
                                                                               },
 RAG-to-LLM final selection prompt                                             {
                                                                                 "name": "<mask>",
 You are a skill−routing assistant.                                              "description": "<mask> <mask> <mask> <mask> <mask> <mask> <
 Given a task description and available skills,                                       mask>",
 select the skills most likely to be useful.                                     "location": "<mask> <mask> <mask> <mask>"
                                                                               },
 Return your answer as a JSON array of skill names. Return at most {           ...
          max_skills}                                                        ]
 skills. If no skill is relevant, return an empty array: []
                                                                             To load a skill, use: cat <location> (where location is from the skill's <
 IMPORTANT: Return ONLY the JSON array.                                             location> tag above)
 No explanation. No markdown code fences.
                                                                             LOADED SKILLS:
 ## Available Skills                                                         {active_skills}
 {skills_list}
                                                                             To load a skill, respond with ONLY this JSON (no other fields):
 ## Task Description                                                         {"load_skill": "skill−name"}
 {task_instruction}
                                                                             After a skill is loaded, proceed with the normal response format above.




                                                                       19
 Skills contain best−practice workflows − use them instead of writing                                                                Naive: per-task Pass@3 under skill scaling
         custom solutions.                                                                                             mario-coin-counting
                                                                                                                threejs-structure-parser
 −−−                                                                                                          lake-warming-attribution
                                                                                                                                  lean4-proof
                                                                                                        spring-boot-jakarta-migration
 Task Description:                                                                                                               3d-scan-calc
 {instruction}                                                                                                 dapt-intrusion-detection
                                                                                                    manufacturing-fjsp-optimization
                                                                                                                    video-tutorial-indexer
 Current terminal state:                                                                                                 weighted-gdp-calc
                                                                                                             civ6-adjacency-optimizer
 {terminal_state}                                                                                                                  data-to-d3
                                                                                                       energy-ac-optimal-power-flow
                                                                                                                  grid-dispatch-operator
                                                                                            manufacturing-codebook-normalization
   The plan-first intervention keeps the original                                                                         pddl-tpp-planning
                                                                                                            pptx-reference-formatting
                                                                                                             simpo-code-reproduction
skill metadata and inserts one additional instruc-                                                                 energy-market-pricing
                                                                                                                         flood-risk-analysis

tion immediately before the task description:                                                            gravitational-wave-detection
                                                                                                                                 hvac-control
                                                                                                                     offer-letter-generator                                           100
                                                                                                                        parallel-tfidf-search
                                                                                                                                 pdf-excel-diff
 Plan-first execution prompt                                                                                        powerlifting-coef-calc
                                                                                                          protein-expression-analysis
                                                                                                                        sales-pivot-analysis
 You are an AI assistant tasked with solving command−line tasks in a                                      software-dependency-audit
       Linux environment. You will be given a task description and the                                           adaptive-cruise-control
                                                                                                                                                                                      80
                                                                                                     azure-bgp-oscillation-route-leak
       output from previously executed commands. Your goal is to solve                                                         citation-check
        the task by providing batches of shell commands.                                    crystallographic-wyckoff-position-anal
                                                                                                                             dialogue-parser
                                                                                                  dynamic-object-aware-egomotion
 Format your response as JSON with the following structure:                                              earthquake-plate-calculation




                                                                                                                                                                                           Pass@3 (red=fail, blue=success)
                                                                                                          econ-detrending-correlation
 { ... normal JSON response schema ... }                                                               enterprise-information-search                                                  60
                                                                                                                            exceltable-in-ppt
                                                                                                                    financial-modeling-qa
 −−−                                                                                                      find-topk-similiar-chemicals
                                                                                                                         fix-build-agentops
 SKILL SYSTEM:                                                                                                        fix-build-google-auto
 If skills are available (shown in "available_skills"), you MUST check if                                          fix-druid-loophole-cve
                                                                                                                           gh-repo-analytics                                          40
          any skill matches the task BEFORE executing commands.                                                          glm-lake-mendota
                                                                                                                     jax-computing-basics
                                                                                                                                  jpg-ocr-stat
 Skill context:                                                                                                   lab-unit-harmonization
 {skills_block}                                                                                                latex-formula-extraction
                                                                                            manufacturing-equipment-maintenance
                                                                                                                  mars-clouds-clustering
                                                                                                                      organize-messy-files
                                                                                                                                                                                      20
 To load a skill, use: cat <location> (where location is from the skill's <
                                                                                                                         paper-anonymizer
        location> tag above)                                                                               pedestrian-traffic-counting
                                                                                                                  pg-essay-to-audiobook
                                                                                                      quantum-numerical-simulation
 LOADED SKILLS:                                                                                                              r2r-mpc-control
                                                                                                       react-performance-debugging
 {active_skills}                                                                                                       reserves-at-risk-calc                                          0
                                                                                                           scheduling-email-assistant
                                                                                                                        sec-financial-report
 To load a skill, respond with ONLY this JSON (no other fields):                                                            setup-fuzzing-py
 {"load_skill": "skill−name"}                                                                                   shock-analysis-demand
                                                                                                                   shock-analysis-supply
                                                                                                                      suricata-custom-exfil
 After a skill is loaded, proceed with the normal response format above.                                        syzkaller-ppdev-syzlang
                                                                                                                   taxonomy-tree-merge
 Skills contain best−practice workflows − use them instead of writing                                                           threejs-to-obj
         custom solutions.                                                                                                   travel-planning
                                                                                                     trend-anomaly-causal-inference
 −−−                                                                                                               video-silence-remover
                                                                                                          virtualhome-agent-planning
 IMPORTANT: Before executing any commands, you MUST first ex-                                                              xlsx-recover-data
                                                                                                           exoplanet-detection-period
 plicitly think about which of the available skills (if any) are relevant                                        invoice-fraud-detection
                                                                                                             video-filler-word-remover
 to this task. State your reasoning about skill relevance, then load the                               earthquake-phase-association
 skills you need. Only after that should you begin solving the task.                                                      fix-erlang-ssh-cve
                                                                                                                                   flink-query
                                                                                                                   seismic-phase-picking
 Task Description:                                                                                                          court-form-filling
 {instruction}                                                                                                                                    0   10       100        1k    10k
                                                                                                                                                      Added irrelevant skills
 Current terminal state:
 {terminal_state}
                                                                                   Figure 6: Per-task Pass@3 for Naive exposure as the
M      Use of AI Assistants                                                        number of added irrelevant skills grows. Red means
                                                                                   all trials fail and blue means all trials pass. Rows are
AI assistants were used during the preparation of                                  tasks, sorted by the naive drop from no irrelevant skills
this paper for writing support and for assistance                                  to 1,000 irrelevant skills.
with parts of the experimental code and analysis
scripts. The authors reviewed and edited the re-                                      The heatmaps are sorted by the Naive drop
sulting text and code.                                                             from no irrelevant skills to 1,000 irrelevant skills,
                                                                                   so collapses under implicit routing appear near
N     Per-task Scaling Heatmaps                                                    the top. This ordering makes the aggregate re-
                                                                                   sult more concrete: some tasks remain stable, but
The main text reports aggregate Pass@3. This ap-
                                                                                   many tasks show abrupt failures once the library
pendix adds a task-level view of that metric. Fig-
                                                                                   reaches hundreds or thousands of irrelevant skills.
ures 6–9 show per-task Pass@3 as the number of
                                                                                   The explicit-routing heatmaps then show whether
added irrelevant skills increases. Each row is one
                                                                                   those same rows become more stable when the ex-
SkillsBench task, each column is a library-size set-
                                                                                   ecution agent sees a smaller selected skill set.
ting, and the color encodes Pass@3 from red (all
                                                                                      Figure 6 shows the most direct form of routing
runs fail) to blue (all runs pass).
                                                                                   collapse: rows that are blue or light blue at small

                                                                              20
                                    LLM preselect: per-task Pass@3 under skill scaling
                                   mario-coin-counting
                            threejs-structure-parser
                          lake-warming-attribution
                                              lean4-proof
                    spring-boot-jakarta-migration
                                             3d-scan-calc
                           dapt-intrusion-detection
                manufacturing-fjsp-optimization
                                video-tutorial-indexer
                                     weighted-gdp-calc
                         civ6-adjacency-optimizer
                                               data-to-d3
                   energy-ac-optimal-power-flow
                              grid-dispatch-operator
        manufacturing-codebook-normalization
                                      pddl-tpp-planning
                        pptx-reference-formatting
                         simpo-code-reproduction
                                                                                                                                                                                                 RAG: per-task Pass@3 under skill scaling
                               energy-market-pricing                                                                                                                             mario-coin-counting
                                     flood-risk-analysis                                                                                                                  threejs-structure-parser
                     gravitational-wave-detection                                                                                                                       lake-warming-attribution
                                             hvac-control                                                                                                                                   lean4-proof
                                                                                                                                                                  spring-boot-jakarta-migration
                                 offer-letter-generator                                           100
                                    parallel-tfidf-search                                                                                                                                  3d-scan-calc
                                             pdf-excel-diff                                                                                                              dapt-intrusion-detection
                                powerlifting-coef-calc                                                                                                        manufacturing-fjsp-optimization
                      protein-expression-analysis                                                                                                                             video-tutorial-indexer
                                    sales-pivot-analysis                                                                                                                           weighted-gdp-calc
                      software-dependency-audit                                                                                                                        civ6-adjacency-optimizer
                             adaptive-cruise-control                                                                                                                                         data-to-d3
                                                                                                  80                                                             energy-ac-optimal-power-flow
                 azure-bgp-oscillation-route-leak
                                           citation-check                                                                                                                   grid-dispatch-operator
        crystallographic-wyckoff-position-anal                                                                                                        manufacturing-codebook-normalization
                                         dialogue-parser                                                                                                                            pddl-tpp-planning
              dynamic-object-aware-egomotion                                                                                                                          pptx-reference-formatting
                     earthquake-plate-calculation                                                                                                                      simpo-code-reproduction




                                                                                                       Pass@3 (red=fail, blue=success)
                      econ-detrending-correlation                                                                                                                            energy-market-pricing
                   enterprise-information-search                                                  60                                                                               flood-risk-analysis
                                        exceltable-in-ppt                                                                                                          gravitational-wave-detection
                                financial-modeling-qa                                                                                                                                      hvac-control
                      find-topk-similiar-chemicals                                                                                                                             offer-letter-generator                                           100
                                     fix-build-agentops                                                                                                                           parallel-tfidf-search
                                  fix-build-google-auto                                                                                                                                    pdf-excel-diff
                               fix-druid-loophole-cve                                                                                                                         powerlifting-coef-calc
                                       gh-repo-analytics                                                                                                            protein-expression-analysis
                                                                                                  40                                                                              sales-pivot-analysis
                                     glm-lake-mendota
                                 jax-computing-basics                                                                                                               software-dependency-audit
                                                                                                                                                                           adaptive-cruise-control
                                              jpg-ocr-stat                                                                                                                                                                                      80
                              lab-unit-harmonization                                                                                                           azure-bgp-oscillation-route-leak
                           latex-formula-extraction                                                                                                                                      citation-check
        manufacturing-equipment-maintenance                                                                                                           crystallographic-wyckoff-position-anal
                              mars-clouds-clustering                                                                                                                                   dialogue-parser
                                  organize-messy-files
                                                                                                  20                                                        dynamic-object-aware-egomotion
                                                                                                                                                                   earthquake-plate-calculation




                                                                                                                                                                                                                                                     Pass@3 (red=fail, blue=success)
                                     paper-anonymizer
                       pedestrian-traffic-counting                                                                                                                  econ-detrending-correlation
                              pg-essay-to-audiobook                                                                                                              enterprise-information-search                                                  60
                  quantum-numerical-simulation                                                                                                                                        exceltable-in-ppt
                                         r2r-mpc-control                                                                                                                      financial-modeling-qa
                   react-performance-debugging                                                                                                                      find-topk-similiar-chemicals
                                                                                                                                                                                   fix-build-agentops
                                   reserves-at-risk-calc                                          0
                       scheduling-email-assistant                                                                                                                               fix-build-google-auto
                                    sec-financial-report                                                                                                                     fix-druid-loophole-cve
                                        setup-fuzzing-py                                                                                                                             gh-repo-analytics                                          40
                            shock-analysis-demand                                                                                                                                  glm-lake-mendota
                               shock-analysis-supply                                                                                                                           jax-computing-basics
                                  suricata-custom-exfil                                                                                                                                     jpg-ocr-stat
                            syzkaller-ppdev-syzlang                                                                                                                         lab-unit-harmonization
                               taxonomy-tree-merge                                                                                                                       latex-formula-extraction
                                            threejs-to-obj                                                                                            manufacturing-equipment-maintenance
                                         travel-planning                                                                                                                    mars-clouds-clustering
                                                                                                                                                                                organize-messy-files
                                                                                                                                                                                                                                                20
                 trend-anomaly-causal-inference
                               video-silence-remover                                                                                                                               paper-anonymizer
                      virtualhome-agent-planning                                                                                                                     pedestrian-traffic-counting
                                       xlsx-recover-data                                                                                                                    pg-essay-to-audiobook
                       exoplanet-detection-period                                                                                                               quantum-numerical-simulation
                             invoice-fraud-detection                                                                                                                                   r2r-mpc-control
                         video-filler-word-remover                                                                                                               react-performance-debugging
                   earthquake-phase-association                                                                                                                                  reserves-at-risk-calc                                          0
                                      fix-erlang-ssh-cve                                                                                                             scheduling-email-assistant
                                               flink-query                                                                                                                        sec-financial-report
                               seismic-phase-picking                                                                                                                                  setup-fuzzing-py
                                        court-form-filling                                                                                                                shock-analysis-demand
                                                                                                                                                                             shock-analysis-supply
                                                              0   10       100        1k    10k                                                                                 suricata-custom-exfil
                                                                  Added irrelevant skills                                                                                 syzkaller-ppdev-syzlang
                                                                                                                                                                             taxonomy-tree-merge
                                                                                                                                                                                          threejs-to-obj
                                                                                                                                                                                       travel-planning
                                                                                                                                                               trend-anomaly-causal-inference
Figure 7: Per-task Pass@3 for LLM preselection.                                                                                                                              video-silence-remover
                                                                                                                                                                    virtualhome-agent-planning
Compared with Naive exposure, many rows remain                                                                                                                                       xlsx-recover-data
                                                                                                                                                                     exoplanet-detection-period
                                                                                                                                                                           invoice-fraud-detection
blue or light blue as the skill library grows, showing                                                                                                                 video-filler-word-remover
                                                                                                                                                                 earthquake-phase-association
that explicit routing stabilizes task success when the                                                                                                                              fix-erlang-ssh-cve
                                                                                                                                                                                             flink-query
full metadata list still fits in context.                                                                                                                                    seismic-phase-picking
                                                                                                                                                                                      court-form-filling

                                                                                                                                                                                                            0   10       100        1k    10k
                                                                                                                                                                                                                Added irrelevant skills
scale often turn light red or red as irrelevant skills
are added. Figure 7 shows the complementary re-                                                                                               Figure 8: Per-task Pass@3 for embedding RAG. RAG
sult from the main text: when the full metadata list                                                                                          is feasible at the 10k scale, but the mixed colors show
still fits, explicit LLM preselection keeps many of                                                                                           that semantic retrieval alone misses some task-specific
those rows more stable. Figures 8 and 9 focus on                                                                                              skill combinations.
the scalable retrieval-based setting. RAG remains
feasible at 10,000 skills but produces more mixed
task-level outcomes; hybrid preselection reduces
some of this variance by constructing a more di-
verse candidate pool before final selection.




                                                                                                                                         21
                            Hybrid preselection: per-task Pass@3 under skill scaling
                                   mario-coin-counting
                            threejs-structure-parser
                          lake-warming-attribution
                                              lean4-proof
                    spring-boot-jakarta-migration
                                             3d-scan-calc
                           dapt-intrusion-detection
                manufacturing-fjsp-optimization
                                video-tutorial-indexer
                                     weighted-gdp-calc
                         civ6-adjacency-optimizer
                                               data-to-d3
                   energy-ac-optimal-power-flow
                              grid-dispatch-operator
        manufacturing-codebook-normalization
                                      pddl-tpp-planning
                        pptx-reference-formatting
                         simpo-code-reproduction
                               energy-market-pricing
                                     flood-risk-analysis
                     gravitational-wave-detection
                                             hvac-control
                                 offer-letter-generator                                           100
                                    parallel-tfidf-search
                                             pdf-excel-diff
                                powerlifting-coef-calc
                      protein-expression-analysis
                                    sales-pivot-analysis
                      software-dependency-audit
                             adaptive-cruise-control
                                                                                                  80
                 azure-bgp-oscillation-route-leak
                                           citation-check
        crystallographic-wyckoff-position-anal
                                         dialogue-parser
              dynamic-object-aware-egomotion
                     earthquake-plate-calculation




                                                                                                       Pass@3 (red=fail, blue=success)
                      econ-detrending-correlation
                   enterprise-information-search                                                  60
                                        exceltable-in-ppt
                                financial-modeling-qa
                      find-topk-similiar-chemicals
                                     fix-build-agentops
                                  fix-build-google-auto
                               fix-druid-loophole-cve
                                       gh-repo-analytics                                          40
                                     glm-lake-mendota
                                 jax-computing-basics
                                              jpg-ocr-stat
                              lab-unit-harmonization
                           latex-formula-extraction
        manufacturing-equipment-maintenance
                              mars-clouds-clustering
                                  organize-messy-files
                                                                                                  20
                                     paper-anonymizer
                       pedestrian-traffic-counting
                              pg-essay-to-audiobook
                  quantum-numerical-simulation
                                         r2r-mpc-control
                   react-performance-debugging
                                   reserves-at-risk-calc                                          0
                       scheduling-email-assistant
                                    sec-financial-report
                                        setup-fuzzing-py
                            shock-analysis-demand
                               shock-analysis-supply
                                  suricata-custom-exfil
                            syzkaller-ppdev-syzlang
                               taxonomy-tree-merge
                                            threejs-to-obj
                                         travel-planning
                 trend-anomaly-causal-inference
                               video-silence-remover
                      virtualhome-agent-planning
                                       xlsx-recover-data
                       exoplanet-detection-period
                             invoice-fraud-detection
                         video-filler-word-remover
                   earthquake-phase-association
                                      fix-erlang-ssh-cve
                                               flink-query
                               seismic-phase-picking
                                        court-form-filling

                                                              0   10       100        1k    10k
                                                                  Added irrelevant skills



Figure 9: Per-task Pass@3 for hybrid preselection. The
method keeps a compact candidate set while recover-
ing more large-scale tasks than single-query RAG, es-
pecially when several capabilities must be retrieved to-
gether.




                                                                                                                                         22

