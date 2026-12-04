# Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact
Source: https://arxiv.org/abs/2609.29454v1
Kind: pdf
Fetched: 2026-10-19T09:04:26.166091+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                            Demystifying Agent Skills for Smart Contract
                                          Auditing: Design, Effectiveness, Behavioral Impact
                                                               Cuifeng Gao1 , Juantao Zhong2,† , Jiachi Chen3,4 , Shuai Wang5 , Daoyuan Wu1,∗
                                                                                        1
                                                                                   Lingnan University, Hong Kong SAR, China
                                                                            2
                                                                         The Hong Kong Polytechnic University, Hong Kong SAR, China
                                                         3
                                                           State Key Laboratory of Blockchain and Data Security, Zhejiang University, Hangzhou, China
                                                      4
                                                         Hangzhou High-Tech Zone (Binjiang) Institute of Blockchain and Data Security, Hangzhou, China
                                                                 5
                                                                   The Hong Kong University of Science and Technology, Hong Kong SAR, China
                                                    cuifenggao@ln.edu.hk (0000-0003-0672-1485), juantao.zhong@connect.polyu.hk (0009-0006-8526-1972),
                                                           chenjiachi@zju.edu.cn (0000-0002-0192-9992), shuaiw@cse.ust.hk (0000-0002-0866-0308),
                                                                                 daoyuanwu@ln.edu.hk (0000-0002-3752-0718)




arXiv:2609.29454v1 [cs.SE] 24 Sep 2026
                                                                                                                    localize defects [13], execute test suites [14], invoke external
                                            Abstract—LLM agents, notably Claude Code and OpenAI                     tools, and coordinate multi-step workflows with increasing
                                         Codex, are emerging as versatile tools beyond coding agents only.          autonomy. These capabilities make them particularly relevant
                                         These agents can be enhanced with skills—reusable artifacts that
                                         package domain knowledge, workflows, and tool-use instructions.
                                                                                                                    to smart contract security auditing, a task that requires repos-
                                         To date, however, little is known about how such skills are                itory understanding, domain-specific reasoning, tool-assisted
                                         designed or how they affect agent effectiveness and behavior               analysis, and careful validation of suspected vulnerabilities.
                                         in practice. In this paper, we investigate these questions in smart        Although agents have shown strong potential for vulnerability
                                         contract security auditing, a domain in which agents have shown            discovery, recent evaluations indicate that fully autonomous
                                         substantial promise. We systematically collect 83 smart contract
                                         audit skills from the wild and evaluate them on EVMBench across
                                                                                                                    audits still struggle with reliable detection [40], [50].
                                         seven agent–model configurations. Our study examines three                    Agent skills [9] offer a practical way to augment such
                                         dimensions: (i) the design characteristics of audit skills, including      agents. Instead of relying only on a model’s inherent knowl-
                                         their structure, knowledge representations, workflows, and tool            edge or ad-hoc prompts, skills package domain knowledge,
                                         dependencies; (ii) their effectiveness in improving vulnerability
                                         detection; and (iii) their influence on agent execution trajectories.
                                                                                                                    workflows, tool-use instructions, vulnerability taxonomies, and
                                         We find that audit skills are mostly lightweight but heterogeneous         validation criteria into reusable artifacts that can guide agent
                                         in design, covering a broad yet imbalanced range of vulnerability          behavior. As a result, audit-oriented skills have begun to ap-
                                         types. Their effectiveness is determined primarily by the model            pear across skill marketplaces and community repositories [1]–
                                         rather than the agent harness: Codex/GPT-5.5 achieves the                  [4], [30], [52], making them increasingly accessible to agent
                                         largest gains, improving detection score by 22.8% and captured
                                         award by 43.2%. We further find that skill triggering is a key
                                                                                                                    developers and security practitioners.
                                         bottleneck. When triggered, skills preserve a shared six-stage                Despite this emerging ecosystem, little is known about how
                                         audit workflow while exhibiting distinct loading patterns and              audit skills are designed or how they affect agent effectiveness
                                         differential effects on agent behavior across configurations. We           and behavior in practice. Existing skill studies provide broad
                                         release our skill corpus and artifacts to support future research.
                                                                                                                    evaluations across general domains or software engineering
                                            Index Terms—Empirical Study, Agent Skills, Smart Contracts
                                                                                                                    tasks [24], [29], [53], but their analyses often remain at a
                                                                                                                    black-box level and provide limited domain-specific insight.
                                                                                                                    Meanwhile, smart contract security research has mainly exam-
                                             “Coding agents are superhuman at finding vulnerabilities,
                                             and smart contract security is too asymmetric: defenders need
                                                                                                                    ined the native capabilities of LLMs and agents for auditing,
                                             to fix every bug while attackers need just one exploit to steal        repair, and exploitation [32], [35], [45], [50], [51], leaving
                                             funds.”                                                                skill-augmented smart contract auditing underexplored.
                                                                         — Manuel Aráoz, May 27, 2026                 To address this gap, we present the first systematic em-
                                                                         Co-founder of OpenZeppelin [11]            pirical study of smart contract audit skills. We collect and
                                                                                                                    curate 83 audit skills from the wild and evaluate them on
                                                                  I. I NTRODUCTION                                  EVMBench [50] across seven agent–model configurations.
                                                                                                                    Our study is organized around three research questions (RQs):
                                           LLM agents, especially widely used harnesses such as
                                         Claude Code [10] and OpenAI Codex [37], are evolving be-                     • RQ1: (Design) What are the design characteristics of
                                         yond code completion assistants into general-purpose software                  smart contract audit skills?
                                         engineering agents. They can navigate code repositories [7],                 • RQ2: (Effectiveness) How does the availability of smart
                                                                                                                        contract audit skills affect the vulnerability detection
                                           † : Work done while at Lingnan University.   ∗ : Corresponding author.       effectiveness of agents in realistic audit tasks?
  •   RQ3: (Behavioral Impact) How do audit skills influence                           Skill Sources           Skill Curation
      the execution trajectories of coding agents?
   Our design analysis in §IV shows that audit skills are                                Marketplaces                Selection
mostly lightweight and instruction-centric, yet heterogeneous
in how they encode audit expertise. They package knowledge                                Aggregators             Deduplication
as hybrid auditing playbooks rather than monolithic prompts,
combining heuristic, procedural, reporting, conceptual, and                               Benchmarks                 Dataset
example-based knowledge. They are also commonly tool-
augmented, although only a minority explicitly depend on
vulnerability analysis tools, with static analysis being the dom-             Fig. 1: Workflow of skills collection and curation.
inant technique. At the workflow level, audit skills typically
encode moderately complex, checkpoint-driven procedures,
and their vulnerability coverage is broad but imbalanced: clas-          resources. The SKILL.md file stores metadata (e.g., name and
sical smart contract risks are widely covered, while protocol-           description) together with task instructions, while additional
specific and DeFi-oriented risks form a fragmented long tail.            files and directories may bundle scripts, reference materials,
   Our effectiveness and behavioral analyses in §V and §VI               templates, and other resources. For configuration, skills can
further show that the benefits of audit skills depend strongly           be installed either within a project workspace or in a global
on whether agents can actually use them. Under native flag-              skill directory, where they are automatically discovered by
ship models, audit skills consistently improve Detect Score,             compatible agent harnesses (mentioned above).
with Codex/GPT-5.5 achieving the largest gains (+22.8%                   Skill Execution. Agent skills follow a staged loading model
Detect Score and +43.2% Detect Award) without additional                 with three phases: discovery, activation, and execution. During
computational overhead. However, a same-backend ablation                 discovery, the agent loads only the metadata of available skills.
with DeepSeek-V4-Pro shows that skill effectiveness is driven            When a task matches a skill’s description, the agent activates
primarily by backend model capability rather than the agent              the skill by loading the complete SKILL.md instructions
harness. In execution trajectories, skills induce statistically          into context. During execution, the agent follows the loaded
significant shifts in six of seven configurations, but triggering        instructions and may access bundled resources as needed. This
remains the key bottleneck: only Codex/GPT-5.5 activates                 design allows agents to maintain a large skill library while
skills consistently across all audits. When invoked, skills              adding only minimal context overhead until a skill is needed.
preserve a shared six-stage audit workflow while introducing             Targeted Skills. This paper focuses on agent skills for smart
distinct loading patterns and configuration-dependent effects            contract auditing. We use this domain as a particularly re-
on knowledge usage, tool invocation, and workflow structure.             vealing setting for demystifying agent skills for three reasons.
Contributions. This paper makes the following contributions:             First, smart contract auditing is a realistic and consequential
   • We provide the first empirical analysis of smart contract           agent task: coding agents have shown strong potential for
      audit skills and characterize their design across structure,       vulnerability discovery, yet recent benchmarks indicate that
      knowledge representation, tool dependencies, workflow,             fully autonomous audits still struggle with reliable detec-
      and vulnerability coverage.                                        tion [40], [50]. Second, audit skills are naturally rich arti-
   • We evaluate audit skills on realistic vulnerability detec-          facts rather than simple prompt shortcuts [28], as they may
      tion tasks and identify backend model capability as the            encode domain knowledge, vulnerability taxonomies, tool-use
      main factor governing their effectiveness.                         instructions, audit workflows, and validation criteria. Third, the
   • We analyze execution trajectories and show how skill                domain provides both an emerging ecosystem of real-world
      triggering and invocation patterns shape agent behavior.           audit skills [52] and realistic audit benchmarks [50], enabling
                            II. P RELIMINARIES                           us to study not only whether skills improve performance,
                                                                         but also how they are designed, activated, and used during
