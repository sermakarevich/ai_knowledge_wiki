# Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness
Source: https://arxiv.org/abs/2608.20389v1
Kind: pdf
Fetched: 2026-10-19T08:32:13.460325+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                                          Representation Affects Retrieval:
                                             A Case Study of Skill Discovery and Routing in a Multimodal
                                                                    Agent Harness
                                                                                                        Kevin Dela Rosa
                                                                                                            Cloudglue
                                                                                                               USA
                                                                                                        kdr@cloudglue.dev

                                         Abstract                                                                       design choice is not which retriever to train but which surface to
                                         A production agent harness must discover and rank, from a grow-                expose each skill on?




arXiv:2608.20389v1 [cs.AI] 30 Jun 2026
                                         ing library of skills, the one most appropriate for a user’s task.                We use retrieval in the broad sense of selection among candidates.
                                         At small scale this selection happens in context: the LLM planner              At our scale (13 skills exposed in the system prompt) there is no
                                         chooses among skill representations exposed in its system prompt,              explicit embedding-based retrieval step; the LLM planner performs
                                         without an explicit embedding-based retrieval step. We treat this              in-context selection, attending to skill representations already in
                                         in-context selection as the small-N counterpart to embedding-based             the prompt. We treat this as the small-N counterpart to embedding-
                                         skill retrieval at scale, and present a case study of how Tinycloud,           based skill retrieval: same problem (pick the right capability for
                                         a production multimodal video agent harness, represents its skills             the task), different mechanism (in-context attention vs. learned
                                         for the planner. The harness ships skills under two recurring rep-             ranking), with implications that flow in both directions.
                                         resentations: tool-skills that wrap a single external API or system               We study Tinycloud,1 a freely-available multimodal video agent
                                         tool and serve as primitive vocabulary, and workflow-skills that               harness [3, 5], which exposes its skills to the planner via two sur-
                                         orchestrate tool-skill calls plus a template render to produce one             faces in the system prompt: an inlined-body surface (full SKILL.md
                                         named deliverable. The harness exposes them via two surfaces                   body, scripts, templates) for autoloaded skills, and a one-line-listing
                                         in the system prompt: an inlined-body surface (full instructions,              surface (name + short description, full instructions injected only
                                         scripts, templates) for autoloaded skills, and a one-line listing for          when invoked) for on-demand skills. The SKILL.md format [2] has
                                         on-demand skills. A six-task selection ablation across three expo-             become a community-wide convention; [11] provides a recent sur-
                                         sure regimes (all-on, default, all-off) shows that full autoload selects       vey. The exposure-surface choice is conventionally framed as a
                                         the gold skill on every task; all-off slows execution and produces             context-budget decision; we treat it instead as a representation
                                         hard discovery failures; and the production default misroutes one              choice for in-context selection.
                                         task because its lexical signal collides with an autoloaded tool-skill            Two observations frame the case study. First, Tinycloud’s skills
                                         that pulls planner attention away from a listed workflow-skill. The            cluster into two recurring categories that map cleanly onto the two
                                         headline finding is that in-prompt exposure of skills is not monoton-          exposure surfaces:
                                         ically helpful: partial exposure can create lexical competition that           • Tool-skills wrap a single external API or system tool and serve
                                         suppresses correct selection. We connect this small-N observation                as primitive vocabulary; they are autoloaded (inlined-body), so
                                         to recent retrieval-based skill-routing work at large scale, and frame           the planner always has them available.
                                         this contribution as a case study rather than a benchmark.                     • Workflow-skills orchestrate multiple tool-skill calls plus a tem-
                                                                                                                          plate render to produce one named deliverable; they are on-
                                         Keywords                                                                         demand (listing-only), and their full body is injected only when
                                                                                                                          the user requests their specific deliverable.
                                         agent search, skill retrieval, in-context selection, agent represen-
                                         tation, tool selection, multimodal agents, agent harnesses, skill              Second, this representation choice has measurable effects on se-
                                         routing                                                                        lection. We run a six-task selection ablation across three exposure
                                                                                                                        regimes (all-on, default, all-off), measuring tool-selection correct-
                                                                                                                        ness, wall-clock cost, and tool-call count per cell. The ablation
                                         1    Introduction                                                              surfaces a non-monotonicity: partial exposure (the production de-
                                                                                                                        fault) can route worse than either full exposure or none, because an
                                         As agent harnesses ship more skills, every harness becomes a small
                                                                                                                        autoloaded tool-skill can lexically dominate a listed workflow-skill
                                         skill-search engine. When a user asks “coach the rep in this meeting,”
                                                                                                                        on prompts whose surface form matches both.
                                         the planner must find, rank, and select from among many candidate
                                         skills the one whose capability matches the task. Concurrent work                 Contributions. This paper is a case study at the small-N end of
                                         [13] frames retrieval-based skill routing as a first-class problem at          the agent-search spectrum:
                                         ∼80k-skill scale, training learned retrievers over skill descriptions          • A taxonomy of skills-as-representations in a production multi-
                                         and reporting that hiding the skill body causes a 31–44 percentage-              modal agent (Section 3), with template count as a useful structural
                                         point drop in routing accuracy. We ask the same question at the                  marker (Section 4, Table 1).
                                         other end of the scale: what does skill selection look like inside a
                                         production harness with a dozen heterogeneous skills, where the                1 https://tinycloud.sh

                                                                                                                    1
