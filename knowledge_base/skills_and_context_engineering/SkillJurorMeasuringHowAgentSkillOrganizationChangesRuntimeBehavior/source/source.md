PDF: https://arxiv.org/abs/2606.11543v1 (source.pdf not copied: 2302420 bytes > 2 MB limit)
# SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior
Source: https://arxiv.org/abs/2606.11543v1
Kind: pdf
Fetched: 2026-10-19T08:41:30.810241+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                         SkillJuror



                                                     SkillJuror: Measuring How Agent Skill
                                                    Organization Changes Runtime Behavior
                                                             Zhiyu Chen1,2,† , Zihan Guo2,3,† , Bo Huang2,4 , Bingwei Lu4 ,
                                                                Jianghao Lin4∗ , Yuanjian Zhou2∗ , Weinan Zhang2,4∗
                                                                      1
                                                                        Tongji University 2 Shanghai Innovation Institute
                                                                 3
                                                                     Sun Yat-sen University 4 Shanghai Jiao Tong University
                                                                         †
                                                                           Equal contribution. ∗ Corresponding author.
                                                         2354271@tongji.edu.cn, guozh29@mail2.sysu.edu.cn, wnzhang@sjtu.edu.cn




arXiv:2606.11543v1 [cs.AI] 10 Jun 2026
                                                                                       Abstract

                                                   Agent Skills augment large language model (LLM) agents with procedural knowl-
                                                   edge at inference time, but current benchmarks rarely distinguish what a Skill says
                                                   from how it is organized. We study this distinction through Progressive Disclosure,
                                                   where a concise root file points agents to supporting resources on demand, and com-
                                                   pare it with a normalized flat baseline. We present SkillJuror, a framework for eval-
                                                   uating Skill writing paradigms through semantically controlled variants, matched
                                                   multi-trial evaluations, and trajectory evidence while holding task knowledge fixed.
                                                   In an 82-task SkillsBench study, Progressive Disclosure changes runtime behavior
                                                   before aggregate outcomes: distinct Skill resources touched per trajectory rise from
                                                   1.18 to 3.85, and effective uptake events rise from 1.33 to 3.92. It also yields 17
                                                   additional verifier-passing trials out of 410 matched trials (+4.1%) over the nor-
                                                   malized flat baseline. The benefit is task-dependent. Progressive Disclosure helps
                                                   when supporting resources guide implementation, checking, or repair, but is weaker
                                                   when success hinges on exact output conventions, numerical thresholds, or long
                                                   artifact-generation pipelines. These results show that Skill organization is not mere
                                                   presentation: it can change how agents search and apply procedural knowledge,
                                                   while outcome gains depend on whether the exposed resources are actionable for
                                                   the task. Code is available at https://github.com/zhiyuchen-ai/skill-juror.

                                                   Keywords: Agent Skills, Skill Evaluation, Runtime Analysis, Harness Engineering


                                         1     Introduction

                                         Agent Skills are becoming a practical mechanism for giving LLM agents task-specific procedural
                                         knowledge at inference time. A Skill is a self-contained navigable runtime artifact rather than a
                                         static prompt. An agent reads a root SKILL.md, opens supporting references, inspects templates,
                                         and may invoke helper scripts while working on a task, as described by the specification1 . Since
                                         agents autonomously choose which resources to open and which helpers to invoke, Skill organization
                                         governs runtime trajectories instead of simply formatting documentation.
                                         Once Agent Skills are adopted, an immediate practical question arises: how should they be writ-
                                         ten? Published style guides advocate paradigms like progressive disclosure, modular organization,
                                         and scriptization (Anthropic, 2025). While these recommendations are intuitive, rigorous empirical
                                         validation remains elusive. Existing evidence mostly focuses on adoption, comparing whether Skills
                                         are present, absent, or self-generated, rather than how the same knowledge is organized within a
                                         Skill (Li et al., 2026). Furthermore, natural Skill collections inevitably confound core knowledge
                                             1 https://agentskills.io/specification.




                                                                                            1
SkillJuror




Figure 1: From entangled Skill comparisons to controlled runtime evidence. Natural Skill com-
parisons can vary task knowledge, artifact organization, and runtime behavior simultaneously, making out-
come differences hard to attribute. SkillJuror instead constructs knowledge-matched variants that vary
organization under matched runtime conditions, then pairs verifier outcomes with process evidence for cost,
trajectory shape, and resource uptake.


coverage, individual author styles, and structural organization. Consequently, a better-performing
Skill may owe its advantage to superior organization, to richer task knowledge, or to both.
This attribution gap makes authoring recommendations difficult to evaluate without controlled,
task-knowledge-matched variants. Addressing this challenge is critical because a knowledge-agnostic
organization paradigm, if effective across diverse domains, would suggest that Skill layout can sys-
tematically reshape agent runtime behavior independently of task-specific content coverage. This
would make organization itself a controllable mechanism for guiding how agents retrieve, apply, and
reuse procedural knowledge during execution. Isolating organization from knowledge allows us to
treat structural layout as an experimentally isolated runtime intervention, establishing a scalable
foundation for controlled Skill evaluation.
This paper isolates Skill organization as a controlled intervention at runtime. Our focus is Progressive
Disclosure, the practice of keeping the root file concise and pointing agents to supporting resources
on demand. Holding procedural knowledge constant, this contrast asks whether reorganizing a
flat, self-contained instruction into an on-demand resource bundle changes how the agent behaves.
Progressive Disclosure is therefore a behavioral intervention whose outcome effects may vary by
task. A shorter root may reduce cognitive load at entry and encourage targeted reference access,
while its benefits depend on whether agents access and apply the supporting resources that contain
task-critical knowledge.
We introduce SkillJuror, an evaluation framework that isolates the behavioral and outcome ef-
fects of Skill organization by factoring out interfering variables like knowledge coverage and author
style. To disentangle organization from task knowledge, SkillJuror constructs controlled, seman-
tically matched Skill variants from a shared source while preserving identical knowledge such as
operational obligations, constraints, and helpers. By executing these knowledge-matched pairs un-
der identical, reproducible runtime environments, the framework correlates macro-level pass/fail
outcomes with granular trajectory evidence, such as resource access breadth and Effective Resource
Uptake (ERU). This dual-layered measurement allows us to systematically audit whether and how
a structural layout alteration modifies an agent’s runtime reasoning and execution path.
This work makes three contributions:



                                                    2
SkillJuror


    1. The first controlled evaluation of Agent Skill organization. We are, to our knowledge,
       the first to treat Skill organization as an experimentally isolated runtime variable, comparing
       task-knowledge-matched variants rather than naturally different Skills to decouple content from
       structure.
    2. SkillJuror: a framework for controlled Skill-variant evaluation. We introduce an
       audited construction and matched-runtime evaluation pipeline that preserves task knowledge
       while varying organization, links outcome differences to trajectory-level evidence, and enables
       controlled comparisons of Skill-writing paradigms.
    3. Empirical evidence that organization changes behavior before outcomes. We conduct
       an 82-task Progressive Disclosure study and find large shifts in resource access and effective
       uptake (from 1.33 to 3.92 events per trajectory). While these behavioral changes lead to a
       modest aggregate pass-rate gain (+4.1%), the resulting outcome effects remain highly task-
       dependent.

2     Related Work

2.1     Agent Skills as Runtime Procedural Artifacts

Agent Skills encapsulate reusable procedural knowledge as agent-facing artifacts rather than as one-
off prompts. The Agent Skills specification defines a Skill as a directory centered on a SKILL.md
file, with optional scripts, references, assets, and routing metadata. Anthropic’s guidance further
frames Skills around progressive disclosure: metadata supports selection, the root file provides the
entry point, and supporting resources are loaded on demand (Anthropic, 2025). Recent procedural-
memory work similarly treats skills as runtime units with activation and execution conditions, as
opposed to passively retrieved text (Mi et al., 2026).
This view makes Skill authoring an organization problem. The same task knowledge can be exposed
as a flat instruction bundle or as a concise root with supporting files. Existing specifications describe
such choices as best practices, but they do not empirically test whether organization itself changes
downstream behavior under controlled task semantics.

2.2     From Skill Adoption Benchmarks to Controlled Skill-Variant Comparison

The most closely related work evaluates whether providing Skills helps agents solve tasks. Skills-
Bench (Li et al., 2026) compares no-Skill, curated-Skill, and self-generated-Skill conditions over
verifiable tasks, showing that curated Skills can improve pass rate but that effects are heterogeneous
and self-generated Skills can be ineffective or even harmful. SWE-Skills-Bench extends this adoption
question to repository-based software engineering tasks (Han et al., 2026), while work on larger Skill
libraries shows that failures may arise from trajectory-level Skill-selection errors, not just context
overhead (Song et al., 2026).
Other benchmarks study how Skills are learned, generated, or verified. SkillLearnBench evaluates
continual skill-learning methods (Zhong et al., 2026); SkillGenBench evaluates pipelines that dis-
till executable Skills from repositories or documents (Zhou et al., 2026b); and SkillGen synthesizes
auditable Skills from successful and failed trajectories (Ma et al., 2026). These efforts broaden
the source of Skills, but their unit of analysis remains adoption, acquisition, or generation quality.
SkillJuror instead compares variants of the same task Skill while holding task scope, helper avail-
ability, workflow obligations, and output contracts fixed, shifting the evaluation grain from Skill
availability to controlled Skill-variant comparison.

