> PDF pinned (not copied, 17 MB > 2 MB): https://arxiv.org/abs/2610.08875v2 · local copy at /Users/sergii/.local/share/agentic_factory/distill/research-skills-2026-10-19/src-01/source.pdf
# An Empirical Study of Agent Skills' Downstream Utility
Source: https://arxiv.org/abs/2610.08875v2
Kind: pdf
Fetched: 2026-10-19T08:09:17.757289+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                                    An Empirical Study of Agent Skills’ Downstream Utility
                                                              Yu Cheng                                   Dehai Zhao                                     Zhongxin Liu
                                                      Zhejiang University                           Zhejiang University                               Zhejiang University
                                                       Hangzhou, China                               Hangzhou, China                                    Hangzhou, China
                                                    yucheng1127@zju.edu.cn                         dehai.zhao@zju.edu.cn                               liu_zx@zju.edu.cn

                                                           Qing Huang                                Zhenchang Xing                                     Xiaoxue Ren∗
                                                   Jiangxi Normal University                        CSIRO’s Data61                                    Zhejiang University
                                                       Nanchang, China                                 Australia                                       Hangzhou, China
                                                        qh@jxnu.edu.cn                       zhenchang.xing@data61.csiro.au                            xxren@zju.edu.cn

                                        Abstract                                                                     These packages can capture domain workflows, project-specific




arXiv:2610.08875v2 [cs.AI] 8 Oct 2026
                                        Agent Skills package procedural guidance and resources for reuse,            rules, or review checklists, giving agents concrete guidance for car-
                                        but a relevant Skill does not necessarily improve task performance.          rying out tasks [2]. Developers can version, share, and adapt the in-
                                        Existing studies characterize Skill content and evaluate downstream          struction files and bundled resources for reuse across projects [2, 3].
                                        performance, yet provide limited explanations of how utility de-             Public marketplaces distribute tens of thousands of Skills, allowing
                                        pends on content, execution configuration, and multi-Skill organiza-         developers to find relevant Skills and supply agents with third-
                                        tion. We conduct an empirical study on 87 SkillsBench tasks, defin-          party procedures instead of having agents rediscover them from
                                        ing downstream utility as the pass-rate difference from No-Skill on          scratch [4–6].
                                        the same tasks under the same model–harness configuration. We                   Supplying a relevant Skill, however, does not reliably help. Prior
                                        compare the same Skills across nine configurations, then examine al-         evaluations report that Skills can raise task pass rates, have no
                                        ternative published Skills and organizations of fixed Skill sets under       effect, or even lower them [7–10]. We define the downstream util-
                                        three selected configurations. We retrieve marketplace candidates            ity of a Skill condition as the difference in task pass rate between
                                        from a curated corpus of 37,596 Skills. LLM-assisted analysis of             that condition and the No-Skill condition, evaluated on the same
                                        content, execution traces, and final artifacts, followed by author re-       tasks under the same model–harness configuration. For developers
                                        view, relates provided support to actual use and task outcomes. The          reusing published Skills, task relevance alone is insufficient to judge
                                        same Skills help some configurations and hurt others on 36.78% of            their utility [11]. Skills with similar purposes can differ in the oper-
                                        tasks, with trajectories showing that recommended procedures can             ations they cover, the resources they provide, and the conditions
                                        become an execution burden. Relevance rankings overlook more                 their procedures require [2]. Their use also depends on how the
                                        useful candidates. Within the evaluated candidate sets, reranking            target model–harness configuration carries out those procedures
                                        by support for required operations raises first-choice pass rates by         and how intermediate results are passed between Skills [12–15].
                                        4.35–5.80 percentage points across the three configurations. We              Without understanding how these differences affect task comple-
                                        derive 17 authoring practices linking executable procedures to re-           tion, developers have limited guidance for selecting, adapting, or
                                        covery, preservation of task requirements, and checks on final arti-         coordinating relevant Skills.
                                        facts. Stage Plan and Dependency DAG outperform use order alone,                Existing studies examine Agent Skills primarily through con-
                                        with DAG’s additional benefits concentrated in tasks supplied with           tent analysis and downstream performance evaluation. Content
                                        five or six Skills. These findings guide developers to assess usable         studies analyze semantic components, authoring practices, and
                                        operation support, allow procedure adaptation while preserving               downstream modifications [2, 3, 16]. They identify current and
                                        task requirements, and make artifact dependencies explicit when              recommended content, but leave unclear whether these practices
                                        organizing Skills.                                                           improve task completion. Execution benchmarks compare pass
                                                                                                                     rates with and without Skills [8, 9]. Pass rates indicate performance
                                        CCS Concepts                                                                 changes, but do not show which instructions agents followed, which
                                                                                                                     resources they used, or where they encountered difficulties. In short,
                                        • Software and its engineering → Empirical software valida-
                                                                                                                     prior work characterizes Skill content and measures task performance,
                                        tion.
                                                                                                                     but does not sufficiently explain how downstream utility depends on
                                        Keywords                                                                     Skill content, the model–harness configuration, and the organization
                                                                                                                     of multiple Skills.
                                        LLM agents, agent harnesses, skill utility, skill organization                  Explaining Skill utility through comparisons of published Skills
                                                                                                                     and analysis of their actual use involves two challenges. Challenge-
                                        1    Introduction
                                                                                                                     1: Useful authoring practices must be grounded in the con-
                                        Agent Skills package procedural guidance, scripts, and reference ma-         tent and execution of real-world Skills. This requires comparing
                                        terials as reusable resources that LLM-based agents load during task         relevant alternatives on the same task and evaluating the same
                                        execution. A Skill typically describes procedures and usage require-         Skills across execution configurations and organization strategies.
                                        ments in a SKILL.md file and may bundle supporting resources [1].            Challenge-2: Differences in Skill content may not be reflected
                                        ∗ Corresponding author.                                                      in what agents actually do. Agents may skip instructions, adapt
                                                                                                                 1
                                                                                                                                          Cheng et al.


procedures, or supply missing operations, so execution traces and fi-         support improves selection among relevant candidates (Finding 2b).
nal artifacts are needed to identify the guidance used and execution          Reranking the same candidates raises first-choice pass rates by 4.35–
problems.                                                                     5.80 percentage points across three configurations. Skill authoring
   To address these challenges, we conduct an empirical study com-            for utility links executable procedures to recovery and checks on
bining real-world Skill comparisons with LLM-assisted analysis.               the final artifact (Finding 2c). From content and execution compar-
We collect Skills from claude-plugins.dev [17] and ClawHub [18]               isons, we summarize 17 authoring practices, including preserving
and filter them for content completeness, adoption, language, and             justified acceptance criteria when changing methods and speci-
duplication, retaining 37,596 Skills [3]. From this corpus, we retrieve       fying which changes require rechecking final artifacts. For the
relevant alternatives for tasks supplied with a single Skill and com-         effects of multi-Skill organization, Stage Plan and Dependency
pare their execution using each candidate’s original instructions             DAG yield greater downstream utility than Sequence across all
and resources. We then use an LLM to extract and compare task and             three configurations (Finding 3). DAG’s additional gains over Stage
Skill operations and identify patterns in Skill content, execution            Plan concentrate in tasks supplied with five or six Skills, reaching
trajectories, and final artifacts [2, 13, 16]. Two authors review these       3.03–12.12 percentage points. Trajectories show that intermediate
patterns against the source evidence, examine alternative explana-            artifacts support source checking and propagation of corrections.
tions, and derive authoring practices from the comparisons [19, 20].             With the findings above, we can connect practices in real-world
Our study uses 87 SkillsBench tasks and their 232 supplied Skills,            Skills to downstream utility and distinguish the guidance Skills pro-
with three LLMs and three agent harnesses, and addresses the fol-             vide from what agents actually use. These results offer developers
lowing research questions [8].                                                concrete criteria for selecting Skills with usable operation support,
   RQ1. How does the downstream utility of the same Skills vary               adapting procedures while preserving task requirements, and co-
across model–harness configurations? Aggregate gains do not show              ordinating Skills through explicit artifact dependencies. There is
whether a Skill’s benefit transfers across configurations. We cross           a need for tools that identify unsupported operations, assess suit-
three models with three harnesses and compare execution with and              ability for target model–harness configurations, and track which
without the benchmark-supplied Skills in all nine configurations, at          downstream operations and checks are affected by artifact changes.
both the overall and the task level. We also use the results to select        Finally, there are opportunities for researchers to investigate rep-
one configuration per model for RQ2 and RQ3.                                  resentations and evaluation methods that connect Skill content,
   RQ2. How does downstream utility differ among Skills target-               execution behavior, and task outcomes. The identified authoring
ing the same task capability? Relevance-based retrieval supplies              practices provide concrete starting points for testing which content
candidates, but whether relevance predicts utility is untested. We            revisions improve utility and whether their benefits transfer across
compare the benchmark-supplied Skill with the top five relevance-             tasks and configurations.
ranked marketplace candidates on the 23 single-Skill tasks to avoid              The main contributions of this study are as follows.
confounding from multi-Skill coordination. We decompose task                  • We address the gap between Skill content analysis and down-
requirements and Skill procedures into atomic operations—basic                   stream performance evaluation by jointly examining published
actions on concrete objects with identifiable outcomes—and rerank                Skills, execution traces, and final artifacts. This analysis distin-
candidates by their support for these operations. Finally, compar-               guishes supplied support from agents’ actual use and relates
isons of candidate content, trajectories, and deliverables within                these differences to task outcomes.
candidate groups yield authoring practices grounded in observed               • We systematically analyze how downstream utility varies across
utility differences.                                                             model–harness configurations, relevant Skill alternatives, and or-
   RQ3. How do Skill organization strategies affect downstream                   ganizations of the same Skill set. Within-task comparisons reveal