AgentSearch ’26, July 24, 2026, Melbourne, Australia                                                                                              Kevin Dela Rosa


• A six-task selection ablation (Section 5) measuring how exposure                                     User: “meeting breakdown for X.mp4”
   surface affects in-context selection accuracy, latency, and tool-call
   cost.                                                                                                       Agent (LLM planner)
• An observation that in-prompt exposure is not monotonically                                                             bash + /skills:meeting-breakdown
   helpful (Section 6): we describe the lexical-competition failure
                                                                                                   Workflow-skill: meeting-breakdown/generate
   mode, present a minimal falsification attempt, and connect the
   finding to retrieval-based skill-routing at large scale [4, 13].
We frame this as a case study, not a benchmark or scaling study;                   VLM describe                    VLM extract                  Template render
                                                                                   (per-segment)                (custom schemas)                   (HTML)
the empirical floor is one harness with thirteen skills and six fixture
tasks. The harness source and cataloged skills are available at https:
//tinycloud.sh.

2     Background                                                                                            HTML deliverable (artifact)
   Agent and tool retrieval. Skill and tool retrieval is the closest con-
current line of work. SkillRouter [13] learns retrieval-based routing
                                                                                Figure 1: A workflow-skill (purple) orchestrates tool-skill
over ∼80k skills and reports the same body-vs-listing asymmetry
                                                                                calls (green): one or more VLM describe / extract jobs plus
we observe at the within-harness scale. ToolLLM [8] catalogues
                                                                                a template render, producing one user-facing deliverable
over 16k real-world APIs as agent tools and argues for tool selec-
                                                                                (orange). The agent invokes the workflow-skill once via
tion at scale; Toolformer [9] establishes the foundational tool-use
                                                                                bash; the underlying tool-skills are orchestrated inside the
pattern; ReAct [12] provides the canonical interleaved reasoning-
                                                                                skill’s orchestration script, not step-by-step by the agent.
and-acting loop. SkillsBench [6] benchmarks skill efficacy across
                                                                                This frames the workflow-skill as a recipe over a tool-skill
domains. Multimodal-retrieval routing more broadly is studied in
                                                                                vocabulary.
[4].
   Skill format, composition, and memory. The SKILL.md conven-