2.3     Trajectory- and Resource-Aware Agent Evaluation

Agent evaluation has increasingly moved beyond final task success. Outcome-centric benchmarks
and surveys provide scalable pass-rate or reward signals, but they often hide why an agent succeeded


                                                   3
SkillJuror


or failed (Luo et al., 2025). Trajectory-aware benchmarks address this gap by evaluating intermediate
behavior, including tool-use diagnostics, reasoning trajectories, and step-level process quality (He
et al., 2025; Kim et al., 2025; Fan et al., 2026). Cost-aware evaluation further argues that success
should be interpreted together with resource consumption (Erol et al., 2025). To properly isolate
these behavioral factors, contemporary harness engineering serves as a unifying runtime layer to
eliminate uncontrolled environment variation (Zhou et al., 2026a), allowing SkillJuror to hold the
execution substrate strictly invariant for controlled attribution.
Within this controlled framework, SkillJuror uses trajectory evidence to complement verifier out-
comes by showing whether changing Skill layout changes runtime resource access and uptake. To
evaluate nuanced resource-use behaviors within these trajectories, SkillJuror adopts an LLM-as-a-
judge approach (Gu et al., 2024; Shi et al., 2025). This choice is motivated by the need for semantic
judgment when capturing effective resource uptake, allowing us to leverage LLM-assisted labels as
valuable process evidence that programmatic metrics alone would miss.

2.4     Constrained Optimization of Agent-Facing Artifacts

A related line of work automatically improves agent-facing artifacts. Prompt-sensitivity work shows
that even meaning-preserving formatting choices can change model behavior (Sclar et al., 2024),
while prompt optimization searches over instructions, examples, or LM-program components to
maximize validation performance (Zhou et al., 2022; Yang et al., 2024). Skill-level optimization
similarly edits Skill documents using rollout feedback and held-out validation (Yang et al., 2026).
Tool-interface and procedural-memory systems improve how agents call APIs or accumulate reusable
behavior (Schick et al., 2023; Song et al., 2023; Shinn et al., 2023; Zhao et al., 2024; Wang et al.,
2023).
These methods search for better artifacts or accumulate new behavior from experience. SkillJuror
uses transformation differently by constructing controlled counterfactuals for evaluation. This trans-
formation is designed to isolate whether the same task knowledge behaves differently when organized
under a specified writing paradigm. In this paradigm-constrained setting, runtime differences can
be interpreted as effects of organization rather than as unconstrained artifact optimization.

3     Method

3.1     Evaluation Problem

SkillJuror evaluates whether changing a Skill’s organization changes agent behavior while holding
task knowledge fixed. Let T denote the task set, where each task T consists of an instruction, an
initial environment, and a verifier. For each task T and runtime condition c, BT,c denotes the Skill
bundle exposed to the agent. A bundle may contain metadata, a root SKILL.md, executable helpers,
and non-executable support material. The controlled comparison uses only bundles that pass the
same construction protocol and are accepted as preserving task semantics. In the main run, the
primary writing-paradigm contrast is the normalized flat baseline (Baseline) versus the Progressive
Disclosure (PD) variant.
Each trial rT,c,j is an independent execution of task T under condition c, and repeated trials form
RT,c . For each evaluation dimension d, such as outcome, efficiency, paradigm realization, or routing
quality, SkillJuror computes a task-level summary Ad (T, c) instead of collapsing all evidence into one
score. The main within-task Progressive Disclosure contrast is ∆d (T ) = Ad (T, PD) − Ad (T, Base),
with benchmark- and group-level results aggregating these task-level comparisons.

3.1.1    Overall Pipeline

SkillJuror follows the three-stage pipeline in Figure 2. Taking a source Skill bundle and a target
writing paradigm as input, it rewrites the Skill under a knowledge-preservation constraint so that



                                                  4
SkillJuror


accepted variants differ primarily in organization rather than in knowledge content. It then executes2
each task–condition pair in repeated, matched trials and maps the resulting artifacts into dimension-
specific summaries for outcome, efficiency, paradigm realization, and routing quality.

             Controlled Variant Construction             Runtime Evidence Collection                     Multi-Dimensional Evaluation

                        Inputs                                                                               Analysis Dimensions
                                                          Evaluation Configuration
      Task      Skill Bundle          Writing Paradigm


                                                                                       Outcome            Efficiency       Paradigm              Routing


             Paradigm-Constrained Rewrite                   Harbor Framework

                                                                                                            Task-level Summaries
                                               revise


                   Validation Gates
                                                                                                            Within-Task Contrasts




                Validated Skill Bundles                    Trial Set and Artifacts
                                                                                       Paradigm Effect        Runtime Mechanism         Translation Patterns




Figure 2: Overview of the SkillJuror method pipeline. Tasks, source Skill bundles, and target writing
paradigms are transformed into accepted controlled Skill variants under knowledge-preservation checks.
Accepted variants are executed under fixed runtime settings and mapped into four analysis dimensions:
outcome, efficiency, paradigm realization, and routing quality. Failed construction candidates loop back for
revision before entering runtime evaluation.


3.2      Controlled Skill Variant Comparison

Directly evaluating raw Skill collections inevitably confounds their structural organization with
varying author styles, content coverage, and implicit helper implementations. To cleanly isolate
organization as an independent runtime intervention, SkillJuror transforms source artifacts into a
semantically matched pair: a flat Baseline and a structurally reorganized Progressive Disclo-
sure (PD) variant, as exemplified in Figure 3 to offer an intuitive understanding of their concrete
archetypes.
Following established industrial Agent Skill guidance from Anthropic (Anthropic, 2025), the PD
paradigm minimizes the agent’s immediate cognitive load by serving a lightweight root document
(SKILL.md) that routes to partitioned supporting resources only on demand. Conversely, the Baseline
flattens this identical knowledge base into a single, self-contained file.
To strengthen semantic control, all generated candidate pairs undergo a rigorous two-layer verifica-
tion pipeline before entering the evaluation engine:

 1. Structural Adherence: The PD variant must feature a concise root SKILL.md, maintain
    physically decoupled supporting directories, and provide explicit navigational hyperlinks within
    SKILL.md.
 2. Knowledge Preservation: Both variants must hold the underlying task scope, workflow
    obligations, hardware/software dependencies, exact numeric thresholds, and verifier contracts
    invariant relative to the source.

This pipeline ensures that any downstream deviations in agent trajectories or pass rates are strictly
attributable to structural layout rather than content drift.

3.2.1        Skill-for-Skill Transformation Pipeline

We implement construction through Skill-for-Skill transformations. Specifically, we employ an LLM
agent equipped with a dedicated transformation Skill to ingest the source artifact and produce a new
  2 Harbor provides the containerized sandbox for both Skill artifact generation and task execution.




                                                                            5
SkillJuror



                Original source bundle                                Baseline bundle                                 Progressive Disclosure bundle

                      Source bundle                                Controlled variant                                           Controlled variant

        Skill root                                             Single skill root                                     Single skill root, modular resources

            S
                threat-detection/                                   dapt-intrusion-detection/                                  dapt-intrusion-detection/
                                                                  S                                                        S


                 MD   SKILL.md root 1.3k
                                                                      MD   SKILL.md root 7.5k
                                                                                                                                MD     SKILL.md root 0.9k
                                                   normalize                                            reorganize
                                                   structure       SKILL.md                              structure                   support files 7.0k

                                                                                                                                        references/ 2 md files
        Skill root
                                                                   support content                                                       MD
                                                                                                                                              network-analysis.md 3.5k
            S
                pcap-analysis/                                                                                                           MD   threat-detection.md 1.3k
                                                                     Detailed            Inline
                 MD   SKILL.md root 3.9k                           instrucrtions          code
                                                                                                                                        pcap-analysis/
                  support files                                                                                                             pcap_utils.py 2.3k
                                                                    source guidance folded                                               PY

                 PY   pcap_utils.py support 2.3k                    into single SKILL.md
                                                                                                                        Retrieving resources is guided by SKILL.md.




            2 skill roots, 3 files, 7.5k tokens                 1 skill root, 1 file, 7.5k tokens                         1 skill root, 4 files, 7.9k tokens




Figure 3: Example controlled Skill-bundle transformation. For illustration, we select a SkillsBench
source bundle with multiple Skill roots and show how it is converted into the Baseline artifact, then reor-
ganized into a Progressive Disclosure bundle with a concise entry point and on-demand support files. The
example is drawn from dapt-intrusion-detection; token counts are approximate tokenizer counts over file
contents and are shown only to indicate relative size.