utility in multi-Skill tasks? To isolate the effect of organization, on          the limits of relevance-based selection and quantify the benefits
the 41 tasks supplied with at least three Skills we keep the Skill set           of operation-support reranking and organization through stage
and resources fixed and compare execution without organization                   objectives and artifact dependencies.
instructions (Flat) with three schemes that add progressively richer          • We derive a five-stage framework of 17 authoring practices
information: a use order (Sequence), stage objectives (Stage Plan),              grounded in the content and execution of real-world Skills, ad-
and artifact dependencies (Dependency DAG). Trajectories show                    dressing the need for utility-informed authoring guidance. We
how intermediate results are passed, checked, and revised across                 discuss their implications for Skill development, selection, coor-
Skills.                                                                          dination tools, and future empirical evaluation.
   Our analysis exposes actionable findings for adapting, selecting,
authoring, and organizing Skills. For utility across configura-               2 Background and Related Work
tions, Skills help when their procedures match what the target                2.1 LLM Agents and Agent Skills
model–harness configuration can execute and adapt (Finding 1).
The same Skills yield gains under some configurations and losses un-          Agent Skills are read and used by LLM agents during task execu-
der others on 36.78% of tasks. Trajectories show that recommended             tion. Their utility depends on how models interpret the instruc-
procedures can become an execution burden when agents strug-                  tions and on the tools and control mechanisms provided by the
gle to implement or adapt them. For utility differences among                 execution framework. LLMs such as GPT, DeepSeek, and Qwen
Skills, task relevance can mask gaps in the operations a Skill sup-           generate action decisions from task instructions and environmen-
ports (Finding 2a). Lower-ranked candidates outperform the first              tal feedback [21, 22], following the interleaving of reasoning and
choice in 23.19% of task–configuration groups. Assessing operation
                                                                          2
An Empirical Study of Agent Skills’ Downstream Utility


action exemplified by ReAct [23]. An agent harness manages con-                  formats for deployment across frameworks [39]. Such represen-
text, tool calls, and execution control. SWE-agent and OpenHands                 tations provide a basis for extracting comparable operations and
investigate agent interface design and general-purpose software                  constraints from natural-language content. We adopt this opera-
execution platforms, respectively [24, 25]. For example, Codex and               tion decomposition to analyze support for task requirements, while
OpenCode support coding tasks through file operations and com-                   using the original Skill content and resources for execution.
mand execution [26, 27]. OpenClaw connects models to external                       Multi-Skill organization research examines how selected capa-
tools and services for general-purpose tool use and automation [28].             bilities are connected [40]. Graph of Skills incorporates dependen-
Skill-Use shows that the same model can exhibit different Skill-use              cies into retrieval to return Skill sets within a context budget [41].
behavior across harnesses [12]. Skill utility thus depends on the                SkillDAG uses typed edges to represent dependencies, conflicts,
model–harness pairing, which we call a model–harness configura-                  and other relationships, allowing agents to update the graph using
tion.                                                                            execution evidence [42]. GraSP converts Skill sets into graphs with
    Agent Skills provide reusable procedural knowledge through                   precondition and effect relationships, combining node verification
instructions and supporting resources. Under the Agent Skills spec-              with local repair during execution [15]. AgentSkillOS organizes dis-
ification, each Skill contains a required SKILL.md file comprising               covery through a capability tree and coordinates execution through
YAML metadata and a Markdown body, optionally accompanied                        a DAG, reporting higher artifact quality than flat invocation with
by scripts, references, and assets. Progressive disclosure first ex-             the same Skill set [14]. These findings provide evidence for explicit
poses the name and description for discovery, loads the body upon                organization. We compare the utility of four organization schemes
activation, and accesses supporting resources as needed [1]. This                while holding the original Skills and resources fixed. These schemes
structure separates information for Skill selection, instructions for            provide no additional organization instructions, a use sequence,
task execution, and resources available during use. Public skill                 stage objectives, or artifact dependencies. Execution trajectories let
marketplaces enable developers to distribute and reuse these mate-               us trace how agents pass intermediate results between Skills, check
rials [4, 5]. SkillNet further provides infrastructure for Skill creation,       them, and revise them under each organization scheme.
evaluation, and relational organization [6]. Procedural knowledge
reuse also appears in experience-based learning [29, 30], including              2.3    Empirical Studies of Agent Skills
natural-language insights in ExpeL [31], executable programs in                  Existing empirical studies examine Agent Skills primarily through
Voyager and ASI [32, 33], and task workflows in Agent Workflow                   content analysis and downstream performance evaluation. Content
Memory [34]. Our focus is on published Skills with procedural in-                studies characterize what Skills contain and how developers revise
structions and supporting resources, specifically their downstream               them. Hong et al. analyze the semantic components of SKILL.md,
utility when supplied to agents.                                                 synthesize authoring practices through a multivocal literature re-
                                                                                 view, and define violations as Skill smells to study their prevalence
2.2     Skill Retrieval and Organization                                         and evolution [3]. Wu et al. examine downstream modifications,
Skill retrieval research examines how to select relevant support                 identifying adaptation patterns and relationships among changes
for a task from a candidate library. Related tool reuse research                 to procedures, resources, and local environments [2]. These studies
has established key challenges: general-purpose retrievers struggle              establish content requirements and recurring adaptation needs, but
with specialized tools [35], and structured documentation improves               do not test whether alternative published Skills following different
matching [36]. Skill-specific approaches push further. SkillRet intro-           practices improve completion of the same tasks. Our authoring
duces a large-scale retrieval benchmark and finds that Skill-specific            analysis grounds practices in comparisons of published Skill con-
training outperforms general-purpose retrievers [37]. SkillRouter                tent, the procedures agents actually follow, and the outcomes they
shows that names and descriptions alone omit useful routing in-                  achieve on the same tasks.
formation and reports task-performance gains from its full-text                     Downstream evaluations measure whether Skills improve per-
retrieval and reranking pipeline [38]. Yet SRA finds that retrieving             formance and whether agents use their guidance. SkillsBench com-
a relevant Skill does not ensure appropriate decisions about load-               pares execution without Skills, with curated Skills, and with model-
ing and use [11], highlighting a gap between retrieval quality and               generated Skills across domains using programmatic verification [8].
downstream performance. We compare observed utility within a                     SWE-Skills-Bench evaluates Skills in software repositories, report-
fixed, relevance-filtered candidate set to assess whether operation              ing limited gains and regressions involving conflicts with project
support helps candidate selection.                                               context [9]. Skill-Use examines triggering, procedural compliance,
   Structured representations and compilation further characterize               and operational boundaries across harnesses [12]. These studies es-
the operations and execution conditions required by Skills. SSL                  tablish outcome differences and obstacles to Skill use. We compare
separates scheduling information, execution structure, and evi-                  relevant alternatives for the same task under the same configura-
dence of actions and resource use, applying this representation                  tion, tracing which procedures and resources agents use, skip, or
to Skill discovery and risk assessment [16]. SkVM decomposes                     supplement. This distinguishes support described in Skills from
Skill requirements into primitive capabilities, assesses support from            support used in task execution.
model–harness configurations, and adapts execution through com-                     Some studies also connect content changes to downstream out-
pilation and runtime mechanisms [13]. SkCC uses an intermediate                  comes when improving Skill generation and management. Huang
representation to separate Skill semantics from platform-specific                et al. compare experience generation, Skill extraction, and con-
                                                                                 sumption, deriving content evaluation criteria and a meta-skill for

                                                                             3
                                                                                                                                                                                                           Cheng et al.



     1 Corpus Construction                                                    2 Controlled Execution                                                3 Utility Evidence

                 SkillsBench
               SkillsBench
             SkillsBench                                                                                                     With Skill                  Trajectories      Verifier Outcomes     Final Artifacts
            SkillsBench               Claude-plugins.dev Clawhub.ai                     3 LLMs x 3 Harnesses
                                                                                                                                No-Skill                      = Pass rate(Skill) – Pass rate(No-Skill)
    87 Tasks & 232 Benchmark Skills

                                                                                         9 Configurations                    Condition
                                                            SKILL

    Tasks     Env     Verifiers       124,425 Records -> 37,596 Skills              3 Runs per condition · Fresh environment                                               Comparative Analysis
                                                                                                                                                        Evidence                                     Usage Patterns


    RQ1: Utility across Configurations                           RQ2: Utility Differences among Skills                                                   RQ3: Effects of Multi-Skill Organization
    87 Tasks · 9 Configurations                                   23 Single-skill tasks · 3 Configurations                                                41 Tasks · ≥ 3 Skills · 3 Configurations
                                                                                                                                                             Flat                         Sequence

                          Paired                                 Skill corpus     BM25: 200 Embedding: 50 LLM Reranking Top-5: M1-M5
    Benchmark-Skill     Comparison           No-Skill
                                                                                        M1-M5 vs. Benchmark-Skill vs. No-Skill                               Stage Plan                    DAG
               Benchmark-Skill vs. No-Skill
                                                                                                                                                              Stage1        Stage2
                 Select one harness per LLM                      Task Requirement
                Highest Benchmark-Skill pass rate                   Skill Content
                                                                                         Extract Operations        Scoring        Rerank: MR1-MR5
                                  GPT + Codex
                                                                                  MR1-MR5 vs. M1-M5 (Reuse execution results)                                           Structured vs. Flat vs. No-Skill
                                  DeepSeek + OpenClaw

                                  Qwen + OpenCode                                            Pattern            Author Review      Practices Findings            Review &
                                                                         Evidence                                                                                                          Coordination Findings
                                                                                           Development                                                        Execution Analysis


                                                    Figure 1: Overview of the empirical study on Agent Skill utility.

                    Table 1: Skill corpus construction.                                                           compares organizations of the same Skill set to examine cross-Skill
                                                                                                                  coordination.