tion and the autoload mechanism trace to Anthropic’s Agent Skills
launch [2], adopted across multiple harnesses including Claude
Code [1]; [11] provides a recent survey. Voyager [10] framed skills as          3.3    Two emergent categories
composable code chunks discovered via automatic curriculum; our                 In production, the autoload split appears to correspond to a struc-
workflow-skills resemble these but are author-curated, deliverable-             tural distinction in what each skill does:
shaped, and template-emitting. MemGPT [7] frames the context
window as managed memory; the autoload flag is a static, design-                • Tool-skills are atomic primitives that wrap an external API or
time analog of its runtime paging.                                                system tool: speech transcription, semantic search, file manage-
                                                                                  ment, structured extraction, ffmpeg-style media manipulation.
3 The Skill System                                                                The agent treats them as a vocabulary that composes. They are
3.1 Format and loader                                                             autoloaded so the agent always has them available.
                                                                                • Workflow-skills are domain-specific deliverable recipes that
A skill in Tinycloud is a directory containing three artifacts: a
                                                                                  orchestrate multiple tool-skills, an LLM reasoning step, and a
SKILL.md file with YAML frontmatter (name, description, op-
                                                                                  template render to produce something a user explicitly asked
tional autoload; default true) and a free-form body the agent reads
                                                                                  for: a meeting breakdown, a sales-coaching report, a blog post,
as procedural knowledge; an optional scripts/ directory with ex-
                                                                                  a YouTube publishing package. They are loaded on-demand be-
ecutable .ts or .sh files invoked via the agent’s bash tool; and an
                                                                                  cause each is long, narrow, and fires only when its specific deliv-
optional templates/ directory with reference files (HTML, JSON
                                                                                  erable is requested.
schemas, Markdown) the agent reads then customizes.

3.2     Surface area in the system prompt                                       3.4    Templates as a structural fingerprint
The autoload flag controls how a skill is surfaced to the agent at              In our harness the templates/ directory serves as a useful category
session start. Skills with autoload: true appear in a Skills block              marker alongside the autoload flag. Workflow-skills consistently
of the system prompt with full per-skill detail (name, description,             contain exactly one template: the deliverable shape (an HTML re-
paths to scripts, paths to templates, plus per-skill usage guidelines           port, a publishing-metadata page, a blog-post layout). Tool-skills
maintained by the harness). Skills with autoload: false appear in               contain either zero templates or, in the special case of a primitive-
a separate Additional Skills block with name and description only;              library tool-skill, multiple templates that other skills consume via
their full instructions are injected on demand when the user (or                a template-name flag. Thus the same artifact (templates/) plays
agent) issues /skills:<name>. The asymmetry is deliberate: full                 two distinct roles (deliverable shape vs primitive library), and the
skill bodies and per-skill guidelines can be hundreds to thousands              per-skill template count helps distinguish them.
of tokens each, so loading every skill at every turn would consume                 Figure 1 shows how a workflow-skill orchestrates tool-skills
context budget on workflows that fire only a small subset.                      under the hood for a single user request.
                                                                            2
Representation Affects Retrieval:
A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness                                                   AgentSearch ’26, July 24, 2026, Melbourne, Australia


4    Catalogue                                                                             Two production skills sit outside the Table 1 taxonomy: yt-dlp (a
Table 1 lists the twelve skills currently shipped with the harness,                        utility skill omitted as it doesn’t fit either category) is included in the
classified along the tool / workflow distinction. The autoload col-                        ablation under each condition’s loading rule, while a Cloudglue SDK
umn is the production default; scripts counts non-utility scripts                          skill is force-autoloaded as a system invariant under all three con-
(excluding shared helpers); templates counts files in templates/.                          ditions and excluded from the ablation; it contributes an additional
In this harness, the split is consistent: every workflow-skill is on-                      ∼1,862 tokens of body content to every prompt regardless of condi-
demand and contains exactly one template; every tool-skill is au-                          tion. The ablation thus measures the marginal effect of the remain-
toloaded and contains either zero templates or, in one case, a primi-                      ing 13 skills (the 12 catalogued plus yt-dlp). Token counts are com-
tive library of templates that other skills consume.                                       puted by running Tinycloud’s system-prompt builder under each
                                                                                           condition and tokenizing the output with tiktoken cl100k_base2 .