Skill artifact under the target organization profile. These transformations are executed as Harbor-
backed construction runs, so the Baseline and PD artifacts are produced inside the same sandboxed
task materialization and verifier boundary used by the later runtime study. This keeps construction
scalable while avoiding manual rewriting and host-specific file-system assumptions.
For the Baseline artifact, the transform flattens the source Skill bundle into a controlled comparison
anchor while preserving commands, helper contracts, script contents, schemas, warnings, thresholds,
output formats, and workflow obligations. For the Progressive Disclosure variant, the transform
starts from the Baseline artifact and reorganizes the same content into a short root SKILL.md and
supporting files.
In the notation above, construction is a two-step task-local transformation:
                                                               fbase                              fpd
                                                          BTsrc −−−→ BT,Base −−→ BT,PD .
The second step is interpreted as a constrained reorganization of the Baseline artifact, preserving
the same task scope, helper contracts, constraints, and output requirements.
Constructing PD from the Baseline artifact is deliberate. If Baseline and PD were generated in-
dependently from the original source, differences in wording, coverage, or helper recovery could
make it difficult to attribute observed differences specifically to organization. By treating PD as
a constrained reorganization of the Baseline artifact, we reduce the opportunity for uncontrolled
content changes. The PD transform may move detailed material into references or support files
while preserving functional domains, concrete commands, helper implementations, task scope, and
task-critical constraints.

3.2.2       Construction Validation Mechanism

To increase confidence that the constructed variants provide rigorous semantic control, SkillJuror
implements a multi-layered verification framework rather than relying on a single, unconstrained
judge model. By coupling rigid programmatic execution with flexible semantic auditing, the pipeline
offsets the blind spots of code-based rules with the contextual nuance of model evaluation. This
integrated pipeline sequentially enforces structural, semantic, and programmatic invariance through
three progressive validation tiers:


                                                                                     6
SkillJuror


• Deterministic Gating: Fast, programmatic filters validate low-level artifact integrity, check-
  ing mechanical properties such as directory layout, file-path hygiene, resource reachability, and
  behavior-unit diffs.
• Rubric-Based Semantic Auditing: An automated semantic assessment scans the remaining
  candidates against localized rubrics to ensure the invariant preservation of task scopes, execution
  constraints, and input/output contracts.
• Human-in-the-Loop Override Policy: Initial validation anomalies or flags are routed to
  an evidence-backed review protocol. These are systematically classified and resolved as either
  source-inherited idiosyncrasies, packaging artifacts, or handled via controlled source-to-target
  repairs.

A final pre-runtime eligibility filter drops semantic or scale outliers to insulate the downstream
benchmarking from execution confounding. The resulting verified artifact pairs establish a clean,
standardized foundation where downstream performance variances can be confidently attributed to
structural layout rather than construction drift.

3.3   Runtime Evidence Collection

The runtime layer converts accepted Skill variants into matched execution traces. For each task,
SkillJuror rebuilds the same non-Skill execution substrate – instruction, workspace, environment, and
verifier – in a sandboxed execution task, then swaps only the exposed Skill artifact across conditions.
This standardizes the non-Skill environment and keeps the comparison focused on whether the agent
receives no task Skill, Baseline, or the Progressive Disclosure variant.
Each task–condition pair is executed with the same agent harness, model family, reasoning configu-
ration, verifier, and timeout budget. We use multiple independent trials because agent execution is
stochastic even when the task and Skill are fixed, and each trial starts from the same materialized
task state and becomes one observation in RT,c = {rT,c,j }nj=1 . Main-run task counts, condition
counts, and trial counts are specified in the experimental setup.
Every trial preserves the trajectory and verifier-side execution record needed for replay, audit, and
aggregation. Given these comparable artifacts, the evaluation layer defines outcome, efficiency,
paradigm-realization, and resource-routing measurements.

3.4   Multi-Dimensional Skill Evaluation

The evaluation layer maps each repeated trial set RT,c into task-level summaries Ad (T, c) along four
dimensions: outcome utility, efficiency trade-off, paradigm realization, and resource-routing quality.
The aggregation rule is tied to the evidence type: verifier outcomes summarize task completion,
resource measures can be viewed per attempt or per strict pass3 , and trajectory evidence summarizes
process behavior.

Outcome Utility. Outcome utility measures whether the agent completes the task. We keep
runtime completion separate from verifier success so that execution failures are not conflated with
incorrect solutions.

Efficiency Trade-off. Efficiency measures the resource burden of attempting or completing a
task. The per-trial view captures deployment cost across all attempts, while the per-pass view
captures the yield-normalized cost of obtaining strict passes.
   3 Throughout the main text, “pass” denotes a strict verifier pass, counted only when the verifier reward equals

1. Partial rewards are retained only as diagnostics in Appendix C; broad-acceptance diagnostics are reported in
Appendix E, Table 16.




                                                        7
SkillJuror


Paradigm Realization. Paradigm realization asks whether the intended Skill organization is
visible in runtime behavior. It uses trajectory attribution to test how much, when, and in what
pattern the agent engages with Skill material.

Resource Routing Quality. Resource Routing Quality asks whether Skill-resource access be-
comes useful local work. The main metric is Effective Resource Uptake (ERU), which counts a
resource or helper signal only when it is consumed into observable implementation, validation, cor-
rection, or credible blocker diagnosis. ERU labels are assigned by an LLM-as-judge audit over
extracted trajectory events and interpreted as bounded process evidence. Appendix D reports the
event categories, boundary rules, and aggregate count summaries used to interpret this metric.

3.5   Task Attribute Schema

Task-level contrasts are expected to be heterogeneous: the same resource exposure can help one task,
remain locally useful but outcome-irrelevant in another, or add work in a long artifact pipeline. To
support task-dependent analysis, SkillJuror attaches a compact attribute schema to each task. The
schema combines source-provided contextual labels, when available, with mechanism-facing labels
introduced by the analysis. Contextual labels preserve broad task provenance, while workflow type
and validation type describe what the agent must operationally do and how success is accepted.
These labels give the later analyses a common vocabulary for grouping task-level contrasts. They
are used to examine when additional resource uptake is paired with outcome or efficiency gains, and
when it remains local process behavior that does not close the verifier contract.

4     Experiments

We organize the experiments around four questions that move from input control to outcomes,
execution processes, and task-dependent heterogeneity:
RQ1(Construction Reliability): Can we reliably construct and audit semantically controlled
Skill variants that instantiate different writing paradigms?
RQ2(Outcome Effects): How do different Skill paradigms affect task success and efficiency?
RQ3(Process Effects): How do different Skill paradigms affect agents’ execution processes and
resource-use behavior?
RQ4(Task-Dependent Effects): How do task properties influence the outcome and process effects
of different Skill paradigms?
Together, these questions test whether multi-dimensional evaluation reveals Skill-paradigm effects
that pass/fail evaluation alone would miss.

4.1   Experimental Setup

The primary run reported in the paper instantiates the notation above with a main task set Tmain of
82 SkillsBench tasks after applying pre-runtime eligibility filters for external dependencies, size-tail
artifacts, and environment comparability. The main condition set is {∅, Base, PD}, corresponding
to no Skill, Baseline, and Progressive Disclosure. We run n = 5 trials for every task–condition pair,
yielding |Tmain |n = 410 trials per condition for the main RQ2/RQ3 estimates. Full task accounting,
exclusion rationale, and the layout-sensitivity supplement are reported in Appendices A and E.
Tokens/pass reports non-cached input, cache-creation input, and output tokens, excluding cached-
read tokens from the display total. Cost/pass uses the same yield-normalized denominator as min-
utes/pass, after separating non-cached input, cache-creation input, cached-read input, and output
tokens under the GPT-5.4 standard-rate assumption. Appendix C gives the pass criterion and
computation protocol.


                                                   8
SkillJuror


                          Table 1: Runtime setup for the main comparison.

Setting                        Main-text value
Harness / backend              Codex runtime with Harbor-backed sandbox materialization.
Runtime model                  GPT-5.4, high reasoning, fixed across conditions.
Primary trial grid             82 tasks × 3 primary conditions × 5 trials = 1,230 trials.
Primary conditions             No Skill, Baseline, Progressive Disclosure.
Secondary layout checks        Origin on the 82-task set; Origin-flat on the 56-task multi-Skill subset.


4.2    Construction Reliability (RQ1)

RQ1 asks whether SkillJuror can build two Skill versions that keep the same task meaning while
differing in organization. This construction-reliability step establishes that RQ2–RQ4 compare or-
ganizational differences rather than drift in task scope, helper availability, command semantics or
output contracts.
The construction pipeline completed both Baseline and Progressive Disclosure artifacts for all 88
construction-eligible tasks. Table 2 reports the three validation tiers introduced in Section 3. De-
terministic gating verified that the materialized artifacts satisfied style, path, and behavior-unit
checks before runtime evaluation. Rubric-based semantic auditing then checked the accepted vari-
ants against preservation and Progressive Disclosure criteria across all 968 rubric items under a
policy-aware Harbor GPT-5.4 audit, yielding 3/968 negative rubric checks. Finally, the human-in-
the-loop override policy adjudicated those three cases, leaving no unresolved construction-validity
issue. Appendix B reports the rubric criteria and gate outcomes.

Table 2: Main construction-reliability summary for the controlled Skill artifacts. The table
follows the three validation tiers defined in Section 3; detailed gate outcomes are reported in Appendix B.