Stage       Collection Completeness Popularity Language Deduplication
                                                                                                                  3.1         Corpus Construction
Records       124,425             113,972               65,048       40,412             37,596
                                                                                                                  Skill Curation. To study third-party Skill reuse, we collect candi-
                                                                                                                  date Skills from two public platforms serving different agent ecosys-
    Table 2: Distribution of tasks by supplied Skill count.
                                                                                                                  tems: https://claude-plugins.dev, a community-maintained plat-
                                                                                                                  form for Claude Code plugins and Agent Skills [17], and ClawHub
               Skills per task             1       2        3    4       5    6     7                             (https://clawhub.ai), OpenClaw’s public Skill registry [18]. The
               Tasks                      23      23       20    9       6    5     1                             snapshots we collect on August 20, 2026 contain 47,645 and 76,780
                                                                                                                  records, respectively, for a total of 124,425 records. Following prior
                                                                                                                  work [3], we filter the corpus for content completeness, adoption,
subsequent extraction [10]. ASSAY estimates Skill contributions                                                   language, and duplication, as summarized in Table 1. First, records
to restructure libraries and select Skills for individual tasks [43].                                             must have nonempty names, descriptions, and bodies, since re-
SkillReducer compresses and restructures content to reduce token                                                  trieval and subsequent content analysis depend on all three fields.
costs [44], while SkillMOO optimizes Skill bundles for pass rate and                                              Second, we keep records with at least 100 downloads as evidence
inference cost and analyzes effective edits [45]. We compare rele-                                                of actual use. Third, names and descriptions must be English, and
vant published Skills using their original instructions and resources,                                            non-Latin letters must account for at most 3% of body letters, which
and examine configuration and organization effects while holding                                                  limits language variation. Finally, we identify duplicates by hash-
the supplied Skills fixed. Joint analysis of content, trajectories, and                                           ing normalized Skill bodies with SHA-256. For normalization, we
final artifacts relates these utility differences to observed Skill use,                                          remove frontmatter and Markdown formatting, lowercase the body,
providing evidence for authoring, selection, and coordination deci-                                               and remove nonalphanumeric characters. We retain one represen-
sions.                                                                                                            tative per duplicate group, prioritizing download count, then star
                                                                                                                  count, then source identifier. This leaves 37,596 Skills for candidate
3     Methodology                                                                                                 retrieval.
We combine controlled execution with content and trajectory anal-                                                 Task Benchmark. We select SkillsBench as the task benchmark for
ysis to link task requirements, Skill content, observed use, and task                                             studying Skill utility. It provides tasks with associated Skills, exe-
outcomes, examining how Skill content and organization relate to                                                  cutable environments, and programmatic verifiers, enabling utility
downstream utility. As Figure 1 shows, RQ1 examines the utility of                                                assessment through task execution and outcome verification [8].
the same Skills across model–harness configurations and selects                                                   We use 87 tasks spanning eight domains, collected as of September
configurations for subsequent analyses; RQ2 compares alternative                                                  20, 2026 [46]. Table 2 summarizes their distribution by the number
Skills for the same task to derive content design insights; and RQ3                                               of supplied Skills. These tasks include 232 benchmark-supplied
                                                                                                            4
An Empirical Study of Agent Skills’ Downstream Utility


Skills, which we refer to as Benchmark Skills. We select task subsets           configuration includes Benchmark-Skill and No-Skill conditions;
according to each RQ’s comparison objective. RQ1 uses all 87 tasks              for a given task, the Benchmark-Skill condition provides the same
to examine the utility of the same Skills across model–harness con-             benchmark-supplied Skills and resources across configurations. Ex-
figurations. RQ2 uses the 23 tasks supplied with a single Skill to              ecution follows Section 3.2, with evaluation defined in Section 3.3.
compare how alternative Skills support the same task. RQ3 uses                     For each configuration, we compute overall pass rates under
the 41 tasks supplied with at least three Skills to compare how                 both conditions and the gain from Benchmark-Skill relative to No-
ordering, stage grouping, and dependencies for the same Skill set               Skill. We compare gains across harnesses for the same model and
affect downstream utility.                                                      across models under the same harness, and compare model pass-
                                                                                rate gaps under the two conditions within each harness. At the task
3.2     Controlled Execution                                                    level, we distinguish four groups based on gains and losses across
LLMs and Agent Harnesses. We select a proprietary LLM and                       the nine configurations, comprising gains without losses, losses
two open-weight LLMs with different architectures and parameter                 without gains, both gains and losses, and no changes. For tasks
scales [10, 11]. GPT-5.5 is a proprietary model for coding and tool-            showing both gains and losses, we compare case trajectories across
based tasks [47]. DeepSeek-V4-Flash is an open-weight mixture-                  configurations to examine Skill resource use and the handling of
of-experts (MoE) model with 284B total and 13B activated parame-                task constraints.
ters [48]. Qwen3.5-27B is an open-weight 27B dense model [49]. We                  Based on the overall RQ1 results, we select the harness with the
select Codex and OpenCode for coding-oriented execution [26, 27],               highest Benchmark-Skill pass rate for each model, yielding three
and OpenClaw for general-purpose tool use and automation [28].                  configurations for comparing the utility of Skill content and organi-
Each harness retains its native interfaces and tools, as well as the            zation in RQ2 and RQ3. This retains all three models while limiting
mechanisms it uses to control task execution.                                   the experiment scale. We compare candidates and organization
Task Execution. Skill conditions provide the corresponding Skills,              schemes within each configuration.
and the task instruction explicitly asks agents to consult and use
them. The No-Skill condition provides neither Skills nor the corre-             3.5    RQ2: Utility Differences among Skills
sponding consultation and use request. We run each task under each                     Targeting the Same Capability
condition three times per configuration, using a fresh environment              RQ2 uses 23 tasks, each supplied with one Benchmark Skill, so
for every run.                                                                  that alternative Skills for the same task can be compared and their
                                                                                differences examined through content and execution evidence. This
3.3     Utility Evidence                                                        focuses the comparison on individual Skill support and reduces
Utility Measurement. After each execution, the task’s original ver-             variation from multi-Skill coordination. Under the three config-
ifier assesses the final state: runs that pass verification are recorded        urations selected in RQ1, we compare candidate utility, examine
as successful, and all others as unsuccessful. We measure task per-             operation information for selection, and trace content use during
formance by pass rate and downstream utility by the pass-rate                   execution.
change relative to No-Skill [10]. As in SkillsBench [8], repeated
                                                                                3.5.1 Alternative Skill Selection. Comparing downstream utility
outcomes are first averaged within each task and then averaged
                                                                                across Skills for the same task first requires alternatives relevant
equally across tasks. Let 𝑝𝑡,𝑐,𝑥 denote the fraction of three runs that
                                                                                to its requirements, which we select from the marketplace corpus
pass for task 𝑡 under configuration 𝑐 and condition 𝑥. For task set
                                                                                in Section 3.1. We use a retrieve-then-rerank framework [11, 37],
𝑇 , the pass rate is
                                                                                with the original task instruction as the query. We exclude records
                                      1 ∑︁                                      sharing the normalized body or source URL of the task’s benchmark-
                        𝑃𝑐 (𝑥;𝑇 ) =            𝑝𝑡,𝑐,𝑥 .               (1)
                                     |𝑇 | 𝑡 ∈𝑇                                  supplied Skill, then retrieve 200 candidates with BM25 [50]. We
On the same task set and model–harness configuration, we define                 encode the task instruction and each candidate’s name and descrip-
the downstream utility of a Skill condition relative to No-Skill as             tion using text-embedding-3-large and retain the 50 candidates
                                                                                with the highest cosine similarity.
                 Δ𝑐 (𝑥;𝑇 ) = 𝑃𝑐 (𝑥;𝑇 ) − 𝑃𝑐 (No-Skill;𝑇 ).           (2)
                                                                                   Beyond names and descriptions, the SKILL.md body provides
The sign of Δ𝑐 (𝑥;𝑇 ) indicates a pass-rate gain or loss relative to            specific procedures and applicability conditions [38]. We use Claude-
No-Skill.                                                                       opus-4.6 to rank these 50 candidates using the task instruction and
Execution Evidence. Building on outcome evaluation, we examine                  their names, descriptions, and bodies [51]. We call the top five Skills
execution trajectories and final artifacts to compare Skill use in              marketplace candidates and denote them M1–M5 in relevance order.
actual operations and relate it to task outcomes across conditions.             Each rank refers to a candidate for that task, rather than a single
Subsequent RQ sections describe case selection and analysis.                    Skill shared across all tasks in the benchmark.
                                                                                   Each task has seven conditions comprising Benchmark-Skill,
3.4     RQ1: Skill Utility across Model–Harness                                 five marketplace candidates, and No-Skill. Under the three config-
        Configurations                                                          urations selected in RQ1, each candidate condition provides one
To examine how the utility of the same Skills varies across model–              Skill with its original content and supporting resources. Execution
harness configurations, we cross three LLMs with three agent har-               and evaluation follow Sections 3.2 and 3.3, respectively. We com-
nesses and evaluate all nine configurations on the 87 tasks. Each               pute each condition’s overall pass rate and each Skill condition’s
                                                                                downstream utility relative to No-Skill. Marketplace candidates
                                                                            5
                                                                                                                                              Cheng et al.


are aggregated across tasks by relevance rank M1–M5 to examine                  We rerank the five marketplace candidates by descending score
how relevance rankings relate to observed utility. We also compare              as MR1–MR5 and reuse execution results to aggregate pass rates
candidate pass rates within each task and configuration, providing              by rank. Within each configuration, reranking gain is the mean
contrasts for atomic-operation reranking and subsequent content                 task-level pass-rate difference between MR1 and M1 (Section 3.3).
and execution analysis.
                                                                                3.5.3 Utility-Grounded Authoring Practices. Our unit of analysis is
3.5.2 Atomic-operation Reranking. The candidate utility compari-                a candidate comparison group for the same task and configuration,
son shows that Skills with higher relevance ranks do not necessarily            used to identify authoring requirements associated with down-
yield higher downstream utility (Section 4.2). We observe that can-             stream utility. We combine pass-rate differences with Skill content,
didates for the same task differ in operation coverage, inputs and              execution trajectories, and final deliverables to examine how con-
outputs, and applicability conditions. We therefore rerank candi-               tent requirements are adopted and the corresponding task outcomes.
dates by examining how their procedures support required task                   Drawing on studies of prerequisites and adaptation needs [2], pro-
operations and which steps the agent still needs to supply.                     cedural guidance and verification [3], and program refinement
   We decompose task requirements and Skill procedures into                     through execution feedback and self-verification [32, 54], we orga-
atomic operations for item-by-item comparison, defining them as                 nize observations and practices into five stages of Skill use, namely
basic operation units explicitly described in the source that act on            Preparation, Adaptation, Implementation, Verification, and Correc-
concrete objects and have identifiable outcomes. We use an LLM to               tion. Our analysis followed three steps comprising case comparison,
extract actions, objects, inputs or parameters, and constraints from            LLM induction, and author review.
task instructions [13]. For Skills, we extract procedures or interfaces            We selected the initial sample from execution outcomes. The
from SKILL.md and available supporting files, recording objects,                1,449 RQ2 runs form 69 comparison groups, each containing three
inputs and outputs, applicability conditions, and resources, along              runs under each of seven conditions. Five groups contrast market-
with source locations and excerpts [13, 16]. These representations              place candidates that pass all three runs with those that fail all three,
support assessment, while execution uses the original Skill content.            and another five contain this contrast between the benchmark-
We use Claude-opus-4.6 to extract both task and Skill operations.               supplied Skill and marketplace candidates. These ten groups form
   For each task operation, we assess whether the candidate’s pro-              the initial sample, covering nine tasks and 210 trajectories, includ-
cedures meet the object, input, output, and constraint requirements,            ing each group’s No-Skill runs. Using the operation representa-
distinguishing support that requires only task-parameter binding                tions in Section 3.5.2, we compared the procedures, resources, and
from support that requires additional substantive logic. Multiple               constraints provided by each candidate, checking whether require-
Skill operations may jointly meet a requirement, but their con-                 ments were present, read, or followed, and comparing execution
nections must have source evidence, and missing steps cannot                    behavior and deliverables.
be supplied to establish full support. We use Claude-opus-4.6 for                  Following prior work [2], we used Claude-opus-4.6 to identify
LLM-based support assessment [52, 53], providing the task’s atomic              candidate patterns in these comparisons. The model received task
operations, the candidate Skill’s operation descriptions, and the               requirements, original Skill content and resources, operation repre-
corresponding source excerpts. The model applies these criteria to              sentations from both sides, execution trajectories, final deliverables,
each task operation and returns one of the following support labels             and verification results. It examined relationships between con-
in JSON format.                                                                 tent requirements, observed behavior, and outcomes across the five
• Full (1). The required operation can be performed through task-               stages. For each candidate pattern, the model returned its name,
  parameter binding alone, with no identified conflict with the                 description, content and execution evidence, and potential coun-
  task’s explicit constraints.                                                  terexamples in JSON format. Source locations, trajectory excerpts,
                                                                                or deliverable evidence linked observations to interpretations [19].
• Partial (0.5). Relevant support is provided without an identified
                                                                                   Two authors checked the patterns and source evidence, dis-
  constraint conflict, but additional substantive logic or decisions
                                                                                tinguishing missing content requirements, requirements that are
  are required.
                                                                                present but not followed, and support supplied by the agent during
• Absent (0). No evidence of support for the operation is found.                execution. They also examined alternative explanations for outcome
• Conflicting (−1). The provided procedure violates an explicit                 differences. The authors merged similar patterns, clarified category
  task constraint, and the Skill provides no alternative compatible             boundaries, resolved disagreements through discussion, and revised
  with that constraint.                                                         or removed unsupported explanations [20]. We added cases from
   To rank candidates, we assign heuristic scores of 1, 0.5, 0, and             groups with smaller or no outcome differences to examine recur-
−1 to Full, Partial, Absent, and Conflicting judgments, respectively.           rence and scope and revisited previously analyzed cases. The two
These values distinguish full support, support requiring additional             authors then derived concrete authoring requirements, specifying
logic, missing support, and explicit conflicts. We average scores               the operations or resources concerned, applicability conditions, and
equally across task operations. Let O𝑡 denote the atomic operation              supporting evidence, and grouped them into the five-stage frame-
set for task 𝑡, and let 𝑁 F , 𝑁 P , and 𝑁 C count the Full, Partial, and        work by their primary stage of use. For each practice, we record
Conflicting judgments for candidate Skill 𝑠. The score is                       the corresponding tasks and configurations, content and execution
                                                                                evidence, and counterexamples. We distinguish insights based on
                                     𝑁 F + 0.5𝑁 P − 𝑁 C
                  Match(𝑡, 𝑠) =                         .             (3)       recurring observations from those based on a single case.
                                            |O𝑡 |

                                                                            6
An Empirical Study of Agent Skills’ Downstream Utility


3.6     RQ3: Effects of Multi-Skill Organization on                         Table 3: Pass rates and gains over No-Skill across model–
        Utility                                                             harness configurations. Bold values indicate the highest
                                                                            Benchmark-Skill pass rate and gain within each model.
We compare the downstream utility of the same Skill set under
different use orders, stage groupings, and artifact dependencies.
The experiments use 41 tasks supplied with at least three Bench-             Configuration          No-Skill (%)   Benchmark-Skill (%)   Gain (pp)
mark Skills under the three configurations selected in RQ1. All              GPT + Codex                  42.15                 54.02       11.88
Skill conditions retain the complete Skill set, original content, and        GPT + OpenClaw               30.65                 47.89       17.24
resources, with instructions organizing their use.                           GPT + OpenCode               24.14                 43.68       19.54
   Based on task planning [55, 56] and dependency-based coordina-            DeepSeek + Codex             34.10                 44.44       10.34
tion [14, 57, 58], we compare Sequence, Stage Plan, and Dependency           DeepSeek + OpenClaw          35.63                 50.19       14.56
DAG against Flat, which provides no task-specific organization in-           DeepSeek + OpenCode          36.40                 48.28       11.88
structions. Instructions may specify subsets or repeated uses of             Qwen + Codex                  2.30                  6.90        4.60
Skills.                                                                      Qwen + OpenClaw               3.45                 17.24       13.79
• Flat. Original Skills are provided with a general instruction to           Qwen + OpenCode              13.41                 24.52       11.11
  consult and use them, without task-specific organization instruc-
  tions.
                                                                            gain 19.54 and 11.11 percentage points, respectively, widening their
• Sequence. The order in which Skills should be used is specified.          pass-rate gap from 10.73 to 19.16 percentage points. In the GPT–
• Stage Plan. Execution is divided into ordered stages, each iden-          Qwen comparison, the model with higher No-Skill performance
  tifying the Skills to use and specifying the intermediate objective       also obtains larger Skill gains under all three harnesses.
  they should achieve.                                                          However, the same Skills can yield gains on a task in one config-
• Dependency DAG. Each node represents one use of a Skill.                  uration and losses in another. Figure 2 shows this pattern in 32 of
  Prerequisite dependencies and artifacts passed between nodes              the 87 tasks (36.78%), and the differences appear both across models
  are explicitly specified, with subsequent nodes instructed to             under the same harness and across harnesses for the same model.
  execute only when the required artifacts are available.                   What varies with the configuration is therefore not only the size of
                                                                            a Skill’s gain but whether it helps at all.
   The authors manually constructed the experimental organiza-
                                                                                Execution trajectories further show that Skill-recommended pro-
tion instructions using only SkillsBench task descriptions and the
                                                                            cedures can become an execution burden, with utility depending on
corresponding Skills. Another author checked whether use orders,
                                                                            whether the configuration can carry them out effectively. For exam-
stage objectives, and artifact dependencies were supported by the
                                                                            ple, exam-block-sequencing allows solvers, heuristics, or hybrid
source materials [19]. The review distinguished explicitly speci-
                                                                            methods, while its supplied Skills prioritize integer programming.
fied relationships from author choices and resolved disagreements
                                                                            DeepSeek + Codex passes all three No-Skill runs but times out in all
through evidence review and discussion.
                                                                            three Benchmark-Skill runs. One successful No-Skill run uses simu-
   Execution and evaluation follow Sections 3.2 and 3.3, respec-
                                                                            lated annealing and local search. In contrast, one Benchmark-Skill
tively. We report each condition’s overall pass rate and downstream
                                                                            run omits count coefficients from the integer program’s objective
utility relative to No-Skill, measuring organization gains by the
                                                                            function, then repeatedly debugs the search process after correct-
mean task-level pass-rate difference from Flat. We also group tasks
                                                                            ing the formulation, eventually timing out. GPT passes all three
by the number of supplied Skills to compare pass rates and organi-
                                                                            runs with the same Skills under the same harness. In one run, its
zation gains across groups. For execution analysis, we followed the
                                                                            solver process is also terminated, but it then switches to an allowed
case comparison, LLM induction, and author review procedure in
                                                                            heuristic method, retains a feasible solution, and checks the final
Section 3.5.3. We compared organization conditions for the same
                                                                            files before delivery. This contrast suggests that when a configu-
task and configuration, checking whether use orders were followed,
                                                                            ration struggles to carry out Skill-recommended procedures, the
stage objectives were met, and intermediate artifacts were read,
                                                                            guidance can add execution burden and reduce task performance
used, or revisited by subsequent operations. Cases with pass-rate
                                                                            below No-Skill.
gains and losses informed design insights for cross-Skill coordina-
                                                                                Following the selection rule in Section 3.4, RQ2 and RQ3 use
tion and their scope of applicability.
                                                                            the configuration with the highest Benchmark-Skill pass rate for
4 Results                                                                   each model, namely GPT + Codex (54.02%), DeepSeek + OpenClaw
                                                                            (50.19%), and Qwen + OpenCode (24.52%).
4.1 RQ1: Skill Utility across Model–Harness
    Configurations                                                           Finding 1: Skill utility depends on the fit between sup-
As Table 3 shows, Benchmark Skills improve the overall pass rate in          plied procedures and the target model–harness configu-
all nine configurations, with gains of 4.60–19.54 percentage points          ration’s ability to execute and adapt them. Recommended
over No-Skill. The same Skills also widen the performance gap be-            procedures can become an execution burden, even on tasks the
tween GPT and Qwen. Under the same harness, GPT already has a                configuration can solve without Skills.
higher No-Skill pass rate and obtains a Skill gain 3.45–8.43 percent-
age points larger than Qwen’s. Under OpenCode, GPT and Qwen
                                                                        7
                                                                                                                                            Cheng et al.



        GPT + Codex                                                                                                                         +100
    GPT + OpenClaw
    GPT + OpenCode
   DeepSeek + Codex
DeepSeek + OpenClaw                                                                                                             Gain (pp)   0
DeepSeek + OpenCode
      Qwen + Codex
   Qwen + OpenClaw
   Qwen + OpenCode                                                                                                                          -100
                                        Gains & losses                      Gains, no losses        Losses only Unchanged
                                             (32)                                (32)                   (8)        (15)

Figure 2: Task-level gains over No-Skill from the same Benchmark Skills across nine configurations. Rows and columns
represent configurations and tasks, respectively. Tasks are grouped by gains and losses across configurations, with group sizes
in parentheses.

      Table 4: Pass rates (%) by original relevance rank.                       Table 5: Pass rates (%) and reranking gains over M1.

                           Benchmark-                                                                          Benchmark-
  Configuration No-Skill      Skill     M1    M2    M3    M4    M5           Configuration          No-Skill      Skill     M1 MR1 Gain (pp)
  GPT +                                                                      GPT + Codex               36.23        49.28 42.03 46.38            +4.35
  Codex            36.23        49.28 42.03 40.58 43.48 37.68 37.68          DeepSeek + OpenClaw       28.99        44.93 40.58 44.93            +4.35
  DeepSeek +
                                                                             Qwen + OpenCode           17.39        18.84 14.49 20.29            +5.80
  OpenClaw         28.99        44.93 40.58 39.13 37.68 42.03 36.23
  Qwen +
  OpenCode         17.39        18.84 14.49 20.29 14.49 15.94 17.39
                                                                               A candidate can match the task topic while leaving key opera-
                                                                            tions for the agent to supply. The original first choice for lab-unit-
4.2    RQ2: Utility Differences among Skills                                harmonization, M1 (medical-unit-converter), provides medi-
       Targeting the Same Capability                                        cal unit conversion, but its interface requires known source and
                                                                            target units. The task also requires removing incomplete records,
We first compare the utility of alternative Skills for the same task,       normalizing scientific notation and decimal formats, and using
then examine whether operation support improves candidate se-               physiological ranges to identify values requiring conversion. Using
lection, and finally relate Skill content and observed execution to         M1 still leaves the agent to implement unit identification and ad-
authoring practices associated with utility differences.                    ditional cleaning steps, and operational gaps of this kind are not
4.2.1 Utility Differences among Alternative Skills. Relevant Skills         fully reflected in the overall relevance ranking. Candidate selection
for the same task do not provide equivalent downstream utility.             also needs to distinguish the support provided from the steps the
Among the 69 comparison groups formed by 23 tasks and three                 agent must supply.
configurations, 27 (39.13%) have different pass rates across the five
marketplace candidates. Table 4 aggregates candidate pass rates by            Finding 2a: Relevance ranking overlooks Skills with
original relevance rank M1–M5 and shows that candidates selected              higher downstream utility. Highly ranked candidates can
for relevance can still yield losses. Under Qwen + OpenCode, M1,              match the task topic while leaving operations for the agent to
M3, and M4 have lower overall pass rates than No-Skill, only M2               implement.
exceeds it, and M5 ties it. Relevance to a task does not guarantee
an improvement in task performance.                                         4.2.2 Utility Gains from Atomic-operation Reranking. Reranking
   Higher relevance also need not translate into larger gains. In 16        by atomic operation support improves the overall utility of the first-
of the 69 comparison groups (23.19%), the first-choice candidate            choice Skills in all three configurations. MR1, the first choice after
M1 has a lower pass rate than at least one lower-ranked candidate.          reranking, improves pass rates over the original first choice M1 by
When aggregated by rank, the highest-performing marketplace                 4.35, 4.35, and 5.80 percentage points under GPT + Codex, DeepSeek
groups are M3 (GPT + Codex), M4 (DeepSeek + OpenClaw), and                  + OpenClaw, and Qwen + OpenCode, respectively (Table 5). Under
M2 (Qwen + OpenCode). Overall relevance ranking misses utility              Qwen + OpenCode, the first-choice pass rate rises from 14.49% to
differences of this kind, leaving more useful candidates below the          20.29%, turning a loss relative to No-Skill into a gain. The candidate
first choice.                                                               set, Skill content, and execution records remain unchanged. This
                                                                            support information complements overall relevance judgments in
                                                                            identifying Skills with higher downstream utility.
                                                                        8
An Empirical Study of Agent Skills’ Downstream Utility


   Atomic operation matching distinguishes the specific support               Table 6: Five-stage Skill authoring framework with 17 prac-
candidates provide and the prerequisites for using it. The score in           tices.
Section 3.5.2 accounts for directly usable support, support requiring
additional substantive logic, absent support, and constraint conflicts,        PREPARATION 4 practices
relating candidate scores to individual task requirements. On lab-             P1 Define Applicability          State the supported tasks, objects, and conditions,
                                                                                   Boundaries                   including cases in which the Skill does not apply.
unit-harmonization, MR1 is the original M2 (clinical-data-
                                                                               P2 Link References to Operations At each operation that needs a reference, specify its
cleaner). Whereas M1’s conversion interface requires known                                                      location, when to consult it, and how to use it.
source and target units, M2 provides unit-standardization guid-                P3 Specify Environment           List required tools, versions, and environment
                                                                                  Requirements                  conditions, with readiness checks and setup steps.
ance, a drop strategy for removing incomplete rows, operations
                                                                               P4 Specify Access Requirements State authentication methods and required
for detecting outliers using clinical thresholds, and reference-                                                permissions, and explain how to confirm resource
range checks. These provisions address the required cleaning and                                                access.
anomaly-detection steps beyond conversion between known units.                 ADAPTATION 3 practices
Although both candidates concern medical unit processing, they                 A1 Explain Selection Criteria   Explain which task conditions justify each method
differ in the operations supported and the steps left for the agent                                            or parameter choice.
                                                                               A2 Define Data Semantics        Define input and output meanings, including units,
to supply.                                                                                                     conventions, mappings, missing-value rules, and
   Execution trajectories further show how this support enters task                                            their basis.
processing. In one successful GPT + Codex run with M2, the agent               A3 Mark Replaceable Example     Mark values to replace and structures to retain
                                                                                   Parameters                  when adapting examples or templates.
reads the Skill’s threshold reference file, removes incomplete rows,
                                                                               IMPLEMENTATION 4 practices
converts numeric formats, and processes units for each feature. It
also checks output formats, missing values, and numeric ranges.                I1 Provide Referenced Resources Include referenced scripts and resources or provide
                                                                                                               a valid way to obtain them; verify their locations.
This run links the candidate’s reference resources to concrete pro-            I2 Document Resource            Provide executable invocation instructions, required
cessing steps, showing how operation support is used during execu-                Invocation                   arguments, input formats, and expected outputs.
tion. Together with the overall reranking gains, these observations            I3 Specify Operation            State necessary ordering and explain how
                                                                                  Dependencies                 intermediate files, data, or states pass to later
suggest that Skill utility depends not only on relevance to the task                                           operations.
but also on usable support for its required operations.                        I4 Preserve Outcomes Across     Define the results and constraints that alternative
                                                                                  Alternatives                 methods must preserve, including any additional
                                                                                                               steps required.
  Finding 2b: Selecting Skills by their support for required
                                                                               VERIFICATION 3 practices
  operations improves downstream utility. Within the same
  candidate sets, atomic-operation reranking raises first-choice               V1 Define Acceptance Criteria    For each key requirement, identify what to check
                                                                                                                and the criteria for passing.
  pass rates by 4.35–5.80 percentage points over relevance rank-               V2 Validate Final Deliverables   Identify the actual deliverable and require checks of
  ing.                                                                                                          its contents and final state.
                                                                               V3 Specify Revalidation Triggers Specify which changes invalidate earlier checks and
                                                                                                                which results must be checked again.
4.2.3 Utility-Grounded Authoring Practices. Beyond task relevance              CORRECTION 3 practices
and operation matching, downstream utility also relates to how                 C1 Explain Diagnosis and         Explain how to diagnose relevant failures and
Skill content specifies conditions of use, execution procedures, and               Recovery                     which corrective actions to take.
required outcomes. We organize the authoring requirements identi-              C2 Define Retry Boundaries       State what must change before retrying and when
                                                                                                                to stop or switch methods.
fied through content and execution analysis into the 17 practices in           C3 Preserve Justified Acceptance Preserve justified acceptance requirements during
Table 6. The framework groups practices into five stages by their                 Criteria                      repair; revise them only with evidence that they are
primary use. Each applies to the relevant operations or resources.                                              incorrect or inapplicable.

   Preparation and Adaptation address the conditions under which
Skill support can be used for the current task. Preparation specifies
                                                                              pass between operations and which outcomes and constraints al-
applicability boundaries, reference use, and environment and access
                                                                              ternative methods must preserve (I3–I4). These practices address
prerequisites (P1–P4), helping the agent assess applicability and
                                                                              the executability of operation support, guiding resource invocation,
prepare for use. Adaptation connects general guidance to the task
                                                                              step coordination, and method substitution while reducing what
by explaining method and parameter choices, input and output
                                                                              the agent must supply to turn capability descriptions into concrete
semantics, and the parts of examples that require replacement (A1–
                                                                              actions.
A3). These requirements explain how relevant capabilities can be
                                                                                 Verification and Correction address whether execution results
used in the current task, addressing execution gaps left by unclear
                                                                              meet task requirements and how to proceed when execution is
prerequisites or insufficient task adaptation.
                                                                              blocked. Verification specifies acceptance criteria, the actual de-
   Implementation concerns whether Skill content translates its
                                                                              liverable, and conditions for revalidation after changes (V1–V3),
stated capabilities into concrete operations. Beyond naming scripts
                                                                              so that checks cover the final delivery state. Correction explains
or describing tools, content needs to provide accessible resources
                                                                              diagnosis and recovery, defines when to retry or switch methods,
and explicit invocation instructions, including required parameters,
                                                                              and preserves justified acceptance requirements during repair (C1–
input formats, and expected outputs (I1–I2). For procedures involv-
                                                                              C3). Together, these practices connect operation completion, result
ing multiple steps, it should explain how intermediate data or states
                                                                              checking, and failure handling to the delivery of results that meet
                                                                              task requirements, enabling Skill support to contribute to task gains.
                                                                          9
                                                                                                                                          Cheng et al.



  Finding 2c: Skill authoring for utility links executable                      Table 7: Pass rates (%) under alternative organizations of the
  procedures to recovery and checks on the final deliver-                       same Skill set.
  able. The identified practices emphasize rechecking results after
  changes and preserving justified acceptance criteria during re-                                                                 Stage Dependency
  pair.                                                                         Configuration         No-Skill   Flat    Sequence Plan     DAG
                                                                                GPT + Codex             44.72    52.03    52.85   55.28    58.54
4.3    RQ3: Effects of Multi-Skill Organization on                              DeepSeek + OpenClaw     34.96    39.84    47.97   51.22    51.22
                                                                                Qwen + OpenCode         11.38    21.14    21.95   25.20    27.64
       Utility
The downstream utility of the same Skills varies with their organi-
zation, with schemes specifying stage objectives or artifact depen-              Finding 3: Organizing the same Skills around stage objec-
dencies outperforming order alone. As Table 7 shows, Sequence,                   tives or artifact dependencies yields greater utility than
Stage Plan, and Dependency DAG all achieve higher overall pass                   specifying use order alone. Intermediate artifacts let agents
rates than Flat in all three configurations, while Stage Plan and                check results and carry corrections through to the final deliver-
DAG also outperform Sequence. DAG improves over Flat by 6.50,                    able.
11.38, and 6.50 percentage points under GPT + Codex, DeepSeek
+ OpenClaw, and Qwen + OpenCode, respectively, achieving the                    5 Discussion
highest or tied-highest overall pass rate. All conditions provide the
same Skills and supporting resources. Organizing their use thus
                                                                                5.1 Addressing the Study Challenges
yields additional gains, whose magnitude varies across organization             Our study addresses both challenges through comparisons of real-
schemes.                                                                        world Skills and analysis of their actual use. For Challenge 1, we
   DAG’s additional gains over Stage Plan occur mainly among                    compare relevant published alternatives on the same tasks under
tasks supplied with five or six Skills. The two schemes have identical          common configurations, retain their original instructions and re-
overall pass rates in the three-Skill group for GPT and Qwen and                sources, and examine the same Skills across configurations and
differ by only 1.67 percentage points for DeepSeek (Figure 3). In               organization strategies. These comparisons ground the 17 author-
the four-Skill group, their pass rates are identical across all three           ing practices in observed content and execution differences. For
configurations. In contrast, across the 11 tasks supplied with five             example, the unit-harmonization comparison reveals different sup-
or six Skills, DAG improves over Stage Plan by 12.12, 3.03, and 9.09            port for identifying units and cleaning records despite both can-
percentage points in the three configurations, respectively. In this            didates matching the task topic. Comparing the support actually
group, Stage Plan improves over Flat by 15.15–18.18 percentage                  available helps identify concrete requirements that a topic-level
points and DAG by 21.21–27.27 points, both exceeding their gains in             assessment would miss. For Challenge 2, we jointly examine Skill
the combined three- and four-Skill group under the corresponding                content, execution traces, and final artifacts to distinguish guid-
configuration. Stage Plan benefits this task group, while the DAG               ance agents follow, skip, or adapt from operations they supply
scheme yields further gains.                                                    themselves. LLM-assisted analysis and author review connect these
   Execution trajectories show that intermediate artifacts specified            observations to task outcomes, providing evidence for interpret-
in organization instructions serve both to connect operations and to            ing utility differences without treating the presence of guidance
support checks and revisions. For example, jpg-ocr-stat requires                as proof of its use. Reviewing alternative explanations and cases
extracting dates and total amounts from receipts and generating                 with smaller or no outcome differences also helps clarify the scope
a workbook. Stage Plan assigns OCR and field extraction to one                  of the inferred practices. These comparisons support empirical in-
stage and workbook generation to another. DAG instead requires                  terpretations, while the effects of individual content requirements
saving the OCR text produced using image-ocr, then extracting                   need controlled validation.
and saving structured fields for subsequent workbook generation
using xlsx. GPT + Codex passes 0/3 runs under Flat, Sequence, and               5.2   Implications for Skill Development and
Stage Plan, but 3/3 under DAG. In one successful DAG run, the                         Research
agent inspects the extracted fields, reads the OCR text for the corre-          Skill Development and Reuse. RQ1 and RQ2 motivate making
sponding receipts, then reruns field extraction, updates the field file,        operation support, prerequisites, and evaluated configurations ex-
and rebuilds the workbook. The OCR text preserves the source of                 plicit when publishing Skills. This information can guide candidate
the fields, while the field file connects extraction to workbook gen-           selection, while the authoring framework supports adaptation that
eration. The agent can revisit these intermediate results and carry             preserves task requirements and checks final artifacts. Building
revisions through to the final deliverable. These artifacts support             on prior work on Skill quality and adaptation [2, 3], the practices
both cross-Skill result transfer and correction before delivery.                can inform review tools and revision suggestions. Representative
                                                                                tasks can also support regression checks when Skill content or
                                                                                execution configurations change. For authors, this means making
                                                                                clear which methods can change, which task requirements remain
                                                                                binding, and which checks must be repeated after a revision. For
                                                                                adopters, candidate descriptions could distinguish directly usable
                                                                                support from operations requiring additional logic. Recording the
                                                                           10
An Empirical Study of Agent Skills’ Downstream Utility




                                                 Figure 3: Pass rates by the number of supplied Skills.


tasks and configurations used for validation would further help                 6    Threats to Validity
users judge whether reported gains apply to their setting and decide            Construct Validity. We use the original task verifiers to compare
what to retest before deployment.                                               pass rates under consistent acceptance criteria, and examine execu-
Harness Design and Automation. Our findings motivate harness                    tion trajectories and final artifacts to assess how Skill content is used.
support that connects candidate assessment, execution, and multi-               This measure captures downstream utility in terms of task comple-
Skill coordination. Tools could identify unsupported operations,                tion, leaving partial completion and execution cost outside its scope.
check prerequisites, and track which guidance agents use. RQ3 fur-              Atomic operation-based reranking uses common operation repre-
ther suggests deriving stage objectives and artifact dependencies,              sentations, support labels, and scoring rules, with utility evaluated
retaining intermediate results, and flagging downstream operations              through candidates’ actual execution outcomes. LLM-based oper-
or checks affected by changes. Automating these capabilities would              ation extraction and support judgments use source evidence but
connect planning with recovery and revision, while requiring evalu-             may still introduce annotation errors that affect candidate rankings.
ation of the correctness and cost of automatically generated organi-            The scores assigned to support labels are heuristic choices. Differ-
zation instructions. The organization results suggest that such tools           ent label scores or operation granularities could change candidate
need to represent both the results passed between Skills and the                rankings and the resulting selection gains.
conditions for checking them. When an upstream artifact changes,                Internal Validity. Each run starts from a fresh environment, and
its consumers may need to rerun and earlier checks may become                   we compare conditions on the same task under the same configu-
invalid. A harness could track these relationships and retain source            ration, which reduces interference from residual state and config-
artifacts for inspection. Our manually constructed organization                 uration differences. Skill conditions provide both content and an
schemes provide a starting point for studying automatic inference               explicit request to consult and use it, whereas No-Skill provides
of these dependencies and their maintenance during execution.                   neither. Gains relative to No-Skill therefore reflect this combined
Evaluation and Generalization. The authoring practices pro-                     setting. RQ2 retains candidates’ original content and resources and
vide concrete variables for controlled experiments on individual                compares content with execution evidence to identify authoring
content changes and their interactions. Combining pass rates with               features associated with utility. Because candidate attributes may
evidence of guidance use can help explain their effects, following              vary together, these insights concern associations observed during
the process perspective of Skill-Use [12]. Further evaluation can               reuse. RQ3 retains the same available Skill set, with organization
test transfer across tasks, configurations, and Skill combinations,             instructions constructed solely from task descriptions and the cor-
including selection and interference in larger libraries [10]. Ex-              responding Skills and reviewed by another author. Skill-use order,
ecution time, token use, and maintenance effort can help assess                 stage objectives, and artifact handoffs still involve author choices,
whether the gains justify adoption costs. Experiments can vary                  and we therefore interpret gains at the level of complete organiza-
recovery guidance, acceptance criteria, and revalidation triggers               tion schemes.
separately, then test their combinations to identify interactions.              External Validity. The study covers 87 tasks across eight domains,
Recording whether agents read and act on the revised instructions               three models, and three harnesses, and draws candidate Skills from
can help distinguish limited adoption from ineffective guidance.                snapshots of two public platforms to compare utility across tasks
Independent task sets are also needed to evaluate the stability of              and configurations. Corpus filters focus on English-language Skills
operation-support reranking. Together, these evaluations can clar-              with complete content and some evidence of adoption. RQ2 and RQ3
ify when richer Skill content or more explicit organization is worth            use 23 and 41 tasks, respectively, under the selected configuration
its additional execution and maintenance cost.                                  for each model. RQ2 candidates are restricted to the top five Skills
                                                                                retrieved for each task. Generalization to other languages, newly
                                                                                published or less widely adopted Skills, open-ended workflows, and
                                                                                other configurations requires further study.
                                                                           11
                                                                                                                                                                         Cheng et al.


Conclusion Validity. We repeat each condition three times, aver-                                [9] Tingxu Han, Yi Zhang, Wei Song, Chunrong Fang, Zhenyu Chen, and Youcheng
age outcomes within each task, and then average equally across                                      Sun. 2026. Do Agent Skills Actually Help in Real-World Software Engineering.
                                                                                                    arXiv preprint arXiv:2603.15401 (2026).
tasks to reduce the influence of individual runs on aggregate com-                             [10] Zisu Huang, Jingwen Xu, Yifan Yang, Ziyang Gong, Qihao Yang, Muzhao Tian,
parisons. With only three repetitions per task and condition, task-                                 Xiaohua Wang, Changze Lv, Xuemei Gao, Qi Dai, et al. 2026. From raw experience
                                                                                                    to skill consumption: A systematic study of model-generated agent skills. arXiv
level pass rates have limited resolution and remain sensitive to                                    preprint arXiv:2605.23899 (2026).
execution randomness [59]. RQ2 compares gains before and af-                                   [11] Weihang Su, Jianming Long, Qingyao Ai, Qiaozhi He, Yichen Tang, Changyue
ter reranking using the same candidate set and existing execution                                   Wang, Yiteng Tu, Yingbo Wang, and Yiqun Liu. 2026. Skill retrieval augmentation
                                                                                                    for agentic ai. arXiv preprint arXiv:2604.24594 (2026).
records, focusing the comparison on changes in selection order.                                [12] Jinyi Han, Yuanjian Xu, Ying Liao, Xinyi Wang, Zishang Jiang, Zixiang Di,
Because the reranking method was motivated by observations on                                       Fanyang Lu, Zhichao Hu, and Yanghua Xiao. 2026. Skill-Use: Can LLMs Actually
the current task set, the stability of its gains requires evaluation                                Use Skills in Agentic Harnesses? arXiv preprint arXiv:2608.04828 (2026).
                                                                                               [13] Le Chen, Erhu Feng, Yubin Xia, and Haibo Chen. 2026. Skvm: Revisiting lan-
on independent tasks. RQ3 examines organization gains by sup-                                       guage vm for skills across heterogenous llms and harnesses. arXiv preprint
plied Skill count. The five- and six-Skill groups contain six and                                   arXiv:2604.03088 (2026).
                                                                                               [14] Hao Li, Chunjiang Mu, Jianhao Chen, Siyue Ren, Zhiyao Cui, Yiqun Zhang, Lei
five tasks, respectively, so group differences may also reflect task                                Bai, and Shuyue Hu. 2026. Organizing, orchestrating, and benchmarking agent
composition.                                                                                        skills at ecosystem scale. arXiv preprint arXiv:2603.02176 (2026).
                                                                                               [15] Tianle Xia, Lingxiang Hu, Yiding Sun, Ming Xu, Lan Xu, Siying Wang, Wei Xu,
                                                                                                    and Jie Jiang. 2026. Grasp: Graph-structured skill compositions for llm agents.
7    Conclusion                                                                                     arXiv preprint arXiv:2604.17870 (2026).
We study the downstream utility of Agent Skills on 87 SkillsBench                              [16] Qiliang Liang, Hansi Wang, Zhong Liang, and Yang Liu. 2026. From skill text to
                                                                                                    skill structure: The scheduling-structural-logical representation for agent skills.
tasks, combining controlled execution with comparisons of Skill                                     arXiv preprint arXiv:2604.24026 (2026).
content and analysis of execution trajectories. The utility of the                             [17] claude-plugins.dev [n. d.]. Claude Code Plugins & Agent Skills—Community
same Skills varies across model–harness configurations, and rel-                                    Registry. https://claude-plugins.dev/ Accessed 2026-09-26.
                                                                                               [18] OpenClaw. [n. d.]. ClawHub—Public Skill Registry.            https://github.com/
evance rankings do not fully reflect candidate utility. Reranking                                   openclaw/clawhub Accessed 2026-09-26.
by task-operation support improves first-choice pass rates across                              [19] Per Runeson and Martin Höst. 2009. Guidelines for conducting and reporting
                                                                                                    case study research in software engineering. Empirical software engineering 14,
the three evaluated configurations. With the Skill set unchanged,                                   2 (2009), 131–164.
schemes specifying stage objectives or artifact dependencies                                   [20] Daniela S Cruzes and Tore Dyba. 2011. Recommended steps for thematic syn-
achieve higher overall pass rates than specifying order alone.                                      thesis in software engineering. In 2011 international symposium on empirical
                                                                                                    software engineering and measurement. IEEE, 275–284.
Content and trajectory comparisons provide case evidence for                                   [21] Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli,
authoring practices concerning deliverable verification, revalida-                                  Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. 2023.
tion after changes, and dependency recovery, organized within                                       Toolformer: Language models can teach themselves to use tools. In Advances in
                                                                                                    Neural Information Processing Systems, Vol. 36. 68539–68551.
a five-stage Skill authoring framework. These findings link Skill                              [22] Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan Yan, Yaxi Lu, Yankai Lin, Xin
content, actual use, and task outcomes, informing decisions about                                   Cong, Xiangru Tang, Bill Qian, et al. 2024. Toolllm: Facilitating large language
                                                                                                    models to master 16000+ real-world apis. In International Conference on Learning
Skill authoring, selection, and organization.                                                       Representations, Vol. 2024. 9695–9717.
                                                                                               [23] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R Narasimhan,
Data Availability                                                                                   and Yuan Cao. 2023. ReAct: Synergizing Reasoning and Acting in Language
                                                                                                    Models. In The Eleventh International Conference on Learning Representations.
All materials supporting this study, including experimental data,                                   https://openreview.net/forum?id=WE_vluYUL-X
execution records, analysis scripts, and paper sources, are available                          [24] John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik
                                                                                                    Narasimhan, and Ofir Press. 2024. SWE-agent: Agent-Computer Interfaces
at https://anonymous.4open.science/r/skill_utility-D2C6.                                            Enable Automated Software Engineering. In Advances in Neural Information
                                                                                                    Processing Systems, A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet,
References                                                                                          J. Tomczak, and C. Zhang (Eds.), Vol. 37. Curran Associates, Inc., 50528–50652.
                                                                                                    doi:10.52202/079017-1601
 [1] Anthropic and the Agent Skills Community. 2025. Agent Skills Specification.               [25] Xingyao Wang, Boxuan Li, Yufan Song, Frank F Xu, Xiangru Tang, Mingchen
     https://agentskills.io/specification. Accessed 2026-09-17.                                     Zhuge, Jiayi Pan, Yueqi Song, Bowen Li, Jaskirat Singh, et al. 2025. Openhands:
 [2] Xinjian Wu, Jingzhi Gong, Gunel Jahangirova, Zhenpeng Chen, and Jie M Zhang.                   An open platform for ai software developers as generalist agents. In International
     2026. An Empirical Study of Downstream Adaptation for Agent Skills. arXiv                      Conference on Learning Representations, Vol. 2025. 65882–65919.
     preprint arXiv:2607.03238 (2026).                                                         [26] OpenAI. 2026. Codex CLI. https://github.com/openai/codex Accessed 2026-09-
 [3] David Boram Hong, Aaron Imani, and Iftekhar Ahmed. 2026. From Anatomy                          24.
     to Smells: An Empirical Study of SKILL. md in Agent Skills. arXiv preprint                [27] OpenCode. 2026. OpenCode Documentation. https://opencode.ai/docs/ Accessed
     arXiv:2607.01456 (2026).                                                                       2026-09-24.
 [4] Yi Liu, Weizhe Wang, Ruitao Feng, Yao Zhang, Guangquan Xu, Gelei Deng,                    [28] OpenClaw. [n. d.]. OpenClaw Documentation. https://docs.openclaw.ai/. Ac-
     Yuekang Li, and Leo Zhang. 2026. Agent skills in the wild: An empirical study                  cessed 2026-09-17.
     of security vulnerabilities at scale. arXiv preprint arXiv:2601.10338 (2026).             [29] Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and
 [5] George Ling, Shanshan Zhong, and Richard Huang. 2026. Agent skills: A data-                    Shunyu Yao. 2023. Reflexion: Language agents with verbal reinforcement learn-
     driven analysis of claude skills for extending large language model functionality.             ing. In Advances in Neural Information Processing Systems, Vol. 36. 8634–8652.
     arXiv preprint arXiv:2602.08004 (2026).                                                   [30] Peng Xia, Jianwen Chen, Hanyang Wang, Jiaqi Liu, Kaide Zeng, Yu Wang, Siwei
 [6] Yuan Liang, Ruobin Zhong, Haoming Xu, Chen Jiang, Yi Zhong, Runnan Fang,                       Han, Yiyang Zhou, Xujiang Zhao, Haifeng Chen, et al. 2026. Skillrl: Evolving
     Jia-Chen Gu, Shumin Deng, Yunzhi Yao, Mengru Wang, et al. 2026. Skillnet:                      agents via recursive skill-augmented reinforcement learning. arXiv preprint
     Create, evaluate, and connect ai skills. arXiv preprint arXiv:2603.04448 (2026).               arXiv:2602.08234 (2026).
 [7] Wei-Jung Huang. 2026. Do LLM-Generated Skills Make Better AI Data Scien-                  [31] Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, and Gao
     tists? A Component Ablation Across Data-Science Workflows. arXiv preprint                      Huang. 2024. Expel: Llm agents are experiential learners. In Proceedings of the
     arXiv:2607.07504 (2026).                                                                       AAAI Conference on Artificial Intelligence, Vol. 38. 19632–19642.
 [8] Xiangyi Li, Yimin Liu, Wenbo Chen, Bingran You, Zonglin Di, Yifeng He, Sheng-             [32] G Wang, Y Xie, Y Jiang, A Mandlekar, C Xiao, Y Zhu, L Fan, and AV Anandkumar.
     han Zheng, Kyoung Whan Choe, Jiankai Sun, Shuyi Wang, et al. 2026. SkillsBench:                2023. An open-ended embodied agent with large language models. arXiv preprint
     Benchmarking how well agent skills work across diverse tasks. arXiv preprint                   arxiv:2305.16291 (2023).
     arXiv:2602.12670 (2026).                                                                  [33] Zora Zhiruo Wang, Apurva Gandhi, Graham Neubig, and Daniel Fried. 2025.
                                                                                                    Inducing programmatic skills for agentic tasks. arXiv preprint arXiv:2504.06821.
                                                                                          12
An Empirical Study of Agent Skills’ Downstream Utility


[34] Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig. 2025. Agent                     //openreview.net/forum?id=uQ2FUoFjnF
     Workflow Memory. In Forty-second International Conference on Machine Learning.             [58] Zhaoyang Liu, Zeqiang Lai, Zhangwei Gao, Erfei Cui, Ziheng Li, Xizhou Zhu,
     https://openreview.net/forum?id=NTAhi2JEEE                                                      Lewei Lu, Qifeng Chen, Yu Qiao, Jifeng Dai, et al. 2024. Controlllm: Augment
[35] Zhengliang Shi, Yuhan Wang, Lingyong Yan, Pengjie Ren, Shuaiqiang Wang,                         language models with tools by searching on graphs. In European conference on
     Dawei Yin, and Zhaochun Ren. 2025. Retrieval models aren’t tool-savvy: Bench-                   computer vision. Springer, 89–105.
     marking tool retrieval for large language models. In Findings of the Association           [59] Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. 2024. 𝜏 -
     for Computational Linguistics: ACL 2025. 24497–24524.                                           bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains.
[36] Xuan Lu, Haohang Huang, Rui Meng, Yaohui Jin, Wenjun Zeng, and Xiaoyu                           arXiv preprint arXiv:2406.12045 (2024).
     Shen. 2026. Tools are under-documented: Simple document expansion boosts
     tool retrieval. In International Conference on Learning Representations, Vol. 2026.
     141631–141653.
[37] Ryangkyung Kang, Hongcheol Cho, and Youngeun Kim. 2026. SkillRet: A large-
     scale benchmark for skill retrieval in LLM agents. arXiv preprint arXiv:2605.05726
     (2026).
[38] YanZhao Zheng, ZhenTao Zhang, Chao Ma, YuanQiang Yu, JiHuai Zhu, Yong Wu,
     Tianze Xu, Baohua Dong, Hangcheng Zhu, Ruohui Huang, et al. 2026. Skillrouter:
     Skill routing for llm agents at scale. arXiv preprint arXiv:2603.22455 (2026).
[39] Yipeng Ouyang, Yi Xiao, Yuhao Gu, and Xianwei Zhang. 2026. Skcc: Portable
     and secure skill compilation for cross-framework llm agents. arXiv preprint
     arXiv:2605.03353 (2026).
[40] Kun Zeng, Yu Huo, Siyu Zhang, Zi Ye, Yuecheng Zhuo, Haoyue Liu, Yuquan Lu,
     Junhao Wen, and Xiaoying Tang. 2026. Group of skills: Group-structured skill
     retrieval for agent skill libraries. arXiv preprint arXiv:2605.06978 (2026).
[41] Dawei Liu, Zongxia Li, Hongyang Du, Xiyang Wu, Shihang Gui, Yongbei Kuang,
     and Lichao Sun. 2026. Graph-of-Skills: Dependency-Aware Structural Retrieval
     for Massive Agent Skills. arXiv preprint arXiv:2604.05333 (2026).
[42] Tong Bai, Zhenglin Wan, Pengfei Zhou, Xingrui Yu, Yang You, and Ivor W Tsang.
     2026. SkillDAG: Self-Evolving Typed Skill Graphs for LLM Skill Selection at
     Scale.
[43] Yixuan Wang, Yiyang Zhou, Yiming Liang, Congyu Zhang, Fuxiao Liu, Jiawei
     Zhou, and Huaxiu Yao. 2026. Not All Skills Help: Measuring and Repairing Agent
     Knowledge. arXiv preprint arXiv:2606.15390 (2026).
[44] Yudong Gao, Zongjie Li, Yuanyuan Yuan, Zimo Ji, Pingchuan Ma, and Shuai
     Wang. 2026. Skillreducer: Optimizing llm agent skills for token efficiency. arXiv
     preprint arXiv:2603.29919 (2026).
[45] Jingzhi Gong, Ruizhen Gu, Zhiwei Fei, Yazhuo Cao, Lukas Twist, Alina Geiger,
     Shuo Han, Dominik Sobania, Federica Sarro, and Jie M Zhang. 2026. Skillmoo:
     Multi-objective optimization of agent skills for software engineering. arXiv
     preprint arXiv:2604.09297 (2026).
[46] SkillsBench Contributors. 2026. SkillsBench Task Directory. https://github.com/
     benchflow-ai/skillsbench/tree/main/tasks. Accessed 2026-09-20.
[47] OpenAI. 2026. GPT-5.5 Model. https://developers.openai.com/api/docs/models/
     gpt-5.5 Accessed 2026-09-24.
[48] DeepSeek. 2026. DeepSeek-V4-Flash Model Card. https://huggingface.co/
     deepseek-ai/DeepSeek-V4-Flash Accessed 2026-09-24.
[49] Qwen Team. 2026. Qwen3.5-27B Model Card. https://huggingface.co/Qwen/
     Qwen3.5-27B Accessed 2026-09-24.
[50] Stephen Robertson and Hugo Zaragoza. 2009. The probabilistic relevance frame-
     work: BM25 and beyond. Foundations and trends® in information retrieval 4, 1-2
     (2009), 1–174.
[51] Weiwei Sun, Lingyong Yan, Xinyu Ma, Shuaiqiang Wang, Pengjie Ren, Zhumin
     Chen, Dawei Yin, and Zhaochun Ren. 2023. Is ChatGPT good at search? inves-
     tigating large language models as re-ranking agents. In Proceedings of the 2023
     conference on empirical methods in natural language processing. 14918–14937.
[52] Toufique Ahmed, Premkumar Devanbu, Christoph Treude, and Michael Pradel.
     2025. Can LLMs Replace Manual Annotation of Software Engineering Artifacts?.
     In 2025 IEEE/ACM 22nd International Conference on Mining Software Repositories
     (MSR). 526–538. doi:10.1109/MSR66628.2025.00086
[53] Ruiqi Wang, Jiyu Guo, Cuiyun Gao, Guodong Fan, Chun Yong Chong, and Xin
     Xia. 2025. Can llms replace human evaluators? an empirical study of llm-as-a-
     judge in software engineering. Proceedings of the ACM on Software Engineering
     2, ISSTA (2025), 1955–1977.
[54] Haotian Sun, Yuchen Zhuang, Lingkai Kong, Bo Dai, and Chao Zhang. 2023.
     Adaplanner: Adaptive planning from feedback with language models. In Advances
     in Neural Information Processing Systems, Vol. 36. 58202–58245.
[55] Lei Wang, Wanyu Xu, Yihuai Lan, Zhiqiang Hu, Yunshi Lan, Roy Ka-Wei Lee,
     and Ee-Peng Lim. 2023. Plan-and-solve prompting: Improving zero-shot chain-
     of-thought reasoning by large language models. In Proceedings of the 61st annual
     meeting of the association for computational linguistics (volume 1: Long papers).
     2609–2634.
[56] Ishika Singh, Valts Blukis, Arsalan Mousavian, Ankit Goyal, Danfei Xu, Jonathan
     Tremblay, Dieter Fox, Jesse Thomason, and Animesh Garg. 2023. ProgPrompt:
     Generating Situated Robot Task Plans using Large Language Models. In 2023
     IEEE International Conference on Robotics and Automation (ICRA). 11523–11530.
     doi:10.1109/ICRA48891.2023.10161317
[57] Sehoon Kim, Suhong Moon, Ryan Tabrizi, Nicholas Lee, Michael W. Mahoney,
     Kurt Keutzer, and Amir Gholami. 2024. An LLM Compiler for Parallel Function
     Calling. In Forty-first International Conference on Machine Learning. https:
                                                                                           13