Table 1: The twelve production skills. Cat. is T (tool-skill)
or W (workflow-skill); Auto. is the production autoload flag;                              Table 2: System-prompt token budget by loading condition.
Sc/Tp = (non-utility scripts) / (template files). Workflow-skill                           Skills block is just the Skills + Additional Skills sections;
templates shape the deliverable; media-artifact’s seven tem-                               Static rules is the fixed walkthrough and per-tool guidelines
plates are a primitive library consumed by other skills.                                   block emitted regardless of skill set.

           Skill                    Cat.     Auto.   Sc/Tp   Role                                                                        All-on    Default   All-off
           Tool-skills (atomic primitives)                                                              Skills block (tokens)              1,789     1,411       457
                                                                                                        Static rules + tools (tokens)      6,379     6,379     6,379
           video-analyze            T         ✓       7/0    VLM describe + extract
           cloudglue-files          T         ✓       7/0    Fetch / describe by ID                     Total system prompt (tokens)       8,168     7,790     6,836
           data-connectors          T         ✓       6/0    Connector ingestion
           collection-search        T         ✓       4/0    Semantic search + Q&A                      Skills-block ratio vs. All-off    3.91 ×    3.09 ×    1.00 ×
           captions                 T         ✓       2/0    SRT / VTT / transcripts                    Total prompt ratio vs. All-off    1.19 ×    1.14 ×    1.00 ×
           local-search             T         ✓       1/0    Grep cached enrichments
           media-artifact           T         ✓       2/7    Render template library
           Workflow-skills (deliverable recipes)
           meeting-breakdown        W         ✗       2/1    Timeline + chapters
                                                                                              Token-budget findings. The absolute autoload tax is modest: the
           sales-coaching           W         ✗       2/1    Coaching dashboard            entire workflow-skill bundle adds ∼378 tokens to the prompt vs.
           ad-analysis              W         ✗       2/1    Hook + pacing + CTA
           blog-post                W         ✗       2/1    Long-form post                Default, and even All-on sits within the same order of magnitude as
           youtube-publish          W         ✗       2/1    Title / desc / chapters       All-off. The skills block itself varies ∼4×, but static-rule overhead
                                                                                           (∼6.4k tokens) dominates the total prompt. The autoload split mod-
   Two patterns are worth highlighting. Tool-skills vary in script                         estly reduces prompt surface area; the larger practical effect, we
complexity but uniformly carry no deliverable template (they are                           will show next, appears in routing behavior rather than raw token
vocabulary, not output), while all five workflow-skills share an                           savings.
identical fingerprint — two scripts (an orchestrator and a renderer)                          Tool selection and task success. We complement the budget
plus one deliverable template — because the recipe is the same:                            measurement with a six-task ablation under each loading condition.
orchestrate tool-skill calls, synthesize, render. The one tool-skill                       Each cell is a single headless run of Tinycloud v0.2.1 (with Claude
carrying templates (media-artifact) holds a reusable library of                            Opus 4.6 as the planner) that emits a structured JSON trace of the
seven primitives that other workflow-skills consume by name; the                           planner’s tool calls; 𝑛=1 per condition–task pair, no paraphrase
same artifact directory thus plays two distinct roles, and the per-                        or seed sweep. The working directory contained ∼30 unrelated
skill template count helps signal which.                                                   videos beyond the fixture targets. Per cell we record (a) which
                                                                                           skill the agent invokes to do the task’s work and (b) whether
5    Empirical                                                                             the canonical deliverable is produced. The fixtures: q1 “meeting
   Question. What does the autoload split cost? We measure the                             breakdown for [meeting].mp4” (gold: meeting-breakdown); q2
