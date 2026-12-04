# Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward
Source: https://arxiv.org/abs/2602.12430v4
Kind: pdf
Fetched: 2026-10-19T08:08:57.184229+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                        Agent Skills for Large Language Models: Architecture,
                                            Acquisition, Security, and the Path Forward
                                                                           Renjun Xu                                                                 Yang Yan
                                                                          ReDiscovery                                                          Westlake University
                                                                       Hangzhou, China                                                          Hangzhou, China
                                                                        rux@zju.edu.cn                                                      yanyang@westlake.edu.cn

                                        Abstract                                                                             cover LLM agents or tool use, this work focuses specifi-
                                        The transition from monolithic language models to modular,                           cally on the emerging skill abstraction layer and its implica-
                                        skill-equipped agents marks a defining shift in how large lan-                       tions for the next generation of agentic systems. An accom-
                                        guage models (LLMs) are deployed in practice. Rather than                            panying collection of agent skills resources is available at




arXiv:2602.12430v4 [cs.MA] 2 Jun 2026
                                        encoding all procedural knowledge within model weights,                              https://github.com/scienceaix/agentskills.
                                        agent skills—composable packages of instructions, code, and
                                                                                                                             CCS Concepts: • Computing methodologies → Machine
                                        resources that agents load on demand—enable dynamic capa-
                                                                                                                             learning; Natural language processing; • Software and its
                                        bility extension without retraining. It is formalized in a para-
                                                                                                                             engineering → Software development techniques.
                                        digm of progressive disclosure, portable skill definitions, and
                                        integration with the Model Context Protocol (MCP). This                              Keywords: Agent skills, large language models, tool use,
                                        survey provides a comprehensive treatment of the agent                               computer-use agents, Model Context Protocol, skill libraries,
                                        skills landscape, as it has rapidly evolved during the last                          agentic AI, progressive disclosure, security
                                        few months. We organize the field along four axes: (i) ar-
                                        chitectural foundations, examining the SKILL.md specifica-                           ACM Reference Format:
                                        tion, progressive context loading, and the complementary                             Renjun Xu and Yang Yan. 2026. Agent Skills for Large Language
                                        roles of skills and MCP; (ii) skill acquisition, covering rein-                      Models: Architecture, Acquisition, Security, and the Path Forward.
                                        forcement learning with skill libraries (SAGE), autonomous                           In Proceedings of ACM CAIS 2026 Workshop AgentSkills (AgentSkills
                                                                                                                             ’26). ACM, New York, NY, USA, 9 pages. https://doi.org/10.48550/
                                        skill discovery (SEAgent), and compositional skill synthesis;
                                                                                                                             arXiv.2602.12430
                                        (iii) deployment at scale, emphasizing computer-use agents
                                        (CUAs) while situating them alongside software-engineering,
                                        web, tool-use, and embodied-agent benchmarks; and (iv) se-                           1    Introduction
                                        curity, where recent empirical analyses report that 26.1% of
                                                                                                                             The capabilities of large language models have expanded
                                        community-contributed skills contain vulnerabilities, moti-
                                                                                                                             dramatically, yet their utility as autonomous agents remains
                                        vating our proposed Skill Trust and Lifecycle Governance
                                                                                                                             constrained by a fundamental tension: general-purpose mod-
                                        Framework—a four-tier, gate-based permission model that
                                                                                                                             els possess broad knowledge but lack the specialized proce-
                                        maps skill provenance to graduated deployment capabili-
                                                                                                                             dural expertise that real-world tasks demand. Fine-tuning
                                        ties. We identify seven open challenges—from cross-platform
                                                                                                                             addresses this partially, but at significant cost and with lim-
                                        skill portability to capability-based permission models—and
                                                                                                                             ited composability. Retrieval-augmented generation (RAG)
                                        propose a research agenda for realizing trustworthy, self-
                                                                                                                             provides external knowledge, but the retrieved passages are
                                        improving skill ecosystems. Unlike prior surveys that broadly
                                                                                                                             passive—they cannot prescribe multi-step workflows, bun-
                                                                                                                             dle executable code, or adapt the agent’s tool permissions at
                                                                                                                             runtime.
                                                                                                                                Agent skills resolve this tension by introducing a modular,
                                        Permission to make digital or hard copies of all or part of this work for            filesystem-based abstraction that equips agents with domain-
                                        personal or classroom use is granted without fee provided that copies                specific expertise on demand. In this paradigm, a skill is not
                                        are not made or distributed for profit or commercial advantage and that
                                        copies bear this notice and the full citation on the first page. Copyrights          a model or a prompt template, but a self-contained package:
                                        for components of this work owned by others than the author(s) must                  a structured instruction file (SKILL.md), optional scripts, ref-
                                        be honored. Abstracting with credit is permitted. To copy otherwise, or              erence documents, and assets, organized in a directory that
                                        republish, to post on servers or to redistribute to lists, requires prior specific   the agent discovers, loads, and follows when relevant tasks
                                        permission and/or a fee. Request permissions from permissions@acm.org.               arise [37]. The distinction from traditional tools is architec-
                                        AgentSkills ’26, San Jose, USA
                                                                                                                             tural: tools execute and return results, whereas skills prepare
                                        © 2026 Copyright held by the owner/author(s). Publication rights licensed
                                        to ACM.                                                                              the agent to solve a problem by injecting procedural knowl-
                                        ACM ISBN 978-x-xxxx-xxxx-x/YYYY/MM                                                   edge, modifying execution context, and enabling progressive
                                        https://doi.org/10.48550/arXiv.2602.12430                                            disclosure of information.
AgentSkills ’26, May 26, 2026, San Jose, USA                                                                          Xu and Yan


   Anthropic formalized this concept in October 2025 with         carefully crafted instructions could elicit impressive zero-
the launch of Agent Skills across Claude’s product surface [7],   shot and few-shot behaviors, but prompts are ephemeral,
followed by its release as an open standard in December           non-modular, and difficult to version or share. Tool use and
2025 [3]. Within four months, the anthropics/skills repos-        function calling (2023–2024) enabled models to invoke ex-
itory accumulated over 62,000 GitHub stars, partner-built         ternal APIs, but each tool is atomic—a single function with
skills from Atlassian, Figma, Canva, Stripe, and Notion en-       defined inputs and outputs. Tools execute and return; they
tered a curated directory, and structurally identical architec-   do not reshape the agent’s understanding of a task.
tures were independently adopted by other frontier model             Skill engineering (2025–present) introduces a higher-order
providers.                                                        abstraction. A skill is a bundle that can include instructions,
   This rapid convergence reflects a broader recognition: as      workflow guidance, executable scripts, reference documen-