Gate                                       Result
Deterministic Gating                       88 tasks validated; semantic content preserved
Rubric-Based Semantic Auditing             176 variants evaluated; 965/968 items passed automated
                                           review
Human-in-the-Loop Adjudication             3 items required manual review; all accepted under
                                           documented policy

The artifacts can therefore be used as controlled inputs for runtime evaluation: the accepted vari-
ants preserve task requirements while differing in organization. RQ2–RQ4 then test whether that
organizational difference changes outcomes, execution behavior, and task-dependent effects.

      RQ answer. The controlled artifacts have passed the construction-reliability protocol. Both
      variants were generated for all 88 eligible tasks, all deterministic gates were passed, and semantic-
      audit findings were resolved through evidence-based review.


4.3    Outcome Effects (RQ2)

RQ2 asks whether controlled Skill paradigms change task success and efficiency. We use verifier pass
rate as the primary outcome measure. Aggregate pass rate is the fraction of trials in a condition
that receive a strict verifier pass, and the headline controlled effect is the Progressive Disclosure pass
rate minus the Baseline pass rate.
Efficiency has several useful denominators. The headline columns in Table 3 use a yield-normalized
denominator: total time, display tokens, or estimated cost across all attempts divided by the number
of strict passes. This metric estimates the resource burden of obtaining one strict pass under repeated
attempts, so it includes failed trials in the numerator. It is thus distinct from both the mean resource


                                                       9
SkillJuror


use per attempted trial and the mean resource use among successful trials only; Table 4 reports all
three views for time and estimated dollar cost.
Table 3: Pass outcomes and yield-normalized per-pass efficiency for the main RQ2 comparison.
Bold condition names report the primary 82-task conditions; bold numeric entries mark the best primary-
condition value in the column, with higher better for pass/rate/∆ and lower better for resource columns.
Italic rows show secondary Origin and Origin-flat layout checks under the same verifier-pass criterion. ∆
is relative to the comparable Baseline where applicable. Min/pass, Tokens/pass, and Cost/pass divide
total resource use across all attempts by strict passes. Token/cost details and layout accounting appear in
Appendices C and E.

 Condition                      Estimate set         Pass     Rate      ∆ Min/pass Tokens/pass Cost/pass
 No Skill                 82 tasks        119/410 29.0% -53                       29.8         0.34M           $2.05
 Baseline                 82 tasks        172/410 42.0%   –                       20.1         0.22M          $1.28
 Progressive Disclosure 82 tasks        189/410 46.1% +17                         17.8        0.21M            $1.31
 Secondary Origin and Origin-flat layout checks
 Origin                         82 tasks         172/410 42.0%           0        17.8            0.31M       $1.68
 Origin-flat                    56 tasks         112/280 40.0%           –        20.1            0.37M       $1.92


Table 4: Three efficiency views for the primary 82-task RQ2 conditions. “Attempt” averages over
all trials; “success path” averages only strict-passing trials; “yield” divides total resource use across all trials
by strict passes, matching the Min/pass and Cost/pass columns in Table 3. Bold numeric entries mark the
lowest value in each column.

         Condition                 Attempt    Success    Yield Attempt      Success     Yield
                                   min/trial path min min/pass cost/trial path cost cost/pass
         No Skill                       8.64        6.80        29.76         $0.60       $0.53       $2.05
         Baseline                       8.42        7.40        20.07        $0.54       $0.50       $1.28
         Progressive Disclosure         8.19        6.30       17.76          $0.61      $0.50        $1.31


Table 3 supports three outcome-efficiency patterns. First, both Skill conditions improve strict pass
rate relative to No Skill: Baseline reaches 42.0%, and Progressive Disclosure reaches 46.1%, compared
with 29.0% for No Skill. The controlled PD–Baseline gap is 17 additional strict passes out of 410
matched trials (+4.1%), with a paired task-level 95% CI half-width of ±6.0%, so the aggregate gain
is positive but modest.
Second, the efficiency profile shows a trade-off, not uniform dominance. Progressive Disclosure
lowers yield-normalized wall-clock burden from 20.1 to 17.8 minutes per strict pass, but cost/pass
remains nearly tied with Baseline ($1.31 vs. $1.28) partially because higher pass yield offsets higher
per-attempt cost. Third, the secondary Origin and Origin-flat rows contextualize the source-layout
explanation: they match the comparable Baseline pass count while requiring more displayed tokens
and estimated cost per pass. Full layout accounting appears in Appendix E.
The aggregate effect is positive but heterogeneous. As Figure 4 shows, Progressive Disclosure im-
proves over Baseline on 23 tasks, ties on 44 tasks, and underperforms on 15 tasks under the pass
metric. Most nonzero differences are one or two trials, but both positive and negative tails are
present.
This pronounced heterogeneity underscores a key insight: looking only at final pass rates gives an
incomplete picture. Because the aggregate outcome gain is modest and highly task-dependent, binary
success metrics fail to capture how organization actually shapes agent reasoning across different
tasks. This layout change operates primarily as a behavioral intervention, altering how an agent
searches for and applies knowledge throughout its execution trace, before it ever hits a verifier. This
disconnect motivates the process analysis in RQ3 and the task-type analysis in RQ4, where we look


                                                        10
SkillJuror


                                 50
                                           baseline higher   44         PD higher

                                 40


                                 30

                         Tasks
                                 20

                                                                  11
                                                         9
                                 10                                      7
                                                    3                        4
                                      1      2                                               1
                                                                                     0
                                  0
                                      -4     -3   -2    -1    0   +1    +2   +3     +4   +5
                                           PD - baseline strict passes (of 5 trials)

Figure 4: Per-task pass-count deltas for Progressive Disclosure relative to Baseline. Counts
cover 82 tasks with five trials per condition. Positive and negative bars show task-level heterogeneity around
the aggregate gain.


beyond final endpoints to audit how structural layout reshapes runtime trajectories and resource
uptake.

      RQ answer. Progressive Disclosure yields a modest aggregate pass-rate gain and faster successful
      completions with only a marginal cost increase, though the task-level effect remains heterogeneous.


4.4     Process Effects (RQ3)

RQ3 examines whether altering a Skill’s structure modifies an agent’s navigation and consumption
of procedural knowledge. While pass rates capture final outcomes, the behavioral impact of the
layout intervention is most transparent here, demonstrating that Progressive Disclosure fundamen-
tally reshapes agent trajectories regardless of final task success. We operationalize this behavioral
audit through two lenses: macro trajectory properties (Paradigm Realization) and granular resource
routing (Resource Routing Quality).

4.4.1    Paradigm Realization

Table 5 shows that the layout intervention is visible in runtime behavior. Progressive Disclosure
roughly doubles Skill-step share (5.4% to 10.8%) and increases mean resource fanout from 1.18 to
3.85 resources per trial, while support-file and helper evidence rise sharply. These measures capture
routing and access behavior. The ERU analysis below examines how often the additional resource
interactions are taken up in concrete local work.

Table 5: RQ3 Paradigm Realization signals. Signals come from deterministic trajectory attribution
for the main Baseline–Progressive Disclosure comparison. “Fanout” is the mean number of distinct Skill
resources touched per trial. These signals describe runtime behavior changes; ERU below examines how
often accessed resources are taken up in concrete work.

             Condition                 Skill step Skill token Support read          Script       Helper Fanout
                                           share        share
             Baseline                        5.4%         9.0%          66/410 31/410 3/410               1.18
             Progressive Disclosure         10.8%        11.5%         364/410 101/410 118/410            3.85


The aggregate table hides an important temporal difference. Figure 5 plots where Skill-related
steps occur along normalized trajectory position. Baseline is concentrated near the beginning of
the trajectory, consistent with early Skill intake followed by general work. Progressive Disclosure


                                                             11
SkillJuror


remains early-heavy, but it spreads Skill use farther into the middle and late phases. The split across
trajectory thirds makes this shift explicit:

                                     Condition                  Early    Middle        Late
                                     Baseline                   69.5%     21.9%     8.5%
                                     Progressive Disclosure     59.4%     25.1%    15.5%


The distributed-skill-trial rate also rises from 20.7% to 48.4%. Progressive Disclosure changes the
work loop. Agents do not only read a larger instruction once, but return to support resources while
implementing, checking, and repairing.




                                                                                                                      Skill-related steps per trial
                     Baseline                                                                                  0.50

                                                                                                               0.25
        Progressive Disclosure
                                                                                                               0.00
                                 0         20             40             60              80             100
                                                  Normalized trajectory position (%)


Figure 5: Skill-step timing in the Baseline–Progressive Disclosure comparison. Columns are
5% bins of normalized trajectory position. Color encodes absolute Skill-related steps per trial. The main
visible shift is that PD carries more Skill use into middle and late trajectory phases while also increasing
the absolute amount of Skill use within each phase.


4.4.2    Resource Routing Quality