system-prompt token budget under three loading conditions, de-                             “coach the rep in [meeting].mp4” (sales-coaching); q3 “analyze
composing the cost into (a) the static-rule overhead the harness                           [video].mp4 ad: hook structure, pacing, CTA” (ad-analysis); q4
emits regardless of skill set and (b) the marginal cost of each skill                      “describe [clip].mp4” (video-analyze); q5 “find every moment
that surfaces as autoloaded.                                                               across the 4 sales meetings where pricing or fees are discussed”
   Conditions. We compare three configurations of the Table 1 skill                        (collection-search); q6 “make a video player for [meeting].mp4”
set:                                                                                       (media-artifact). q1–q3 target workflow-skills, q4–q6 target
                                                                                           tool-skills. We treat this as a small in-house complement to larger
• All-on: every skill has autoload: true (the full Skills block lists
                                                                                           skill benchmarks [6]; Table 3 summarizes the eighteen-cell result.
  every skill at full detail, including its scripts and template paths).
• Default: the production configuration (tool-skills autoloaded,                              Routing findings. Three observations. First, All-on is the only
  workflow-skills on-demand).                                                              condition that hits gold-skill selection on every cell; Default misses
• All-off: every skill has autoload: false (the entire skill set                           q3 and All-off misses q2 and q5. Second, mean wall-clock is roughly
  surfaces in the lightweight Additional Skills block as name and                          2 Used here as a public-tokenizer proxy for Claude Opus’s tokenizer, which is not
  description only; full bodies and per-skill paths inject only via                        publicly distributable. Token ratios across conditions are insensitive to the tokenizer
  /skills:<name>).                                                                         choice.
                                                                                       3
AgentSearch ’26, July 24, 2026, Melbourne, Australia                                                                                  Kevin Dela Rosa


Table 3: Tool selection per fixture task. ✓/✗ indicates                       multimodal routing studies [4]. The autoload knob is a static, design-
whether the agent invoked the gold skill; the canonical                       time signal — tractable at the dozens-of-skills scale we operate in; at
deliverable was produced in every ✓ cell and in no ✗ cell.                    thousands-of-skills scale, learned retrieval-based routing becomes
wall-seconds/tool-calls follows. q1–q3 target workflow-                       necessary, and lexical interference like q3’s would remain a risk but
skills, q4–q6 target tool-skills.                                             could be adapted to via training signal in a way that static autoload
                                                                              assignments cannot. A practical implication for skill authors: if a
                      Task         Default     All-on    All-off              workflow-skill’s name overlaps semantically with an autoloaded
                      q1           ✓ 194/6    ✓ 201/7 ✓ 262/11                tool-skill, leaving the workflow-skill on-demand may actively hurt
                      q2           ✓ 223/7    ✓ 206/10   ✗ 58/7
                      q3           ✗ 231/13   ✓ 157/13 ✓ 192/12               rather than just save context budget.
                      q4            ✓ 93/7    ✓ 101/5 ✓ 147/14
                      q5           ✓ 298/24   ✓ 277/16 ✗ 1038/83
                      q6           ✓ 168/4    ✓ 261/13 ✓ 447/23                  Failure modes under All-off. Two of the six All-off cells fail out-
                      correct        5/6        6/6        4/6                right in qualitatively different ways. Q2 produces no deliverable:
                      mean s         201        200       357                 after searching seven plausible skill locations on disk, the agent asks
                      mean calls     10.2       10.7      25.0
                                                                              the user to manually run /skills:sales-coaching. Q5 bypasses
                                                                              the gold tool entirely, escalating to subagent-delegation over cached
                                                                              describe-JSON files at 17 minutes and 83 tool calls. The other All-off