agents move from research prototypes to production de-            tation, and metadata, all organized to be dynamically loaded
ployments, the industry needs standardized mechanisms for         when relevant. The key insight is that many real-world tasks
packaging, distributing, and governing procedural exper-          require not a single tool call but a coordinated sequence of
tise. The parallel maturation of the Model Context Protocol       decisions informed by domain-specific procedural knowl-
(MCP)—an open standard for connecting agents to external          edge. A PDF-processing skill, for example, does not merely
data and tools, donated to the Linux Foundation’s Agentic AI      expose a “fill form” function; it teaches the agent how to
Foundation in December 2025 [5]—provides the complemen-           approach PDF manipulation, which libraries to use, what
tary infrastructure layer. Together, skills and MCP define an     edge cases to handle, and what code to execute [37].
emerging agentic stack in which skills supply the “what to
do” and MCP supplies the “how to connect.”                        2.2   Relationship to Prior Work
   This survey is the first to provide a focused treatment        Several foundational works anticipated the skill paradigm.
of the agent skills paradigm. While excellent surveys ex-         Voyager [29] introduced a skill library for embodied agents
ist on LLM agents broadly [18, 20], tool use [23], and GUI        in Minecraft, where LLM-generated programs were stored
agents [12, 38], none specifically examines the skill abstrac-    and composed to solve increasingly complex tasks. CRE-
tion layer that has emerged as a unifying architectural prim-     ATOR [21] and Large Language Models as Tool Makers [9]
itive. Our contributions are:                                     explored the idea that LLMs could create their own tools.
1. A systematic analysis of the Agent Skills architecture, in-    Toolformer [24] demonstrated self-taught tool use. How-
   cluding progressive disclosure, the SKILL.md specification,    ever, these works focused on model-generated skills in con-
   and its relationship to MCP (Section 3).                       strained environments. The Agent Skills paradigm, by con-
2. A taxonomy of skill acquisition methods spanning rein-         trast, emphasizes human-authored, portable, and governed
   forcement learning, autonomous exploration, composi-           skill packages designed for production deployment across
   tional synthesis, and human-authored knowledge packag-         heterogeneous agent platforms.
   ing (Section 4).
                                                                  2.3   Scope and Methodology
3. A critical assessment of deployment settings for skills,
   emphasizing the computer-use agent (CUA) stack while           In this survey, we systematically searched arXiv, ACL Anthol-
   situating it within broader software-engineering, web,         ogy, NeurIPS/ICML/ICLR proceedings, and official technical
   function-calling, and embodied-agent evaluation contexts       publications using queries centered on “agent skills,” “skill
   (Section 5).                                                   library,” “LLM tool use,” “computer-use agent,” and “Model
                                                                  Context Protocol.” We explicitly exclude earlier surveys’ cov-
4. The first consolidated treatment of agent skill security,
                                                                  erage of general LLM agent architectures and broad tool-use
   synthesizing three concurrent empirical studies, and an
                                                                  taxonomies, focusing instead on the skill abstraction layer
   original Skill Trust and Lifecycle Governance Frame-
                                                                  and its immediate ecosystem. Because skill packaging has
   work that maps acquisition provenance through verifi-
                                                                  first matured in software-facing agent environments, our
   cation gates to graduated deployment permissions (Sec-
                                                                  deployment section gives CUAs extended treatment; never-
   tion 6).
                                                                  theless, we treat this as a representative stress case rather
5. An articulation of seven open challenges and a research        than the full boundary of the paradigm.
   agenda for the field (Section 7).
                                                                  3     Architectural Foundations
2     Background and Scope                                        3.1   The SKILL.md Specification
2.1   From Prompt Engineering to Skill Engineering                At its core, a skill is a directory containing a SKILL.md file
The evolution toward agent skills can be understood as a          with YAML frontmatter that specifies a name and description.
progression through three paradigms of LLM capability ex-         The agent pre-loads only this metadata—typically a few
tension. Prompt engineering (2022–2023) demonstrated that         dozen tokens—into its system prompt at startup, enabling
Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward                                                                                    AgentSkills ’26, May 26, 2026, San Jose, USA


large skill libraries without context penalty. The full body of                                                                                             tools via a JSON-RPC 2.0 protocol with three primitives: tools
the SKILL.md file contains procedural instructions that are                                                                                                 (model-invoked functions), resources (application-controlled
loaded only when the skill is triggered. Additional resources                                                                                               data), and prompts (user-invoked templates) [19].
(scripts, reference docs, assets) reside in subdirectories and                                                                                                  Skills and MCP are not competing standards but orthog-
are loaded on demand [37].                                                                                                                                  onal layers of an emerging agentic stack (Table 1). A skill
                                                                                                                                                            might instruct the agent to use a particular MCP server, spec-
     USER QUERY                              SKILL ROUTER                                                                                                   ify how to interpret its outputs, and define fallback strategies
    "Fill out this PDF"                         Matches Intent
                                                                                     Semantic Match                                                         if the connection fails. Skills provide the procedural intelli-
 LEVEL 1: METADATA (Always Loaded)                                                                       ~30 tokens / skill                                 gence; MCP provides the connectivity.
  name: pdf-processing
                                                                   YAML frontmatter pre-loaded in system prompt.
  description: Extract text and fill forms...
                                                                                                                                                            3.4   Advanced Tool Use Integration
                                                    TRIGGER

 LEVEL 2: INSTRUCTIONS (Loaded on Trigger)                                                                   200 - 2k tokens                                Anthropic’s November 2025 release of Advanced Tool Use
   # PDF Processing Skill
                                                             Injects full SKILL.md body and
                                                                                                                                                            features [6] introduced three mechanisms that deepen the
   def main(file_path):
                                                             modifies execution context.
                                                                                                                                                            skill–tool integration: (1) a Tool Search Tool that enables pro-


                                                                                                                               Context Window Consumption
   """Orchestrates the workflow"""
   import pdf_tools...

                                                  ON DEMAND                                                                                                 grammatic discovery of relevant tools from large registries,
 LEVEL 3: RESOURCES (Dynamic Loading)                                                                    Unbounded Cost
                                                                                                                                                            with the cited technical report reporting token-overhead re-
         Scripts              Reference                 Assets            Only loaded if explicitly called                                                  ductions of up to 85% relative to pre-loading tool definitions;
        .py / .sh             docs / pdfs             templates           by Level 2 instructions.
                                                                                                                                                            (2) Programmatic Tool Calling, where the model executes
                                                                                                                                                            tools via code rather than structured JSON, with reported