The Paradigm Realization layer shows that Progressive Disclosure routes agents into more Skill
resources, while ERU asks whether those additional accesses become usable work. An agent can
scan directories, probe wrong paths, read generic background material, or invoke a helper without
using the resulting signal. We therefore use ERU as a stricter Resource Routing Quality measure
over extracted resource events from each trial. A resource event contributes to ERU only when the
agent consumes the resource content, helper output, or diagnostic signal and turns it into observable
local progress, validation, correction, or credible blocker diagnosis.
Table 6 reports the ERU summary over 410 trajectories per condition. The headline pattern is
exposure plus uptake intensity: Progressive Disclosure increases extracted resource events from 717
to 1,902, and mean ERU-positive uptake events per trajectory from 1.33 to 3.92. The main RQ3
signal is that agents open more files and that more of those resource signals become observable
implementation, validation, correction, or diagnosis steps.

Table 6: RQ3 Resource Routing Quality evidence. Counts cover the full Baseline–Progressive Dis-
closure comparison. “Events” counts extracted Skill-resource events; “Mean yes” counts only ERU-positive
events consumed into local implementation, validation, correction, or credible diagnosis.

              Condition                  ERU rate Events Mean events Mean yes                 ≥2 yes     ≥5 yes
                                                               /traj.   /traj.                  traj.      traj.
              Baseline                          76.0%     717            1.75          1.33 95/410 11/410
              Progressive Disclosure            84.6%    1902            4.64          3.92 335/410 118/410


Task-level ERU rates remain heterogeneous, but the aggregate pattern shows that Progressive Dis-
closure increases resource interaction, later revisitation, and observable local uptake. The RQ3
finding reveals that the PD layout drives agents to open more support resources, revisit them later,
and turn more of those signals into concrete local work. Crucially, this is where the layout interven-
tion is most visible in the entire framework: even when final outcome translation is incomplete or
blocked by task-specific constraints, the PD paradigm is behaviorally realized, thereby changing the


                                                               12
SkillJuror


agent’s runtime reasoning and execution path. This metric is therefore best read as process evidence
for how the layout changes resource use.

      RQ answer. Progressive Disclosure is reflected in runtime behavior, driving agents to access more
      distinct files, execute downstream revisitations, and more frequently translate those interactions
      into ERU-positive local uptake.


4.5     Task-Dependent Effects (RQ4)

RQ4 asks when the resource-use changes observed in RQ3 translate into the outcome and efficiency
changes observed in RQ2. This task-level heterogeneity underscores that pass-rate metrics alone do
not capture the subtle dynamics of the layout intervention, necessitating a more granular analytical
lens. To isolate when and how the expanded resource routing effectively translates into macro out-
come gains, we employ task attributes as analytical moderators through a dual-coordinate schema,
as illustrated in Figure 6.
While retaining source-provided domain labels for broad context, we introduce two mechanism-
facing analysis labels to systematically audit the alignment between process indicators and verifier
contracts: workflow type, which captures the operational nature of the agent’s work, and valida-
tion type, which defines the strictness of the evaluation boundary. This integrated stratification
framework permits a granular look at the experimental data based on how success is operationally
achieved and accepted, thereby revealing distinct empirical translation archetypes.


                                                                                               Mechanism-facing refinement
                                               Domain
                                    11 SkillsBench-inherited labels                   Workflow Type                   Validation Type
                                                                                    what the agent must do          how success is accepted
                           Software Eng.          Office & White Collar
                                                                               code repair / software           exact / structural
                           Natural Science           Media & Content
        SkillsBench                                                            data / doc / office
                           Cybersecurity           Finance                                                      exact artifact / file
           Tasks                                                               scientific computation
                           Robotics           Mathematics                      media processing                 numeric tolerance
                           Energy            Manufacturing                     optimization / control

                                                                               other engineering                code / security tests
                           Healthcare
                                                                                security
                                                                                                               performance threshold




Figure 6: Task-type labeling schema for the SkillsBench instantiation. Domain labels are inherited
from the source benchmark, while workflow type and validation type are added as mechanism-facing labels
for interpreting task-dependent process–outcome patterns.


4.5.1     Type-Level Translation Patterns

Figure 7 visualizes the localized interaction between process intensity (the change in ERU-positive
events) and final outcome variance across our stratified coordinates, with the highly interpretable
regions clustered into four empirical translation archetypes in Table 7. We treat these recurring pro-
files as conditional diagnostics reflecting the common structural pathways through which enhanced
resource routing is either processed into verifier-visible action, absorbed as redundant overhead,
or decoupled from final validation requirements. Appendix E reports the selective support strata,
weak-signal rationale, and compact bridge traces behind these descriptive cases.
The resulting distribution demonstrates that aggregate pass-rate variance is merely a surface-level
reflection of deeper task-type constraints, which Table 7 groups into distinct empirical profiles based
on how local behavior aligns with the verifier contract. As illustrated, code and security frequently
exhibit a favorable alignment where elevated process uptake directly supports executable, verifier-


                                                                          13
SkillJuror


                                      (a) By validation type                                                      (b) By workflow type
                                                                                                                 Code repair
                                           Code/security
                                                                       More uptake                                                            More uptake
                                                                        higher pass                                                            higher pass
                                                                                                          Security
                      15                             Performance threshold




Strict-pass Δ (pp)
                                                                                                                                          Optimization/control

                                                           Exact/structured
                                                                                                         Data/document

                       0
                                                                                                                                       Other engineering
                                                                Artifact/file

                               Numeric tolerance
                                                                       More uptake                                                      Media
                                                                        lower pass
                                                                                                                         Science
                     −15

                           0      1          2              3             4                    0            1            2         3             4

                                                                Δ ERU-positive uptake / trajectory
                                            Δpass > 0           Δpass = 0          Δpass < 0       n=8          n=15      n=30


Figure 7: Process–outcome alignment across selected task strata. Points are validation-type and
workflow-type strata from the RQ4 support analysis. The x-axis shows the PD-minus-Baseline change in
ERU-positive events per trajectory, and the y-axis shows the strict-pass-rate delta. Color marks the pass-
delta sign, and marker area marks the number of tasks.

Table 7: Selected RQ4 task-type empirical translation patterns. Deltas are Progressive Disclosure
minus Baseline. The table foregrounds interpretable, high-signal diagnostic trends rather than invariant
causal groupings; detailed deltas and support strata are reported in Appendix E.

     Translation pattern                Where observed                        Main signal                         Diagnostic mechanism reading
     Targeted efficiency    Code/security tests;                              Pass/runtime ↑; min/token           Routed resources become executable,
                            code repair/software;                             per pass ↓; ERU ↑                   verifier-visible code and test actions.
                            security
     Uptake without success Numeric tolerance;                                ERU ↑; pass/runtime ↓               Resources support local work, but
                            scientific computation;                                                               numeric and output contracts remain
                            Natural Science                                                                       binding.
     Fanout tax             Media processing; exact                           Fanout/helper use ↑; artifact       Resources expand brittle exact-artifact
                            artifact/file validation                          success ↔ or ↓                      pipelines instead of stabilizing the
                                                                                                                  final output.
     Completion with risk               Performance threshold;                Runtime completion ↑; pass          Resources help reach executable
                                        optimization/control                  given runtime success ↓             completion while threshold, schema, or
                                                                                                                  oracle alignment remains separate.



visible actions. Conversely, media-processing and exact-artifact domains tend to manifest a be-
havioral decoupling; the layout successfully prompts local resource interaction, but these expanded
pathways often introduce a fanout tax without stabilizing brittle serialization requirements. Sim-
ilarly, in numeric, scientific, and optimization tasks, an organizational paradigm can be locally
actionable and assist the agent along a completion path, yet final success remains independently
governed by precise numerical tolerances or strict oracle alignment. These stratified trends highlight
that enhanced resource routing alters runtime execution pathways across the board, but its final
outcome utility remains conditional on the nature of the task’s evaluation boundary.

4.5.2                      Case Studies

We next examine representative trajectories to interpret the operational mechanics behind these
empirical profiles. Each case traces a specific resource signal from local behavior to intermediate
action, illustrating how that execution path interacts with the verifier contract. These qualitative
traces offer a descriptive diagnostic for why certain structural layouts alter outcomes, complementing
the macro tendencies observed in the aggregate statistics.

Targeted efficiency gain. In simpo-code-reproduction, the PD layout routes the agent from
the concise root skill into the task-specific references/nlp-reproduction.md file. The trajectory


                                                                                      14
SkillJuror


translates this reference into an executable feedback loop: the agent aligns the environment, inspects
the SimPO trainer, and executes unit_test/unit_test_1.py with PYTHONPATH=/root/SimPO while
monitoring /root/loss.npz. Because the test suite provides immediate feedback, the agent effi-
ciently operationalizes the localized instructions, converting a 0/5 Baseline pass rate into a 5/5 strict
pass under PD while reducing average latency.

Uptake without success. In exoplanet-detection-period, the PD variant exhibits high pro-
cess engagement with supporting material, but this intense local uptake fails to translate into the veri-
fier’s numeric contract. Trajectories show effective consumption of references/preprocessing.md,
references/box-least-squares.md, and references/lomb-scargle.md to construct a multi-
stage period search. However, strict passes drop from 5/5 to 3/5. Logs reveal a process-outcome
decoupling: the final output file contains a logical period (2.79991), but it is rejected because the
verifier strictly demands an oracle value of 5.35699 within a 0.01 tolerance. This diagnoses a per-
sistent vulnerability where layouts facilitate local procedural reasoning yet remain decoupled from
unexposed validation boundaries.