tied between Default and All-on but ∼1.8× higher under All-off,               cells succeed but pay a 35–170% wall-clock premium for filesystem
driven by the agent’s need to filesystem-search for skill scripts when        search. The autoload knob’s role on the routing axis is therefore
no skill body is in the prompt; q5/All-off in particular escalated to         less about raising the capability ceiling than about reducing the
subagent-delegation over raw cached describe-JSON files, costing              variance of how the agent gets there.
17 minutes and 83 tool calls. Third, q3 is the most informative
cell: it fails under Default but recovers under both All-on and All-             A practical heuristic for skill authoring. The pattern in Table 1
off, indicating the autoload knob is not monotonic in helpfulness             suggests a practical test in this harness for whether a new skill
on the routing axis (Section 6). With 𝑛=6 per condition, the 95%              should be authored as a tool or a workflow: does it produce a single
binomial CI on per-condition routing accuracy spans ±0.30 (e.g.,              artifact a user can name? If yes (a meeting breakdown, a YouTube
Default’s 5/6 = 0.833±0.298); the Default-vs-All-on difference is not         package, a blog post), we found it useful to treat it as a workflow-
statistically significant in isolation, and we rely on the qualitative        skill, on-demand with a deliverable template. If no (a search, an
q3 mechanism evidence in Section 6 to interpret it.                           extraction, a transcoding), we found it useful to treat it as a tool-
                                                                              skill, autoloaded with no template. In this harness, the autoload
6    Discussion                                                               pattern aligns with this distinction: workflow-skills fire only when
    Prompt exposure is not monotonically helpful. The headline find-          the user requests the deliverable, while tool-skills are vocabulary
ing of the routing ablation is the q3 cell. The prompt — “Analyze the         that has to be present.
honda_eleveate.mp4 ad: hook structure, pacing, CTA” — routes to
the ad-analysis workflow-skill under both All-on (where its body                 Composition. Workflow-skills in this harness are leaves: they
is inlined) and All-off (where it is listed alongside everything else),       call tool-skills, but no workflow-skill calls another. Higher-level
but routes incorrectly to video-analyze under Default. Default                workflows (e.g. “quarterly review report from 𝑁 sales calls”) prefer
is the only condition where video-analyze appears with its full               𝑁 tool-skill chains over an inner workflow-skill, since the inner
body inlined while ad-analysis appears only as a one-line list-               deliverable shape is rarely the right shape for the outer’s.
ing, so the lexical match Analyze→video-analyze dominates the
listing-only match ad→ad-analysis. We use lexical competition                    Generality. We described the split for multimodal video agents
here to mean surface-form token overlap between the user query                because that is the domain we have shipped. We hypothesize that
and an autoloaded skill’s inlined body that pulls planner attention           a similar distinction may arise wherever a fragmented tool surface
toward that skill, away from a competing skill whose name matches             meets deliverable-oriented users (audio production, GIS, compu-
but whose body is absent from the prompt. Partial prompt expo-                tational biology), though the present evidence is limited to one
sure can therefore create lexical competition that hurts routing              harness.
relative to either full or none. As a minimal falsification, we re-
named video-analyze’s SKILL.md name field to video-describe                      Why no embedding-retrieval baseline. At our scale (13 skills ex-
(a name without the token “Analyze”) and reran q3 under Default;              posed in the system prompt) there is no candidate set to retrieve
the agent still routed to the renamed skill rather than ad-analysis,          from, only representations the planner already attends to. Running
producing the same inline analysis. We read this as evidence that             an embedding-retrieval or learned-router baseline would not ad-
the lexical pull operates over the full inlined body content (includ-         dress the question this paper asks: how does the prompt-side repre-
ing the description, which still contained “Analyze videos using              sentation of skills affect in-context selection? The right comparison
Cloudglue API. . . ”) rather than the surface skill name alone, and           points at this scale are exposure regimes (which we ablate), not
that skill authors cannot reliably fix this kind of failure by renaming       retriever architectures. We expect retriever-based comparisons to
alone. Concurrent work on retrieval-based skill routing at ∼80k-              become the right baselines as skill libraries grow past the size where
skill scale reports the same body-vs-listing asymmetry as a 31–44             every skill body can fit in the prompt; the q3 lexical-competition
percentage-point routing-accuracy drop [13], complementing prior              mechanism is a candidate failure mode for those systems as well.
                                                                          4
Representation Affects Retrieval:
A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness                                                    AgentSearch ’26, July 24, 2026, Melbourne, Australia


    Scaling future work. Three extensions would strengthen the                                   Analysis. In Proceedings of the 2nd Workshop on Agentic AI for Enterprise: Emerging