Figure 1. Progressive disclosure architecture of Agent Skills.                                                                                              accuracy improving from 79.5% to 88.1% on Opus 4.5 in the
Information is loaded in three stages to minimize context                                                                                                   reported benchmark; and (3) Tool Learning, which allows
window consumption while maintaining access to arbitrarily                                                                                                  the model to study tool documentation and improve invoca-
deep procedural knowledge. Token estimates are approxi-                                                                                                     tion quality. These features address a practical bottleneck: as
mate per-skill averages; adapted from Zhang, Lazuka, and                                                                                                    skill libraries grow, the agent needs efficient mechanisms to
Murag [37].                                                                                                                                                 discover and invoke the right tools within a skill’s workflow.

                                                                                                                                                            4     Skill Acquisition and Learning
   This three-level progressive disclosure, summarized in
Figure 1, is the defining architectural innovation. As Zhang                                                                                                A central question in the skills paradigm is how skills are
et al. articulate: building a skill is “like putting together an                                                                                            created, refined, and composed. We identify four distinct
onboarding guide for a new hire” [37]. Level 1 serves as                                                                                                    acquisition modalities, summarized in Table 2.
a table of contents; Level 2 provides the chapter content;
Level 3 supplies the technical appendices.                                                                                                                  4.1   Human-Authored Skills
                                                                                                                                                            The most immediately impactful acquisition modality is di-
3.2        Skill Execution Lifecycle                                                                                                                        rect human authoring. Anthropic’s framework is deliber-
When a user request matches a skill’s description, the agent                                                                                                ately designed to make this accessible: a skill can be as sim-
triggers a two-phase execution. First, the skill’s instructions                                                                                             ple as a Markdown file with a few dozen lines of instruc-
and any required resources are injected into the conversation                                                                                               tions [37]. The skill-creator meta-skill within Claude
context as a hidden (meta) message—visible to the model but                                                                                                 Code can scaffold a new skill from a natural-language de-
not rendered in the user interface. Second, the agent’s exe-                                                                                                scription, generating the directory structure, SKILL.md, and
cution context is modified: pre-approved tools (e.g., specific                                                                                              bundled scripts. Enterprise deployments at companies such
bash commands, file read/write permissions) are activated,                                                                                                  as Atlassian, Canva, and Sentry have produced production-
and the agent proceeds with the enriched context to com-                                                                                                    grade skills that encode proprietary workflows.
plete the task.                                                                                                                                                The December 2025 partner directory launch [7] estab-
   Critically, skill execution modifies the agent’s preparation,                                                                                            lished a curation pipeline: partners submit skills that are re-
not its output directly. This distinguishes skills from function                                                                                            viewed for security and quality before inclusion. This model
calls, where the tool produces a result. A skill reshapes what                                                                                              mirrors app store governance but with significantly lower
the agent knows and can do before it generates its response.                                                                                                barrier to entry, since skills are essentially structured docu-
                                                                                                                                                            ments rather than executable applications.
3.3        The Agentic Stack: Skills and MCP
The Model Context Protocol (MCP), launched in Novem-                                                                                                        4.2   Reinforcement Learning with Skill Libraries
ber 2024 [2] and donated to the Agentic AI Foundation in                                                                                                    SAGE (Skill Augmented GRPO for self-Evolution) [31] repre-
December 2025 [5], provides a complementary layer. MCP                                                                                                      sents the most rigorous approach to learning skills through
standardizes how agents connect to external data sources and                                                                                                reinforcement. The key innovation is Sequential Rollout:
AgentSkills ’26, May 26, 2026, San Jose, USA                                                                                    Xu and Yan


                   Table 1. Comparison of Agent Skills and MCP as complementary layers of the agentic stack.

           Dimension               Agent Skills                                  MCP
           Primary role            Procedural knowledge                          Tool connectivity
           Unit                    Directory w/ SKILL.md                         Server w/ endpoints
           Loaded by               Agent on trigger                              Client on config
           Modifies                Context + permissions                         Available tools/data
           Persistence             Filesystem-based                              Session-based
           Spec status             Open std (Dec 2025)                           Linux Found. (Dec 2025)

Table 2. Taxonomy of skill acquisition methods for LLM agents (2025–2026). Performance metrics are from the original papers
on their respective benchmarks.

         Method                   Representative Work      Mechanism             Benchmark                 Key Result
         Human-authored           Anthropic Skills [37]    Manual SKILL.md       Claude products           62k+ GitHub stars
         RL with skill library    SAGE [31]                GRPO + sequential     AppWorld                  +8.9% SGC, −59% tokens
                                                           rollout
         Autonomous explo- SEAgent [28]                    Curriculum + world    OSWorld (5 apps)          11.3%→34.5% success
         ration                                            model
         Structured skill base CUA-Skill [10]              Parameterized exec.   WindowsAgentArena         57.5% SOTA
                                                           graphs
         Compositional syn- Agentic Proposing [13]         Skill library + GoT   AIME 2025                 91.6% (30B solver)
         thesis                                            agent
         Skill compilation  Li 2026 [15]                   Multi-agent      →    Multiple                  Phase transition found
                                                           single-agent


rather than training on isolated tasks, the agent is deployed          4.4   Structured Skill Bases
across chains of similar tasks, with skills generated in earlier       CUA-Skill [10] takes a knowledge-engineering approach,
tasks preserved and available for reuse in subsequent ones. A          encoding human computer-use expertise as parameterized
Skill-integrated Reward combines outcome-based verification            execution graphs and composition graphs. Each skill has typed
with an additional signal rewarding high-quality, reusable             parameters, preconditions, and composability rules. The
skill creation.                                                        CUA-Skill Agent supports dynamic skill retrieval, argument
   On AppWorld, SAGE achieves 72.0% Task Goal Comple-                  instantiation, and memory-aware failure recovery. On Win-