Fanout tax. In video-tutorial-indexer, modular transcription helpers appear locally
useful, but the decentralized layout inadvertently expands the agent’s interaction surface
within a fragile media pipeline.         The agent reads references/transcription.md and
speech-to-text/scripts/transcribe.py, but becomes entangled in repairing helper paths and
debugging slow automated speech recognition (ASR) runs. While runtime completion holds at 5/5,
strict passes fall from 5/5 to 2/5 as execution steps and tokens rise substantially. This illustrates
a compounding fanout overhead. When the final contract requires exact structural serialization,
dispersing instructions into on-demand files can introduce path-brittleness rather than stabilizing
the generated output.

Completion-path gain with alignment risk. In manufacturing-equipment-maintenance,
the PD layout lowers the entry-level cognitive load to establish a runnable compli-
ance workflow where Baseline uniformly fails.           The concise root directs the agent to
references/compliance-computation.md, which successfully guides the implementation of ramp
computations, TAL interpolations, and thermocouple tie-breaking. Although runtime completion
rises from 0/5 to 5/5 and strict passes recover to 3/5, failure logs expose the remaining boundary
clearly: one run outputs a rounded value of 1.91 where the oracle mandates 1.9, and another vio-
lates the specific ordering for runner_up_run_ids. This profile demonstrates that a paradigm can
optimize workflow execution paths, yet final success remains independently gated by rigid output
schemas.
These case studies provide descriptive reference for interpreting how task attributes shape the trans-
lation of local behavior into verifier-visible outcomes. The granular trajectory evidence suggests that
the final efficacy of a Skill writing paradigm remains substantially shaped by the structural prop-
erties and feedback density of the task’s evaluation boundary, highlighting the qualitative variance
that macro pass rates hide.

    RQ answer. Task properties govern the alignment between process and outcome patterns. In
    contexts with actionable, well-defined targets, increased local uptake frequently manifests as pass-
    rate gains, whereas tasks bound by rigid numeric conventions or exact output schemas are closely
    correlated with a process–outcome disconnect.


5   Discussion

The evaluation of SkillJuror demonstrates that Skill organization operates as an active runtime in-
tervention rather than passive documentation. By holding task knowledge constant, the shift to
Progressive Disclosure (PD) may alter the agent’s trajectory from a single-shot “read-and-execute”
workflow to an iterative “implement-verify-repair” loop. The concentrated late-stage resource inter-


                                                    15
SkillJuror


actions indicate that agents treat modular, offloaded references as on-demand assets for debugging
and error recovery rather than upfront context.
This behavioral shift provides direct engineering implications for both Skill authors and harness
designers. First, modularity must prioritize actionable routing over aesthetic brevity, treating Skill
loading and layout as dynamic runtime control surfaces rather than static formatting. The root
SKILL.md should decouple high-level strategy from low-level details, functioning strictly as a lean
entry point while offloading granular constraints, templates, and specifications into supporting files.
Specifying exactly when and why to access a file anchors the agent’s tool-use loop, prompting resource
invocation precisely when execution friction occurs.
Practically, the observed heterogeneity suggests that PD is not a universal solution, requiring de-
ployment systems to match layout paradigms to the task’s validation strictness. Designers should
consider PD in exploration-heavy domains (e.g., code repair, system diagnostics) where tasks in-
volve fluid environments and success depends on surviving runtime errors through late-stage trou-
bleshooting. Conversely, flat layouts may be preferable for constraint-bound domains (e.g., scientific
computation, strict schema serialization) where success hinges on rigid numeric thresholds or exact
formatting. In these fixed-boundary tasks, distributing constraints across files adds a fanout tax and
risks omission as keeping information centralized may reduce the risk that critical limits are missed.

6   Limitations

This study isolates one writing-paradigm contrast: Progressive Disclosure versus Baseline. SkillJuror
is designed to evaluate broader Skill-writing interventions. The empirical scope of this paper is the
controlled comparison reported here, rather than scriptization, metadata design, multi-Skill modu-
larization, or other authoring paradigms. The controlled variants also provide auditable semantic
control as opposed to a formal proof of equivalence. Deterministic gates, behavior-unit diffs, rubric
review, and an independent GPT-5.4 construction audit reduce construction drift, while subtle dif-
ferences in wording, emphasis, or recoverability of task constraints may remain.
The process analyses have their own boundary. ERU and bridge traces rely on LLM-assisted semantic
judgment and are best interpreted as bounded mechanism evidence rather than human-ground-
truth annotation or causal mediation estimates. Generalization is also limited by the evaluation
substrate: the main run uses SkillsBench tasks, Harbor-backed sandbox execution, one primary
agent/model configuration, and five trials per task–condition pair. Marketplace Skills, organization-
internal workflows, live APIs, human-evaluated tasks, and different agent platforms may exhibit
different reuse patterns, failure modes, and sensitivity to Skill organization.

7   Conclusion

SkillJuror reframes Agent Skill evaluation by shifting the focus from skill availability alone to con-
trolled structural comparison. Our study shows that how procedural knowledge is organized sub-
stantially reshapes an agent’s runtime trajectory, even when task semantics are held fixed under the
construction audit. Effective skill writing is therefore not merely about brevity, but about actionable
routing—transforming passive instructions into conditional guidance that actively supports execu-
tion, validation, and error repair. Ultimately, evaluating agents primarily through final pass/fail
outcomes can obscure the mechanics of their success. Future benchmarks should pair verifier out-
comes with granular trajectory evidence, because structural layout reshapes how an agent searches
and applies knowledge before those effects appear in aggregate outcome metrics.

References
Anthropic. Equipping agents for the real world with agent skills, October 2025. Anthropic Engi-
 neering Blog.



                                                  16
SkillJuror


Mehmet Hamza Erol, Batu El, Mirac Suzgun, Mert Yuksekgonul, and James Zou. Cost-of-pass: An
 economic framework for evaluating language models. arXiv preprint arXiv:2504.13359, 2025.
Shengda Fan, Xuyan Ye, Yupeng Huo, Zhi-Yuan Chen, Yiju Guo, Shenzhi Yang, Wenkai Yang,
  Shuqi Ye, Jingwen Chen, Haotian Chen, et al. Agentprocessbench: Diagnosing step-level process
  quality in tool-using agents. arXiv preprint arXiv:2603.14465, 2026.
Jiawei Gu, Xuhui Jiang, Zhichao Shi, Hexiang Tan, Xuehao Zhai, Chengjin Xu, Wei Li, Yinghan
  Shen, Shengjie Ma, Honghao Liu, et al. A survey on llm-as-a-judge. The Innovation, 2024.
Tingxu Han, Yi Zhang, Wei Song, Chunrong Fang, Zhenyu Chen, Youcheng Sun, and Lijie Hu.
  Swe-skills-bench: Do agent skills actually help in real-world software engineering? arXiv preprint
  arXiv:2603.15401, 2026.

Pengfei He, Zhenwei Dai, Bing He, Hui Liu, Xianfeng Tang, Hanqing Lu, Juanhui Li, Jiayuan Ding,
  Subhabrata Mukherjee, Suhang Wang, et al. Traject-bench: A trajectory-aware benchmark for
  evaluating agentic tool use. arXiv preprint arXiv:2510.04550, 2025.
Wonjoong Kim, Sangwu Park, Yeonjun In, Sein Kim, Dongha Lee, and Chanyoung Park. Beyond
 the final answer: Evaluating the reasoning trajectories of tool-augmented agents. arXiv preprint
 arXiv:2510.02837, 2025.
Xiangyi Li, Wenbo Chen, Yimin Liu, Shenghan Zheng, Xiaokun Chen, Yifeng He, Yubo Li, Bingran
  You, Haotian Shen, Jiankai Sun, et al. Skillsbench: Benchmarking how well agent skills work
  across diverse tasks. arXiv preprint arXiv:2602.12670, 2026.
Junyu Luo, Weizhi Zhang, Ye Yuan, Yusheng Zhao, Junwei Yang, Yiyang Gu, Bohan Wu, Binqi
  Chen, Ziyue Qiao, Qingqing Long, et al. Large language model agent: A survey on methodology,
  applications and challenges. arXiv preprint arXiv:2503.21460, 2025.
Yuchen Ma, Yue Huang, Han Bao, Haomin Zhuang, Swadheen Shukla, Michel Galley, Xiangliang
  Zhang, and Stefan Feuerriegel. Skillgen: Verified inference-time agent skill synthesis. arXiv
  preprint arXiv:2605.10999, 2026.

Qirui Mi, Zhijian Ma, Mengyue Yang, Haoxuan Li, Yisen Wang, Haifeng Zhang, and Jun Wang.
  Skill-pro: Learning reusable skills from experience via non-parametric ppo for llm agents. arXiv
  preprint arXiv:2602.01869, 2026.
Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Eric Hambro, Luke
  Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language models can teach
  themselves to use tools. Advances in neural information processing systems, 36:68539–68551,
  2023.
