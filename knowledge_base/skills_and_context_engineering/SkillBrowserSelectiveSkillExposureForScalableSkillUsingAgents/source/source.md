# SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents
Source: https://arxiv.org/abs/2610.23554v1
Kind: pdf
Fetched: 2026-10-19T08:24:48.386895+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                         S KILL B ROWSER: Selective Skill Exposure for Scalable Skill-Using Agents

                                                     Jin Ye               Yifan Jiang                                         Lan-zhe Guo
                                               Nanjing University      Nanjing University                                  Nanjing University
                                              School of Information   School of Information                               School of Information
                                             Science and Technology  Science and Technology                              Science and Technology
                                             yej@smail.nju.edu.cn 231880465@smail.nju.edu.cn                                guolz@nju.edu.cn



                                                               Abstract                              dural instructions and may include auxiliary re-
                                             Large language model agents increasingly rely           sources such as scripts or references (Xu and Yan,




arXiv:2610.23554v1 [cs.AI] 16 Oct 2026
                                             on reusable skills to extend their capabilities         2026). Unlike callable tools, loaded Skills con-
                                             in complex tasks. However, scalable skill use           tribute instructions directly to the agent’s working
                                             requires Selective Skill Exposure: providing rel-       context and can therefore influence its subsequent
                                             evant procedural content when needed while              reasoning (Li et al., 2026b; Han et al., 2026). This
                                             avoiding unnecessary exposure that may dis-             property raises a central scalability problem, which
                                             rupt reasoning. Existing paradigms fall short
                                                                                                     we term Selective Skill Exposure (SSE): a scalable
                                             in complementary ways. Progressive disclo-
                                             sure exposes metadata for a growing skill li-
                                                                                                     Skill system should expose the procedural support
                                             brary, introducing context pollution; retrieval         needed for solving a task while avoiding unneces-
                                             limits catalog exposure, but static retrieval           sary Skill information that may disrupt the agent’s
                                             from the initial task query may be misaligned           reasoning.
                                             with capability needs that emerge during rea-              Existing paradigms fall short of SSE in com-
                                             soning and may still inject unnecessary skills.         plementary ways. Recent Skill-compatible agents
                                             We propose S KILL B ROWSER, a Meta-Skill-               commonly adopt progressive disclosure, exposing
                                             managed framework that enables an agent to
                                                                                                     lightweight metadata, typically Skill names and
                                             identify current capability needs, formulate tar-
                                             geted queries, and selectively load skills on           descriptions, before loading detailed instructions
                                             demand. Across six SRA-Bench subsets and                and resources on demand (Xu and Yan, 2026; Jiang
                                             five LLMs, S KILL B ROWSER improves aggre-              et al., 2026). Although this avoids preloading ev-
                                             gate accuracy over static retrieval and LLM-            ery full Skill, its globally exposed metadata still
                                             based selection, including multi-step tool use,         grows with the repository, consuming context bud-
                                             and mitigates accuracy degradation on already-          get, introducing semantic noise, and preventing
                                             solvable instances. Benefits remain model- and
                                                                                                     the agent from accessing the required Skill (Zheng
                                             task-dependent, with under-invocation of use-
                                             ful skills and additional latency as key limita-
                                                                                                     et al., 2026). As illustrated in Figure 1 (a), metadata
                                             tions. These results demonstrate the viability          exposure alone may exhaust the available context
                                             of Meta-Skill-managed access for scalable skill         before the Gold Skill is loaded.
                                             repositories.                                              Retrieval provides a natural alternative by select-
                                                                                                     ing a small subset of Skills from an external reposi-
                                         1   Introduction
                                                                                                     tory (Su et al., 2026; Cho et al., 2026; Lumer et al.,
                                         Large language models have rapidly evolved from             2025). However, static Skill retrieval addresses ex-
                                         passive text generators into agentic systems capable        posure size rather than SSE itself. First, retrieving
                                         of planning, tool invocation, environmental interac-        from the initial user request may be misaligned
                                         tion, and iterative problem solving. As LLM-based           with the procedural capability required during solv-
                                         agents are applied to increasingly open-ended and           ing: as shown in Figure 1 (b), that capability may
                                         long-horizon tasks, they must draw on external              be obscured by a noisy request or emerge only af-
                                         reusable capabilities beyond their static paramet-          ter reasoning begins. Second, once retrieved, Skill
                                         ric knowledge. Such modularity enables agents               contents are injected irrespective of whether ex-
                                         to reuse procedural knowledge and interact with             ternal procedural assistance is necessary. Because
                                         task-specific resources in a structured manner.             Skills alter the reasoning context, such blind injec-
                                            Skills extend LLM agents with reusable task-             tion may interfere with tasks that the agent could
                                         specific capabilities: each Skill contains proce-           otherwise solve correctly.

                                                                                                 1
  Skill Library                         Query
                                                Patient Note: A 70-year-old male suffered progressive generalized edema after consuming stale crabs, with only mild abdominal discomfort
        26,262metadata
 large skill   Skills
                                                and no fever or other symptoms. Before this, he was healthy … <long patient note>
 list isGold Skill:to the
          appended                              In the hospital, his initial vitals were BP 108/78 mmHg, HR 111, respiratory rate 22, and oxygen saturation 98%. Initial laboratories included
 prompt CKD-EPI-Equation                        white blood cells 13.32 × 10^9/L, creatinine 134 μmol/L, … <Other Medical Data>
                                                Task: Using the 2021 CKD-EPI Creatinine equation, what is the patient's Glomerular Filtration Rate (GFR) in mL/min/1.73 m²?




   (a) Progressive Disclosure                               (b) Static Retrieval                                                              (c) SkillBrowser
                                                                                                                        Intent Extracted
                                                       Noisy Query Leads to Poor Retrieval
           System Prompt
                                                                        Clinical-Reports                           •   "query": "2021 CKD-EPI creatinine equation …",
   Skill metadata list is appended to
                                                                                                                   •   "task_context": “Compute initial admission …",
   the prompt capped at 20,000
                                                                         Medical-Reports                           •   "required_capabilities": […],
   tokens                                                                                                          •   "positive_signals": […]
                                                   BM25                  Apache-II-Score
                                                                                                                       Retrieved Gold Skill
                                                                             PSI-Score
            No Skills Loaded                                                                                                                                  CKD-EPI-Equation

     Using the 2021 CKD-EPI
                                                     Step 1: Identify the needed inputs                                                                      MDRD-GFR-Equation
     creatinine equation for 70-
     year-old male:                                  for the 2021 CKD-EPI Creatinine                                     Hybrid
                                                     equation.                                                            Tool                             Creatinine-Clearance
     1. Serum creatinine = 134                       - Age = 70 years
        μmol/L. Convert to                           - Sex = male
        mg/dL: 134 ÷ 88.4 =                          - Serum creatinine = 134 μmol/L
        1.516 mg/dL                                  - Convert creatinine to mg/dL:
                                                       - 134 ÷ 88.4 = 1.516 mg/dL                                         Step 1: Identify the needed inputs for CKD-EPI 2021
     ……                                                                                                                   creatinine equation.
                                                     ……
                                                                                                                          ……
     ANSWER: 48.3                                    ANSWER: 48.24                                                        ANSWER: 49.0




Figure 1: Motivating example of Skill access over a large repository. (a) Progressive disclosure exposes excessive
Skill metadata to the agent and distracts it from loading the required Skill, while (b) static retrieval is misled by a
noisy user query. (c) S KILL B ROWSER lets the agent formulate a capability-oriented query and retrieve the required
Skill on demand, enabling a correct solution.


   To address this problem, we propose S KILL -                                                             cide whether external Skills are needed, for-
B ROWSER, a Meta-Skill-managed framework for                                                                mulate structured capability-oriented queries
selective Skill exposure over large Skill reposito-                                                         and load retrieved Skill contents on demand
ries. Rather than globally exposing Skill meta-                                                             during problem solving.
data or unconditionally injecting statically retrieved
Skills, S KILL B ROWSER equips the agent with                                                           • We develop S KILL G REP, a capability-
a reusable Meta-Skill that governs access to the                                                          oriented Skill search system that expands
repository during reasoning. The agent can iden-                                                          Skill metadata into multiple retrieval views
tify its current capability need, generate a targeted                                                     and applies hybrid retrieval to align agent-
query, retrieve relevant Skills through S KILL G REP,                                                     formulated needs with relevant Skills.
and load selected Skill contents only on demand,                                                        • We conduct experiments on SRA-Bench (Su
as illustrated in Figure 1 (c). This design changes                                                       et al., 2026), showing improved end-task per-
repository access from passive exposure to agent-                                                         formance over static retrieval and substantially
controlled acquisition: repository scale is decou-                                                        reduced degradation from unnecessary Skill
pled from the context visible to the agent, while                                                         exposure on already-solvable instances.
unnecessary procedural content need not enter an
already successful reasoning process.                                                             2       Related Work
   Our contributions are as follows:
                                                                                                  2.1        Skill-Based Agents
   • We formulate Selective Skill Exposure as a
                                                                                                  Early tool-augmented agents extend LLMs with ex-
     central problem in scaling Agent Skills, and
                                                                                                  ternal callable capabilities: ReAct (Yao et al., 2023)
     identify two complementary failures of exist-
                                                                                                  establishes the reasoning-and-acting paradigm,
     ing paradigms: metadata-level context pollu-
                                                                                                  while API-Bank, ToolLLM, and Gorilla (Li et al.,
     tion under progressive disclosure and capabil-
                                                                                                  2023; Qin et al., 2024; Patil et al., 2024; Patel
     ity misalignment or unnecessary Skill expo-
                                                                                                  et al., 2026) study API use and selection over in-
     sure under static retrieval.
                                                                                                  creasingly large tool collections. Recent Agent
   • We propose S KILL B ROWSER, a Meta-Skill-                                                    Skills broaden this abstraction to reusable capa-
     managed framework that allows agents to de-                                                  bility packages containing procedural instructions

                                                                                             2
and optional resources such as scripts, templates,           necessity under controlled capability boundaries
examples, or references (Xu and Yan, 2026). Un-              and shows that agents frequently invoke tools even
like callable tools, Skills are loaded as procedural         when their parametric capabilities suffice (Ross
context for subsequent reasoning.                            et al., 2025; Sun et al., 2026). Moving from tool
   To access Skills efficiently, recent systems com-         invocation to retrieval, ProactAgent treats access to
monly adopt progressive disclosure, exposing com-            factual, episodic, and behavioral-skill experience
pact metadata before loading detailed Skill contents         as an explicit policy action and learns when and
on demand (Xu and Yan, 2026; Jiang et al., 2026).            what to retrieve through process-level reinforce-
Although this avoids preloading full Skill docu-             ment learning (Cai et al., 2026). These works es-
ments, the exposed metadata catalog still grows              tablish that capability access itself can be treated
with the repository and may hinder reliable Skill se-        as a decision rather than mandatory.
lection at scale (Zheng et al., 2026). This limitation          Recent work has begun to study this question
motivates retrieving a compact candidate set rather          specifically for Agent Skills. SelSkill formulates
than exposing the full Skill catalog; however, as            Skill use as a decision-point-level skill-or-skip
discussed next, retrieval alone does not determine           problem and learns selective invocation through
whether the returned procedural contents should              dual-granularity preference learning (Chen et al.,
enter the agent’s reasoning context.                         2026). SkillApt instead separates retrieval from
                                                             activation: after a candidate Skill has already been