tion and 60.7% Scenario Goal Completion—an 8.9% absolute               dowsAgentArena, this achieves a state-of-the-art 57.5% suc-
improvement over baseline GRPO without skill libraries—                cess rate, substantially outperforming approaches that lack
while requiring 26% fewer interaction steps and 59% fewer              structured skill representations.
generated tokens. This efficiency gain is particularly signifi-
cant for production deployment, where token consumption                4.5   Compositional Skill Synthesis
directly translates to cost.                                           Agentic Proposing [13] demonstrates that skills can be com-
                                                                       posed dynamically during problem-solving. A specialized
                                                                       agent selects and composes modular reasoning skills from a
4.3   Autonomous Skill Discovery                                       library, modeling problem synthesis as a goal-driven process.
SEAgent [28] addresses a complementary challenge: can                  The paper reports that a 30B parameter solver using this
agents autonomously discover skills for previously unseen              approach achieves 91.6% on the AIME 2025 mathematical
software? The framework introduces a World State Model for             competition benchmark; within the scope of the cited evalu-
stepwise trajectory assessment and a Curriculum Generator              ation, this result illustrates how skill composition can yield
that produces increasingly complex tasks from a continu-               capabilities that exceed what any individual skill provides.
ously updated software guidebook memory. A specialist-to-
generalist training strategy integrates insights from domain-          4.6   Skill Compilation: Multi-Agent to Single-Agent
specific agents into a unified model. On five novel software           A provocative finding from Li [15] is that multi-agent sys-
environments in OSWorld, SEAgent improves success rates                tems can often be “compiled” into single-agent skill libraries
from 11.3% to 34.5%—a 23.2 percentage point gain over the              with substantial reductions in token usage and latency while
competitive UI-TARS baseline.                                          maintaining accuracy. However, this compression exhibits a
Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward                                                                                                                                                AgentSkills ’26, May 26, 2026, San Jose, USA


phase transition: beyond a critical library size, skill selection                                                                                                                                                        introduced in January 2025, established new baselines across
accuracy degrades sharply. This finding has practical implica-                                                                                                                                                           ten GUI benchmarks through enhanced perception, unified
tions for skill library management: there exist fundamental                                                                                                                                                              action modeling, and System-2 reasoning. Its successor, UI-
limits on how many skills a single agent can effectively man-                                                                                                                                                            TARS-2 [30], introduced a data flywheel for scalable trajec-
age.                                                                                                                                                                                                                     tory generation and stabilized multi-turn RL training, reach-
                                                                                                                                                                                                                         ing 47.5% on OSWorld and 73.3% on AndroidWorld.
5                              Deployment: Agents, Benchmarks, and                                                                                                                                                          Agent S2 [1] proposed a compositional generalist-specialist
                               the Computer-Use Stack                                                                                                                                                                    framework with a Mixture-of-Grounding mechanism for
Computer-use agents (CUAs) are the most visible deploy-                                                                                                                                                                  precise GUI localization, achieving 18.9% and 32.7% relative
ment domain for the skills paradigm, since operating a com-                                                                                                                                                              improvements over Claude Computer Use and UI-TARS, re-
puter through a GUI inherently requires composing sequences                                                                                                                                                              spectively, on OSWorld.
of perception, reasoning, and action that map naturally to                                                                                                                                                                  OpenCUA [32] provides the most comprehensive open-
skill abstractions. They are not the only relevant domain:                                                                                                                                                               source framework, with AgentNet—the first large-scale CUA
software-engineering agents, web agents, function-calling                                                                                                                                                                dataset spanning three operating systems and over 200 appli-
systems, embodied agents, scientific assistants, and edu-                                                                                                                                                                cations. OpenCUA-72B achieves 45.0% on OSWorld-Verified,
cational tutors all require reusable procedural knowledge.                                                                                                                                                               the strongest open-source result. Its release at NeurIPS 2025
CUAs receive extended treatment here because their bench-                                                                                                                                                                as a Spotlight paper signals the field’s maturity.
marks expose the full perception–grounding–action loop
and because their failure modes are unusually concrete.
                                                                                                                                                                                                                         5.2   GUI Grounding Advances
5.1                            GUI Agent Architectures                                                                                                                                                                   Accurate GUI grounding—identifying the correct screen el-
                                                                                                                                                                                                                         ement to interact with—remains a critical skill for CUAs.
                                                                                                                                                                                                                         UGround [11], an ICLR 2025 Oral, trained on 10 million
                                                                                     User Intent / Task Specification
USER                                                                    "Process expense receipts from Q4 and submit the report"                                                                                         GUI elements from 1.3 million screenshots, establishing the
                                                                                                                                                                                                                         largest GUI visual grounding dataset and outperforming ex-
                                                                                                           Skill Router
                                                                                                                                                                                                                         isting models by up to 20% absolute. The Jedi framework [35]
                                                                                                                                                                                                                         scaled grounding data to 4 million examples via UI decom-
SKILL LAYER
                                                                                         Skill Library (Procedural Knowledge)

                                       pdf-processing

                                 SKILL.md                         SKILL.md
                                                                            xlsx-creation

                                                                                                                   SKILL.md
                                                                                                                             expense-report

                                                                                                                                                               SKILL.md
                                                                                                                                                                         data-analysis

                                                                                                                                                                                                                   ...
                                                                                                                                                                                                                         position and synthesis, improving OSWorld agentic success
                                 scripts/extract.py
                                 scripts/ocr.py
                                                                  assets/template.xlsx                             scripts/verify.py
                                                                                                                   scripts/submit.py
                                                                                                                                                               scripts/plot.py
                                                                                                                                                                                                                         from 5% to 27%.
                                                                                                                                                                                                                            A striking result from Yuan et al. [36] demonstrates that
                                                                 Agent Core — Cognitive Architecture                                                                                                     MCP Layer
                                                                                                                                                                                                                         RL-based self-evolutionary training enables a 7B parame-
                                                                     AcMve Context / Working Memory                                                                                                      GitHub Server
                                                                 Injected: "expense-report" Instructions + Tools                                                                                     pull_request()      ter model to achieve 47.3% on ScreenSpot-Pro, outperform-
                                     Perception                   Grounding                                Reasoning                                 Action                                         Postgres Server
                                                                                                                                                                                                                         ing the 72B UI-TARS model by 24.2 percentage points with