present case study without changing its scope. First, does the lexical-                          Applications and Real-world Challenges (KDD AAE). Toronto, ON, Canada.
                                                                                             [6] Xiangyi Li, Wenbo Chen, Yimin Liu, Shenghan Zheng, Xiaokun Chen, Yifeng
competition mechanism persist as skill libraries grow toward the                                 He, Yubo Li, Bingran You, Haotian Shen, Jiankai Sun, et al. 2026. SkillsBench:
hundreds-or-thousands of skills SkillRouter [13] considers, or does                              Benchmarking How Well Agent Skills Work Across Diverse Tasks. arXiv preprint
                                                                                                 arXiv:2602.12670 (2026).
it dissolve into the retriever’s noise floor? Second, do production                          [7] Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion
user task logs (real prompts, not fixture prompts) surface the same                              Stoica, and Joseph E. Gonzalez. 2023. MemGPT: Towards LLMs as Operating
partial-exposure failure mode at higher rates? Third, can a learned                              Systems. arXiv preprint arXiv:2310.08560 (2023).
                                                                                             [8] Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan Yan, Yaxi Lu, Yankai Lin,
autoload policy — treating the static design-time autoload flag as                               Xin Cong, Xiangru Tang, Bill Qian, et al. 2024. ToolLLM: Facilitating Large
a learned per-prompt decision — close the q3-style gap without                                   Language Models to Master 16000+ Real-world APIs. In International Conference
paying the All-on token cost? Each of these is straightforward to                                on Learning Representations (ICLR).
                                                                                             [9] Timo Schick, Janvier Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli,
instrument but out of scope for the present case study.                                          Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. 2023.
                                                                                                 Toolformer: Language Models Can Teach Themselves to Use Tools. In Advances
References                                                                                       in Neural Information Processing Systems (NeurIPS).
                                                                                            [10] Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu,
 [1] Anthropic. 2024. Claude Code. Anthropic Documentation. https://code.claude.                 Linxi Fan, and Anima Anandkumar. 2024. Voyager: An Open-Ended Embodied
     com/docs.                                                                                   Agent with Large Language Models. Transactions on Machine Learning Research
 [2] Anthropic. 2025. Equipping Agents for the Real World with Agent Skills. An-                 (2024).
     thropic Engineering Blog. https://www.anthropic.com/engineering/equipping-             [11] Renjun Xu and Yang Yan. 2026. Agent Skills for Large Language Models: Architec-
     agents-for-the-real-world-with-agent-skills, October 16, 2025.                              ture, Acquisition, Security, and the Path Forward. arXiv preprint arXiv:2602.12430
 [3] Kevin Dela Rosa. 2025. RAVEN: An Agentic Framework for Multimodal Entity                    (2026).
     Discovery from Large-Scale Video Collections. arXiv preprint arXiv:2504.06272          [12] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan,
     (2025).                                                                                     and Yuan Cao. 2023. ReAct: Synergizing Reasoning and Acting in Language
 [4] Kevin Dela Rosa. 2025. Smart Routing for Multimodal Video Retrieval: When to                Models. In International Conference on Learning Representations (ICLR).
     Search What. In Proceedings of the IEEE/CVF International Conference on Computer       [13] YanZhao Zheng, ZhenTao Zhang, Chao Ma, YuanQiang Yu, JiHuai Zhu, Yong Wu,
     Vision Workshops (ICCVW).                                                                   Tianze Xu, Baohua Dong, Hangcheng Zhu, Ruohui Huang, and Gang Yu. 2026.
 [5] Kevin Dela Rosa, Amy Xiao, and Matt Pua. 2025. VideoMCP: MCP-Enabled Video                  SkillRouter: Skill Routing for LLM Agents at Scale. arXiv preprint arXiv:2603.22455
     Intelligence for Multimodal Agent Reasoning and Enterprise Video Collection                 (2026).




                                                                                        5