2.2   Skill Retrieval Methods
                                                             retrieved, it uses counterfactual evidence from
Retrieval provides an alternative to global capabil-         matched executions to decide whether the Skill
ity exposure. Prior work investigates dedicated              should actually be loaded (Guo et al., 2026). Skill-
tool retrieval, feedback-enhanced retrieval, and             Gate trains in-policy, mid-episode Skill selection
generation-based tool selection over large tool in-          with action-local credit assignment over a visible
ventories (Xu et al., 2024; Wang et al., 2025; Shi           candidate slate, reducing exposure to misleading
et al., 2025; Fei et al., 2025). ToolReAGt further           Skills, although its selection-specific objective does
performs iterative retrieval of callable tools for de-       not directly assign credit to abstention (Li et al.,
composed complex requests (Braunschweiler et al.,            2026a). S KILL B ROWSER differs in both the de-
2025). These methods are related to our work in              cision point and the mechanism: we study pre-
external capability access, but focus on executable          retrieval Skill necessity, allowing an agent to by-
tool interfaces rather than procedural Skill contents        pass Skill search entirely when external procedural
injected into the model context.                             guidance is unnecessary, while jointly formulating
   In the Skill setting, SRA retrieves Skills from a         a capability-oriented query when search is war-
large external corpus and evaluates both retrieval           ranted. Moreover, unlike learned invocation or ac-
quality and downstream Skill use (Su et al., 2026;           tivation policies, this control is realized through a
Liu et al., 2026), while SkillRouter studies large-          training-free Meta-Skill and can be combined with
scale Skill routing with richer Skill representa-            different underlying Skill retrieval methods.
tions (Zheng et al., 2026). We study a comple-
mentary problem: static retrieval may fail to match
capability needs that emerge during reasoning, and           3   Motivation
retrieved Skill contents need not always be exposed
to the agent. S KILL B ROWSER addresses this prob-           Accessing a large Skill library requires deciding
lem through Meta-Skill-managed access, allowing              which Skills should enter the agent’s working con-
agents to formulate capability-oriented queries and          text. Existing paradigms make this decision imper-
load selected Skills on demand.                              fectly: progressive disclosure exposes metadata for
                                                             a growing candidate catalog, while static retrieval
2.3   Selective Capability Use                               exposes a small set of Skill contents selected from
Beyond selecting which external capability is rele-          the initial task query. We formulate the resulting
vant, a complementary line of work studies whether           problem as Selective Skill Exposure: a scalable
external assistance should be used at all. In tool-          Skill access mechanism should expose only the
augmented agents, When2Call explicitly evaluates             information necessary for the agent’s current solv-
decisions to invoke a tool, request clarification, or        ing need, avoiding both irrelevant metadata and
refrain from tool use, while When2Tool studies tool          unnecessary procedural contents.

                                                         3
                 TheoremQA        LogicBench     CHAMP            MedcalcBench             BigCodeBench       Method         Theo. Logic CHAMP MedCalc BigCode
                                                                                                              Qwen3-8B GL     99.3 100.0 98.7   100.0    99.1
                             Qwen3-8B                                      Qwen3.6-Plus
                75                                       90
                                                                                                              Qwen3.6-Plus GL 99.5 98.5 100.0   100.0    92.6
                70                                                                                            BM25 R@5        77.7 28.7   30.7  66.3     96.5
                65                                       80


Accuracy (%)
                60
                                                                                                              SkillGrep R@5   82.0 31.7   32.1  81.3     86.9
                                                         70
                55
                50
                                                         60
                                                                                                              Table 1: Comparison between agent-side gold-skill
                45
                                                                                                              identification and static retrieval from the original task
                40                                       50
                     4       16        32       64            4       16         32        64      512        query under a skill library of size N = 16. GL denotes
                                                                                                              the gold-skill loading rate, and R@5 denotes Recall@5.
                                               -20%                                               -64%
                                               -12%                                               -73%
                                               -39%      80                                        -1%
                60                             -26%                                               -62%
                                               -54%                                               -36%



Gold Load (%)
                                                         60
                40                                                                                               To examine this assumption, we compare LLM
                                                         40

                20
                                                                                                              gold-Skill identification with static retrieval under
                                                         20
                                                                                                              a fixed library size of K = 16. Table 1 reports
                 0                                        0
                     4       16        32       64            4       16         32        64      512        Gold Load when models directly observe candi-
                             # Skills (K)                                   # Skills (K)
                                                                                                              date Skill descriptions, together with Recall@5
Figure 2: Effect of scaling the number of exposed skill
                                                                                                              for BM25 and SkillGrep static retrieval from the
descriptions under progressive disclosure.                                                                    original query. Once candidates are available, both
                                                                                                              models identify the gold Skill with near-perfect reli-
                                                                                                              ability. In contrast, even SkillGrep retrieval reaches
3.1                  Progressive Disclosure Does Not Eliminate                                                only 31.7 Recall@5 on L OGIC B ENCH and 32.1 on
                     Context Pollution                                                                        CHAMP, far below the corresponding agent-side
As the Skill repository grows, progressive disclo-                                                            Gold Load rates.
sure requires the agent to identify the needed capa-                                                             This gap indicates that stronger matching alone
bility from an increasingly large metadata catalog.                                                           is insufficient: the original query may describe task
We examine whether this growing metadata expo-                                                                context or final objectives rather than the interme-
sure impairs reliable Skill access.                                                                           diate capability needed during solving. Thus, static
   We evaluate this effect by fixing the task in-                                                             retrieval bounds exposure size, but may expose
stances, backbone model, and target Skill, while                                                              Skills misaligned with the agent’s current procedu-
varying only the number of exposed Skill descrip-                                                             ral need.
tions, denoted by K. Figure 2 reports downstream
accuracy and gold-Skill loading rate (Gold Load).
Increasing K consistently reduces the agent’s abil-                                                           3.3   Design Implication: Selective Skill
ity to load the required Skill. For example, on                                                                     Exposure
M ED C ALC B ENCH, Qwen3-8B’s Gold Load de-
creases from 76.1 at K = 4 to 48.7 at K = 32,                                                                 Together, these observations show that scalable
with accuracy dropping from 68.6 to 58.6. On                                                                  Skill access requires controlling how Skill contents
T HEOREM QA, Qwen3.6-Plus’s Gold Load further                                                                 enter the agent’s context. Progressive disclosure
drops from 71.2 at K = 4 to 7.1 at K = 512.                                                                   forces the agent to select Skills from an increas-
   Since only the number of exposed descriptions                                                              ingly polluted metadata context, while static re-
changes, this degradation reveals metadata-level                                                              trieval may preselect Skills from an initial query
context pollution: progressive disclosure reduces                                                             that does not reflect the capability need emerg-
full-content exposure, but does not provide scalable                                                          ing during solving. Furthermore, retrieved Skill
selective access to large Skill repositories.                                                                 contents should not be injected unconditionally
                                                                                                              when external support is unnecessary. We therefore
3.2                  Static Retrieval May Misalign with Agent                                                 formulate Selective Skill Exposure: Skill contents
                     Needs                                                                                    should be introduced according to the agent’s cur-
Static retrieval relies on the original task query to                                                         rent capability need, rather than through global
identify relevant Skills before solving. We exam-                                                             metadata exposure or one-shot query-based re-
ine whether this query adequately represents the                                                              trieval. We instantiate this principle with S KILL -
procedural capability required by the agent.                                                                  B ROWSER in the next section.

                                                                                                          4
                                                     User Prompt                                     Preprocess
        “ SkillBrowser ”                                                                    Raw               Searchable
                                        Task Query & Meta Skill                             Skill              Library


                         Environment                                       Relevant
                                                  LLM Inference                                     Structured Query
                          Feedback                                          Skills
                                        Need
        Environment                    External
                                       Skills？
                         No
                                                                                             B         B              C
                              Is Unseen                                                      M         G              o
                                                                                             2               …        s
                                Skills?                                                      5         E
         Meta Skill                                                      SkillGrep                                    t
       Intent Extraction,
       Targeted query                  Yes           Agent Loop
       generation,                                                                                   Ranking Fusion
       Selective
       candidate skill                       Meta                   Query
                                             Skill                Generation                          Top K Filter
       retrieval




Figure 3: Overview of S KILL B ROWSER. A reusable Meta-Skill enables the agent to decide whether external
procedural support is needed and, when necessary, formulate a retrieval intent for S KILL G REP. Only selected Skills
are introduced into the agent–environment interaction loop.


4     Methods                                                     Skill is needed and zi⋆ = 1 indicates that external
                                                                  procedural support is required. When zi⋆ = 1, let
We propose S KILL B ROWSER, a Meta-Skill-
                                                                  Sineed ⊆ S denote the Skills providing the required
managed framework for Selective Skill Exposure
                                                                  capability. The ideal exposure is