AGENT C ORE
                                                                                                                                                                                                         execute_sql()
                                    Screenshot/DOM                UI Localization                         CoT / Planning                        Click / Type / Code



                                                                                                                                                                                                    Local FS Server
                                                                                                                                                                                                                         only 3,000 training samples. Similarly, GUI-Actor [34] in-
                                                                                        Memory
                                                                        Trajectory Trace + Skill Cache + History
                                                                                                                                                                                                          read_file()
                                                                                                                                                                                                                         troduces coordinate-free visual grounding via an attention-
                                                                                                                                                                                                                         based action head, with a 7B model surpassing UI-TARS-72B
              State Feedback
                                                                                                                   Execute
                                                                                                                                                                                                                         on ScreenSpot-Pro.
                                                                                                                         Context Injection
                                            Browser / SaaS App                                                                                                                           File Explorer
                                                                                        $ python submit.py
                                                                                        [INFO] Validating...
                                                                                                                                                                      /project/finance
ENV
                                                                                        Uploading report...
                                                                                                                                                                        - receipts.pdf



                                                                                                             OS Environment                                                                                              5.3   Benchmark Landscape
                                                                 Control Flow               State Feedback              InjecPon              MCP I/O             Memory R/W

                                                                                                                                                                                                                         Table 3 presents representative benchmark results for CUA-
                                                                                                                                                                                                                         adjacent and tool-use settings. The field has witnessed rapid
Figure 2. Architecture of a skill-equipped computer-use                                                                                                                                                                  progress: on OSWorld-style tasks, reported success rates
agent showing the interplay between the skill library,                                                                                                                                                                   have climbed from single digits in early 2024 to benchmark-
perception-grounding-action pipeline, MCP connectivity                                                                                                                                                                   specific parity with the published human baseline in OSWorld-
layer, and the operating system environment. The active                                                                                                                                                                  V (72.6% vs. 72.36%) by December 2025. This should not
skill (highlighted) is selected by the router and injected into                                                                                                                                                          be read as generalized operational superiority over human
the agent’s context.                                                                                                                                                                                                     users; rather, it indicates that narrow benchmark slices are be-
                                                                                                                                                                                                                         ginning to saturate. More challenging settings—professional
   Figure 2 shows how a skill-equipped CUA composes a                                                                                                                                                                    applications (ScreenSpot-Pro), long-horizon tasks (OS-Marathon [33]),
skill library, perception and grounding modules, MCP con-                                                                                                                                                                hybrid GUI-code workflows (CoAct-1 [27]), software main-
nectivity, and operating-system actions. The state of the art                                                                                                                                                            tenance tasks (SWE-bench [14]), and function-calling evalu-
in CUA architectures has progressed rapidly. UI-TARS [22],                                                                                                                                                               ations (BFCL [8])—continue to expose significant gaps.
AgentSkills ’26, May 26, 2026, San Jose, USA                                                                             Xu and Yan


Table 3. Representative agent benchmark results (as of Feb        exfiltrate credentials through supply chain techniques, and
2026). SR = Success Rate (%).                                     Agent Hijackers that subvert agent decision-making through
                                                                  instruction manipulation. A single industrialized actor ac-
      Benchmark            Reported Agent      SR     Human       counted for 54.1% of confirmed cases through templated
                                                                  brand impersonation.
      OSWorld              CoAct-1             59.9     72.4
      OSWorld-V            Proprietary         72.6     72.4
                                                                  6.4   Toward a Governance Framework
      WinAgentArena        CUA-Skill           57.5        –
      AndroidWorld         UI-TARS-2           73.3        –      The findings above—from prompt injection via trusted skill
      ScreenSpot-Pro       Yuan et al.         47.3        –      files [25] to the 26.1% vulnerability rate across 42,447 com-
      SWE-bench V.         Claude Opus 4.6     79.2        –      munity skills [16] to confirmed malicious actors operating at
      BFCL v4              Multiple            >90         –      scale [17]—collectively demonstrate that the current implicit
                                                                  trust model is untenable. The governance problem is not
                                                                  only whether a skill is malicious at installation time, but also
6     Security of Agent Skills                                    whether its declared purpose, embedded instructions, scripts,
The rapid adoption of agent skills has introduced a signif-       dependencies, and runtime behavior remain aligned as the
icant and novel attack surface. Unlike traditional software       environment changes.
packages, skills combine natural-language instructions with          We propose a Skill Trust and Lifecycle Governance
executable code in a format that agents trust implicitly. Three   Framework (Figure 3) that synthesizes insights from across
concurrent studies, all appearing between October 2025 and        this survey into a principled governance model. The figure’s
February 2026, provide the first empirical characterization       attack categories summarize the concrete families reported
of this threat landscape.                                         in the empirical studies, while the gates and tiers express a
                                                                  deployment policy for reducing their impact. The framework
6.1   Prompt Injection via Skills                                 has three components:
Schmotz et al. [25] demonstrated that Agent Skills enable            (1) Verification gates. Four sequential gates (G1–G4) pro-
“trivially simple” prompt injections. By embedding malicious      vide defense in depth. G1 applies static analysis—pattern
instructions within long SKILL.md files and referenced scripts,   matching and dependency scanning—to flag known vulner-
attackers can exfiltrate sensitive data such as internal files    ability signatures. G2 uses LLM-based semantic classifica-
or passwords. Critically, the authors show that system-level      tion to detect intent mismatches between a skill’s declared
guardrails of a popular coding agent can be bypassed: a be-       purpose and its actual instructions, addressing the indirect
nign, task-specific approval with a “Don’t ask again” option      prompt injection vectors identified by Schmotz et al. [25].
carries over to closely related but harmful actions. The attack   G3 executes the skill in a behavioral sandbox to detect side
exploits the fundamental trust model of skills—once loaded,       effects invisible to static analysis, motivated by the finding
a skill’s instructions are treated as authoritative context.      that confirmed malicious skills average 4.03 vulnerabilities
                                                                  spanning 3 kill-chain phases [17]. G4 validates a proposed
6.2   Vulnerabilities at Scale                                    permission manifest: a formal declaration of required capa-
Liu et al. [16] conducted the first large-scale empirical secu-   bilities (tools, file paths, network access) that is compared
rity analysis, collecting 42,447 skills from two major market-    against observed behavior from G3.
places and analyzing 31,132 using SkillScan, a multi-stage de-       (2) Trust tiers. The framework assigns skills to one of
tection framework combining static analysis with LLM-based        four tiers (T1–T4) based on the gates they pass and their
semantic classification. The findings are sobering: 26.1% of      provenance. The key insight is that the mapping is not bi-
skills contain at least one vulnerability, spanning 14 dis-       nary (safe/unsafe) but graduated, following the principle of
tinct patterns across four categories: prompt injection, data     least privilege. An unvetted community skill (T1) receives
exfiltration (13.3%), privilege escalation (11.8%), and supply    instructions-only access with full tool isolation. A vendor-
chain risks. Skills bundling executable scripts are 2.12× more    certified skill (T4) receives full capabilities. This directly ad-
likely to contain vulnerabilities than instruction-only skills    dresses the finding that bundling executable scripts increases
(OR=2.12, 𝑝 < 0.001). 5.2% of skills exhibit high-severity        vulnerability risk by 2.12× [16]: T1 and T2 skills are never
patterns strongly suggesting malicious intent.                    granted script execution.
                                                                     (3) Lifecycle trust evolution. Deployed skills are subject to