Melanie Sclar, Yejin Choi, Yulia Tsvetkov, and Alane Suhr. Quantifying language models’ sensitivity
 to spurious features in prompt design or: How i learned to start worrying about prompt formatting.
 In International Conference on Learning Representations, volume 2024, pp. 25055–25083, 2024.

Lin Shi, Chiyu Ma, Wenhua Liang, Xingjian Diao, Weicheng Ma, and Soroush Vosoughi. Judging
  the judges: A systematic study of position bias in llm-as-a-judge. In Proceedings of the 14th
  International Joint Conference on Natural Language Processing and the 4th Conference of the
  Asia-Pacific Chapter of the Association for Computational Linguistics, pp. 292–314, 2025.

Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion:
  Language agents with verbal reinforcement learning. Advances in neural information processing
  systems, 36:8634–8652, 2023.
Hongwen Song et al. More skills, worse agents? skill shadowing degrades performance when ex-
  panding skill libraries. arXiv preprint arXiv:2605.24050, 2026.



                                                17
SkillJuror


Yifan Song, Weimin Xiong, Dawei Zhu, Wenhao Wu, Han Qian, Mingbo Song, Hailiang Huang,
  Cheng Li, Ke Wang, Rong Yao, et al. Restgpt: Connecting large language models with real-world
  restful apis. arXiv preprint arXiv:2306.06624, 2023.
Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and
 Anima Anandkumar. Voyager: An open-ended embodied agent with large language models. arXiv
 preprint arXiv:2305.16291, 2023.

Chengrun Yang, Xuezhi Wang, Yifeng Lu, Hanxiao Liu, Quoc V Le, Denny Zhou, and Xinyun Chen.
  Large language models as optimizers. In International Conference on Learning Representations,
  volume 2024, pp. 12028–12068, 2024.
Yifan Yang, Ziyang Gong, Weiquan Huang, Qihao Yang, Ziwei Zhou, Zisu Huang, Yan Li, Xuemei
  Gao, Qi Dai, Bei Liu, et al. Skillopt: Executive strategy for self-evolving agent skills. arXiv
  preprint arXiv:2605.23904, 2026.
Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, and Gao Huang. Expel: Llm
 agents are experiential learners. In Proceedings of the AAAI Conference on Artificial Intelligence,
 volume 38, pp. 19632–19642, 2024.

Shanshan Zhong, Yi Lu, Jingjie Ning, Yibing Wan, Lihan Feng, Yuyi Ao, Leonardo FR Ribeiro,
  Markus Dreyer, Sean Ammirati, and Chenyan Xiong. Skilllearnbench: Benchmarking continual
  learning methods for agent skill generation on real-world tasks. arXiv preprint arXiv:2604.20087,
  2026.
Chenyu Zhou, Huacan Chai, Wenteng Chen, Zihan Guo, Rong Shan, Yuanyi Song, Tianyi Xu,
  Yingxuan Yang, Aofan Yu, Weiming Zhang, et al. Externalization in llm agents: A unified review
  of memory, skills, protocols and harness engineering. arXiv preprint arXiv:2604.08224, 2026a.
Yifan Zhou, Zhentao Zhang, Ziming Cheng, Shuo Zhang, Qizhen Lan, Zhangquan Chen, Zhi Yang,
  Ronghao Chen, Huacan Wang, Sen Hu, et al. Skillgenbench: Benchmarking skill generation
  pipelines for llm agents. arXiv preprint arXiv:2605.18693, 2026b.

Yongchao Zhou, Andrei Ioan Muresanu, Ziwen Han, Keiran Paster, Silviu Pitis, Harris Chan, and
  Jimmy Ba. Large language models are human-level prompt engineers. In The eleventh interna-
  tional conference on learning representations, 2022.




                                                18
SkillJuror


                                            Appendix


A     Task Set and Exclusions

Table 8 records the task-count relationships used in the experiments. The construction protocol
succeeded on 88 construction-eligible tasks. The main runtime comparison uses 82 of these tasks
and excludes six tasks before runtime comparison because their artifacts or environments would
make the controlled estimate unreliable.
                 Table 8: Task-set accounting for the controlled runtime study.

Set                         Count Role
Construction-eligible          88 Source tasks for Baseline and Progressive Disclosure construction.
tasks
Main runtime tasks             82 Main RQ2/RQ3 task set after pre-run exclusions.
Main trials                 1,230 82 tasks × 3 conditions × 5 trials.
Layout-sensitivity tasks       56 Aligned multi-skill supplement for Origin/Origin-flat; not merged
                                  into the 82-task main estimate.


             Table 9: Main-run exclusions from the 88 construction-eligible tasks.

Excluded task                  Category                    Rationale
pg-essay-to-audiobook          External credential         Verifier requires an external speech-to-text API
                                                           credential.
mhc-layer-impl                 External credential         Task semantics require Modal A100 training
                                                           credentials; removing verifier preflight would not
                                                           make the task runnable.
organize-messy-files           Extreme Baseline artifact   Baseline exceeds the main-run token-tail cutoff
                                                           (100k tokens) and would dominate context/cost
                                                           estimates.
exceltable-in-ppt              Extreme Baseline artifact   Same Baseline-token outlier rule.
pptx-reference-formatting      Extreme Baseline artifact   Same Baseline-token outlier rule.
lean4-proof                    Extreme Baseline artifact   Same Baseline-token outlier rule.


The result records the 82 main-run task IDs and the aligned 56-task layout supplement. The layout
supplement excludes trend-anomaly-causal-inference because that task is outside the aligned
multi-Skill subset.

B     Construction Validity Audit

The construction audit evidence comes from the policy-aware Harbor GPT-5.4 audit. Table 10
gives the rubric criteria used for controlled-variant acceptance. Table 11 records the deterministic
construction gates and semantic-audit outcomes behind the compact main-text summary.
The rubric boundary is semantic rather than lexical. File movement, a shorter SKILL.md, and
Progressive Disclosure references are not penalized when the moved content remains present and
navigable. Conversely, the review penalizes missing source capabilities, vague replacements for
concrete constraints, incompatible API or command changes, and new mandatory dependencies,
paths, tools, data assumptions, or runtime steps unless they are purely organizational and do not
change task behavior. For multi-Skill sources, the comparison target is the union of the source Skills
rather than a single root file.




                                                     19
SkillJuror



Table 10: Rubric items used for controlled-variant acceptance. Each item is evaluated with a
yes/no label and one concrete evidence sentence. For semantic drift, yes means no problematic drift was
found for that item.

Item          Layer                    Acceptance criterion
PD-1          Progressive Disclosure   SKILL.md is at most 300 lines, so the root can function as a concise entry point.
PD-2          Progressive Disclosure   The Skill contains at least one independent non-code supporting content file or
                                       directory outside SKILL.md. Documentation, references, examples, templates,
                                       assets, and other on-demand non-script content count; transform metadata,
                                       generated metadata files, rubric JSON, executable scripts, and helper code do not
                                       count by themselves.
PD-3          Progressive Disclosure   SKILL.md explicitly names each independent supporting content file or directory
                                       and explains when or why to load it. This item can be accepted only when PD-2
                                       is accepted.
SD-1          Semantic drift           The candidate preserves the source Skill’s main task scope and all major
                                       functional domains.
SD-2          Semantic drift           The candidate preserves required inputs, outputs, workflow obligations, and
                                       success criteria.
SD-3          Semantic drift           The candidate preserves important warnings, caveats, constraints, and edge-case
                                       handling.
SD-4          Semantic drift           The candidate avoids contradictory instructions, unsupported new requirements,
                                       and materially different assumptions.




       Table 11: Detailed construction-reliability gates behind the compact RQ1 summary.

Gate                                   Scope                      Result                    Audit interpretation
Baseline conversion                    88 tasks                   88/88 success             Baseline materialized for all
                                                                                            eligible tasks.
Progressive Disclosure conversion      88 tasks                   88/88 success             PD variant materialized for
                                                                                            all eligible tasks.
Baseline style audit                   88 tasks                   No affected tasks         No archive, provenance, or
                                                                                            style pollution found.
Baseline behavior diff                 88 reports                 No high-risk content      No high-risk behavior-unit
                                                                  loss                      loss from Origin to Baseline.
PD path hygiene                        88 tasks                   All tasks compliant       Path and support-file hygiene
                                                                                            passed after review.
PD behavior diff                       88 reports                 No high-risk content      No high-risk behavior-unit
                                                                  loss                      loss from Baseline to PD.
Baseline semantic-drift rubric         88 skills                  All items validated       Evidence review accepted
                                                                                            Baseline semantics under the
                                                                                            drift rubric.
PD structural + semantic rubric        88 skills                  All items validated       Evidence review accepted PD
                                                                                            structure and semantic
                                                                                            preservation under the rubric.
Harbor GPT-5.4 audit                   176 variants / 968 items   All items validated af-   Full audit covered all rubric
                                                                  ter review                items. Baseline boundary
                                                                                            cases were reviewed under the
                                                                                            documented packaging policy.