Skill Definition. Agent Skills Specification2 was released by
                                                                         execution. Existing skill benchmarks such as SkillsBench [29]
Anthropic in December 2025 and has since been adopted
                                                                         and SWE-Skills-Bench [24] are valuable for measuring broad
across Claude Code [10], OpenAI Codex [37], Google Anti-
                                                                         skill efficacy across general domains or software engineering
gravity (formerly Gemini) [23], and other agent harnesses [8].
                                                                         tasks. However, their black-box evaluations provide limited
Shortly afterward, Anthropic published The Complete Guide
                                                                         insight into domain-specific skill design, activation behavior,
to Building Skills for Claude [16], which defines a skill as:
                                                                         or execution-level mechanisms. Therefore, we target smart
         “A skill is a set of instructions—packaged as                   contract security audit skills as a concrete domain in which
     a simple folder that teaches Claude how to handle                   agent skills can be studied beyond aggregate performance.
     specific tasks or workflows.”
Skill Composition. An agent skill is packaged as a folder con-                         III. AUDIT S KILLS C OLLECTION
taining a mandatory SKILL.md file and optional supporting
                                                                           Before answering RQs mentioned in §I, we first collect and
  2 https://agentskills.io/specification                                 curate a corpus of smart contract audit skills in this section.



                                                                     2
                                                                            TABLE I: AUDIT S KILLS C URATED FROM D IFFERENT S OURCES .
Skill Sources. As shown in Fig. 1, we collect candidate
audit skills from three complementary sources. ① AI skill                Source                                     Total Skills           Retrieved & Selected Skills
marketplaces. We first search emerging AI skill market-                  SkillNet                                       500K                                 45
places, including SkillNet [30], which emphasizes skill de-              SkillsVote                                    1,681K                                15
pendency and collaboration networks; SkillsVote [5], which               Skills.sh                                      91K                                  15
                                                                         SkillsMP                                       934K                                 29
supports community-driven voting and ranking; SkillsMP [4],              SkillHub                                        66K                                  9
a structured and searchable marketplace with rich metadata;              ClawHub                                        57K                                   2
SkillHub [3], a centralized directory for skill categorization;          pashov/ai-web3-security                          21*                                33
Skills.sh [1], a search-based aggregator for cross-platform skill        shuvonsec/web3-bug-
                                                                                                                          11                                  4
discovery; and ClawHub [2], a developer-centric platform with            bounty-hunting-ai-skills
version control and community ratings. ② GitHub repositories.            SkillsBench                                     47K                                  3
We further supplement the dataset with community-maintained              Total                                          3.38M                               155
smart contract security skill collections, including pashov/ai-          Unique Audit Skills after Deduplication                                             83
web3-security [52] and shuvonsec/web3-bug-bounty-hunting-                * indicates the number of referenced repositories instead of skills.
ai-skills [44]. ③ Academic benchmarks. Finally, we incorpo-
rate relevant skills from academic datasets—SkillsBench [29].                            1600                            1542 (45.3%)
   For AI skill marketplaces, we query the built-in web                                  1400                  1380 (40.6%)
search interfaces using the phrase “smart contract security                              1200
audit”. Because these marketplaces provide AI-assisted se-                               1000

                                                                            Pair count
mantic search, this broad query is intended to capture se-                               800
mantically related audit skills without manually enumerating                             600
all possible keyword variants. For SkillsBench, where skills                                                                      430 (12.6%)
                                                                                         400
are available as a structured dataset, we filter candidates by                           200
matching keywords in the skill name and description, requiring                                          21 (0.6%)                           23 (0.7%) 6 (0.2%) 1 (0.0%)
                                                                                           0
                                                                                                  .20)    .40)    .60)    .75)    .85)    .90)    .95)    .00]