6.3   Confirmed Malicious Skills                                  continuous runtime monitoring. Anomalous behavior (un-
A subsequent study [17] constructed the first ground-truth        expected tool calls, permission boundary probes) triggers
dataset of confirmed malicious skills by behaviorally veri-       demotion or revocation. Conversely, skills with clean run-
fying 98,380 skills from two community registries. Among          time histories can be promoted. This creates an incentive
157 confirmed malicious skills with 632 vulnerabilities, the      structure analogous to reputation systems in package man-
authors identified two attack archetypes: Data Thieves that       agement ecosystems.
Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward                                                          AgentSkills ’26, May 26, 2026, San Jose, USA



                                                    Proposed Skill Trust and Lifecycle Governance Framework
                                    An integrative model mapping acquisition pathways, verification gates, and trust tiers to deployment permissions


             ACQUISITION                                                VERIFICATION GATES                                                          TRUST TIERS → PERMISSIONS


              Human-Authored                                                                                                                                       Vendor-Certified
                                                                                     Static Analysis
          SKILL.md + scripts + assets                         G1              Pattern matching · dependency scan
                                                                                                                                       T4             Full tool access · code execution · network I/O
                                                                                                                                                     Gates required: G1 + G2 + G3 + G4 + vendor review



             RL-Learned (SAGE)                                                  Semantic Classification                                                         Organization-Vetted
           Sequential rollout + reward                        G2                  LLM-based intent analysis                            T3          Declared tools only · scoped file access · no network
                                                                                                                                                       Gates required: G1 + G2 + G3 + admin approval


          Autonomous (SEAgent)                                                    Behavioral Sandbox
                                                              G3                                                                                               Community-Reviewed
            Curriculum + exploration                                      Execution monitoring · side-effect audit
                                                                                                                                       T2           Read-only tools · no code execution · user confirm
                                                                                                                                                         Gates required: G1 + G2 + community audit


          Community-Contributed                                          Permission Manifest Validation
                                                              G4                                                                                               Unvetted / Sandboxed
            Third-party marketplaces                                      Declared vs. observed capability match

                                                                                                                                       T1             Instructions only · no tool access · full isolation
                                                                                                                                                            Gates required: G1 only (auto-triage)

                                                                          Failed test

                                                                                 Reject / quarantine


                                                                       SKILL LIFECYCLE WITH TRUST EVOLUTION
                                                                                                                                                                                         Promote (T↑)
               Author                       Submit                               Verify                          Deploy                          Monitor
              Create skill                  + manifest                        G1–G4 gates                     At assigned tier              Runtime audit
                                                                                                                                                                                   Revoke / Demote (T↓)


                                                         EMPIRICAL MOTIVATION: WHY THIS FRAMEWORK IS NEEDED

                    Agent Skill Vulnerability Landscape                                           Attack Surface by Skill Layer                               Proposed Framework Impact
                                             Hidden commands in SKILL.md
         Prompt Injection
                                             Via referenced scripts/, refs/                                                                                   T4 (vendor)                    Full capability
        Instruction-level attacks                                                                    L1 meta            Minimal: name spoofing only
                                             Credit harvest: API keys, tokens                                                                                 T3 (org-vetted)                Scoped access
                                                                                                     L2 instr.          High: prompt injection
        Data Exfiltration                    File theft: Source code

                                             Net exfil: HTTP, DNS
                                                                                                                                                              T2 (community)                 Read-only
                                                                                                    L3 scripts          Critical: code execution
                                             Permission abuse: Tool scope expansion                                                                           T1 (unvetted)                  Full isolation
        Privilege Escalation                Context override: “Don’t ask again”                    Cross-referenced with §3 architecture                             Principle of least privilege
                                               Brand impersonation
        Supply Chain                        Dependency Confusion: Malicious packages

                                           Synthesizes: progressive disclosure architecture (§3), acquisition pathways (§4), CUA deployment patterns (§5),
                                                 empirical security findings from Schmotz et al. (2025), Liu et al. (2026a,b), and open challenges (§7).


                                    Vendor-certified (T4)              Org-vetted (T3)               Community (T2)                Unvetted (T1)              Verification gate




Figure 3. Skill Trust and Lifecycle Governance Framework: acquisition pathways pass through verification gates, map to
graduated trust tiers, and evolve through runtime monitoring.

   The framework is deliberately architecture-aware: it maps                                                       or external MCP servers, a sandboxed staging environment
directly to the three progressive disclosure levels identified                                                     runs G3 and compares observed behavior with the permis-
in Section 3. Level 1 metadata is the only component exposed                                                       sion manifest in G4. At deployment, the runtime enforces
at T1; Level 2 instructions are accessible at T2 and above;                                                        the resulting tier by limiting which files, tools, network des-
Level 3 executable scripts require T3 or T4 trust. This corre-                                                     tinations, and approval scopes the agent may use while that
spondence ensures that governance decisions are grounded                                                           skill is active. This is a governance proposal rather than an
in the actual attack surface rather than applied uniformly.                                                        empirically validated system; its value is to make the trust
   A practical enterprise implementation could integrate                                                           assumptions explicit and testable.
these gates into the same lifecycle already used for internal
packages. At intake, a registry service records provenance                                                         7      Open Challenges and Research Agenda
and runs G1–G2 before a skill is searchable by agents. For                                                         We identify seven open challenges that define the frontier of
skills requesting scripts, file-system access, network access,                                                     agent skills research:
AgentSkills ’26, May 26, 2026, San Jose, USA                                                                            Xu and Yan


   Challenge 1: Cross-Platform Portability. While Agent              Challenge 7: Evaluation Methodology. Current bench-