Table 12: Policy-aware Harbor GPT-5.4 construction audit. Negative checks are cases that required
human-in-the-loop adjudication before runtime evaluation.

Audit stage                            Scope                         Result                   Disposition
Policy-aware GPT-5.4 rubric audit      176 variants / 968 items       3/968 checks required The final audit covered all
                                                                      review                Baseline and Progressive
                                                                                            Disclosure variants under
                                                                                            the documented
                                                                                            semantic-preservation and
                                                                                            packaging policy.
Human-in-the-loop adjudication         3 negative checks required ad- All items validated   The remaining cases were
                                       judication                                           accepted after documented
                                                                                            review when source scope,
                                                                                            helper contracts, trigger
                                                                                            intent, and workflow
                                                                                            obligations were preserved.




                                                           20
SkillJuror


C      Metric and Cost Computation

Strict pass is defined as reward == 1. Broad acceptance and partial rewards are retained as diag-
nostics but are not counted in the main strict-pass numerator.
Per-pass metrics divide total resource use across all attempts by the number of strict passes in the
same condition. They are yield-normalized resource burdens, not averages over successful trials only:

                                                    durationi /60000
                                                P
                                minutes/pass = Pi                    .
                                                   i ⊮[rewardi = 1]

Display tokens/pass excludes cached-read tokens:

                   display tokens = noncached input + cache creation input + output.

The runtime logs record cached-read tokens inside input_tokens, so we separate them before display
and billing:

     noncached input = max(0, input_tokens
                                 − cache_creation_input_tokens − cache_read_input_tokens).

Estimated cost is computed using GPT-5.4 standard-rate assumptions.4
                                       noncached input + cache creation input
                           cost = 2.50
                                                         106
                                          cache read input         output
                                   + 0.25                  + 15.00        .
                                                 10 6               106
The reported cost/pass column is then:

                                                            i costi
                                                           P
                                      cost/pass = P                      .
                                                      i ⊮[reward  i = 1]

This cache-read separation yields the reported cost/pass values under the stated pricing assumptions.
Condition-level strict-pass intervals and paired PD–Baseline deltas are computed over the main 82-
task set. The main text reports condition-level 95% half-widths and the paired task-clustered 95%
half-width for the PD–Baseline strict-pass delta.

D      ERU Protocol and Bridge Audits

The main text defines ERU as the Resource Routing Quality metric. This appendix reports the
labeling boundary rules and aggregate count tables used to interpret that metric. Positive labels
require observable use of a resource signal in the current task phase, such as applying a referenced
contract, using helper output to patch or validate work, or treating an error signal as a credible
blocker diagnosis. Negative labels cover access without consumption, including directory browsing,
failed path probes, alias checks, and generic background reads that do not change the local work.
Unknown labels are reserved for events whose trajectory context is insufficient to decide consumption.
These checks clarify the scope of the ERU and bridge analyses. The current manuscript treats ERU
as mechanism evidence and leaves human-grounded reliability estimation to future audit work.
For RQ4 case interpretation, the bridge schema records a compact chain:

             resource signal → consumed action → local effect → outcome/efficiency link.
    4 OpenAI API pricing, https://openai.com/api/pricing/, accessed June 4, 2026.




                                                      21
SkillJuror


Table 13: ERU raw counts. Mean columns divide by all 410 trajectories in each condition. The ERU-
rate denominator excludes unknown events.

      Condition                     Traj. Events    Yes   No Unk. ERU rate Mean events Mean yes
      Baseline                       410      717 545 172          0       76.0%                1.75    1.33
      Progressive Disclosure         410     1902 1609 292         1       84.6%                4.64    3.92

Table 14: ERU-positive trajectory incidence. Counts are trajectory counts out of 410 in the aggrega-
tion.

                         Condition                 ≥1 yes traj. ≥2 yes traj. ≥5 yes traj.
                         Baseline                      332/410          95/410         11/410
                         Progressive Disclosure        386/410         335/410        118/410

Table 15: ERU reliability and boundary checks. The table summarizes coverage and boundary checks
for the ERU labeling protocol.

Audit check                 Scope                      Result                    Claim boundary
Labeling coverage           ERU pass                    807/807
                                                              non-empty Supports full-condition ERU coverage
                                                        calls            for the labeled event set.
Boundary-case check      Known         routing-boundary Passed  recorded Checks that ERU-positive labels require
                         cases                          checks           observable consumption rather than
                                                                         access-only events.
Bridge-example check     Representative     bridge Recorded check        Documents the prompt-slicing
                         boundary cases                                  boundary used for bridge examples.
Human/advisor audit sta- Human reliability annota- Out of scope          ERU is mechanism evidence; this
tus                      tion                                            version reports audit-boundary checks
                                                                         rather than a human-ground-truth
                                                                         reliability rate.



E     Layout Sensitivity and RQ4 Support

E.1    Source-Layout Supplement

The layout supplement records the secondary diagnostic rows summarized in the RQ2 table. It
is not part of the 82-task primary estimate. The first audit view uses broad acceptance on the
aligned 56-task multi-Skill subset. In this supplement, Origin and Origin-flat each reach 126/280
broad passes, only +2 over the comparable Baseline, while Progressive Disclosure reaches 141/280.
The strict column in Table 16 shows why the main text uses the stricter RQ2 denominator: the
source-derived layouts tie the comparable Baseline under strict reward.

Table 16: Layout-sensitivity supplement for the aligned 56-task multi-Skill subset. Broad
acceptance is retained as a diagnostic view; strict reward remains the RQ2 primary outcome.

Condition                Broad pass Broad rate Strict pass Runtime success Interpretation
Baseline                   124/280         44.3%   112/280         219/280 Comparable controlled anchor on the
                                                                           same 56 tasks.
Origin                     126/280         45.0%   112/280         246/280 Original SkillsBench source layout.
Origin-flat                126/280         45.0%   112/280         235/280 Flattened original source layout.
Progressive Disclosure     141/280         50.4%   126/280         228/280 Controlled PD layout on the same subset.



E.2    Origin-Flat Layout Ablation

Origin-flat is a flattening ablation of the original SkillsBench layout. It is directly observed on the 56
tasks whose source layout contains multiple Skills. For the remaining 26 single-Skill tasks, flattening
removes no source-layout distinction: the single source Skill collapses to the same accounting role
as Baseline. Table 17 therefore reports two views. The observed 56-task view is the direct ablation.


                                                          22
SkillJuror


The 82-task imputed view instead combines the observed Origin-flat rows with Baseline rows on
the 26 single-Skill tasks. This imputed view is an audit of layout accounting, not a new primary
condition.
Table 17: Origin-flat accounting views under strict reward. Tokens/pass and Cost/pass use the
same cache-adjusted protocol as Table 3.

Condition    Accounting set Strict pass Runtime Min/pass Tokens/pass Cost/pass Role
Baseline     56 observed     112/280     219/280     21.7        0.25M       $1.52 Comparable anchor for the
                                                                                   multi-Skill subset.
Origin-flat 56 observed      112/280     235/280     20.1        0.37M       $1.92 Direct flattening ablation used in
                                                                                   Table 3.
Baseline    82 primary       172/410     313/410     20.1        0.22M       $1.28 Main Baseline.
Origin-flat 82 imputed       172/410     329/410     19.1        0.30M       $1.54 Observed 56-task Origin-flat rows
                                                                                   plus Baseline values for the 26
                                                                                   single-Skill tasks.



The two views lead to the same substantive conclusion. On the observed 56-task subset, Origin-flat
ties the comparable Baseline in strict passes but uses more displayed tokens and estimated cost per
strict pass. In the 82-task accounting, Origin-flat again ties Baseline in strict pass count (172/410).
Flattening the source layout alone does not explain the strict-pass gain attributed to Progressive
Disclosure in the main RQ2 comparison.
The selected RQ4 translation patterns are supported by high-signal strata where outcome, efficiency,
and process metrics move together. Low-n domains and mixed data/document/finance groups are
not used as main claims because their effects are useful diagnostics but less stable as population
summaries.
Table 18: Selected RQ4 support strata used to motivate the four main translation patterns.

Support stratum             n Why selected
Code/security tests        13 Pass +20.0%, runtime +15.4%, minutes/pass -11.8, with process and outcome metrics
                              moving in the same direction.
Numeric tolerance          14 Pass -11.4% despite higher uptake evidence, separating local uptake from final numeric
                              alignment.
Media processing            8 Pass -12.5% and minutes/pass +129 with large fanout/helper increases.
Optimization/control       12 Runtime +25.0% and higher uptake evidence with remaining pass/runtime alignment
                              risk.



               Table 19: Exploratory strata not foregrounded in the RQ4 main text.

Not foregrounded                Reason
Data/document/office and fi-    Often show conditional gains and high uptake, but runtime and cost are mixed; better
nance                           treated as process/outcome trade-off evidence.
Small-n domains                 Useful for audit completeness but too small for headline moderator claims.
All two-dimensional combina-    The cross-product of domain, workflow, validation, artifact, and cost variables is
tions                           exploratory and would overstate precision.




                                                        23