over a large external Skill repository. As illus-                                  (
trated in Figure 3, S KILL B ROWSER separates scal-                            ⋆     ∅,           zi⋆ = 0,
able repository maintenance from online Skill ac-                            Ei =                                 (3)
                                                                                     F(Sineed ), zi⋆ = 1.
cess: S KILL G REP maintains an offline searchable
library, while a reusable Meta-Skill allows the solv-                Existing paradigms instantiate exposure differ-
ing agent to request and load external Skills only                ently. Progressive disclosure conditions Skill selec-
when needed.                                                      tion on the exposed repository metadata:
                                                                                       PD
4.1    Selective Skill Exposure Formulation                                           Emeta = {mj }N
                                                                                                   j=1 .                   (4)
Let S = {(mj , fj )}N  j=1 denote an external Skill               Static retrieval instead directly exposes the contents
repository, where mj is the metadata of the j-th                  of Skills retrieved from the initial task query:
Skill and fj is its full procedural content. Let P
                                                                                E SR = F(R(P, S, k)) .                     (5)
denote the user task and ci−1 the solving context
before the i-th potential Skill exposure step. For                Neither formulation represents the state-dependent
any subset A ⊆ S, we denote the corresponding                     ideal Ei⋆ : the former requires selection over repos-
full Skill contents by                                            itory metadata, while the latter fixes exposure
           F(A) = {fj | (mj , fj ) ∈ A}.                (1)       through task-level retrieval without an explicit no-
                                                                  exposure decision.
   Following the definition of Selective Skill Expo-                 Approximating Ei⋆ requires exposing relevant
sure introduced above, we formalize the ideal Skill               Skills only when an external capability need arises
exposure under the agent’s current solving state. At              during solving. S KILL B ROWSER implements this
step i, let                                                       by providing a Meta-Skill-managed search inter-
                   zi⋆ ∈ {0, 1}                   (2)             face that the agent can invoke within its ordinary
denote whether external Skill contents should be in-              reasoning trajectory, while S KILL G REP retrieves
troduced, where zi⋆ = 0 indicates that no additional              Skills matching the expressed need.

                                                              5
4.2   Meta-Skill-Managed Agent Loop                           and UER diagnose the model’s access behavior
The online interaction process is shown in the cen-           rather than certify correct self-assessment.
ter of Figure 3. We provide the agent with a fixed
                                                              4.3    SkillGrep: Capability-Oriented Skill
Meta-Skill s⋆ together with the user task. Unlike
                                                                     Retrieval
task-specific Skills, s⋆ does not contain a procedure
for solving a particular problem. Instead, it de-             Once the agent invokes Skill search with a struc-
scribes how the agent can access the external Skill           tured query qi , S KILL G REP retrieves a small set of
repository when its ongoing reasoning requires ad-            Skills that approximate the capability required at
ditional procedural support.                                  the current solving state:
   Importantly, the Meta-Skill does not impose a
separate retrieve-or-not decision stage. The agent                        Sbi = R(qi , S, k) ≈ Sineed .         (8)
proceeds with ordinary inference and environment
interaction, and may invoke S KILL G REP through                 As shown on the right side of Figure 3, S KILL -
the Meta-Skill whenever an external capability                G REP consists of offline repository construction
need arises. When such an invocation occurs at                and online retrieval. Offline, each raw Skill is con-
step i, the agent constructs a structured retrieval           verted into searchable representations derived from
query                                                         its metadata and instructional content, such as capa-
               qi = QM (P, ci−1 ; s⋆ ),           (6)         bility descriptions, usage conditions, representative
                                                              queries, and the original instructions. This pre-
where qi expresses the capability needed under the            processing provides a shared retrieval interface for
current solving context rather than simply repeating          heterogeneous Skills while preserving their origi-
the original task request.                                    nal contents.
   In our implementation, qi may include a con-                  Online, S KILL G REP matches the agent-
cise capability description, relevant task context, re-       generated query against these representations using
quired or preferred capability attributes, type hints,        hybrid retrieval. It combines lexical matching,
positive or negative retrieval signals, and explicit          which captures precise terms and identifiers, with
constraints. These fields allow the agent to artic-           semantic matching, which captures paraphrased
ulate diverse intermediate needs, refine retrieval            capability needs, and fuses the resulting rankings
when necessary, and reuse the same Meta-Skill                 to return the top-k Skills. The contents of the re-
across heterogeneous tasks.                                   trieved Skills are then returned to the agent loop for
   Given the agent’s invocation behavior, the actual          subsequent application. Further implementation
repository-derived exposure introduced by S KILL -            details are provided in Appendix A.
B ROWSER is
            (                                                 5     Experiments
               F(R(qi , S, k)) , invocation,
    EiSB =                                         (7)
               ∅,                  otherwise.                 5.1    Experimental Setup
                                                              Benchmarks. We evaluate S KILL B ROWSER on
Retrieved Skills are then returned to the agent loop          six subsets of SRA-Bench (Su et al., 2026): T HE -
as additional procedural context. Depending on the            OREM QA, L OGIC B ENCH , CHAMP, M ED C AL -
task, they may provide a formula, reasoning pro-              C B ENCH , B IG C ODE B ENCH , and T OOL QA. The
cedure, domain workflow, software usage pattern,              first five cover theorem application, logical reason-
or tool-use instruction, which the agent applies in           ing, mathematical problem solving, clinical calcula-
subsequent inference and interaction.                         tion, and software-library usage. ToolQA addition-
   This design approximates selective Skill expo-             ally evaluates multi-step tool interaction, jointly
sure without prescribing when retrieval must occur:           testing Skill retrieval, exposure, tool selection, and
the Meta-Skill makes external Skill access avail-             execution. All full-corpus retrieval experiments
able as a reusable capability, while the agent retains        use the same fixed repository of 26,262 candidate
flexibility over whether and when to invoke it dur-           Skills. Appendix B gives benchmark details.
ing problem solving. It relies on capability-need
recognition but does not assume that this recogni-            Models. We use five LLMs from different model
tion is accurate. The ideal variable zi⋆ is a concep-         families: Qwen3-8B, Qwen3.6-Plus, GLM-5.1,
tual target, not an observed supervision label; BER           GPT-5.4-mini, and Gemini-3.1-Flash-Lite.

                                                          6
Methods. SkillBrowser combines Meta-Skill-                   ing. It does not isolate the no-exposure decision
managed access with S KILL G REP. Static BM25                from capability-oriented query generation.
and Static SkillGrep retrieve from the initial task             Against LLM Selection, the reported compar-
query and expose the retrieved contents before solv-         ison yields 21 wins, four ties, and five losses at
ing; Static SkillGrep shares the full framework’s            whole-percentage-point reporting precision. Im-
retrieval backend. LLM Selection follows the SR-             provements are task-dependent: the advantage
Agent baseline (Su et al., 2026), selecting Skills           over Static SkillGrep is consistent across all five
from a precomputed BM25 top-50 candidate set.                models on T HEOREM QA, M ED C ALC B ENCH, and
Gold Exposure directly provides the annotated                T OOL QA, whereas losses remain on CHAMP
gold Skill as a relevance-controlled reference, not          and L OGIC B ENCH. On ToolQA, SkillBrowser
a performance upper bound. Meta-Skill+BM25                   reaches 43–61% accuracy versus 17–39% for static
retains managed access with BM25 retrieval for               retrieval. Appendix E details retrieval behavior.
component analysis. Progressive disclosure is eval-             Gold Exposure does not consistently achieve the
uated separately as a feasible-budget scaling diag-          highest accuracy: SkillBrowser surpasses it in 13
nostic (Figure 2), since exposing metadata for all           of 30 settings, comprising four on TheoremQA,
26,262 Skills exceeds the evaluated context budget.          four on MedCalcBench, three on CHAMP, and two
Retrieval configuration. Dense retrieval uses                on BigCodeBench. This does not establish that
bge-base-en-v1.5 with mean pooling and L2 nor-               retrieved Skills are more relevant than the gold an-
malization. Retrieval evaluation uses k = 5. Multi-          notations. Relevant instructions may be redundant,
view weights, fusion weights, and the abstention             may have mismatched granularity, or may alter an
threshold were selected by grid search on the de-            otherwise successful reasoning trajectory. The tran-
velopment set; Appendix A specifies the available            sition analysis in Appendix G examines both gains
scoring configuration.                                       and failures without attributing all improvements
                                                             to skipping retrieval.
Metrics. We report end-task accuracy as the pri-
mary metric. For Selective Skill Exposure, we addi-          Paired statistical evidence. On valid paired
tionally analyze two subsets constructed separately          predictions pooled across six datasets, Skill-
for each model–benchmark pair: skill-beneficial              Browser improves over Static SkillGrep (78.59%
instances, which are solved incorrectly without              vs. 74.64%; N = 11,736; two-sided exact Mc-
Skills but correctly with the gold Skill, and skill-         Nemar p = 1.46 × 10−28 ) and LLM Selec-
unnecessary instances, which are solved correctly            tion (75.93% vs. 72.82%; p = 4.41 × 10−10 ),
under both conditions. We report Beneficial Expo-            while remaining below Gold Exposure (78.59%
sure Rate (BER) on the former and Unnecessary                vs. 80.52%; p = 1.49 × 10−8 ). These pooled com-
Exposure Rate (UER) on the latter, each defined as           parisons use baseline-specific valid intersections,
the fraction of instances receiving retrieved Skill          so their accuracies need not match macro-averages
contents. These are outcome-conditioned, model-              of Table 2. They support aggregate differences,
dependent diagnostic partitions, not intrinsic labels        not uniform gains or significance in every setting;
of Skill necessity; they omit instances incorrect            Appendix H reports discordant counts and interpre-
under both conditions and those harmed by gold               tation limits.
exposure. BER measures exposure to any retrieved
Skill, not successful gold-Skill retrieval. We addi-         5.3   Selective Skill Exposure Analysis
tionally report retrieval quality, end-to-end resource
use, and paired correctness comparisons.                     Table 3 compares Meta-Skill-managed access with
                                                             Static S KILL G REP under the same retrieval back-
5.2   Main Results                                           end. Static S KILL G REP exposes retrieved Skill con-
Table 2 reports accuracy across five models and six          tents for every query, whereas Meta-Skill-managed
benchmarks. S KILL B ROWSER outperforms Static               access allows the agent to decide whether exter-
BM25 in 26 of 30 settings and Static S KILL G REP            nal procedural support should enter its reasoning
in 23, with one tie against the latter. Because Static       context. This comparison controls for retrieval-
SkillGrep uses the same retrieval backend, this              backend strength; its effect jointly reflects the deci-
comparison controls for backend strength while               sion to search and the capability-oriented queries
changing both query formulation and exposure tim-            generated when searching.

                                                         7
          Model         Method                T HEO . L OGIC CHAMP M ED C ALC B IG C ODE T OOL QA
                        SkillBrowser           71.0    79.5         68.2       65.4       46.7      44.0
                        Static S KILL G REP    61.7    72.0         69.0       60.6       46.7      17.0
          Qwen3-8B      Static BM25            53.0    72.0         67.3       51.4       45.8      17.0
                        LLM Selection          56.0    80.0         61.0       71.0       42.0      13.0
                        Gold Exposure          58.9    87.0         66.8       75.0       50.0      51.0
                       SkillBrowser            84.5    84.1         81.2       93.0       61.0      57.0
                       Static S KILL G REP     83.1    80.9         82.1       90.1       57.3      27.0
          Qwen3.6-Plus Static BM25             83.9    80.0         81.6       87.8       58.3      32.0
                       LLM Selection           83.0    84.0         80.0       92.0       54.0      40.0
                       Gold Exposure           83.5    90.5         84.3       91.7       59.7      76.0
                        SkillBrowser           82.5    84.3         74.9       90.7       61.7      51.0
                        Static S KILL G REP    78.1    80.3         79.4       80.5       59.3      39.0
          GLM-5.1       Static BM25            77.9    73.0         78.5       73.2       60.0      37.0
                        LLM Selection          78.0    84.0         77.0       88.0       57.0      41.0
                        Gold Exposure          78.1    89.7         80.3       87.2       60.0      73.0
                        SkillBrowser           80.7    71.7         78.9       85.0       62.0      43.0
                        Static S KILL G REP    76.7    77.7         76.2       81.0       57.7      32.0
          GPT-5.4-
                        Static BM25            74.3    68.3         73.5       81.0       59.3      33.0
          mini
                        LLM Selection          75.0    81.0         78.0       83.0       55.0      31.0
                        Gold Exposure          78.0    85.3         76.2       84.1       63.0      71.0
                        SkillBrowser           81.3    69.3         74.9       83.0       58.0      61.0
                        Static S KILL G REP    81.0    80.7         75.3       82.6       56.3      18.0
          Gemini-3.1-
                        Static BM25            83.0    72.7         69.1       79.9       57.7      17.0
          Flash-Lite
                        LLM Selection          81.0    75.0         79.0       82.0       52.0      38.0
                        Gold Exposure          83.0    87.7         71.3       81.7       59.3      70.0

Table 2: End-task accuracy (%). Static S KILL G REP shares the retrieval backend of S KILL B ROWSER. LLM
Selection selects from a BM25 top-50 set. Gray rows denote Gold Exposure, a relevance-controlled reference rather
than an upper bound.


Avoiding unnecessary exposure. On skill-                      ures for a particular backbone and run; they do not
unnecessary instances, Meta-Skill-managed access              establish model-independent Skill necessity or a
reduces exposure and improves accuracy for every              causal effect of exposure alone.
model after aggregation across the four diagnos-
tic benchmarks. Since these instances are already             5.4   Component Analysis
solvable without external Skills, the result shows            Table 4 examines how the retrieval backend and
that even retrieved procedural contents can disturb           exposure policy contribute to the effectiveness of
otherwise correct reasoning when introduced un-               S KILL B ROWSER.
conditionally. This finding directly supports SSE:
Skill access requires controlling not only which              Effect of S KILL G REP. Under static exposure, re-
Skills are retrieved, but also whether their contents         placing BM25 with S KILL G REP improves average
should be exposed to the agent at all.                        accuracy by 3.38 points. The largest gains occur on
                                                              L OGIC B ENCH and M ED C ALC B ENCH (+5.12 and
Selective access to beneficial Skills. The fine-              +4.30 points), showing that retrieval-oriented Skill
grained results in Appendix C reveal model-                   representations and hybrid matching improve the
dependent behavior. Qwen3-8B, Qwen3.6-Plus,                   quality of Skills selected from the original query.
and GLM-5.1 expose Skills more often on benefi-
cial than unnecessary instances in multiple bench-            Effect of Meta-Skill-managed exposure. With
marks. However, GPT-5.4-mini and Gemini-3.1-                  BM25 retrieval fixed, Meta-Skill-managed expo-
Flash-Lite frequently under-invoke Skills on ben-             sure yields a modest average improvement, with
eficial instances, particularly on LogicBench and             its clearest benefit on M ED C ALC B ENCH (+3.00
CHAMP. The framework makes capability-need                    points). This is consistent with its long clinical
recognition explicit but does not solve it. These             queries, where the required procedure can be better
outcome-conditioned subsets diagnose such fail-               articulated during solving. In contrast, performance

                                                        8
                   Exposure (%) Accuracy (%)                      Skill use remains challenging for tasks resembling
   Model           SB.        SG.     SB.       SG.     N
                                                                  ordinary internal reasoning.
    Skill-Beneficial (↑ exposure; ↑ accuracy)                     Retrieval components and stronger retrievers.
   Qwen3-8B         74.9     100.0 67.1       67.1     859        Using initial task descriptions as queries over the
   Qwen3.6-Plus 80.3         100.0 76.2       77.4     336        same 26,262-Skill corpus, SkillGrep leads the SRA-
   GLM-5.1          84.0     100.0 85.3       77.1     556        Bench BGE, TF–IDF, BM25, and Contriever base-
   GPT-5.4-mini 30.3         100.0 46.2       72.4     145
                                                                  lines on all six reported retrieval metrics (Ap-
   Gemini-3.1-
                    34.0     100.0 26.2       74.5     141        pendix D). Leave-one-component-out ablations
   Flash-Lite
    Skill-Unnecessary (↓ exposure; ↑ accuracy)
                                                                  show contributions from dense retrieval, sparse
   Qwen3-8B       66.5     100.0 95.2       85.4 1216             views, reciprocal-rank-fusion scoring, and capa-
   Qwen3.6-Plus 77.4       100.0 99.1       95.8 2173             bility/type signals. GoldHit@5 drops from 0.623
   GLM-5.1        88.2     100.0 98.2       95.1 1852             to 0.463 without dense retrieval and to 0.462 with-
   GPT-5.4-mini 45.1       100.0 98.8       93.6 763              out capability/type signals. Removing the compat-
   Gemini-3.1-                                                    ibility penalty has negligible effect, so it is not a
                  43.4     100.0 97.4       93.7 772
   Flash-Lite
                                                                  demonstrated source of gains on this benchmark.
Table 3: Selective Skill Exposure analysis aggregated
                                                                  5.5    Efficiency and Access Overhead
across the four diagnostic benchmarks (TheoremQA,
LogicBench, CHAMP, and MedCalcBench). SB. de-                     Across five models with 100 valid ToolQA tra-
notes the full S KILL B ROWSER pipeline and SG. de-               jectories each, SkillBrowser makes 383 retrieval
notes static S KILL G REP retrieval. Blue-shaded bold             calls on 500 trajectories (0.766 calls per trajectory).
values indicate the better accuracy between the two               Every searching trajectory invokes SkillGrep ex-
methods. Full model–benchmark results are provided
                                                                  actly once and loads five candidates, yielding 3.83
in Appendix C.
                                                                  loaded Skills per trajectory; 278/383 calls retrieve
                                                                  a gold Skill (72.6%). These are cross-model to-
Exposure Retriever T HEO . L OGIC CHAMP M ED C ALC
                                                                  tals, distinct from the GLM-5.1 token and latency
Static     BM25       74.42   73.20     74.00         74.66       measurements.
Static     SG.        76.12   78.32     76.40         78.96
Meta       BM25       75.52   74.32     71.40         77.66          Total ToolQA LLM calls vary by backbone:
Meta       SG.        80.00   77.78     75.62         83.42       SkillBrowser uses more calls than LLM Selection
                                                                  for four models but fewer for GLM-5.1. For GLM-
Table 4: Component analysis averaged across backbone              5.1, combined input/output token use is lower on
models, measured by end-task accuracy (%). Static and             three of six benchmarks and higher on the other
Meta denote static exposure and Meta-Skill-managed                three, whereas measured latency is higher on all
exposure, respectively; SG. denotes S KILL G REP. Meta
                                                                  six. LLM Selection uses precomputed BM25 can-
+ SG. is the full S KILL B ROWSER framework. Blue-
shaded values indicate the best result in each column.            didates and its latency excludes that retrieval stage.
                                                                  Thus, selective access does not imply uniformly
                                                                  lower cost or latency. Appendix F reports complete-
decreases on CHAMP (−2.60 points), where mod-                     trajectory token counts, LLM calls, and measured
els may not request external support for tasks that               latency.
appear solvable through internal reasoning.
                                                                  6     Conclusion
Complementarity of the two components.
Combining Meta-Skill-managed exposure with                        In this work, we formulate Selective Skill Exposure
S KILL G REP produces the strongest overall con-                  as a central problem for scaling Skill-using LLM
figuration, improving over Static + S KILL G REP by               agents: procedural support should be introduced
1.76 points on average. The gains are concentrated                according to the agent’s current need, without ex-
on T HEOREM QA and M ED C ALC B ENCH (+3.88                       posing excessive metadata or unnecessary Skill
and +4.46 points), while small drops remain on                    contents. We show that existing paradigms fall
L OGIC B ENCH and CHAMP. Together with the                        short in complementary ways. Progressive disclo-
SSE analysis, these results indicate that improved                sure remains vulnerable to metadata-level context
retrieval and selective exposure are complementary                pollution, while static retrieval may expose Skills
when the required procedural capability is identifi-              selected from an initial query misaligned with the
able during solving, while recognizing beneficial                 capability needed during reasoning.

                                                              9
   We propose S KILL B ROWSER, a Meta-Skill-                 gains for every model or dataset; repeated task
managed framework for SSE. Rather than selecting             instances across backbones can also induce depen-
Skills from a globally exposed catalog or uncondi-           dence among pooled observations. Broader sensi-
tionally injecting retrieved contents, it makes Skill        tivity studies of k, encoder choice, and abstention
exposure an agent-initiated action: when proce-              thresholds remain open.
dural support is needed, the agent formulates a                 Real repositories may contain erroneous, incom-
capability-oriented query through the Meta-Skill             plete, or unsafe instructions. SSE addresses when
and retrieves relevant Skills from S KILL G REP for          and which Skills enter context; it does not verify
on-demand use.                                               their trustworthiness or guarantee safe execution.
   Experiments on SRA-Bench show that meta-                  Provenance review at ingestion, content validation
data exposure impairs Skill loading at scale, while          before loading, permission checks before tool use,
S KILL B ROWSER improves end-task accuracy over              and execution sandboxing are possible deployment
static query-based retrieval, especially when the            safeguards, none of which is established by the
required procedure is obscured by noisy context.             present evaluation.
Meta-Skill-managed access further mitigates the
degradation caused by unnecessary Skill exposure
on already-solvable instances. The added ToolQA              References
evaluation extends this evidence to multi-step tool          Norbert Braunschweiler, Rama Doddipatla, and Tudor-
interaction, while comparisons with LLM Selection              catalin Zorila. 2025. ToolReAGt: Tool retrieval for
                                                               LLM-based complex task solution via retrieval aug-
support aggregate gains over a stronger deployable             mented generation. In Proceedings of the 3rd Work-
baseline. Under-invocation, task-dependent losses,             shop on Towards Knowledgeable Foundation Models
and additional latency remain limitations of the               (KnowFM), pages 75–83, Vienna, Austria. Associa-
approach.                                                      tion for Computational Linguistics.

                                                             Yuxuan Cai, Wei Li, Jie Zhou, Qin Chen, Xin Li,
Limitations                                                    Bo Zhang, and Liang He. 2026. Ask only when
                                                               needed: Proactive retrieval from memory and skills
S KILL B ROWSER depends on imperfect capability-               for experience-driven lifelong agents. Preprint,
need recognition. Models may under-invoke useful               arXiv:2604.20572.
Skills on problems resembling ordinary internal              Chishui Chen, Jiaye Lin, Te Sun, Yi Yang, Junxi Wang,
reasoning, especially LogicBench and CHAMP.                    Cong Qin, Yangen Hu, Lu Pan, and Ke Zeng. 2026.
The beneficial/unnecessary partitions are model-               Skill or skip? learning selective skill invocation in
and outcome-dependent diagnostics, not intrinsic               agentic tasks via dual-granularity preference learning.
                                                               Preprint, arXiv:2606.00510.
necessity labels. They omit two reference-outcome
groups and do not capture variability across re-             Hongcheol Cho, Ryangkyung Kang, and Youngeun Kim.
peated runs. Improving need recognition through                2026. Skillret: A large-scale benchmark for skill
targeted training, preference optimization, or un-             retrieval in llm agents.
certainty modeling is future work.                           Xiang Fei, Xiawu Zheng, and Hao Feng. 2025. Mcp-
   Our six-subset evaluation includes multi-step               zero: Active tool discovery for autonomous llm
ToolQA interactions but uses a fixed repository.               agents. Preprint, arXiv:2506.01056.
It does not test continual Skill addition, removal,          Shuang Guo, Xiaobo Sui, Fei Jiang, Ruixin Li, Manx-
or updating, persistent cross-session reuse, or long-          iang Li, Rong Li, and Ziyang Ou. 2026. Towards
horizon interaction with an evolving repository. A             strategy-level rsi for skill-augmented agents: Learn-
                                                               ing when to reuse skills from execution feedback.
static corpus isolates exposure behavior from index-
                                                               Preprint, arXiv:2609.26863.
ing, versioning, and invalidation. The separation
between the agent interface and offline index could          Tingxu Han, Yi Zhang, Wei Song, Chunrong Fang,
support dynamic repositories, but this extensibility           Zhenyu Chen, Youcheng Sun, and Lijie Hu. 2026.
                                                               Swe-skills-bench: Do agent skills actually help
has not been evaluated.                                        in real-world software engineering?    Preprint,
   Retrieval adds latency, and token savings depend            arXiv:2603.15401.
on the task. The LLM Selection timing excludes
                                                             Yanna Jiang, Delong Li, Haiyu Deng, Baihe Ma,
precomputed BM25 retrieval, so reported latency                Xu Wang, Qin Wang, and Guangsheng Yu. 2026.
is not a fully symmetric online-system compari-                Sok: Agentic skills – beyond tool use in llm agents.
son. Pooled significance tests do not establish                Preprint, arXiv:2602.20867.


                                                        10
Minghao Li, Yingxiu Zhao, Bowen Yu, Feifan Song,               Zhengliang Shi, Yuhan Wang, Lingyong Yan, Pengjie
  Hangyu Li, Haiyang Yu, Zhoujun Li, Fei Huang,                  Ren, Shuaiqiang Wang, Dawei Yin, and Zhaochun
  and Yongbin Li. 2023. API-bank: A comprehensive                Ren. 2025. Retrieval models aren’t tool-savvy:
  benchmark for tool-augmented LLMs. In Proceed-                 Benchmarking tool retrieval for large language mod-
  ings of the 2023 Conference on Empirical Methods               els. In Findings of the Association for Computational
  in Natural Language Processing, pages 3102–3116,               Linguistics: ACL 2025, pages 24497–24524, Vienna,
  Singapore. Association for Computational Linguis-              Austria. Association for Computational Linguistics.
  tics.
                                                               Weihang Su, Jianming Long, Qingyao Ai, Yichen Tang,
Qingyao Li, Wenxiang Jiao, Shuai Shao, Kangning                  Changyue Wang, Yiteng Tu, and Yiqun Liu. 2026.
  Zhang, Yuan Lu, Yi Guo, Weiwen Liu, Weinan                     Skill retrieval augmentation for agentic ai. Preprint,
  Zhang, and Yong Yu. 2026a. Skillgate: Train-                   arXiv:2604.24594.
  ing in-policy skill selection in long-horizon agents.
  Preprint, arXiv:2608.18852.                                  Chung-En Sun, Linbo Liu, Ge Yan, Zimo Wang, and
                                                                 Tsui-Wei Weng. 2026. Llm agents already know
Xiangyi Li, Wenbo Chen, Yimin Liu, Shenghan Zheng,               when to call tools – even without reasoning. Preprint,
  Xiaokun Chen, Yifeng He, Yubo Li, Bingran You,                 arXiv:2605.09252.
  Haotian Shen, Jiankai Sun, Shuyi Wang, Binxu Li,
  Qunhong Zeng, Di Wang, Xuandong Zhao, Yuanli                 Renxi Wang, Xudong Han, Lei Ji, Shu Wang, Timothy
  Wang, Roey Ben Chaim, Zonglin Di, Yipeng Gao,                  Baldwin, and Haonan Li. 2025. Toolgen: Unified
  and 22 others. 2026b. Skillsbench: Benchmark-                  tool retrieval and calling via generation. In The Thir-
  ing how well agent skills work across diverse tasks.           teenth International Conference on Learning Repre-
  Preprint, arXiv:2602.12670.                                    sentations.
Dawei Liu, Zongxia Li, Hongyang Du, Xiyang Wu,                 Qiancheng Xu, Yongqi Li, Heming Xia, and Wenjie Li.
  Shihang Gui, Yongbei Kuang, and Lichao Sun.                    2024. Enhancing tool retrieval with iterative feed-
  2026. Graph of skills: Dependency-aware struc-                 back from large language models. In Findings of the
  tural retrieval for massive agent skills. Preprint,            Association for Computational Linguistics: EMNLP
  arXiv:2604.05333.                                              2024, pages 9609–9619, Miami, Florida, USA. Asso-
                                                                 ciation for Computational Linguistics.
Elias Lumer, Anmol Gulati, Vamse Kumar Subbiah,
   Pradeep Honaganahalli Basavaraju, and James A.
                                                               Renjun Xu and Yang Yan. 2026. Agent skills for large
   Burke. 2025.      Scalemcp: Dynamic and auto-
                                                                 language models: Architecture, acquisition, security,
   synchronizing model context protocol tools for llm
                                                                 and the path forward. In First Workshop on Agent
   agents. Preprint, arXiv:2505.06416.
                                                                 Skills.
Bhrij Patel, Davide Belli, Amir Jalalirad, Maximilian
  Arnold, Aleksandr Ermolov, and Bence Major. 2026.            Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak
  Dynamic tool dependency retrieval for lightweight              Shafran, Karthik R. Narasimhan, and Yuan Cao. 2023.
  function calling. Preprint, arXiv:2512.17052.                  React: Synergizing reasoning and acting in language
                                                                 models. In ICLR. OpenReview.net.
Shishir G. Patil, Tianjun Zhang, Xin Wang, and
  Joseph E. Gonzalez. 2024. Gorilla: Large language            YanZhao Zheng, ZhenTao Zhang, Chao Ma, YuanQiang
  model connected with massive apis. In Advances in              Yu, JiHuai Zhu, Yong Wu, Tianze Xu, Baohua Dong,
  Neural Information Processing Systems, volume 37,              Hangcheng Zhu, Ruohui Huang, and Gang Yu. 2026.
  pages 126544–126565. Curran Associates, Inc.                   Skillrouter: Skill routing for llm agents at scale.
                                                                 Preprint, arXiv:2603.22455.
Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan
  Yan, Yaxi Lu, Yankai Lin, Xin Cong, Xiangru Tang,            A     Detailed Design of S KILL G REP
  Bill Qian, Sihan Zhao, Lauren Hong, Runchu Tian,
  Ruobing Xie, Jie Zhou, Mark Gerstein, dahai li,              S KILL G REP is the retrieval tool used by S KILL -
  Zhiyuan Liu, and Maosong Sun. 2024. Toolllm: Fa-             B ROWSER to map an agent-generated retrieval in-
  cilitating large language models to master 16000+
  real-world apis. In International Conference on              tent to task-relevant skills. This appendix describes
  Learning Representations, volume 2024, pages 9695–           its repository construction, query representation,
  9717.                                                        hybrid retrieval procedure, and compatibility-aware
Hayley Ross, Ameya Sunil Mahabaleshwarkar, and
                                                               selection mechanism.
  Yoshi Suhara. 2025. When2Call: When (not) to call
  tools. In Proceedings of the 2025 Conference of the          A.1    Retrieval-Oriented Skill Indexing
  Nations of the Americas Chapter of the Association           S KILL G REP operates over an indexed skill reposi-
  for Computational Linguistics: Human Language
  Technologies (Volume 1: Long Papers), pages 3391–            tory. Each skill sj is represented as a pair
  3409, Albuquerque, New Mexico. Association for
  Computational Linguistics.                                                      sj = (mj , fj ),                  (9)

                                                          11
where mj is structured metadata used for retrieval                       This alignment allows different parts of a retrieval
and fj is the full instructional content retained for                    intent to match the corresponding information rep-
downstream application. The metadata includes                            resented in each skill.
a skill description, capability annotations, usage
conditions, representative positive examples, tags,                      A.3   Hybrid Candidate Retrieval
interaction information, and optional input/output                       S KILL G REP combines three complementary re-
information.                                                             trieval signals.
   For each skill, we construct a collection of
                                                                         Lexical Retrieval. We first concatenate the
searchable views:
                                                                         searchable views of each skill into a document rep-
   Vj = {vjdesc , vjcap , vjuse , vjex , vjschema , {vj,l
                                                      sec
                                                          }l }.          resentation and compute a BM25 score:
                                                             (10)
                                                                               slex (j) = BM25 (qi , Concat(Vj )) .           (13)
The description view contains the skill name, de-
scription, category, and tags. The capability view                       This component captures exact matches such as
contains explicit capability annotations. The usage                      method names, formula names, software libraries,
and example views represent when the skill should                        tools, and domain-specific terminology.
be used and typical matching queries. The schema
                                                                         Sparse Multi-View Retrieval. We additionally
view, when available, represents input/output char-
                                                                         compute TF–IDF cosine similarity separately for
acteristics. Finally, content-section views are con-
                                                                         each skill view:
structed from sections of the full instructional doc-
ument.                                                                     svsp (j) = Cos (TFIDF(qi ), TFIDF(vj )) . (14)
   Sections describing failure modes, contraindica-
tions, or conditions under which a skill should not                      The sparse view score is obtained by aggregating
be used are not included as positive content views.                      normalized per-view scores:
Instead, they are retained as negative evidence for                                          P           v
                                                                                                v∈Vj wv ssp (j)
compatibility-aware scoring. This design preserves                                 ssp (j) =     P              .    (15)
the complete skill content while separating infor-                                                 v∈Vj wv

mation that supports retrieval from information that                     The current implementation assigns larger view
indicates non-applicability.                                             weights to capability, usage, example, and schema
                                                                         views than to content-section views:
A.2     Structured Retrieval Intent                                               
The input to S KILL G REP is a structured retrieval                               
                                                                                    1.4, v = capability,
                                                                                  
                                                                                  1.2, v ∈ {usage, examples},
                                                                                  
intent generated by the agent through the meta-skill.                             
                                                                                  
We denote it as                                                             wv = 1.1, v = schema,                      (16)
       qi = (qitext , qictx , Cireq , Cides , Ii , Oi ,
                                                                                  
                                                                                     0.7, v = content section,
                                                                                  
                                                                                  
                                                                                  
                                                           (11)                   
               Pi+ , Pi− , Γi ),
                                                                                  
                                                                                     1.0, otherwise.
                                                                                  

where qitext is a concise capability-oriented query,                     Dense Multi-View Retrieval. To retrieve seman-
qictx is task context, Cireq and Cides are required and                  tically related skills whose wording differs from
desired capabilities, Ii and Oi are input/output type                    the agent query, we embed query groups and cor-
hints, Pi+ and Pi− are positive and negative signals,                    responding skill views with a bge-base-en-v1.5
and Γi contains explicit constraints.                                    encoder. For each semantic group g, we compute
    For lexical retrieval, all non-empty fields are con-                                                         
catenated into a single query representation. For                              sgde (j) = Cos Enc(qig ), Enc(vjg ) .   (17)
dense retrieval, the query is further decomposed
                                                                         The aggregated dense score is
into semantic groups aligned with the skill views:
                                                                          sde (j) = 0.25sdesc          cap           use
                                                                                         de (j) + 0.35sde (j) + 0.20sde (j)
                 qidesc = [qitext ; qictx ],                                                                                  (18)
                                                                                   + 0.10sschema
                                                                                          de     (j) + 0.10ssec
                                                                                                            de (j).
                 qicap = [Cireq ; Cides ; qitext ],
                                                                         In our implementation, dense retrieval uses a local
                  qiuse = [Pi+ ; qitext ],                 (12)
                                                                         Hugging Face encoder with L2-normalized mean-
             qischema = [Ii ; Oi ; Γi ],                                 pooled representations. The concrete model used in
                  qisec = [qictx ; qitext ].                             experiments is reported in the experimental setup.

                                                                    12
A.4   Ranking Fusion and Candidate Recall                            A.6    Selection and Abstention
Each retrieval path produces a ranked list of skills.                Candidates whose final scores do not exceed a con-
We combine the BM25 ranking, sparse-view rank-                       figurable minimum threshold are removed, and the
ings, and dense-view rankings using reciprocal                       remaining candidates are sorted by S(j). S KILL -
rank fusion:                                                         G REP returns the top-k ranked skill cards, includ-
                     X         1                                     ing their identifiers, descriptions, matched capa-
          srrf (j) =                   ,       (19)                  bility signals, available sections, and score break-
                        60 + rankℓ (j)
                        ℓ∈L                                          downs. The full content associated with a retrieved
where L contains all available retrieval rankings.                   skill is incorporated in the subsequent skill-use
   The highest-ranked skills under srrf form an ini-                 stage.
tial candidate pool. In addition, skills that explicitly                The tool abstains when no valid skill can satisfy
overlap with requested capabilities or specified in-                 an explicit hard requirement. In particular, absten-
put/output types are added to the pool. This design                  tion is triggered when the repository is empty, when
prevents structured requirements from being dis-                     all skills violate required input or interaction con-
carded solely because they are not highly ranked                     straints, when all returned candidates miss required
by the general retrieval signals.                                    capabilities, or when no candidate remains above
                                                                     the score threshold. This mechanism allows S KILL -
A.5 Compatibility-Aware Scoring                                      B ROWSER to avoid injecting a retrieved skill when
For each recalled candidate, S KILL G REP computes                   the repository does not contain a suitable capability.
a final ranking score that combines retrieval rele-
vance with compatibility penalties:
                                                                     B     Evaluation Benchmarks
 S(j) = αlex s̄lex (j) + αsp ssp (j) + αde sde (j)
        + αrrf s̄rrf (j) + αcap scap (j) + αuse suse (j)             We evaluate on six subsets of SRA-Bench (Su
                                                         (20)
        + αin sin (j) + αout sout (j)                                et al., 2026): T HEOREM QA, L OGIC B ENCH,
        − αpen (pcontra (j) + pneg (j) + phard (j)) .                CHAMP, M ED C ALC B ENCH, B IG C ODE B ENCH,
                                                                     and T OOL QA.
Here, s̄lex and s̄rrf are normalized lexical and fu-
sion scores; scap and suse capture explicit overlaps                    SRA-Bench formulates each evaluation instance
with capability annotations and usage information;                   as a user query paired with one or more annotated
and sin and sout capture input/output type overlap.                  gold skills. Each skill is a reusable capability arti-
   The three penalty terms have distinct roles.                      fact, including task-solving instructions, mathemat-
The contraindication penalty pcontra is triggered                    ical procedures, logical inference patterns, clinical
when the query matches conditions under which                        calculation rules, or software-library usage guid-
a skill should not be used. The negative-signal                      ance. Importantly, agents do not retrieve from a
penalty pneg is triggered when a skill matches ex-                   small task-specific library: the benchmark mixes
clusions expressed in the retrieval intent. The hard-                gold skills with web-collected distractor skills,
mismatch penalty phard accounts for explicit con-                    yielding a shared retrieval corpus of 26,262 candi-
flicts, including missing required capabilities, in-                 date skills. This setting evaluates whether an agent
compatible input types, and violated readability or                  can identify the capability needed for solving a task
execution constraints.                                               under a realistically noisy skill library.
   Under the default configuration in our implemen-                     Table 5 summarizes the five original benchmark
tation, the final score uses                                         subsets, which contain 3,970 source instances and
                                                                     622 source gold Skills. These source counts are not
   αlex = 0.2,       αsp = 0.1, αde = 10.0,                          the valid-prediction denominators for every model
                                                       (21)
   αrrf = 0.2, αpen = 1.0,                                           or paired comparison. The additional ToolQA eval-
                                                                     uation contains 100 valid trajectories per backbone
while the direct additive weights for capability, us-                (500 model–instance trajectories across five back-
age, and type overlaps are set to zero:                              bones); we do not add these repeated evaluations
          αcap = αuse = αin = αout = 0.                (22)          to the source-instance total. The selected subsets
                                                                     cover both knowledge-oriented skills, such as the-
These structured signals are nevertheless used for                   orem application, logical inference, mathematical
candidate inclusion, compatibility diagnosis, and                    procedures, and medical calculators, and action-
hard-mismatch detection.                                             oriented skills, represented by software-library us-

                                                                13
age in B IG C ODE B ENCH.                                      clearance for a 68-year-old female patient using the
                                                               Cockcroft–Gault equation. The benchmark is es-
B.1   TheoremQA                                                pecially relevant for skill retrieval because correct
T HEOREM QA evaluates the retrieval and applica-               task execution depends on identifying the appro-
tion of reusable mathematical and scientific princi-           priate calculator, grounding its required variables,
ples. Its questions span domains such as combina-              and applying the formula consistently. We use this
torics, calculus, linear algebra, physics, probability,        benchmark only as a procedural calculation task
economics, and graph theory. Each instance is                  and do not interpret model outputs as medical ad-
paired with a single gold skill describing the the-            vice.
orem, formula, or canonical procedure needed to
solve the question. For example, an instance asking            B.5   BigCodeBench
for the number of ways to divide a set of eight ele-           B IG C ODE B ENCH evaluates retrieval of software-
ments into five non-empty ordered subsets is paired            library usage skills. Unlike the other selected sub-
with the skill Lah Numbers. This subset therefore              sets, its evaluation is execution-based: a generated
measures whether the agent can retrieve an appro-              solution is checked by running the associated tests
priate abstract principle rather than relying only on          rather than by comparing a normalized textual an-
surface-level lexical overlap.                                 swer. SRA-Bench models this subset as multi-skill
                                                               retrieval, reflecting the fact that a programming task
B.2   LogicBench                                               may require combining several API or library ca-
L OGIC B ENCH evaluates retrieval for deductive rea-           pabilities. This benchmark therefore tests whether
soning tasks. Each instance contains a collection              retrieved skills can support executable task com-
of premises and several candidate conclusions, and             pletion, complementing the rule-based reasoning
the model must identify which conclusion logically             benchmarks above.
follows from the premises. The associated skills
                                                               B.6   ToolQA
represent reusable logical reasoning patterns rather
than domain-specific facts. Since the benchmark                ToolQA adds multi-step tool interaction to the eval-
uses single-skill annotations and rule-based answer            uation. A capability-oriented query can identify an
checking, it provides a controlled setting for testing         intermediate tool protocol not well represented by
whether retrieved reasoning procedures can support             the initial user request. We evaluate 100 valid tra-
symbolic inference.                                            jectories per model and report accuracy, gold-Skill
                                                               recall, search frequency, LLM calls, and resource
B.3   CHAMP                                                    use in Appendices E and F.
CHAMP contains mathematical problem-solving
                                                               B.7   Example Instances
instances that require applying one or more math-
ematical concepts or procedures. Compared with                 Table 6 presents representative instances from
T HEOREM QA, which is annotated with a single                  the five SRA-Bench subsets used in our evalu-
theorem-oriented skill, CHAMP is configured as a               ation. The examples illustrate the diversity of
multi-skill benchmark in SRA-Bench. Its problems               capabilities covered by the benchmark: mathe-
include combinatorial counting and other struc-                matical theorem application, logical reasoning,
tured mathematical reasoning tasks. Consequently,              combinatorial problem solving, clinical calcula-
this subset evaluates whether a retrieval method               tion, and software-library usage. While T HEO -
can recover multiple complementary skills when                 REM QA, L OGIC B ENCH , and M ED C ALC B ENCH
solving a single query requires composing several              associate each query with a single target skill, B IG -
procedures.                                                    C ODE B ENCH may require multiple complemen-
                                                               tary skills, as illustrated by its example involving
B.4   MedCalcBench                                             both random and itertools.
M ED C ALC B ENCH evaluates retrieval of clinical
calculation procedures. Each query describes pa-
tient attributes such as age, sex, laboratory measure-
ments, or body weight, and asks for the result of a
named or implied medical calculator. For example,
a released instance requests estimated creatinine

                                                          14
                Benchmark        Capability Type              # Inst.   # Skills   Evaluation
                TheoremQA        Theorem application             747        320    Single, rule-based
                LogicBench       Logical reasoning patterns      760         19    Single, rule-based
                CHAMP            Mathematical concepts           223         89    Multi, rule-based
                MedCalcBench     Medical calculators           1,100         55    Single, rule-based
                BigCodeBench     Software libraries            1,140        139    Multi, execution-based
                Subtotal         –                             3,970        622    –

Table 5: Source statistics for the five original SRA-Bench subsets; ToolQA evaluation counts are reported separately.
The complete retrieval corpus additionally contains web-collected distractor skills, resulting in 26,262 candidate
skills in total.




                                                         15
Benchmark      Query Example                                                                          Gold Skill Name
TheoremQA      How many ways are there to divide a set of 8 elements into 5 non-empty ordered         Lah Numbers
               subsets?
LogicBench     If an individual decides to take a temporary break from their professional responsi-   Bidirectional Dilemma
               bilities, it can contribute to their overall sense of rejuvenation. however, if they
               choose to burden themselves with additional tasks, they may find themselves
               feeling overwhelmed. in this scenario, we are aware that at least one of the fol-
               lowing statements holds true: (1) mike takes a break from work, or (2) he do not
               experience overwhelming feelings. it is important to note that we lack knowledge
               regarding which one, or both, of these statements are accurate.
               In light of the context provided, what conclusion can be considered the most ap-
               propriate? choice_1: Luke takes a break from work and feels refreshed. choice_2:
               Mike takes on more tasks and feels overwhelmed. choice_3: Mike takes a break
               from work and feels overwhelmed. choice_4: he will feel refreshed or he doesn’t
               take on more tasks
CHAMP          Let a string consist of digit 1, 2, 3. How many such strings of length 6 have          Rule of Sum (Addition
               adjacent digit differing by less than or equal to 1?                                   Principle)
BigCodeBench   Calculates the average of the sums of absolute differences between each pair of        random – Core API
               consecutive numbers for all permutations of a given list. Each permutation is          and Common Patterns;
               shuffled before calculating the differences. Args: – numbers (list): A list of         itertools – Iterator
               numbers. Default is numbers from 1 to 10.                                              Building Blocks
               The function should output with:
                 float: The average of the sums of absolute differences for each shuffled
               permutation of the list.
               You should write self-contained code starting with:
               import itertools
               from random import shuffle
               def task_func(numbers=list(range(1, 3))):
                                                                                              Continued on the next page.




                                                           16
  Table 6 continued from the previous page.
Benchmark         Query Example                                                                            Gold Skill Name

MedCalcBench      Patient Note: An 87-year-old man was admitted to our hospital for anorexia for sev-      Creatinine Clearance
                  eral days, high-grade fever from the previous day, and liver dysfunction. Of note,       (Cockcroft–Gault
                  he had a history of hypertension, diabetes mellitus (DM), and angina. Physical           Equation)
                  examination findings included: clear consciousness; height, 163 cm; weight, 48 kg;
                  blood pressure, 66/40 mmHg; heart rate, 75/min; respiratory rate, 22/min; oxygen
                  saturation of peripheral artery, 96%; and body temperature, 38.1 °C. He had no
                  surface lymphadenopathy. Laboratory findings included: white blood cell (WBC)
                  count, 4.2 × 109/L; hemoglobin, 9.6 g/dL; platelet count, 106 × 109/L; lactate
                  dehydrogenase (LDH), 1662 IU/L; aspartate aminotransferase (AST), 6562 IU/L;
                  alanine aminotransferase (ALT), 1407 IU/L; alkaline phosphatase (ALP), 509
                  IU/L; γ-glutamyl transpeptidase (γ-GTP), 130 IU/L; total bilirubin, 2.7 mg/dL;
                  prothrombin time (PT), 20.3 s; international normalized ratio (INR), 1.73; blood
                  urea nitrogen (BUN), 34.4 mg/dL; and creatinine, 1.4 mg/dL. Serologic tests
                  were all negative for hepatitis A, B, C, and E. Computed tomography (CT) per-
                  formed at admission revealed no distinct nodules or masses in the liver, but mild
                  splenomegaly, multiple hypodense splenic lesions, and para-aortic lymph node
                  swelling (Fig. a–c). Antibiotics were administered intravenously for suspected
                  acute cholangitis and sepsis, but the fever persisted. Abdominal ultrasonography
                  (US) and magnetic resonance imaging (MRI) performed 2 days later newly de-
                  picted gallbladder wall thickening and ascites (Figs. , ). On the same night, the
                  patient presented with grade II hepatic encephalopathy, with blood tests showing
                  a decrease in platelet count and worsening liver function suggestive of “acute
                  type” ALF with hepatic coma and disseminated intravascular coagulation (DIC).
                  While consideration was being given to treating acute liver failure, the patient sud-
                  denly developed ventricular fibrillation and died despite immediate resuscitation
                  measures on day 3 of hospitalization. Given the rapid clinical course, an autopsy
                  was performed in this patient with suspected ALF likely due to drug-induced
                  liver injury, autoimmune hepatitis, hepatitis of indeterminate etiology, circulatory
                  disturbance, metabolic disease, or malignant cells including malignant lymphoma.
                  This led to the patient being diagnosed with malignant, diffuse large B-cell lym-
                  phoma, characterized by multiple lymph-node, as well as multi-organ (i.e., spleen,
                  liver, lung, and prostate) involvement: (1) general swelling of lymph nodes in
                  the para-abdominal aorta (Fig. a), peripancreatic, peribronchial, pulmonary hilar,
                  subclavicular regions, as well as in the pelvis, especially around the iliac arteries,
                  measuring up to 60 mm in diameter; (2) presence of multiple whitish splenic
                  nodules (Fig. b) with the entire spleen shown to be microscopically infiltrated by
                  tumor cells (Fig. a); (3) irregular geographical morphology of the liver (Fig. c)
                  with the lymphoma cells mainly infiltrating the portal areas (Fig. b); (4) involve-
                  ment of the right lobe of the lung; (5) involvement of both lobes of the prostate
                  consequent to outer connective tissue involvement (Fig. c). Microscopically, the
                  tumor cells in the lymph nodes were shown to have medium-sized irregular nuclei
                  and small nucleoli with a high nuclear cytoplasmic ratio, thus showing diffuse
                  proliferation characterized by the presence of large numbers of small T-cells (Fig.
                  ). Immunohistochemistry revealed the tumor cells to be positive for CD20 (Fig. a),
                  CD79a (Fig. b), bcl-2 (Fig. c), and MUM1 (Fig. d), but negative for CD3 (Fig. e),
                  CD10, bcl-6, and cyclin D1, with a Ki-67 labeling index (Ki-67 LI) of 16% (Fig.
                  f). The causes of death were thus determined as (1) DIC and (2) ALF associated
                  with diffuse large B-cell lymphoma.
                  Task: What is the patient’s Creatinine Clearance using the Cockroft-Gault Equation
                  in terms of mL/min? You should use the patient’s adjusted body weight in kg
                  instead of the patient’s actual body weight if the patient is overweight or obese
                  based on their BMI. If the patient’s BMI’s normal, set their adjusted body weight
                  to the minimum of the ideal body and actual weight. If the patient is underweight,
                  please set their adjusted body weight to their actual body weight. You should use
                  the patient’s medical values and health status when they were first admitted to the
                  hospital prior to any treatment.

Table 6: Representative instances and their annotated gold skills from the five SRA-Bench subsets used in our
evaluation. Complete queries are retained without truncation.




                                                               17
C    Full Results of Selective Skill Exposure                 for L OGIC B ENCH and CHAMP show that some
     Analysis                                                 agents do not reliably invoke Skill access when
                                                              external support would be beneficial. Overall,
We provide the complete model–benchmark level
                                                              Meta-Skill management provides a robust mech-
results for the Selective Skill Exposure analysis.
                                                              anism for avoiding unnecessary Skill exposure,
For each model–benchmark pair, we construct two
                                                              while improving the recognition of beneficial Skill
subsets according to the outcomes under the no-
                                                              use remains an important direction for future work.
Skill and gold-Skill reference conditions. An in-
stance is skill-beneficial if the model answers incor-
rectly without external Skills but correctly when
provided with the annotated gold Skill. An instance
is skill-unnecessary if the model answers correctly
under both conditions. This partition is constructed
separately for each model–benchmark pair because
the utility of external procedural support depends
on the backbone model’s native capability.
   We compare Meta-Skill, which denotes Meta-
Skill-managed Skill access, with SkillGrep, which
statically retrieves Skills through the same hybrid
retrieval backend. On skill-beneficial instances, we
report Beneficial Exposure Rate (BER), i.e., the
percentage of instances on which retrieved Skill
contents are exposed, together with downstream ac-
curacy. On skill-unnecessary instances, we report
Unnecessary Exposure Rate (UER), where lower
values indicate less unnecessary procedural expo-
sure.
Analysis. Tables 7 and 8 provide a fine-grained
view of how Meta-Skill-managed access affects
Skill exposure. On skill-unnecessary instances,
the advantage is highly consistent: Meta-Skill-
managed access lowers unnecessary exposure rela-
tive to static SkillGrep retrieval in 19 of 20 model–
benchmark pairs (with one tie), and improves down-
stream accuracy in 18 out of 20 pairs. Micro-
aggregated across all settings, it reduces UER from
100.0% to 70.9% while improving accuracy from
93.2% to 97.9%. These results support the central
motivation of Selective Skill Exposure: blindly in-
jecting retrieved procedural contents can disrupt
tasks already solvable without external assistance.
   On skill-beneficial instances, Meta-Skill-
managed access exhibits a more task- and
model-dependent pattern. It achieves strong gains
on several M ED C ALC B ENCH and T HEOREM QA
settings, including improvements of 15.2 points on
GLM-5.1/M ED C ALC B ENCH and 11.9 points on
GLM-5.1/T HEOREM QA. These results indicate
that capability-oriented access can improve the
utility of exposed Skills when the agent success-
fully articulates its need. However, substantial
drops on GPT-5.4-mini and Gemini-3.1-Flash-Lite

                                                         18
            Model           Benchmark           #Ben.           BER ↑                 Accuracy ↑
                                                        Meta-Skill    SkillGrep   Meta-Skill   SkillGrep
                            CHAMP                  59          59.3       100.0         67.8        78.0
                            L OGIC B ENCH         144          77.8       100.0         53.5        50.0
            Qwen3-8B
                            M ED C ALC B ENCH     444          64.0       100.0         60.4        64.2
                            T HEOREM QA           212         100.0       100.0         90.1        81.6
                            CHAMP                  15          26.7       100.0         33.3        53.3
                            L OGIC B ENCH         123          59.3       100.0         52.8        64.2
            Qwen3.6-Plus
                            M ED C ALC B ENCH     150          97.3       100.0         94.7        88.7
                            T HEOREM QA            48          97.9       100.0         91.7        83.3
                            CHAMP                  32          43.8       100.0         65.6        78.1
                            L OGIC B ENCH         195          63.6       100.0         70.8        69.7
            GLM-5.1
                            M ED C ALC B ENCH     245         100.0       100.0         97.6        82.4
                            T HEOREM QA            84         100.0       100.0         90.5        78.6
                            CHAMP                  24           8.3       100.0         62.5        70.8
            GPT-5.4-        L OGIC B ENCH          70           4.3       100.0         11.4        64.3
            mini            M ED C ALC B ENCH      22          54.5       100.0         81.8        77.3
                            T HEOREM QA            29          93.1       100.0         89.7        89.7
                            CHAMP                  12           0.0       100.0          0.0        83.3
            Gemini-3.1-     L OGIC B ENCH          71           4.2       100.0          2.8        66.2
            Flash-Lite      M ED C ALC B ENCH      37         100.0       100.0         81.1        81.1
                            T HEOREM QA            21          38.1       100.0         23.8        85.7

Table 7: Full results on skill-beneficial instances. These instances are answered incorrectly without external Skills
but correctly when the annotated gold Skill is provided. BER denotes Beneficial Exposure Rate, i.e., the percentage
of instances on which retrieved Skill contents are exposed.



            Model           Benchmark           #Unn.           UER ↓                  Accuracy ↑
                                                        Meta-Skill    SkillGrep   Meta-Skill   SkillGrep
                            CHAMP                  90          36.7       100.0         94.4        91.1
                            L OGIC B ENCH         517          72.9       100.0         92.8        83.0
            Qwen3-8B
                            M ED C ALC B ENCH     381          45.4       100.0         97.6        86.9
                            T HEOREM QA           228          99.1       100.0         96.9        86.0
                            CHAMP                 173          31.2       100.0         98.8        97.7
                            L OGIC B ENCH         565          52.0       100.0         98.6        89.4
            Qwen3.6-Plus
                            M ED C ALC B ENCH     859          90.6       100.0         99.3        97.8
                            T HEOREM QA           576          96.5       100.0         99.3        98.6
                            CHAMP                 147          61.2       100.0         91.2        94.6
                            L OGIC B ENCH         487          68.4       100.0         97.5        91.2
            GLM-5.1
                            M ED C ALC B ENCH     714          99.4       100.0         98.9        95.8
                            T HEOREM QA           504          99.4       100.0        100.0        98.0
                            CHAMP                 146          13.7       100.0         99.3        95.9
            GPT-5.4-        L OGIC B ENCH         186           5.9       100.0         97.8        88.7
            mini            M ED C ALC B ENCH     226          56.6       100.0         99.1        94.2
                            T HEOREM QA           205          90.2       100.0         99.0        95.6
                            CHAMP                 147          10.2       100.0         97.3        91.8
            Gemini-3.1-     L OGIC B ENCH         192           7.3       100.0         97.9        89.6
            Flash-Lite      M ED C ALC B ENCH     205         100.0       100.0         94.1        96.1
                            T HEOREM QA           228          44.3       100.0        100.0        96.1

Table 8: Full results on skill-unnecessary instances. These instances are answered correctly both without external
Skills and with the annotated gold Skill. UER denotes Unnecessary Exposure Rate, i.e., the percentage of instances
on which retrieved Skill contents are exposed although they are not necessary for correctness under the evaluated
model.



                                                         19
D   Static Retrieval and Retriever                          ablation is not equivalent to setting those already-
    Ablations                                               zero coefficients to zero. The “No RRF Score”
                                                            variant is reported separately from the broader use
                                                            of rankings for candidate recall.

                                                            E   ToolQA Retrieval and Interaction
                                                            Table 11 reports ToolQA retrieval behavior. Search
                                                            is the fraction of trajectories invoking retrieval;
                                                            Recall@5 is evaluated across all trajectories, and
                                                            R@5/Search is the conditional rate among search-
                                                            ing trajectories. Static methods always retrieve
                                                            but obtain zero gold-Skill recall. SkillBrowser’s
Full-corpus static comparison. Table 9 com-
                                                            capability-oriented query yields conditional recall
pares retrieval from the dataset task description
                                                            between 0.54 and 1.00 in the reported runs, with
over the same 26,262-Skill repository. We re-
                                                            one retrieval call per searching trajectory. This sup-
port GoldHit@5, GoldMRR@5, Recall@1/5, and
                                                            ports alignment with intermediate tool-use needs
nDCG@1/5 using the benchmark evaluation. Skill-
                                                            without demonstrating iterative retrieval refine-
Grep leads all reported metrics, supporting its use
                                                            ment.
as a strong static baseline for the exposure compar-
                                                               For GLM-5.1, conditional recall is 1.00, but only
ison.
                                                            34% of trajectories search; high retrieval quality
                                                            when invoked therefore coexists with missed ac-
                                                            cess opportunities. All models remain below Gold
                                                            Exposure in ToolQA accuracy. That gap is con-
                                                            sistent with under-invocation, retrieval misses, and
                                                            downstream execution failures, but these aggregate
                                                            metrics do not identify a causal breakdown of the
                                                            errors.

                                                            F   Resource Use and Latency
                                                            Retrieval calls. The five ToolQA runs contain
                                                            500 valid model–instance trajectories in total. They
                                                            contain 383 SkillGrep calls (76.6% search rate,
                                                            0.766 calls per trajectory). Each searching tra-
Leave-one-component-out ablation. Table 10
                                                            jectory makes one call and loads five candidate
removes individual SkillGrep components for of-
                                                            Skills, averaging 3.83 loaded Skills per trajectory.
fline gold-Skill retrieval at the same k = 5. Keep-
                                                            Of these calls, 278 retrieve a gold Skill (72.6%).
ing the ranking cutoff fixed avoids comparing
                                                            The conditional aggregate is computed from counts,
thresholded single-channel scores that require sep-
                                                            rather than averaging the five model-specific condi-
arate calibration. Removing dense retrieval or ca-
                                                            tional rates.
pability/type signals causes the largest GoldHit@5
drops; removing sparse views and the RRF score              LLM calls. Table 12 counts all LLM calls along
also reduces retrieval quality. The penalty has lit-        the tool-interaction trajectory. SkillBrowser re-
tle measurable effect. This experiment evaluates            quires more calls than LLM Selection for four
retrieval, not downstream end-task accuracy.                backbones and fewer for GLM-5.1. Its cost de-
                                                            pends on both retrieval invocation and subsequent
                                                            tool use; one SkillGrep call does not imply only
                                                            one additional LLM call.
  Capability/type signals participate in candidate          Tokens and latency. Tables 13 and 14 report
inclusion and compatibility checks even though              average complete-trajectory input/output token
their direct additive score weights are zero in the         counts and latency for GLM-5.1. Token counts
default configuration (Appendix A). Thus, their             include the trajectory’s repeated model interactions

                                                       20
          Retriever                   GoldHit@5 GoldMRR@5 Recall@1 Recall@5 nDCG@1 nDCG@5
          SKILLGREP                        0.62            0.50        0.40       0.59        0.43        0.51
          SR-Agent BGE Retriever           0.47            0.37        0.31       0.45        0.31        0.39
          SR-Agent TF-IDF                  0.39            0.29        0.22       0.37        0.23        0.30
          SR-Agent BM25                    0.49            0.36        0.28       0.46        0.30        0.38
          SR-Agent Contriever              0.41            0.31        0.24       0.39        0.24        0.32

Table 9: Static retrieval over the full Skill corpus using original task descriptions as queries. Values are proportions,
reported at the reported precision; bold marks the best result.

         Variant                      GoldHit@5 GoldMRR@5 Recall@1 Recall@5 nDCG@1 nDCG@5
         Full SKILLGREP                    0.623           0.500      0.402       0.590       0.429       0.511
         No Penalty                        0.623           0.500      0.401       0.590       0.429       0.511
         No RRF Score                      0.578           0.471      0.381       0.544       0.408       0.477
         No Sparse View                    0.548           0.446      0.359       0.514       0.383       0.452
         No Dense                          0.463           0.422      0.364       0.436       0.392       0.413
         No Capability/Type Signals        0.462           0.431      0.379       0.436       0.407       0.420

Table 10: Leave-one-component-out SkillGrep ablation. All values are proportions; bold marks the best results,
including ties at the reported precision.


rather than only the final answer. Combined token              provements therefore often involve retrieval, rather
use is lower than LLM Selection on TheoremQA,                  than simply avoiding Skills, while losses more of-
MedCalcBench, and BigCodeBench, and higher                     ten co-occur with failure to search or expose a
on LogicBench, CHAMP, and ToolQA. Latency                      gold Skill. These are descriptive associations: they
is higher on all six benchmarks. SkillBrowser’s                do not establish whether any particular search, re-
online path includes query generation, retrieval,              trieved Skill, or skipped exposure caused the cor-
and Skill loading; Gold Exposure directly loads                rectness transition.
the annotated Skill, whereas LLM Selection starts
from a precomputed BM25 top-50 set and excludes                H    Paired Statistical Comparisons
BM25 retrieval from its reported latency. These                For each comparator, paired analysis retains the
measurements characterize the evaluated configu-               intersection of valid predictions. Let b count in-
rations rather than equal-stage online latency. In-            stances correct only for SkillBrowser and c count
put/output tokens provide a pricing-independent                instances correct only for the comparator. A two-
resource proxy, but not a universal monetary-cost              sided exact McNemar test uses the binomial null
estimate.                                                      b | (b + c) ∼ Binomial(b + c, 1/2). The discor-
                                                               dant counts yield the p-values in Table 16. Aggre-
G    Correctness Transitions Relative to                       gate results favor SkillBrowser over both deploy-
     Gold Exposure                                             able baselines but favor Gold Exposure over Skill-
                                                               Browser. Different valid intersections explain why
To examine why SkillBrowser can exceed Gold Ex-                SkillBrowser’s pooled accuracy differs between
posure in some settings, we compare per-instance               comparator rows.
correctness across six datasets and five models. Ta-              The pooled analysis treats model–instance pairs
ble 15 reports macro-averages across the 30 set-               as observations. Repeated tasks across backbones
tings. The four transition proportions sum to 99.9%            may violate independence, so the nominal pooled
because of rounding. These equal-setting macro-                p-values should not be interpreted as a hierarchical
averages differ from the valid-pair pooled statistics          or cluster-adjusted analysis. Nor do they establish
in Appendix H; in particular, 5.0% − 9.9% is not               significance for every model–dataset setting. Per-
the pooled accuracy difference.                                setting sample counts and correctness outcomes are
   Among Gold-incorrect/SkillBrowser-correct in-               needed for 95% Wilson accuracy intervals and strat-
stances, the reported search and gold-exposure                 ified tests; the reported rounded accuracies alone
rates are 60.1% and 51.6%, respectively. For the               do not determine those intervals.
reverse transition they are 22.9% and 14.8%. Im-

                                                          21
              Model                  Method                Accuracy Recall@5 Search R@5/Search
              Qwen3-8B              Static BM25                   0.17         0.00    1.00          0.00
                                    Static SKILLGREP              0.17         0.00    1.00          0.00
                                    SKILLBROWSER                  0.44         0.50    0.93          0.54
                                    Gold Exposure                 0.51            -       -             -
              Qwen3.6-Plus          Static BM25                   0.32         0.00    1.00          0.00
                                    Static SKILLGREP              0.27         0.00    1.00          0.00
                                    SKILLBROWSER                  0.57         0.66    0.90          0.73
                                    Gold Exposure                 0.76            -       -             -
              GLM-5.1               Static BM25                   0.37         0.00    1.00          0.00
                                    Static SKILLGREP              0.39         0.00    1.00          0.00
                                    SKILLBROWSER                  0.51         0.34    0.34          1.00
                                    Gold Exposure                 0.73            -       -             -
              GPT-5.4-mini          Static BM25                   0.33         0.00    1.00          0.00
                                    Static SKILLGREP              0.32         0.00    1.00          0.00
                                    SKILLBROWSER                  0.43         0.40    0.66          0.61
                                    Gold Exposure                 0.71            -       -             -
              Gemini-3.1-Flash-Lite Static BM25                   0.17         0.00    1.00          0.00
                                    Static SKILLGREP              0.18         0.00    1.00          0.00
                                    SKILLBROWSER                  0.61         0.88    1.00          0.88
                                    Gold Exposure                 0.70            -       -             -

Table 11: ToolQA accuracy and retrieval behavior (proportions), with 100 valid trajectories per model. Dashes
indicate that search metrics do not apply to direct gold exposure.


                       Model                   SkillBrowser Gold Exposure LLM Selection
                       Qwen3-8B                       8.66                4.30                5.30
                       Qwen3.6-Plus                   8.60                6.80                6.90
                       GLM-5.1                        5.35                3.30                6.70
                       GPT-5.4-mini                   5.96                3.30                5.50
                       Gemini-3.1-Flash-Lite          5.40                2.20                4.80

                           Table 12: Average total LLM calls per ToolQA instance.


                         Benchmark         SkillBrowser        Gold Exposure     LLM Selection
                         TheoremQA     3014.1 / 947.7 1095.6 / 419.4 4035.1 / 411.9
                         LogicBench   6014.4 / 1714.3 1392.1 / 527.3 4661.2 / 563.5
                         CHAMP        3372.4 / 3850.1 1857.9 / 693.7 6319.6 / 879.3
                         MedCalcBench 3395.4 / 797.6 1489.8 / 278.6 6120.9 / 293.6
                         ToolQA       44569.1 / 798.5 16279.7 / 214.1 40386.3 / 982.5
                         BigCodeBench 1627.2 / 627.7 4827.5 / 272.4 4492.0 / 301.9

          Table 13: Average GLM-5.1 input / output tokens per instance over the complete trajectory.


                          Benchmark       SkillBrowser Gold Exposure LLM Selection
                          TheoremQA              23.384              8.601            10.055
                          LogicBench             42.356             14.203            14.582
                          CHAMP                  63.435             10.357            16.785
                          MedCalcBench           31.063              9.881            11.148
                          ToolQA                 36.937             18.500            33.139
                          BigCodeBench           19.050              5.649             7.427

Table 14: Average GLM-5.1 latency in seconds per instance. LLM Selection excludes precomputed BM25 retrieval;
SkillBrowser includes online retrieval and Skill loading.



                                                          22
                                       Gold Exposure SkillBrowser Share (%)
                                       Incorrect        Correct          5.0
                                       Correct          Correct         72.1
                                       Correct          Incorrect        9.9
                                       Incorrect        Incorrect       12.9

              Table 15: Correctness transitions, macro-averaged across 30 model–dataset settings.




                     Comparator            SB acc. Ref. acc.        N   b      c          p
                                                                                        −28
                     Static S KILL G REP    78.59     74.64 11,736 1,110 647 1.46 × 10
                     LLM Selection          75.93     72.82      –   646 440 4.41 × 10−10
                     Gold Exposure          78.59     80.52      –   692 920 1.49 × 10−8

Table 16: Pooled valid-pair accuracy (%) and two-sided exact McNemar tests. b/c count exclusive Skill-
Browser/comparator wins. Dashes denote paired sample sizes unavailable in the aggregate statistics; they must not
be assumed equal across comparators.




                                                          23