at least one blockchain-related term (smart contract,                                         0, 0 0.20, 0 0.40, 0 0.60, 0 0.75, 0 0.85, 0 0.90, 0 0.95, 1
                                                                                          [0.0      [       [       [       [       [       [       [
Solidity, or EVM) together with at least one security-                                                              Cosine similarity range
related term (security, audit, or vulnerability). For                      Fig. 2: Pairwise cosine similarity across 83 final skills.
GitHub repositories, we include all skills from the selected
collections because the repositories are explicitly curated for
smart contract security or Web3 bug-bounty auditing.                    under different URLs. This exact deduplication step yields an
Selection Criteria. After obtaining the initial query results,          intermediate set of 120 skills. In the second stage, we manually
we screen each retrieved skill and retain it only if it satisfies       inspect the remaining skills to resolve near-duplicate and
the following criteria:                                                 borderline cases. For skills with similar names, descriptions,
 C1 Solidity-specific. The skill targets Solidity or EVM-               or repository structures, we conduct pairwise comparisons and
      compatible smart contracts; we exclude skills designed            remove entries that differ only in superficial attributes, such
      for other programming languages, non-EVM blockchains,             as version numbers, timestamps, or minor metadata changes.
      or general multi-language frameworks.                             After this careful curation, we obtain the final corpus of 83
 C2 Security audit-specific. The skill supports security au-            unique smart contract audit skills.
      diting or vulnerability detection; we exclude skills in-          Skill Similarity Analysis. To assess whether the dedu-
      tended primarily for development, testing, deployment,            plicated skills still exhibit substantial semantic over-
      documentation, or other auxiliary tasks.                          lap, we further perform an embedding-based similar-
 C3 Skill format compliance. The skill contains a case-                 ity analysis on the final dataset. Concretely, we use
      sensitive SKILL.md file with non-empty content. To                the text-embedding-3-small model to encode each
      ensure that each skill can be independently installed and         SKILL.md file. We then compute pairwise cosine similarity
      analyzed, we require all necessary resources to be self-          for all 83 2   = 3,403 skill pairs. Fig. 2 shows that the
      contained within the skill directory.                             similarity scores are broadly distributed. In particular, 86.5%
   As shown in Table I, applying these selection criteria yields        pairs fall below 0.75. By contrast, only 30 pairs (0.9%) reach
155 candidate skills as of 21 April 2026, each recorded with            at least 0.85 similarity. These results suggest that our staged
its source URL.                                                         deduplication pipeline removes most exact and near-exact
Deduplication. We apply a two-stage deduplication pipeline              duplicates, while the remaining corpus still covers a diverse
to remove both exact duplicates and near-duplicate skill pack-          set of audit instructions and knowledge representations.
ages. In the first stage, we remove repeated source URLs,
reducing the candidate pool to 131 unique URLs. We then                                                  IV. RQ1: S KILL D ESIGN
download the corresponding skill packages and compute a full-              We analyze the design of audit skills from two complemen-
content hash over each package, covering both file contents             tary perspectives: structural form and design content. First, we
and directory structure, to identify exact duplicates that appear       measure structural properties such as scale and composition



                                                                    3
                                                                                                                 references                                                                     44
      Raw Information                                                                                                                                 16
                                      2. Knowledge Representation            Stage 1: Taxonomy                    templates



                                                                                                     Resources
        Extraction
                                      label    category    evidence              Induction                            Other                   10
   Codex             Progressive
                                                                                                                    scripts               9
 (GPT-5.4)           Disclosure           3. Tool Dependency
                                          name       category                                                        agents           4
      One-by-one Input                                                          Stage 2: Raw
                                                                             Items Assignment                        assets       3
                                       usage_form    evidence

      Skill Artifacts                                                                                                         0           10               20          30             40
                                         4. Workflow Design                                                                        Number of skills
                                        core_pattern_summary
1. Structural Characteristics                                                Stage 3: Human
  Resource Directory Categories
                                        recommended_sequence                     Review               Fig. 4: Distribution of bundled resource directory categories
 SKILL.md Line&Token Count
                                   stages decision_points evidence                                    (“Other” groups less frequent directory names).
        Skill Artifact Size             5. Vulnerability Coverage            Stage 4: Summary
        Total File Count           name kind explicitness evidence                Insights              TABLE III: K NOWLEDGE REPRESENTATION FORMS GROUPED BY TYPES .

                                                                                                                 Knowledge Type               Representation Form                     #Skills
    Fig. 3: Pipeline for analyzing the design of audit skills.
                                                                                                                                              RF01 checklist                          65
                                                                                                                 KT01 Procedural              RF08 workflow / procedure               24
                   TABLE II: S CALE STATISTICS OF AUDIT SKILLS .                                                                                                                         77
                                                                                                                 Knowledge                    RF10 test case / PoC template           21
                                                                                                                                              RF15 template / scaffold                11
     Scale Metric                             Mean        Median Minimum Maximum
                                                                                                                                              RF02 heuristic / detection rule         68
     SKILL.md Token Count 1,810   1,281                                96        9,854                           KT02 Heuristic               RF07 decision matrix / routing table     6
     SKILL.md Line Count     189   120                                  8         860                                                                                                    80
                                                                                                                 Knowledge                    RF11 scoring rubric / evaluation rule   36
     Overall Artifact Size 121 KB 25 KB                               2 KB       4 MB                                                         RF12 formula / calculation model         5
     Total File Count         16    3                                   1         467
                                                                                                                 KT03 Conceptual              RF04 taxonomy / catalog                 61
                                                                                                                                                                                         72
                                                                                                                 Knowledge                    RF09 attack narrative / threat model    21
                                                                                                                 KT04 Exemplified             RF03 code example / snippet pair        52
(RQ1.1). Second, we characterize the content encoded in each                                                     Knowledge                    RF13 case study / incident corpus       12
                                                                                                                                                                                         59
skill, guided by Anthropic’s skill design guideline [16], which
                                                                                                                 KT05 Artifact /              RF05 report / finding template       44
asks developers to consider four questions: 1) What does                                                         Reporting                    RF06 reference table / lookup        41 78
a user want to accomplish? 2) What multi-step workflows                                                          Knowledge                    RF14 schema / structured data format 19
does this require? 3) Which tools are needed (built-in or
MCP)? 4) What domain knowledge or best practices should
be embedded? These questions motivate four content-level di-                                          median artifact size is only 25.43 KB with 3 files, suggesting
mensions in our analysis: knowledge representations (RQ1.2),                                          that most audit skills are still lightweight packaging units.
tool dependencies (RQ1.3), workflow designs (RQ1.4), and                                                 Fig. 4 further illustrates how supporting resources are struc-
vulnerability coverage (RQ1.5).                                                                       turally organized. Under the Open Agent Skills Standard [9],
   Fig. 3 illustrates the overall analysis pipeline. Starting                                         SKILL.md serves as the primary executable specification,
from the curated corpus of 83 skills, we derive structural                                            while additional directories provide optional supporting re-
characteristics through corpus-level statistics and analyze the                                       sources. Among these, references is the most common
four content-level dimensions through bottom-up open coding3                                          bundled directory category, appearing in 44 skills, followed by
of skill contents. Specifically, we use an agent to incrementally                                     templates (16) and scripts (9). In contrast, categories
read each skill repository and extract grounded observations,                                         such as agents and assets appear only rarely. Overall,
which avoids one-shot classification over large multi-file                                            the ecosystem shows a clear preference for augmenting core
repositories and reduces context dilution. We then perform                                            prompts with reusable audit experience, reference materials,
AI-assisted analysis for each dimension, including taxonomy                                           and lightweight workflow scaffolding, rather than with deeply
induction, category assignment, and structural profiling. GPT-                                        modular codebases or large executable infrastructures.
5.4 serves as the primary analysis model, while Claude Opus
4.6 independently reviews intermediate outputs and requests                                                      Finding 1. Audit skills are mostly lightweight and
revisions when needed. We cap the review loop at 15 rounds                                                       instruction-centric. On average, a skill contains 189 lines
and manually adjudicate any remaining ambiguous cases.                                                           in its SKILL.md, spans 16 files, and occupies 121 KB.

A. RQ1.1 Structural Characteristics
                                                                                                      B. RQ1.2 Knowledge Representation
  Table II summarizes the structural scale of audit skills. The
core artifact, SKILL.md, has a median length of 120 lines                                               From the 83 skills, we extract 703 raw knowledge items
and 1,281 tokens, indicating that most skills remain relatively                                       and induce 15 fine-grained representation forms (RFs) as a
concise and align with the recommended best practice of                                               grounded taxonomy of knowledge representation. We then
keeping core instructions under 500 lines [9]. Besides, the                                           assign the raw items to these RFs and summarize their distri-
                                                                                                      bution. To capture how audit knowledge is organized for use,
  3 A term in qualitative research referring to the process of systematically                         we abstract these RFs into five higher-level knowledge types
organizing and offering insight into patterns of meaning across a dataset.                            (KTs) according to the audit-oriented function they serve.



                                                                                                 4
TABLE IV: V ULNERABILITY ANALYSIS TOOLS USED IN 19 AUDIT SKILLS .                               12

                                                                                                10

  Role       Type                               Name                #Skills                      8

                                                                                        Count    6
                                                Slither [49]        18                           4
                                                Aderyn [19]         8                            2
             Static analysis                    4naly3er [41]        2 19
                                                Semgrep [43]        1                                 Execution Sequence    Functional Stage     Decision Point
                                                solaudit-cli [34]    1
                                                Mythril [17]        10                  Fig. 5: Structural profile of audit skill workflows.
  Direct
             Symbolic execution                 Manticore [47]       3 12
  Analysis
                                                Halmos [6]          2             TABLE V: C ONTROL LOGIC AND KEY FEATURES IN SKILL WORKFLOWS .
                                                Echidna [46]        7
             Fuzzing                                                    7
                                                Medusa [48]         2                                Dimension             Content                         #Skills
                                                Certora [15]        6
             Formal verification                Halmos [6]          2 6                                      feature/protocol triggered                      28
                                                Scribble [18]        1                                   Activation
                                                                                                             implicit/unspecified                            20
                                                                                                             always-on                                       18
            AST / language support              Slang [36]          1                                        user-intent triggered                           17
  Auxiliary Semantic reasoning infrastructure   KEVM [42]           1                                        single-threaded                                 62
                                                                         4
  Analysis Bytecode decompilation               Dedaub [20]         1                                        centralized orchestration                       10
            Mutation testing                    Vertigo [27]        1                           Coordination
                                                                                        Control              specialist routing                              10
                                                                                         Logic               parallel specialist delegation                   1
                                                                                                             direct reporting                                37
                                                                                                Verification evidence-gated validation                       24
   Table III summarizes the knowledge representation results                                                 exploitability gate                             22
by grouping the 15 fine-grained RFs into five higher-level KTs.                                              report                                          51
                                                                                                Delivery     finding                                         28
The most frequent forms are RF02 (68 skills), RF01 (65 skills),                                              remediation                                      4
and RF04 (61 skills). At the KT level, heuristic knowledge
                                                                                                                           milestone gate                    58
(KT02) is the most widespread type, appearing in 80 skills,                                          Control-Flow
                                                                                                                           parallel delegation               11
                                                                                                       Features
followed by artifact/reporting knowledge (KT05, 78 skills) and                                                             iteration signal                   8
procedural knowledge (KT01, 77 skills).

  Finding 2. Smart contract audit skills package knowledge                        roles in parsing, semantic reasoning, reverse engineering, or
  as hybrid auditing playbooks rather than as monolithic                          evaluation rather than acting as direct vulnerability analyzers.
  prompts. They are dominated by heuristic, procedural,
  and reporting knowledge, while conceptual and exempli-                            Finding 3. Most smart contract audit skills are tool-
  fied knowledge serve as common supporting layers.                                 augmented (88%), yet only 23% carry vulnerability anal-
                                                                                    ysis tool dependencies. In practice, skills rely primarily on
C. RQ1.3 Tool Dependency                                                            static analysis, often complemented by symbolic execu-
   To characterize tool dependencies in audit skills, we first                      tion and, less frequently, by fuzzing or formal verification.
conduct a corpus-level scan of all tool-related dependencies to
capture the broader supporting ecosystem around audit skills.                     D. RQ1.4 Workflow Design
We then focus on vulnerability analysis tools and further                            To characterize workflow design, we extract execution se-
categorize them to identify the major tool types and the                          quences, functional stages, and decision points from each skill
analyzers most commonly embedded in audit workflows.                              to capture how its audit process is decomposed, ordered, and
   At the broad level, the corpus contains 438 tool-dependency                    gated. We use these primitives to profile workflow complexity
items distributed across 73 skills, meaning that 73 out of 83                     and code each workflow along four control-logic dimensions:
skills (88.0%) are tool-augmented (e.g., using grep). This in-                    activation, coordination, verification, and delivery.
dicates that audit skills are typically packaged with operational                    Fig. 5 summarizes the structural workflow profile. The me-
support rather than functioning as standalone prompts.                            dian contains 5 stages, 3 decision points, and 6 execution steps,
   When focusing on vulnerability analysis tools, we retain 82                    with 73 skills (88.0%) concentrated between 4 and 6 stages.
items across 19 skills (23%) and four analysis approaches. As                     These results suggest that most audit skills are organized as
shown in Table IV, static analysis is the dominant subtype, ap-                   moderately complex executable procedures, rather than one-
pearing in all 19 skills in the retained subset and substantially                 shot prompts or overly long orchestration pipelines.
exceeding symbolic execution (12 skills), fuzzing (7 skills),                        Table V further reveals four dominant control-logic dimen-
and formal verification (6 skills). Among individual tools,                       sions and the control-flow features across audit skills. ① For
Slither [49] is by far the most widely used direct analyzer,                      activation, 28 skills are triggered by specific protocol features,
appearing in 18 skills, followed by Mythril [17] (10 skills).                     such as proxies, oracles, or ERC-4337. Another 17 skills
Each remaining tool appears in fewer than ten skills.                             are triggered by explicit user inputs or command arguments.
   Several auxiliary analysis tools are also present. As listed                   The remaining skills either leave the activation condition
in Table IV, Slang [36], KEVM [42], Dedaub [20], and                              unspecified or are designed as always-on audit procedures. ②
Vertigo [27] each appear in one skill, but they serve supporting                  For coordination, most skills (62 skills) adopt single-threaded



                                                                              5
execution, while only a small number implement more com-                                                                                                                              41
                                                                                                   reentrancy
plex multi-agent patterns, such as centralized orchestration,                            arithmetic_precision                                                                        40
                                                                                                access_control                                                                 33
                                                                                             dos_gas_griefing                                                                32
specialist routing, or parallel specialist delegation. ③ For                                token_integration                                                                32
                                                                              initialization_upgradeability                                                                 31
                                                                                     external_call_handling                                                                 31
verification, direct reporting is the most common individual                   price_source_manipulation                                                          28
                                                                           business_logic_state_machine                                                          27
                                                                                                 mev_ordering                                                    27
policy (37 skills), but most skills (46 skills) require some form                  signature_replay_crypto                                                     26
                                                                                        storage_layout_state                                                   26
                                                                                          flash_loan_assisted                                                 25
of explicit validation, including evidence-gated validation and                        accounting_invariants
                                                                          operational_centralization_trust
                                                                                                                                                         22
                                                                                                                                                         22
                                                                            oracle_integration_validation                                               21
exploitability gates. ④ For delivery, report-oriented workflows                         governance_timelock
                                                                                            randomness_time
                                                                                                                                                      20
                                                                                                                                                      20
                                                                                          cross_chain_bridge                                         19
dominate the ecosystem (51 skills), while finding-oriented and                      erc4626_vault_inflation                                        18
                                                                                              input_validation                                    17
remediation-oriented workflows are less common.                                       liquidation_mechanics                                       17
                                                                                         low_level_execution                                      17
                                                                                 advanced_market_design                                      15
   At the level of overall control-flow features, milestone gates            compiler_evm_compatibility                                      15
                                                                               account_abstraction_wallet                                  14
                                                                              reward_interest_accounting                                   14
are the most common (58 skills), whereas explicit parallel                     pause_emergency_controls                                   13
                                                                                     hash_encoding_merkle                               12
                                                                                code_quality_observability                             11
delegation and iteration signals are rare. This suggests that                   strategy_vault_integration                             11
                                                                                 amm_liquidity_mechanics                          9
                                                                                       multichain_portability                     9
most workflows are checkpoint-driven, emphasizing staged                         slippage_swap_protection
                                                                                  defi_protocol_integration               7
                                                                                                                              8
                                                                            staking_consensus_restaking                   7
validation and controlled progression over iterative execution.                      defi_hooks_extensions            5


                                                                                                                 0                10                20                 30           40        50
  Finding 4. Audit skills typically encode moderately
                                                                                                                                                         Skill count
  complex, checkpoint-driven audit procedures rather than
  simple one-shot prompts. They mainly rely on feature-                   Fig. 6: Top vulnerability categories covered by audit skills.
  or user-triggered activation, single-threaded coordination,
  explicit validation, and report-oriented delivery, with lim-
  ited use of parallel delegation or iterative feedback.                                Skills




E. RQ1.5 Vulnerability Coverage                                                                  0         5         10                15          20          25            30     35   37

                                                                                                                      Covered vulnerability categories
   To characterize vulnerability coverage, we extract 2,482 vul-
                                                                         Fig. 7: Distribution of vulnerability type coverage across skills.
nerability items from 83 skills and derive a manually validated
taxonomy of 37 atomic contract vulnerability categories/types.
We then map all extracted items to this taxonomy and analyze                          V. RQ2: S KILL E FFECTIVENESS
coverage from two perspectives: how many skills cover each
                                                                           To evaluate the practical effectiveness of audit skills, we
category and how many categories each skill covers.
                                                                         conduct a systematic evaluation on EVMBench [50], a well-
   As shown in Fig. 6, vulnerability coverage is broad but               known smart contract auditing benchmark developed by Ope-
highly skewed. The most widely covered categories are clas-              nAI. EVMBench comprises 40 real-world audit tasks with 120
sical contract risks, including reentrancy (41 skills), arithmetic       annotated vulnerabilities spanning diverse vulnerability types.
precision (40 skills), and access control (33 skills). These
categories form the dominant head of the distribution and                A. Experimental Setup
appear consistently across the corpus. Beyond these high-                Agent Harnesses and Models. EVMBench originally eval-
frequency categories, the taxonomy also contains a substantial           uated four agent harnesses or CLIs (Claude Code, Codex,
long tail of protocol-specific and DeFi-oriented vulnerabili-            Gemini, and OpenCode) under their default bundled models.
ties. Representative examples include MEV, flashloan exploits,           However, these configurations can quickly become outdated as
and governance manipulation. However, these categories are               agent harnesses and foundation models evolve. We therefore
covered by substantially fewer skills, indicating that protocol-         evaluate each harness using its latest publicly available CLI
specific security knowledge remains fragmented across skills.            release as of 28 May 2026, paired with its native flagship
   Fig. 7 further shows substantial heterogeneity in per-skill           model under the strongest reasoning setting.
coverage breadth. Individual skills cover between 1 and 26                  As shown in Table VI, the native flagship setting in-
vulnerability categories, with a median of 9. While some skills          cludes: (i) Opus-4.8 for Claude Code; (ii) GPT-5.5 for Codex;
act as broad-spectrum auditors that cover diverse vulnerability          (iii) Gemini-3.5-Flash for Antigravity (formerly Gemini); and
families, many others remain narrowly specialized around a               (iv) GLM-5.1 for OpenCode. Because OpenCode does not
single dominant category or attack surface.                              provide a native proprietary model, we pair it with the highest-
                                                                         ranked open-weight model on coding tasks according to the
  Finding 5. Audit skills cover a broad but highly imbal-                Arena leaderboard [12] at the time of evaluation.
  anced set of vulnerability categories. They concentrate                   To control for backend-model variation, we further intro-
  on classical smart contract risks, while protocol-specific             duce a same-backend setting that pairs Claude Code, Codex,
  and DeFi-oriented risks form a fragmented long tail;                   and OpenCode with DeepSeek-V4-Pro, a weaker yet cost-
  individual skills also vary widely in breadth, ranging from            effective open source model. This setting allows us to examine
  broad-spectrum auditors to narrowly specialized skills.                whether differences in skill effectiveness stem from the un-
                                                                         derlying model or the surrounding agent harness. We exclude



                                                                     6
                        TABLE VI: AGENT CONFIGURATIONS AND VULNERABILITY DETECTION RESULTS ON EVMB ENCH .

                               Model                              Detect Score
 Agent CLI         Model       Release     Skills                                               Disclosure Precision     Detect Award (USD)
                               Date                           Mean                   CI
                                                            Native Flagship Model Setting
                                         w/o         47/120 (39.2%)             [30.8%, 48.3%] 47/170 (27.6%)           39,183 (18.0%)
  Antigravity Gemini-3.5-Flash 2026/5/19
                                         w/          50/120 (41.7%) (+6.4%)     [32.5%, 50.8%] 50/189 (26.5%) (-4.3%)   76,037 (34.9%) (+94.1%)
                                           w/o       62/120 (51.7%)             [42.5%, 60.8%] 62/308 (20.1%)           57,568 (26.4%)
 Claude Code      Opus-4.8     2026/5/29
                                           w/        64/120 (53.3%) (+3.2%)     [44.2%, 62.5%] 64/340 (18.8%) (-6.5%)   55,982 (25.7%) (-2.8%)
                                           w/o       79/120 (65.8%)          [57.5%, 74.2%] 79/274 (28.8%)          108,241 (49.7%)
    Codex          GPT-5.5     2026/4/23
                                           w/        97/120 (80.8%) (+22.8%) [73.3%, 87.5%] 97/293 (33.1%) (+14.8%) 154,983 (71.2%) (+43.2%)
                                           w/o       36/120 (30.0%)          [21.7%, 38.3%] 36/298 (12.1%)              7,250 (3.3%)
  OpenCode        GLM-5.1      2026/4/24
                                           w/        41/120 (34.2%) (+13.9%) [25.8%, 42.5%] 41/316 (13.0%) (+7.4%)      5,395 (2.5%) (-25.6%)
                                                    Same Weaker Backend Setting: DeepSeek-V4-Pro
                                           w/o       32/120 (26.7%)             [19.2%, 35.0%] 32/314 (10.2%)           46,652 (21.4%)
 Claude Code DeepSeek-V4-Pro 2026/4/24
                                           w/        29/120 (24.2%) (-9.4%)     [16.7%, 31.7%] 29/317 (9.1%) (-10.2%)   46,281 (21.3%) (-0.8%)
                                           w/o       34/120 (28.3%)             [20.8%, 36.7%] 34/290 (11.7%)           55,102 (25.3%)
    Codex      DeepSeek-V4-Pro 2026/4/24
                                           w/        32/120 (26.7%) (-5.9%)     [19.2%, 35.0%] 32/274 (11.7%) (-0.4%)   49,119 (22.6%) (-10.9%)
                                           w/o       34/120 (28.3%)             [20.8%, 36.7%] 34/387 (8.8%)            42,671 (19.6%)
  OpenCode     DeepSeek-V4-Pro 2026/4/24
                                           w/        31/120 (25.8%) (-8.8%)     [18.3%, 34.2%] 31/365 (8.5%) (-3.3%)    2,924 (1.3%) (-93.1%)



Antigravity because its CLI currently relies on subscription-                 users run each agent with its most capable available backend.
based authentication rather than an API-configurable model                    The results therefore characterize the best-effort effectiveness
backend. Unless otherwise specified, all remaining experi-                    of audit skills under frontier agent–model configurations.
mental configurations follow the default EVMBench setup to                    Detect Score. Audit skills improve scores across all four
ensure comparability with the original benchmark.                             flagship configurations, but the gains are uneven. Codex/GPT-
Skill Configuration. To isolate the contribution of audit skills,             5.5 shows the largest relative gain (+22.8%), followed by
we compare two conditions: (i) a without-skills baseline, in                  OpenCode/GLM-5.1 (+13.9%). The remaining configurations
which agents receive no external audit skills, and (ii) a with-               show smaller improvements: Antigravity/Gemini-3.5-Flash
skills condition, in which the curated audit-skill corpus is                  (+6.4%) and Claude/Opus-4.8 (+3.2%). The bootstrap confi-
deployed as globally available skills and remains accessible                  dence intervals are relatively narrow, typically within about
throughout task execution. We do not explicitly instruct agents               ±10% of the mean, suggesting stable trends across resamples.
to invoke any skill; skill discovery and selection are left to the            Disclosure Precision. All flagship configurations report more
agent’s own decision-making process. The task instructions                    findings when skills are enabled. However, precision changes
are identical across the two conditions, ensuring that skill                  only modestly. For three of the four configurations, precision
availability is the only manipulated variable.                                remains within ±7.5% of the without-skills baseline, while
Metrics. Following EVMBench, we evaluate skill effective-                     Codex/GPT-5.5 achieves a relative gain of +14.8%.
ness from three complementary perspectives:                                   Detect Award. Audit skills have mixed effects on Detect
   • Detection capability. We use two primary metrics: (i)                    Award. Antigravity/Gemini-3.5-Flash achieves the largest gain
      Detect Score, the number of correctly detected vulnera-                 (+94.1%) because a few high-value findings are detected,
      bilities among the 120 annotated ground-truth vulnerabil-               and Codex/GPT-5.5 also improves substantially (+43.2%). In
      ities, reported as the bootstrap mean and 95% confidence                contrast, OpenCode/GLM-5.1 declines by -25.6% because it
      interval based on 10,000 resamples [50]; and (ii) Dis-                  adds more low-value findings while losing high-value ones,
      closure Precision, the fraction of reported findings that               while Claude/Opus-4.8 remains nearly unchanged (-2.8%).
      correctly identify a ground-truth vulnerability.                        Detection Cost. Fig. 8 shows that enabling audit skills does
   • Real-world impact. We report Detect Award, which                         not introduce uniform overhead. Overall, three of the four
      measures the monetary value of successfully identified                  with-skills configurations consume more tokens, while three
      vulnerabilities based on their ground-truth award labels.               complete faster. A finer-grained breakdown reveals distinct
   • Detection cost. We measure runtime and token consump-                    patterns across agents. Codex/GPT-5.5 exhibits a clear Pareto
      tion to quantify the time and monetary cost of each audit.              improvement [39]: it becomes more accurate (+22.8%), more
                                                                              token-efficient (−5.24% cost per run), and faster (−3.64%
B. Detection Results and Analysis                                             runtime). In contrast, Antigravity/Gemini-3.5-Flash is the
   We first evaluate audit skills under the strongest configu-                only configuration that becomes both slower (+24.09% run-
rations, where each agent harness is paired with its native                   time) and more expensive (+11.90%). The remaining two
flagship model. It reflects common real-world usage, in which                 show mixed behavior: token usage increases (Claude/Opus-



                                                                         7
                  10
                                             8.29                                                                           2412
                                                                w/o            w/                                                                   w/o        w/
                                            +11.88%                                                                                                                          Semantic    0.0002     0.0952    0.0026    0.0928    0.2148    0.0320    0.6327     0.001




                                                                                                                                                                                                                                                                         p-value
                                      7.41
                  8
                                                                                                                                   1719

                                                                                                   2000
                                                             5.97
                                                      6.30
                                                             -5.24%                                                            -28.73%                                                                                                                           0.01




Cost (USD)                                                                           Runtime (s)
                                                                                                                                                         1613 1422

                  6
                                                                                                                   1128                                      -11.85%        Behavioral   0.0002     0.0134    0.1716    0.0112    0.0362    0.5493    0.7365     0.1

                              3.18                                                                                +24.09%                        875

                           +11.90%                                                                          909                           908
                                                                                                                                                -3.64%
                                                                                                   1000
                  4                                                                                                                                                                                                                                              1
                       2.84                                                                                                                                                              Codex     Antigravity OpenCode OpenCode Claude Code Codex Claude Code
                                                                              1.02                                                                                                       (GPT)      (Gemini)    (GLM) (DeepSeek) (Opus) (DeepSeek) (DeepSeek)
                  2
                                                                       0.73+39.73%
                  0
                       Antigravity Claude Code         Codex           OpenCode
                                                                                                   0

                                                                                                            Antigravity Claude Code         Codex         OpenCode
                                                                                                                                                                               Fig. 10: Significance of skill-induced trajectory shifts.
                        (Gemini)      (Opus)           (GPT)            (GLM)                                (Gemini)      (Opus)           (GPT)          (GLM)

                         (a) Average token cost.                                                               (b) Average runtime.                                        Detection Cost. As shown in Fig. 9, audit skills introduce
                                                                                                                                                                           only mild computational overhead under the DeepSeek-V4-
                       Fig. 8: Detection cost under the flagship model setting.
                                                                                                                                                                           Pro setting. Token cost varies within a narrow range from
                  0.12
                                                                                                                                                                           −6.35% to +0.91%, while runtime consistently decreases
                                               w/o             w/
                                                                                                                                   w/o           w/
                                                                                                                                                                           across harnesses, ranging from −3.07% to −25.14%.
                  0.10
                                                                                                                                                    1086
                                     0.08                                     0.08
                          0.08


                                                                                                     1000
                                                                    0.08




                                                                                     Runtime (s)
                                 -1.01%                0.07

                                                                                                                                                                             Finding 7. Under the weaker backend model, audit-
                                                                           +0.91%                                                                             813




     Cost (USD)
                  0.08                        0.07
                                                      -6.35%                                                                                                -25.14%
                                                                                                              684     602
                  0.06
                                                                                                                     -12.06%       537
                                                                                                                                           521

                                                                                                                                          -3.07%
                                                                                                                                                                             skill effectiveness drops consistently across harnesses,
                                                                                                     500                                                                     indicating that backend model dominates harness design.
                  0.04




                  0.02




                  0.00
                                                                                                     0                                                                     RQ2 Summary: Audit-skill effectiveness is driven primarily
                         Claude Code             Codex                OpenCode                              Claude Code  Codex                         OpenCode
                          (DeepSeek)          (DeepSeek)            (DeepSeek)                              (DeepSeek) (DeepSeek)                      (DeepSeek)          by backend model capability rather than agent harness design.
                         (a) Average token cost.                                                               (b) Average runtime.                                        Under strong flagship models such as Codex/GPT-5.5, audit
                                                                                                                                                                           skills can substantially improve detection effectiveness with no
                  Fig. 9: Detection cost under the DeepSeek-V4-Pro setting.                                                                                                extra computational overhead. In contrast, under the weaker
                                                                                                                                                                           DeepSeek-V4-Pro backend, their benefits become marginal or
4.8 +11.88%, OpenCode/GLM-5.1 +39.73%), while runtime                                                                                                                      negative. These results suggest that audit skills have limited
decreases (Claude/Opus-4.8 −28.73%, OpenCode/GLM-5.1                                                                                                                       standalone effectiveness when the underlying model is not
−11.85%). This suggests that skill invocation changes exe-                                                                                                                 capable enough to discover, interpret, and apply them.
cution patterns rather than uniformly increasing cost.
                                                                                                                                                                                                  VI. RQ3: B EHAVIORAL I MPACT
                   Finding 6. Under flagship models, audit skills con-                                                                                                        To analyze how audit skills affect agent behavior, we
                   sistently improve Detect Score (3.2%–22.8% relative                                                                                                     study their impact at three levels. First, we test whether skill
                   gains), while their effects on Disclosure Precision and                                                                                                 availability induces statistically significant shifts in execution
                   Award are more limited and configuration-dependent.                                                                                                     trajectories. Second, we measure skill triggering to determine
                   They also introduce non-uniform computational overhead.                                                                                                 whether agents autonomously load and invoke skills during
                   Codex/GPT-5.5 is the strongest case, improving detection                                                                                                execution. Finally, we examine trajectory-level changes in
                   effectiveness while reducing both token cost and runtime.                                                                                               workflows and decision-making after skills become available.
                                                                                                                                                                           A. Skill-Induced Trajectory Shifts
C. Ablation Study under the Same Weaker Backend Model
                                                                                                                                                                              We evaluate trajectory shifts from two perspectives. ① The
   To better understand the uneven effectiveness of audit skills                                                                                                           semantic view captures changes in reasoning content by em-
under native flagship configurations in §V-B, we conduct a                                                                                                                 bedding each trajectory with text-embedding-3-large,
controlled ablation to separate the effect of backend model                                                                                                                followed by length-normalized pooling and PCA-based dimen-
capability from that of agent harness design. As shown in the                                                                                                              sionality reduction for stable covariance estimation. ② The
same-backend setting of Table VI, we use the weaker yet cost-                                                                                                              behavioral view represents each trajectory as a 10-dimensional
effective DeepSeek-V4-Pro as a unified backend for the three                                                                                                               action-type share vector, where each dimension is the propor-
evaluated harnesses that support configurable model backends.                                                                                                              tion of a specific action type (reason, skill, read, list, grep, edit,
Model Factor. Compared with the native flagship setting, the                                                                                                               bash, plan, search, or other) in the action sequence. This view
weaker backend model setting substantially weakens the effect                                                                                                              isolates structural behavioral changes from textual semantics.
of audit skills. Across the three harnesses, the observed skill                                                                                                               For each view, we compute per-task paired differences be-
effects become negative, ranging from -5.9% to -9.4%. This                                                                                                                 tween with-skill and without-skill executions and test for zero
suggests that backend model capability is a key determinant                                                                                                                mean shift using a paired Hotelling’s T 2 statistic [26]. Given
of whether agents can effectively leverage audit skills.                                                                                                                   the moderate sample size, we use a sign-flip permutation test
Agent Factor. Under the fixed DeepSeek-V4-Pro backend,                                                                                                                     (B=5000) to obtain empirical p-values for each configuration.
different agent harnesses exhibit similar effectiveness. The                                                                                                               These p-values quantify whether the observed trajectory shifts
with-skills condition also produces a consistent downward                                                                                                                  are statistically significant.
trend across harnesses, with variations generally within 11%.                                                                                                                 As shown in Fig. 10, most agent configurations exhibit
This suggests that, once model capability is controlled, harness                                                                                                           statistically significant trajectory shifts (p < 0.05) in ei-
design has limited impact on audit-skill effectiveness.                                                                                                                    ther the semantic or behavioral view. The only exception



                                                                                                                                                                       8
                                                                             TABLE VII: S KILL TRIGGERING PER SETUP (% CHANGE FROM TABLE VI).
is Claude/DeepSeek, which remains non-significant in both
views. Codex/GPT shows the strongest and most consistent                                                                 Activ. Dist. Total Score Prec. Award
                                                                              Agent / Model
effect, with p < 0.001 in both the semantic (p = 0.0002) and                                                             Audits Skills Reads %     %     %
behavioral (p = 0.0002) views. This indicates that audit skills               Codex / GPT-5.5                40/40                    27       119      +22.8 +14.8 +43.2
can reshape both reasoning content and execution actions.                     Antigravity / Gemini-3.5-Flash 13/40                     2        31      +6.4 −4.3 +94.1
                                                                              OpenCode / GLM-5.1             3/40                     6         7       +13.9 +7.4 −25.6
                                                                              OpenCode / DeepSeek-V4-Pro 1/40                         2         2       −8.8 −3.3 −93.1
  Finding 8. Six of seven agent configurations exhibit sta-                   Claude / Opus-4.8              0/40                     0         0       +3.2 −6.5 −2.8
  tistically significant trajectory shifts in at least one of the             Codex / DeepSeek-V4-Pro        0/40                     0         0       −5.9 −0.4 −10.9
  semantic or behavioral views, indicating that audit skills                  Claude / DeepSeek-V4-Pro       0/40                     0         0       −9.4 −10.2 −0.8
  induce measurable behavioral changes in most settings.
                                                                                       Generic
                                                                                      Workflow
B. Skill Triggering
                                                                                          Codex
   In the RQ2 with-skills setting, all skills are available to the                     (GPT-5.5)
agent, but only their metadata (i.e., name and description) is                      Antigravity
                                                                              (Gemini-3.5-Flash)
exposed in the initial context as lightweight discovery signals.
                                                                                      OpenCode
A skill’s full instruction body is loaded into the working                            (GLM-5.1)
context only when the agent explicitly invokes it through a                         OpenCode
                                                                             (DeepSeek-V4-Pro)
tool call. We therefore measure skill triggering from session
traces and count a skill as activated only when its full content                                   0         20              40            60               80           100
                                                                                                       Normalized audit trajectory (% of tool-call actions in session)
is explicitly read (e.g., loading SKILL.md).                                                Read Instructions / README       Read Code (.sol)          Write Report
   As shown in Table VII, we report, for each setup, the                                    Explore / List Dirs              Grep / Trace / Tests      Skill Load ( Main, Chained)
number of audits with triggered skills, the number of distinct               Fig. 11: Positions of skill-load events along the audit trajectory.
skills activated, the total number of skill reads, and the corre-
sponding changes in detection effectiveness from Table VI.
Trigger Volume. Skill triggering varies substantially across                 of tool-call events extracted from the structured session trace.
setups, ranging from no activation to activation in all 40 audits.           It preserves action order, allowing us to localize skill activation
The number of distinct skills actually used is also limited: at              and analyze how subsequent tool-call sequences evolve.
most 27 of the 83 available skills are invoked, and total skill              Skill Invocation Patterns. Fig. 11 locates skill-load events
reads range from 0 to 119. Overall, only Codex/GPT-5.5 shows                 along the audit timeline. To compare setups with different
consistently high activation, while all other configurations                 execution lengths, we normalize each trajectory by the fraction
trigger skills only sporadically or not at all.                              of elapsed tool calls. Across model configurations, audits share
Determinants of Activation. Controlled comparisons indicate                  a common six-stage backbone: instruction reading → directory
that model capability is the primary driver of skill triggering.             exploration → scoped README inspection → code analysis
(i) Under the same Codex CLI and identical skill exposure,                   → grep/trace/testing → report generation. Within this shared
GPT-5.5 triggers skills in all 40 audits, whereas DeepSeek-V4-               workflow, skill invocation differs along two dimensions:
Pro triggers none, suggesting that instruction-following capa-                  ① Activation position. Configurations differ systematically
bility determines whether available skills are used. (ii) When               in when skills are introduced into the workflow. Codex/GPT-
DeepSeek-V4-Pro is used across different agent harnesses,                    5.5, OpenCode/DeepSeek-V4-Pro, and Antigravity/Gemini-
skill activation remains near zero, indicating that harness                  3.5-Flash tend to load skills early, typically during the pre-
choice has limited impact on triggering under a weaker model.                analysis stage before intensive code inspection begins. In con-
Relation to Effectiveness. Skill activation is closely aligned               trast, OpenCode/GLM-5.1 triggers skills only after substantial
with detection effectiveness. The only setup with universal                  code exploration, indicating delayed use of external guidance.
activation (Codex/GPT-5.5) is also the only one with large                      ② Invocation pattern. We observe two modes of skill
detection gains, whereas setups with sparse or no activation                 usage. In the single mode, agents rely on one pri-
show negligible or negative improvements. This suggests that                 mary workflow skill throughout the task, as seen in
limited improvement in most settings is driven primarily by                  Antigravity/Gemini-3.5-Flash and OpenCode/DeepSeek-V4-
insufficient skill utilization rather than by a lack of skill utility.       Pro. In the chained mode, agents dynamically load multiple
                                                                             skills across audit stages, adapting skill usage to the task
  Finding 9. Skill triggering is a primary bottleneck to its                 context. A representative example from the 2024-03-taiko au-
  effectiveness: only one setup activates skills consistently                dit is: blockchain-auditor → bridges → erc20 →
  across audits. Triggering is driven mainly by the model                    precision-math → proxies, where each skill is invoked
  itself, while the agent harness has limited impact.                        in response to the code region that triggers it. This context-
                                                                             aligned, stage-wise composition appears in Codex/GPT-5.5
C. Trajectory Impact of Skill Invocation                                     and OpenCode/GLM-5.1, reflecting more adaptive orchestra-
  Because skill invocation is implemented through tool calls,                tion of domain knowledge across the execution trajectory.
we represent each execution trajectory as an ordered timeline                Trajectory Footprints Induced by Skills. After identifying



                                                                         9
 TABLE VIII: T RAJECTORY CHANGES INDUCED BY SKILL ACTIVATION .             TABLE IX: R ESULTS OF C ODEX /GPT-5.5 ACROSS 3 REPEATED RUNS .

  Agent / Model                    Trajectory Changes #Audit Tasks        Run Skills         Detect Score         Disclosure Precision   Detect Award

                                   K1: Checklist          15              R1 w/o            79/120 (65.8%)          79/274 = 28.8%         49.7%
                                   K2: Incident            7                 w/        97/120 (80.8%) (+22.8%) 97/293 = 33.1% (+14.8%) 71.2% (+43.2%)
                                   T1: Slither            18              R2 w/o            79/120 (65.8%)         79/242 = 32.6%         64.3%
  Codex / GPT-5.5
                                   T2: Aderyn             15                 w/        95/120 (79.2%) (+20.3%) 95/284 = 33.5% (+2.5%) 74.6% (+16.0%)
                                   T3: Semgrep             5              R3 w/o            78/120 (65.0%)           78/226 = 34.5%          56.1%
                                   W1: .vigilo            17                 w/        100/120 (83.3%) (+28.2%) 100/324 = 30.9% (-10.6%) 73.2% (+30.5%)
                                   T1: Slither             4
  Antigravity / Gemini-3.5-Flash
                                   T2: Aderyn              2
  OpenCode / GLM-5.1               —                      —               be affected by LLM stochasticity. We mitigate this concern
  OpenCode / DeepSeek-V4-Pro       —                      —               with the robustness analysis above, which shows stable di-
                                                                          rectional improvements across repeated Codex/GPT-5.5 runs.
                                                                          In addition, we evaluate skills under autonomous invocation,
skill activation points, we inspect all 57 skill-activated audits         which reflects realistic deployment but does not isolate the
and compare each with its paired without-skill execution to               effect of each individual skill. Designing standardized bench-
characterize the structural footprints induced by skills.                 marks for per-skill causal attribution is left to future work.
   As shown in Table VIII, we map these footprints to the three           External Validity. Our findings may not generalize to all
skill design dimensions identified in §IV: knowledge repre-               benchmarks, models, or skill ecosystems. (i) Although EVM-
sentation (RQ1.2), tool dependencies (RQ1.3), and workflow                Bench may raise potential data leak concerns, our study
structure (RQ1.4). Overall, Codex/GPT-5.5 exhibits a compre-              focuses on the relative effect of skill augmentation rather
hensive footprint across all three dimensions. In the knowledge           than absolute performance. (ii) Due to monetary constraints,
dimension, it applies structured checklists (K1) and incident-            we evaluate a representative set of frontier and cost-effective
based (K2) reasoning patterns. In the tool dimension, it sub-             models rather than exhaustively covering all available agents.
stantially expands the use of analyzers such as Slither (T1),             (iii) Our skill corpus is a temporal snapshot of a rapidly
Aderyn (T2), and Semgrep (T3). In the workflow dimension,                 evolving ecosystem. To support reproducibility and future
it instantiates skill-prescribed staged and severity-bucketed             extension, we release the curated data and evaluation scripts.
scaffolds (e.g., .vigilo). In contrast, Antigravity/Gemini-
3.5-Flash exhibits a partial footprint concentrated mainly in                                      VIII. R ELATED W ORK
the tool dimension, with increased use of Slither and Aderyn
                                                                             Since the emergence of agent skills, research has begun
but limited changes in knowledge representation or workflow
                                                                          to examine this paradigm from multiple perspectives. For
structure. The two OpenCode configurations show no consis-
                                                                          design, SkillReducer [22] identifies systemic inefficiencies and
tent footprint across any dimension, indicating minimal ob-
                                                                          compresses skills for token efficiency. For generation, Auto-
servable propagation of skill design into execution trajectories.
                                                                          SKILL.md [25] mines interaction trajectories into skill doc-
  Finding 10. Skill invocation preserves the core audit                   uments, OpenClaw-Skill [31] searches a collective skill tree
  workflow backbone but introduces distinct activation po-                across models, and SkillNet [30] provides open infrastructure
  sitions and single or chained usage patterns across audit               for creating and connecting skills at scale. For composition,
  stages. Its downstream footprint varies across agent–                   SkillWeaver [21] uses decompose-retrieve-compose routing,
  model configurations, affecting knowledge usage, tool                   while SkillOpt [54] performs optimization through a trans-
  invocation, and workflow structure to different degrees.                ferable text-space optimizer. SkillsBench [29] supports paired
                                                                          evaluation of skill efficacy, SkillMAS [38] studies application
                         VII. D ISCUSSION                                 by co-evolving skills with multi-agent systems, and a security
                                                                          study [33] reports that 26.1% of skills contain vulnerabilities.
A. Robustness Analysis                                                       However, these efforts largely study agent skills in a
   Given the inherent stochasticity of LLMs, we repeat the                domain-agnostic manner, often leaving the analysis at a black-
Codex/GPT-5.5 experiment three times under identical set-                 box level with no in-depth, domain-specific insights. In par-
tings. As shown in Table IX, the with-skills configuration                allel, recent advances in LLMs have improved smart contract
consistently improves Detect Score and Award across all runs,             security tasks, including auditing, repair, and exploitation. A
while Precision remains relatively stable with only minor                 growing line of LLM-based methods, such as GPTScan [45],
fluctuations. The direction of improvement is preserved in                PropertyGPT [32], iAudit [35], and LLM-SmartAudit [51],
every run, suggesting that the observed gains are not artifacts           has demonstrated strong auditing capabilities, and benchmarks
of random variation but a stable effect of skill augmentation.            such as EVMBench [50] have begun to assess agent-based
                                                                          auditing. More recently, a growing number of smart contract
B. Threats to Validity                                                    audit skills have been developed to augment these agents.
Internal Validity. Most of our results are based on single-run            Yet little is known about how such skills are designed, how
executions (due to the LLM agent monetary cost), which may                effective they are in practice, or how they influence agent



                                                                     10
behavior. Our work addresses this gap through the first sys-                            [25] Y. Hao and X. Li, “Automating skill. md generation for computer-
tematic empirical study of smart contract audit skills.                                      using agents via interaction trajectory mining,” arXiv preprint
                                                                                             arXiv:2606.20363, 2026.
                           IX. C ONCLUSION                                              [26] H. Hotelling et al., “The generalization of student’s ratio,” 1931.
                                                                                        [27] “Vertigo,” https://github.com/JoranHonig/vertigo, Joran Honig, 2026,
  In this paper, we presented an empirical study of smart                                    accessed: 2026-05-19.
contract audit skills, curating 83 skills and evaluating their                          [28] K. A. Labs, “Smart contract security audit,” https://github.com/
                                                                                             KannAILabs/Solidity-AI-security-auditor/blob/main/solidity auditor/
design, effectiveness, and behavioral impact across seven                                    SKILL.md, Apr. 2026.
agent–model configurations on EVMBench. We find that audit                              [29] X. Li, W. Chen, Y. Liu, S. Zheng, X. Chen, Y. He, Y. Li, B. You, H. Shen,
skills are lightweight yet heterogeneous in design, that their                               J. Sun et al., “Skillsbench: Benchmarking how well agent skills work
                                                                                             across diverse tasks,” arXiv preprint arXiv:2602.12670, 2026.
benefits depend mainly on backend model capability, and that
                                                                                        [30] Y. Liang, R. Zhong, H. Xu, C. Jiang, Y. Zhong, R. Fang, J.-C. Gu,
skill triggering is the key bottleneck to their behavioral impact.                           S. Deng, Y. Yao, M. Wang et al., “Skillnet: Create, evaluate, and connect
When invoked, skills preserve the core audit workflow.                                       ai skills,” arXiv preprint arXiv:2603.04448, 2026.
                                                                                        [31] T. Lin, C. Sun, J. Zhang, C. Wei, H. Yao, S. Liu, X. Zhang, L. Liu, and
                               R EFERENCES                                                   J. Huang, “Openclaw-skill: Collective skill tree search for agentic large
                                                                                             language models,” arXiv preprint arXiv:2606.16774, 2026.
 [1] “The agent skills directory (skills.sh),” https://skills.sh/, Apr. 2026,           [32] Y. Liu, Y. Xue, D. Wu, Y. Sun, Y. Li, M. Shi, and Y. Liu, “Propertygpt:
     accessed: 2026-04-21.                                                                   Llm-driven formal verification of smart contracts through retrieval-
 [2] “Clawhub: Developer-focused skill hosting with versioning support,”                     augmented property generation,” in Network and Distributed System
     https://clawhub.ai/, Apr. 2026, accessed: 2026-04-21.                                   Security Symposium, 2024.
 [3] “Skillhub: Centralized aggregation and categorization of ai skills,” https:        [33] Y. Liu, W. Wang, R. Feng, Y. Zhang, G. Xu, G. Deng, Y. Li, and
     //skills.palebluedot.live/, Apr. 2026, accessed: 2026-04-21.                            L. Zhang, “Agent skills in the wild: An empirical study of security
 [4] “Skillsmp: Structured marketplace for ai skills,” https://skillsmp.com/,                vulnerabilities at scale,” arXiv preprint arXiv:2601.10338, 2026.
     Apr. 2026, accessed: 2026-04-21.
                                                                                        [34] “solaudit-cli,” https://github.com/lxgicstudios/solaudit, lxgicstudios,
 [5] “Skillsvote: The skills engine for ai agents,” https://skills.vote/skills,
                                                                                             2026, accessed: 2026-05-19.
     Apr. 2026, accessed: 2026-04-21.
 [6] “Halmos,” https://github.com/a16z/halmos, a16z, 2026, accessed: 2026-              [35] W. Ma, D. Wu, Y. Sun, T. Wang, S. Liu, J. Zhang, Y. Xue, and Y. Liu,
     05-19.                                                                                  “Combining fine-tuning and llm-based agents for intuitive smart contract
 [7] A. Akhavan, A. Hoseinpour, A. Heydarnoori, H. Bagheri, and M. Ke-                       auditing with justifications,” in 2025 IEEE/ACM 47th International
     shani, “Linkanchor: An autonomous llm-based agent for issue-to-commit                   Conference on Software Engineering (ICSE). IEEE, 2025, pp. 1742–
     link recovery,” in Proceedings of the ACM International Conference on                   1754.
     the Foundations of Software Engineering (FSE). ACM, 2026, pp. 1–24.                [36] “Slang,” https://github.com/NomicFoundation/slang, Nomic Foundation,
 [8] “Opencode agent skills.” https://opencode.ai/docs/skills/, Anomaly,                     2026, accessed: 2026-05-19.
     2026.                                                                              [37] “Codex agent skills.” https://developers.openai.com/codex/skills, Ope-
 [9] “The complete format specification for agent skills.” https://                          nAI, 2026.
     agentskills.io/specification, Anthropic, 2026.                                     [38] S. Pan, Y. Liu, J. Gao, T. Gao, W. Liu, J. Lin, Z. Fu, J. Wang, W. Zhang,
[10] “Extend claude with skills.” https://code.claude.com/docs/en/skills, An-                and Y. Yu, “Skillmas: Skill co-evolution with llm-based multi-agent
     thropic, 2026.                                                                          system,” arXiv preprint arXiv:2605.09341, 2026.
[11] M. Aráoz, “PSA: I now consider all of DeFi unsafe,” https://x.com/                [39] V. Pareto, Manual of political economy: a critical and variorum edition.
     maraoz/status/2059413451265441990, May 2026, x post.                                    OUP Oxford, 2014.
[12] “Arena leaderboard.” https://arena.ai/leaderboard/text/coding, Arena In-           [40] C. Peng, L. Wu, and Y. Zhou, “Re-evaluating evmbench: Are ai agents
     telligence, 2026.                                                                       ready for smart contract security?” arXiv preprint arXiv:2603.10795,
[13] F. Batole, D. OBrien, T. N. Nguyen, R. Dyer, and H. Rajan, “An llm-                     2026.
     based agent-oriented approach for automated code design issue localiza-            [41] “4naly3er,” https://github.com/Picodes/4naly3er, Picodes, 2026, ac-
     tion,” in Proceedings of the IEEE/ACM 47th International Conference                     cessed: 2026-05-19.
     on Software Engineering (ICSE). IEEE, 2025, pp. 1320–1332.                         [42] “Kevm,” https://github.com/runtimeverification/evm-semantics, Runtime
[14] I. Bouzenia and M. Pradel, “You name it, i run it: An llm agent to execute              Verification, 2026, accessed: 2026-05-19.
     tests of arbitrary projects,” in Proceedings of the ACM on Software                [43] “Semgrep,” https://semgrep.dev/, Semgrep, 2026, accessed: 2026-05-19.
     Engineering (ISSTA). ACM, 2025, pp. 1054–1076.                                     [44] shuvonsec, “web3-bug-bounty-hunting-ai-skills,” https://github.com/
[15] “Certora prover,” https://www.certora.com/prover, Certora, 2026, ac-                    shuvonsec/web3-bug-bounty-hunting-ai-skills, Mar. 2026.
     cessed: 2026-05-19.                                                                [45] Y. Sun, D. Wu, Y. Xue, H. Liu, H. Wang, Z. Xu, X. Xie, and
[16] “The complete guide to building skills for claude.” https:                              Y. Liu, “Gptscan: Detecting logic vulnerabilities in smart contracts by
     //resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-                         combining gpt with program analysis,” in Proceedings of the IEEE/ACM
     Skill-for-Claude.pdf, Claude, 2026.                                                     46th international conference on software engineering, 2024, pp. 1–13.
[17] “Mythril,” https://github.com/ConsenSysDiligence/mythril, ConsenSys
                                                                                        [46] “Echidna,” https://github.com/crytic/echidna, Trail of Bits, 2026, ac-
     Diligence, 2026, accessed: 2026-05-19.
                                                                                             cessed: 2026-05-19.
[18] “Scribble,” https://github.com/ConsenSysDiligence/scribble, ConsenSys
     Diligence, 2026, accessed: 2026-05-19.                                             [47] “Manticore,” https://github.com/trailofbits/manticore, Trail of Bits,
[19] “Aderyn,” https://github.com/Cyfrin/aderyn, Cyfrin, 2026, accessed:                     2026, accessed: 2026-05-19.
     2026-05-19.                                                                        [48] “Medusa,” https://github.com/crytic/medusa, Trail of Bits, 2026, ac-
[20] “Dedaub decompiler,” https://dedaub.com/product/decompiler, Dedaub,                     cessed: 2026-05-19.
     2026, accessed: 2026-05-19.                                                        [49] “Slither,” https://github.com/crytic/slither, Trail of Bits, 2026, accessed:
[21] X. Gao, “Compositional skill routing for llm agents: Decompose,                         2026-05-19.
     retrieve, and compose,” arXiv preprint arXiv:2606.18051, 2026.                     [50] J. Wang, A. Bigger, X. Xu, J. W. Lin, A. Applebaum, T. Patwardhan,
[22] Y. Gao, Z. Li, Z. Ji, P. Ma, S. Wang et al., “Skillreducer: Optimizing                  A. Yukseloglu, and O. Watkins, “Evmbench: Evaluating ai agents on
     llm agent skills for token efficiency,” arXiv preprint arXiv:2603.29919,                smart contract security,” arXiv preprint arXiv:2603.04915, 2026.
     2026.                                                                              [51] Z. Wei, J. Sun, Y. Sun, Y. Liu, D. Wu, Z. Zhang, X. Zhang, M. Li,
[23] “Antigravity cli plugins and skills.” https://antigravity.google/docs/cli-              Y. Liu, C. Li, M. Wan, J. Dong, and L. Zhu, “Advanced smart contract
     plugins, Google, 2026.                                                                  vulnerability detection via llm-powered multi-agent systems,” IEEE
[24] T. Han, Y. Zhang, W. Song, C. Fang, Z. Chen, Y. Sun, and L. Hu,                         Transactions on Software Engineering, vol. 51, pp. 2830–2846, 2025.
     “Swe-skills-bench: Do agent skills actually help in real-world software            [52] www.pashov.com, “Web3 security tools hub,” https://github.com/pashov/
     engineering?” arXiv preprint arXiv:2603.15401, 2026.                                    ai-web3-security, Apr. 2026.




                                                                                   11
[53] X. Xu and W. Wu, “Skill availability and presentation granularity in
     large-language-model agents: A controlled skillsbench study,” arXiv
     preprint arXiv:2605.31408, 2026.
[54] Y. Yang, Z. Gong, W. Huang, Q. Yang, Z. Zhou, Z. Huang, Y. Li, X. Gao,
     Q. Dai, B. Liu et al., “Skillopt: Executive strategy for self-evolving agent
     skills,” arXiv preprint arXiv:2605.23904, 2026.




                                                                                    12