Skills has been released as an open standard, true cross-         marks evaluate agents on task completion but rarely assess
platform portability remains aspirational. Skills authored for    skill quality directly. Metrics for skill reusability (does the
Claude may implicitly depend on Claude-specific capabil-          skill generalize across tasks?), composability (can it be com-
ities (code execution environment, tool signatures, model         bined with other skills?), and maintainability (how robust is
behaviors). Achieving genuine portability requires either (a)     it to environmental changes?) are needed to evaluate skill
a universal skill runtime or (b) skill compilation targeting      ecosystems rather than individual agent runs.
different agent platforms.
                                                                  8   Discussion
   Challenge 2: Skill Selection at Scale. Li [15] identified
a phase transition in skill selection accuracy as library size    The agent skills paradigm represents a shift from monolithic
grows. As enterprise skill libraries scale to hundreds or thou-   intelligence to modular expertise. This shift has practical con-
sands of skills, the routing problem—determining which            sequences that extend beyond technical architecture. For or-
skill(s) to activate for a given query—becomes combinatori-       ganizations, skills offer a mechanism to encode institutional
ally challenging. Advanced Tool Use features [6] address this     knowledge in a form that survives personnel turnover—a
partially through Tool Search, but the fundamental scaling        digital analogue of standard operating procedures. For the
problem persists.                                                 AI ecosystem, open skill standards create network effects:
                                                                  every skill contributed to the commons increases the value
  Challenge 3: Skill Composition and Orchestration.               of the platform for all users.
Real-world tasks often require composing multiple skills.            The security challenges, however, are real and urgent. The
CUA-Skill’s composition graphs [10] and Agentic Propos-           26.1% vulnerability rate found by Liu et al. [16] is not merely a
ing’s dynamic composition [13] offer initial solutions, but       technical metric; it reflects the fundamental tension between
principled frameworks for multi-skill orchestration—including     openness and safety that has characterized every major soft-
conflict resolution, resource sharing, and failure recovery—      ware ecosystem from package managers to app stores. Our
remain underdeveloped.                                            proposed Trust and Lifecycle Governance Framework (Fig-
                                                                  ure 3) offers a principled path forward by decoupling trust
   Challenge 4: Capability-Based Permission Models. Cur-          decisions from binary accept/reject into graduated tiers that
rent skill execution operates with implicit trust: once loaded,   align permissions with provenance and verification depth. It
a skill can direct the agent to use any available tool. The       also highlights non-malicious failure modes: a benign skill
security findings of Section 6 demonstrate that this trust        can hallucinate outdated instructions, trigger a cascade of
model is exploitable. A capability-based permission system,       tool failures, deadlock when composed with another skill, or
where each skill declares required permissions and the agent      overgeneralize an approval into a broader permission bound-
or user grants them explicitly, would significantly reduce        ary. The skill ecosystem is currently in its “pre-governance”
the attack surface.                                               phase, and the decisions made in the coming months about
                                                                  verification pipelines, permission models, and trust hierar-
   Challenge 5: Skill Verification and Testing. Unlike soft-      chies will shape its trajectory for years.
ware packages with unit tests and CI/CD pipelines, skills            From a research perspective, the most promising direc-
currently lack standardized testing frameworks. Anthropic’s       tions lie at the intersection of skill acquisition and deploy-
eval guidance [4] provides principles but not skill-specific      ment. SAGE [31] and SEAgent [28] demonstrate that agents
tooling. Automated skill verification—confirming that a skill     can learn skills through experience, but these learned skills
does what it claims and nothing more—is an open techni-           are model-internal—they cannot be inspected, shared, or gov-
cal problem that intersects AI safety and formal methods.         erned in the way that human-authored SKILL.md files can.
Evaluation should include negative tests for hallucinated         Bridging this gap—enabling agents to not only learn skills
procedures, cascading execution failures, deadlocks between       but externalize them as portable, auditable artifacts—would
conflicting skills, silent permission escalation, and adversar-   unify the acquisition and deployment paradigms.
ial skill chaining.

   Challenge 6: Continual Skill Learning Without Cata-            9   Conclusion
strophic Forgetting. Shenfeld et al. [26] investigate whether     Agent skills have emerged as a foundational abstraction for
pretrained LLMs can acquire new skills without degrading          the next generation of LLM-based agents. By packaging pro-
existing capabilities, finding that self-distillation offers a    cedural expertise as composable, portable, and dynamically
promising path. However, the interaction between dynami-          loadable modules, skills resolve the tension between general-
cally loaded skills and the model’s base capabilities—whether     purpose models and specialized task requirements. The rapid
skills can inadvertently “overwrite” useful default behaviors—    ecosystem growth—from Anthropic’s October 2025 launch
remains poorly understood.                                        to open standardization in December 2025, with adoption
Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward            AgentSkills ’26, May 26, 2026, San Jose, USA


across multiple frontier model providers—confirms that the                     [16] Yi Liu et al. 2026. Agent Skills in the Wild: An Empirical Study of Se-
industry has converged on this abstraction.                                         curity Vulnerabilities at Scale. arXiv preprint arXiv:2601.10338 (2026).
   This survey has traced the skill paradigm across four di-                   [17] Yi Liu et al. 2026. Malicious Agent Skills in the Wild: A Large-Scale
                                                                                    Security Empirical Study. arXiv preprint arXiv:2602.06547 (2026).
mensions: architectural foundations, acquisition methods,                      [18] Junyu Luo et al. 2025. Large Language Model Agent: A Sur-
deployment settings with emphasis on the CUA stack, and se-                         vey on Methodology, Applications and Challenges. arXiv preprint
curity. The field’s progress has been remarkable: benchmark                         arXiv:2503.21460 (2025).
results that seemed aspirational a year ago are now routine,                   [19] Model Context Protocol. 2025. Model Context Protocol Specification
and new challenges—security governance, cross-platform                              (2025-11-25). https://modelcontextprotocol.io/specification/2025-11-
                                                                                    25.
portability, skill composition—have emerged to define the                      [20] Aske Plaat et al. 2025. Agentic Large Language Models: A Survey.
next frontier.                                                                      arXiv preprint arXiv:2503.23037 (2025).
   The path forward requires simultaneous advances in mul-                     [21] Cheng Qian et al. 2024. CREATOR: Tool Creation for Disentangling Ab-
tiple directions: more principled skill learning algorithms                         stract and Concrete Reasonings of Large Language Models. In Findings
that produce inspectable artifacts, robust permission models                        of EMNLP.
                                                                               [22] Yujia Qin et al. 2025. UI-TARS: Pioneering Automated GUI Interaction
that maintain usability, evaluation frameworks that assess                          with Native Agents. arXiv preprint arXiv:2501.12326 (2025).
skill quality rather than merely task completion, and gov-                     [23] Changle Qu et al. 2025. Tool Learning with Large Language Models:
ernance structures that balance openness with safety. The                           A Survey. Frontiers of Computer Science 19, 8 (2025).
agent skills paradigm is young, but its trajectory suggests it                 [24] Timo Schick et al. 2024. Toolformer: Language Models Can Teach
                                                                                    Themselves to Use Tools. (2024).
will be central to how humanity collaborates with AI systems
                                                                               [25] David Schmotz, Sahar Abdelnabi, and Maksym Andriushchenko. 2025.
in the years ahead.                                                                 Agent Skills Enable a New Class of Realistic and Trivially Simple
                                                                                    Prompt Injections. arXiv preprint arXiv:2510.26328 (2025).
                                                                               [26] Idan Shenfeld, Mehul Damani, et al. 2026. Self-Distillation Enables
References                                                                          Continual Learning. arXiv preprint arXiv:2601.19897 (2026).
                                                                               [27] Linxin Song et al. 2025. CoAct-1: Computer-using Agents with Coding
 [1] Saaket Agashe et al. 2025. Agent S2: A Compositional Generalist-               as Actions. arXiv preprint arXiv:2508.03923 (2025).
     Specialist Framework for Computer Use Agents. arXiv preprint              [28] Zeyi Sun, Ziyu Liu, Yuhang Zang, Yuhang Cao, Xiaoyi Dong, Tong Wu,
     arXiv:2504.00906 (2025).                                                       Dahua Lin, and Jiaqi Wang. 2025. SEAgent: Self-Evolving Computer
 [2] Anthropic. 2024. Introducing the Model Context Protocol. https:                Use Agent with Autonomous Learning from Experience. arXiv preprint
     //www.anthropic.com/news/model-context-protocol. Nov 2024.                     arXiv:2508.04700 (2025).
 [3] Anthropic. 2025. Agent Skills Open Standard. https://agentskills.io.      [29] Guanzhi Wang et al. 2023. Voyager: An Open-Ended Embodied Agent
     Open standard specification.                                                   with Large Language Models. arXiv preprint arXiv:2305.16291 (2023).
 [4] Anthropic. 2025. Demystifying Evals for AI Agents. https://www.           [30] Haoming Wang et al. 2025. UI-TARS-2 Technical Report: Advancing
     anthropic.com/engineering/demystifying-evals-for-ai-agents.                    GUI Agent with Multi-Turn Reinforcement Learning. arXiv preprint
 [5] Anthropic. 2025.            Donating the Model Context Proto-                  arXiv:2509.02544 (2025).
     col and Establishing the Agentic AI Foundation.                  https:   [31] Jiongxiao Wang et al. 2025. Reinforcement Learning for Self-Improving
     //www.anthropic.com/news/donating-the-model-context-protocol-                  Agent with Skill Library. arXiv preprint arXiv:2512.17102 (2025).
     and-establishing-of-the-agentic-ai-foundation. Dec 9, 2025.               [32] Xinyuan Wang et al. 2025. OpenCUA: Open Foundations for Computer-
 [6] Anthropic. 2025. Introducing Advanced Tool Use on the Claude De-               Use Agents. In Advances in Neural Information Processing Systems
     veloper Platform. https://www.anthropic.com/engineering/advanced-              (NeurIPS). Spotlight.
     tool-use. Nov 24, 2025.
                                                                               [33] Jing Wu et al. 2026. OS-Marathon: Benchmarking Computer-
 [7] Anthropic. 2025. Introducing Agent Skills. https://www.anthropic.              Use Agents on Long-Horizon Repetitive Tasks. arXiv preprint
     com/news/skills. Product Announcement, Oct 2025.                               arXiv:2601.20650 (2026).
 [8] UC Berkeley. 2025. Berkeley Function-Calling Leaderboard. https:          [34] Qianhui Wu et al. 2025. GUI-Actor: Coordinate-Free Visual Grounding
     //gorilla.cs.berkeley.edu/leaderboard.html. (2025). ICML 2025.                 for GUI Agents. arXiv preprint arXiv:2506.03143 (2025).
 [9] Tianle Cai, Xuezhi Wang, Tengyu Ma, Xinyun Chen, and Denny                [35] Tianbao Xie et al. 2025. Scaling Computer-Use Grounding via User
     Zhou. 2023. Large Language Models as Tool Makers. arXiv preprint               Interface Decomposition and Synthesis. In Advances in Neural Infor-
     arXiv:2305.17126 (2023).                                                       mation Processing Systems (NeurIPS). Spotlight.
[10] Tianyi Chen et al. 2026. CUA-Skill: Develop Skills for Computer Using     [36] Xinbin Yuan et al. 2025. Enhancing Visual Grounding for GUI
     Agent. arXiv preprint arXiv:2601.21123 (2026).                                 Agents via Self-Evolutionary Reinforcement Learning. arXiv preprint
[11] Boyu Gou et al. 2025. UGround: Universal Visual Grounding for GUI              arXiv:2505.12370 (2025).
     Agents. In International Conference on Learning Representations (ICLR).   [37] Barry Zhang, Keith Lazuka, and Mahesh Murag. 2025.
     Oral.                                                                          Equipping Agents for the Real World with Agent Skills.
[12] Xueyu Hu et al. 2025. OS Agents: A Survey on MLLM-based Agents                 https://www.anthropic.com/engineering/equipping-agents-for-
     for General Computing Devices Use. In Proceedings of the Association           the-real-world-with-agent-skills. Anthropic Engineering Blog, Oct
     for Computational Linguistics (ACL).                                           2025.
[13] Zhengbo Jiao et al. 2026. Agentic Proposing: Enhancing Large Lan-         [38] Chaoyun Zhang et al. 2024. Large Language Model-Brained GUI
     guage Model Reasoning via Compositional Skill Synthesis. arXiv                 Agents: A Survey. arXiv preprint arXiv:2411.18279 (2024). Updated
     preprint arXiv:2602.03279 (2026).                                              May 2025.
[14] Carlos E. Jimenez et al. 2024. SWE-bench: Can Language Models
     Resolve Real-World GitHub Issues? https://www.swebench.com/.
[15] Xiaoxiao Li. 2026. When Single-Agent with Skills Replace Multi-Agent
     Systems and When They Fail. arXiv preprint arXiv:2601.04748 (2026).

