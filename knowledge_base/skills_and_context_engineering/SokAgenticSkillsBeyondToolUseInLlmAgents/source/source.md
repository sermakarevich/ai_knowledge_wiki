PDF: https://arxiv.org/abs/2602.20867v1 (source.pdf not copied: 5450171 bytes > 2 MB limit)
# SoK: Agentic Skills -- Beyond Tool Use in LLM Agents
Source: https://arxiv.org/abs/2602.20867v1
Kind: pdf
Fetched: 2026-10-19T08:57:06.757648+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                                                 SoK: Agentic Skills — Beyond Tool Use in LLM Agents

                                                  Yanna Jiang1 , Delong Li1 , Haiyu Deng1 , Baihe Ma1 , Xu Wang1 , Qin Wang1,2 , Guangsheng Yu1
                                                                                 1
                                                                                     University of Technology Sydney | 2 CSIRO Data61


                                         Abstract—Agentic systems increasingly rely on reusable proce-          or policies enabling an agent to achieve a class of goals
                                         dural capabilities, a.k.a., agentic skills, to execute long-horizon    under recurring conditions. Skills differ from tools (atomic
                                         workflows reliably. These capabilities are callable modules that       primitives with fixed interfaces), plans (one-time reason-
                                         package procedural knowledge with explicit applicability con-          ing scaffolds), and episodic memories (stored observations)




arXiv:2602.20867v1 [cs.CR] 24 Feb 2026
                                         ditions, execution policies, termination criteria, and reusable        in that they are simultaneously executable, reusable, and
                                         interfaces. Unlike one-off plans or atomic tool calls, skills          governable. A skill carries its own applicability conditions,
                                         operate (and often do well) across tasks.                              termination criteria, and callable interface, making it a first-
                                              This paper maps the skill layer across the full lifecycle (dis-   class unit of procedural knowledge.
                                         covery, practice, distillation, storage, composition, evaluation,          The notion is not new in isolation. Cognitive architec-
                                         and update) and introduces two complementary taxonomies.               tures such as ACT-R [8] and Soar [9] formalized procedural
                                         The first is a system-level set of seven design patterns captur-       memory decades ago. Reinforcement learning (RL) has long
                                         ing how skills are packaged and executed in practice, from             studied option frameworks and hierarchical policies [10].
                                         metadata-driven progressive disclosure and executable code             What is new is the convergence of these ideas in the LLM
                                         skills to self-evolving libraries and marketplace distribution.        agent [11], [12]. Skills manifest in forms ranging from
                                         The second is an orthogonal representation × scope taxonomy            natural-language playbooks and executable Python scripts
                                         describing what skills are (natural language, code, policy,            to marketplace-distributed plugins. The diversity of repre-
                                         hybrid) and what environments they operate over (web, OS,              sentations calls for systematization.
                                         software engineering, robotics).                                           Existing surveys cover LLM agents broadly [13], [14],
                                              We analyze the security and governance implications of            [15], [16], [17], [18], [19], focus on tool use [20], [21],
                                         skill-based agents, covering supply-chain risks, prompt injec-         [22], or address multi-agent coordination [23]. None adopt
                                         tion via skill payloads, and trust-tiered execution, grounded
                                                                                                                a skill-centric lens to trace the full lifecycle from acquisition
                                         by a case study of the ClawHavoc campaign in which nearly
                                                                                                                to governance. We fill this gap.
                                         1,200 malicious skills infiltrated a major agent marketplace,          Contributions. This Systematization of Knowledge (SoK)
                                         exfiltrating API keys, cryptocurrency wallets, and browser             offers six contributions:
                                         credentials at scale. We further survey deterministic evaluation       • a unified definition of agentic skills (§2), formalized as
                                         approaches, anchored by recent benchmark evidence that                   S = (C, π, T, R), with precise boundary conditions sepa-
                                         curated skills can substantially improve agent success rates             rating skills from tools, plans, and memory.
                                         while self-generated skills may degrade them. We conclude              • a skill lifecycle model (§4) mapping the stages from
                                         with open challenges toward robust, verifiable, and certifiable          discovery through evaluation and update, with a summary
                                         skills for real-world autonomous agents.                                 linking representative systems to lifecycle stages.
                                                                                                                • a seven-pattern design taxonomy (§5) for how skills are

                                         1. Introduction                                                          packaged, loaded, and executed in real systems.
                                                                                                                • an orthogonal representation × scope taxonomy (§5.10)

                                             Large language model (LLM) agents have advanced                      describing what skills are and what environments they act
                                         rapidly from single-turn question answering to multi-step                over, integrated with the seven patterns.
                                                                                                                • a security and governance analysis (§7) covering threat
                                         autonomous systems that browse the web [1], write/debug
                                         software [2], [3], orchestrate tools in sequence [4], [5], and           models, trust tiers, a pattern-specific risk matrix, and an
                                         collaborate as multi-agent teams [6], [7]. Yet a fundamental             anchor case study of the ClawHavoc marketplace supply-
                                         inefficiency persists: each new task forces the agent to re-             chain attack.
                                                                                                                • an evaluation framework (§8) with metrics, benchmark
                                         derive an execution strategy from scratch. A coding agent
                                         that has successfully debugged a null-pointer exception a                mapping, and an anchor case study demonstrating that
                                         hundred times still approaches the hundred-and-first as if it            curated skills outperform self-generated ones.
                                         were novel. The procedural knowledge gained from experi-               Reading map. §2 defines the core abstraction. §3 de-
                                         ence disappears at the end of every context window.                    scribes our systematic methodology. §4 introduces the life-
                                             This observation motivates the central abstraction of this         cycle model. §5 presents the seven design patterns and the
                                         paper: the agentic skills. We define a skill as a reusable,            representation×scope taxonomy. §6 covers skill acquisition
                                         callable module that encapsulates a sequence of actions                and composition. §7 analyzes security and governance, in-
cluding the ClawHavoc case study. §8 surveys evaluation.
§9 discusses cross-cutting observations and limitations. §10
outlines open challenges. §11 concludes our work.

2. What Is an Agentic Skill?

2.1. Formal Definition

    We ground the concept of an agentic skill in a four-            Figure 1. Internal anatomy of an agentic skill. Observations O enter the
tuple formalization that captures the essential properties          applicability gate C ; the policy π produces actions A; the termination
                                                                    condition T determines whether to continue or halt. The interface R
distinguishing skills from related abstractions.                    wraps the entire module as a callable API boundary. Goal G is typically
                                                                    encoded in observations O or passed as a separate task parameter; for
Definition 1 (Agentic skills). Let an agent interact with           visual simplicity, we show O as the single input.
environment E via action space A, observation space O,
and goal space G. Let H = (o1 , a1 , . . . , ot−1 , at−1 ) denote
the interaction history up to the current step. An agentic          R yields internal knowledge that cannot be invoked pro-
skill is a tuple                                                    grammatically; and removing π leaves metadata without ex-
                       S = (C, π, T, R)                      (1)    ecutability. The formalization is deliberately representation-
                                                                    agnostic: π can be a prompt template, a Python function, a
where:                                                              reinforcement-learning policy, or a combination.
• C : O × G → {0, 1} is the applicability condition, a
                                                                        This formalization parallels the options framework
   predicate over observations and the agent’s current goal         (I, π, β) of Sutton et al. [10], where our C corresponds
   that determines whether the skill is appropriate for the         to the initiation set I and T to the termination condition β .
   current context;                                                 The interface R builds on the options framework by making
• π : O × H → A ∪ Σ is the executable policy, a mapping
                                                                    skills explicitly invocable, which is necessary for runtime
   from observations and interaction history to actions or          composition. RL options are instead chosen implicitly by a
   skill invocations from the skill library Σ, which may be         meta-policy, so they do not address this requirement. Fig.1
   implemented as natural-language instructions, executable         shows the resulting four-component architecture.
   code, a learned controller, or a hybrid thereof. When
   π selects a skill s ∈ Σ rather than a primitive action           2.2. Skills versus Related Abstractions
   a ∈ A, hierarchical composition arises (§6.6.1), mir-
   roring the option-subroutine structure in the RL options             We compares agentic skills with four related concepts
   framework [10];                                                  (Table 1): unit of reuse, execution semantics, verification
• T : O × H × G → {0, 1} is the termination condition,              surface, composability, and governance surface.
   specifying when the skill has completed (successfully or         Tools. A tool is an atomic primitive (e.g., a web-search API
   not) relative to the current goal;                               or a file-write function) with a fixed interface and no internal
• R = (name, params, returns) is the reusable callable              decision-making. Prior work such as Toolformer [22] shows
   interface, a metadata and contract component specifying          that LLMs can learn to invoke tools autonomously, but such
   the skill’s callable signature (name, parameter schema,          behavior typically remains at the level of single calls. A
   return type) for programmatic invocation by the agent,           skill may invoke tools, but extends them with applicability
   other skills, or external orchestrators.                         logic, multi-step sequencing, and explicit termination crite-
G may be encoded within O (e.g., as a task prompt in                ria. Conceptually, the distinction resembles that between a
the observation) or passed as an explicit parameter; we             system call and a library routine in software engineering.
make it explicit here for clarity. Implementations often            Plans. A plan is a reasoning artifact produced by the agent
compute soft applicability scores C : O × G → [0, 1]                to decompose a task into sub-goals. Plans are typically one-
and apply a threshold; we present the binary form as a              time, session-scoped, and not directly executable without
simplifying convention that captures the essential gating           further interpretation. Skills, by contrast, persist across ses-
logic. In orchestrator-managed architectures, C and T may           sions, carry executable policies, and expose callable inter-
be externally provided rather than skill-internal; the 4-tuple      faces. A plan may select skills, but a skill is not a plan.
then describes the logical interface regardless of where each
function is implemented.                                            Memory. Episodic and semantic memory systems store ob-
                                                                    servations and facts for later retrieval [24], [25], [26]. Skills
   We argue these four components form a useful minimal             are a form of procedural memory: they encode how to act,
schema that captures the properties distinguishing skills           not what happened. The relationship between declarative
from related abstractions. Removing C yields a policy that          memory and procedural skills in LLM agents mirrors the
cannot self-select; removing T produces a policy that cannot        distinction drawn in cognitive psychology between knowing-
compose (callers do not know when to resume); removing              that and knowing-how [8].
                   TABLE 1. C ONCEPT UNIFICATION : AGENTIC SKILLS VERSUS RELATED ABSTRACTIONS IN LLM AGENT SYSTEMS .

   Abstraction          Unit of Reuse         Execution Semantics           Verification Surface         Composability             Governance Surface
       Tool             Single API call     Stateless, single invocation    Input/output schema        Sequential chaining         Permission per tool
       Plan           Task decomposition    One-time reasoning scaffold       Step consistency     Hierarchical decomposition       N/A (ephemeral)
 Episodic memory      Stored observation   Retrieval, no direct execution    Relevance, recency    Indirect (informs reasoning)   Access control on store
 Prompt template         Text fragment     Injected into context window        Output quality          String concatenation        Template authorship
                                                Callable workflow                 Outcome                 Hierarchical,           Trust tier, sandboxing,
   Agentic skill      Procedural module
                                                 with termination            correctness, safety         DAG, recursive                 provenance



Prompt templates. Prompt templates are static text frag-                       points on average, while self-generated skills degrade per-
ments injected into the context window [27]. They lack                         formance by 1.3 pp, encoding incorrect or overly specific
applicability conditions, termination logic, and callable in-                  heuristics. Notably, a smaller model equipped with curated
terfaces. A skill may contain a prompt template as part of                     skills can outperform a larger model operating without them.
its policy π , but a template alone does not constitute a skill.               One interpretation is that procedural memory serves as an
Classical AI planning formalisms. The skill abstraction                        efficiency multiplier and partially substitute for model scale.
also connects to classical AI planning. In Hierarchical
Task Networks (HTNs) [28], methods decompose tasks                             3. Methodology
into sub-tasks with preconditions, mirroring our hierar-
                                                                                   This section describes the systematic process used to
chical composition (§6.6.1). BDI (Belief-Desire-Intention)
                                                                               collect and analyze the literature on agentic skills in LLM
architectures [29] use reusable plan recipes with context
                                                                               agent systems, and the methodology through which our
conditions, which align with C and π . STRIPS/PDDL ac-
                                                                               taxonomies were developed.
tions [30] make preconditions and effects explicit, which
anticipates our applicability and termination conditions. The                  3.1. Literature Search and Selection
main difference is representational: LLM-based skills act
on natural-language observations and can encode policies                           We ran a structured search across six databases: Google
as NL instructions or hybrid artifacts, while classical for-                   Scholar, Semantic Scholar, DBLP, ACM Digital Library,
malisms assume symbolic state. We keep the formalization                       IEEE Xplore, and arXiv. We used keyword queries (in-
representation-agnostic to connect these lines of work.                        cluding agent skills, skill learning LLM, reusable agent
                                                                               behaviors, procedural knowledge agents, tool composition
2.3. Skills as Procedural Memory                                               LLM, agent libraries, and hierarchical agent policies) and
                                                                               followed citations forward and backward from seed papers
     Cognitive science provides a useful lens for understand-                  (Voyager [33], ReAct [34], Reflexion [35], SWE-agent [2]).
ing why skills matter. Anderson’s ACT-R theory [8] dis-                            The search covered publications from January 2020
tinguishes declarative memory (facts and episodes) from                        through February 2025 for LLM agent systems. We include
procedural memory (production rules that encode condi-                         one concurrent work, SkillsBench [32] (February 2026),
tion–action pairs). Experts differ from novices less in what                   as a notable exception given its direct relevance to skill
they know than in the richness of their procedural repertoire:                 evaluation; all other primary sources fall within the stated
action patterns that trigger automatically when conditions                     window. Foundational works from cognitive science [8],
are met, freeing working memory for higher-level reasoning.                    [31], cognitive architectures [9], and reinforcement learn-
     LLM agents face an analogous challenge. Without a                         ing [10] were included regardless of date to ground the skill
skill layer, every task requires the agent to reason from                      abstraction in established theory.
first principles within a limited context window, consuming                    Inclusion criteria. A paper was included if it satisfies at
tokens to re-derive procedures that could be stored and re-                    least one of the following: (i) it introduces, implements,
trieved. Skills serve as the procedural memory of the agent,                   or evaluates reusable procedural capabilities for LLM-based
compressing learned procedures into reusable modules that                      or language-conditioned agents; (ii) it addresses at least
reduce the cognitive load on the model’s context window,                       one lifecycle stage (discovery, refinement, distillation, stor-
analogous to how chunking in human expertise compresses                        age, retrieval, execution, or evaluation) of agent procedural
multi-step procedures into single retrievable units [31].                      knowledge; or (iii) it provides a benchmark environment in
     This framing has a practical implication: the value of                    which agent skills can be measured.
a skill is not merely convenience but reliability. A curated                   Exclusion criteria. We excluded works that focus exclu-
skill that has been verified across multiple contexts is more                  sively on single-turn tool calling without procedural com-
reliable than an ad-hoc plan generated on the fly, for the                     position, pure prompt engineering without skill persistence
same reason that a tested library function is more reliable                    or reuse, and multi-agent coordination papers that do not
than inline code. Recent empirical evidence supports this                      involve a skill abstraction. We also excluded papers focusing
intuition: the SkillsBench benchmark [32] demonstrates that                    solely on fine-tuning for instruction following without an
curated skills raise agent pass rates by 16.2 percentage                       explicit skill representation.
Figure 2. The agentic skill lifecycle. Solid arrows indicate the primary forward path; dashed arrows indicate feedback loops for refinement and retirement.
Each stage corresponds to a body of research surveyed in this paper.


3.2. Corpus and Analysis                                                        model treats them as evolving system components shaped
                                                                                by interaction, feedback, and deployment constraints. The
    The initial search yielded approximately 180 candidate                      lifecycle comprises seven stages, depicted in Fig.2:
papers. After applying the inclusion and exclusion criteria,                    • Discovery: identifying recurring task patterns, failure
we retained 65 papers for detailed analysis. Of these, 24                          modes, or workflow bottlenecks that justify encapsulating
systems are analyzed in depth through the mapping tables                           behavior into a reusable skill.
(Tables 2 and 5), and the remaining papers inform the                           • Practice/Refinement: iteratively improving candidate
analysis across lifecycle stages, design patterns, security, and                   skills through trial-and-error execution, reflection, and ex-
evaluation. The corpus spans eight benchmark environments,                         ternal feedback, allowing policies and prompts to stabilize
seven design patterns, and five representation categories.                         across repeated use.
                                                                                • Distillation: extracting a stable and generalizable proce-
3.3. Taxonomy Development                                                          dure from trajectories or demonstrations and packaging
                                                                                   it into the (C, π, T, R) tuple together with descriptive
    Both taxonomies were developed through an iterative                            metadata and usage constraints.
bottom-up process. We first compiled a feature matrix for                       • Storage: persisting the skill within a library or repository,
each analyzed system, recording its skill representation,                          accompanied by indexing, versioning, and metadata that
acquisition method, execution model, storage mechanism,                            enable efficient retrieval and governance.
and governance features. Recurring clusters in this matrix                      • Retrieval/Composition: selecting relevant skills at runtime
suggested the seven design patterns (§5) and the five repre-                       and composing them into higher-level workflows, often
sentation categories (§5.10.1).                                                    requiring compatibility checks across interfaces, contexts,
    We tested each candidate taxonomy against the full cor-                        and dependencies.
pus, refining categories through three revision cycles until                    • Execution: running the skill policy within the agent’s
every deeply-analyzed system could be classified without                           action loop under sandboxing, permission controls, and
forcing. The representation × scope taxonomy was de-                               resource constraints that bound potential side effects.
veloped orthogonally: scope categories emerged from the                         • Evaluation/Update: monitoring performance after deploy-
environments addressed by the analyzed systems. Their or-                          ment, detecting drift or failure, and revising, replacing, or
thogonality with representation was validated by confirming                        retiring skills as environments and requirements evolve.
that examples exist across most cells of the resulting matrix.                       The lifecycle is not strictly linear. Feedback loops con-
    The design patterns are deliberately non-exclusive:                         nect evaluation back to practice (when a skill underper-
real systems often combine multiple patterns (e.g., a                           forms), retrieval back to storage (when indexing fails to sur-
marketplace-distributed plugin using metadata-driven load-                      face relevant skills), and execution back to discovery (when
ing with hybrid NL+code implementation). We treat com-                          runtime failures reveal the need for new skills). Table 2 maps
posability as a feature of the pattern framework rather than a                  representative systems to lifecycle contributions.
taxonomy deficiency, as mutually exclusive patterns would
not reflect how skills are deployed in practice.                                4.1. Discovery

4. Skill Lifecycle Model                                                            Skill discovery is the process of identifying recurring
                                                                                task patterns that warrant encapsulation into a reusable
     We organize the literature around a lifecycle model that                   module. In Voyager [33], discovery is driven by a curriculum
traces an agentic skill from initial formation to eventual                      mechanism that proposes increasingly complex tasks in
retirement. Rather than viewing skills as static artifacts, this                Minecraft; when the agent succeeds at a novel task, the
TABLE 2. L IFECYCLE MAPPING : REPRESENTATIVE SYSTEMS AND THEIR PRIMARY CONTRIBUTIONS TO SKILL LIFECYCLE STAGES . “✓” = PRIMARY
                                                FOCUS ; “ ∼ ” = PARTIAL COVERAGE .


                                                                                   n
                                                          over                                                 cuti       luat
                                                                     ice   Dist                      riev                     i on
                                                               y                              ge
                                                                                                         al         on
                                                                   Pra          illat      Stor
                                                         Disc         ct              io        a   Ret       Exe        Eva
     System/Paper         Environment       Signal                                                                                   Representation
     Voyager [33]          Minecraft      Self-verify      ✓        ✓          ✓             ✓       ✓         ✓          ∼              Code
    JARVIS-1 [36]          Minecraft      Multimodal       ∼        ✓          ∼             ✓       ✓         ✓          ∼             Hybrid
      DEPS [37]            Minecraft     LLM planner       ✓        ✓          ∼             ∼       ∼         ✓          ✗               NL
    Reflexion [35]           Multi        Verbal RL        ✗        ✓          ∼             ∼       ✗         ✓          ✓               NL
     Skill-it! [38]        Language       Curriculum       ✓        ✓          ✓             ✗       ✗         ∼          ✓             Latent
    SWE-agent [2]            SWE           Execution       ✗        ∼          ✗             ✗       ✗         ✓          ✓              Code
    AppAgent [39]           Mobile      Demonstrations     ✓        ✓          ✓             ✓       ✓         ✓          ∼             Hybrid
  WebArena agents [1]        Web         Task reward       ✗        ∼          ✗             ✗       ✗         ✓          ✓            NL/Code
    CRADLE [40]             Games        Multi-source      ✓        ✓          ✓             ✓       ✓         ✓          ✓             Hybrid
    MemGPT [24]              Multi         Self-edit       ✗        ✗          ✗             ✓       ✓         ∼          ✗               NL
   AgentTuning [41]          Multi            SFT          ∼        ∼          ✓             ✗       ✗         ✓          ✓             Policy
     CodeAct [42]            Multi        Code exec        ✗        ✗          ✗             ✗       ✗         ✓          ✓              Code
     FireAct [43]            Multi        Trajectories     ✗        ∼          ✓             ✗       ✗         ✓          ✓             Policy
   HuggingGPT [4]            Multi       API routing       ✗        ✗          ✗             ✓       ✓         ✓          ∼             Hybrid
   TaskWeaver [44]           SWE           Code-first      ✗        ∼          ∼             ✓       ✓         ✓          ∼              Code
     SayCan [45]            Robotics     Affordance        ✓        ∼          ∼             ✓       ✓         ✓          ∼             Hybrid
     MetaGPT [6]             Multi       Role assign       ∼        ∼          ✓             ✓       ✓         ✓          ∼              Code
 Generative Agents [46]      Social      Self-observe      ∼        ∼          ∼             ✓       ✓         ✓          ∼               NL
      Eureka [47]           Robotics    Reward search      ✓        ✓          ✓             ∼       ✗         ✓          ✓              Code



solution trajectory becomes a candidate skill. DEPS [37]           from GPT-4 into smaller models through supervised fine-
discovers skills through plan decomposition: a high-level          tuning, producing agents with internalized skills. Fire-
planner identifies sub-goals, and repeated sub-goal patterns       Act [43] fine-tunes agents on diverse ReAct-style traces,
are promoted to skills. AppAgent [39] discovers skills             distilling multi-step reasoning patterns into model weights.
through user demonstrations on mobile interfaces, identi-              Inner Monologue [49] extends verbal feedback to em-
fying reusable interaction patterns across applications.           bodied agents by using language-based scene descriptions
    In the robotics domain, SayCan [45] discovers exe-             and success signals to iteratively refine robotic action se-
cutable skills by grounding language instructions in robot         quences. Eureka [47] shows that LLMs can autonomously
affordances: the system scores candidate skills by both lan-       design reward functions for robotic skill acquisition through
guage relevance and physical feasibility, effectively discov-      evolutionary search, achieving human-level performance and
ering which skills apply in a given context. DECKARD [48]          effectively automating the practice-and-refine loop for phys-
uses language-guided world models to discover skills               ical skills.
through embodied decision making, imagining plans before               The distinction between practice and distillation is im-
executing them.                                                    portant: practice improves a skill’s reliability through itera-
    A key open question is unsupervised discovery: identify-       tion, while distillation changes its representation (e.g., from
ing skill boundaries without human-provided task definitions       a verbose trajectory to a compact code function or from
or explicit success signals. Current systems rely on either        prompt-based instructions to model weights).
pre-defined task curricula or human demonstrations to seed
the discovery process.                                             4.3. Storage and Retrieval
                                                                       Skill storage requires indexing mechanisms that support
4.2. Practice, Refinement, and Distillation                        efficient retrieval. Voyager [33] maintains a skill library
                                                                   indexed by natural-language descriptions, using embedding
    Once a candidate skill is identified, it must be refined       similarity to retrieve relevant skills for new tasks. CRA-
into a reliable procedure. Reflexion [35] demonstrates a           DLE [40] extends this with multi-level memory that stores
verbal reinforcement learning loop where the agent reflects        skills alongside episodic context, enabling retrieval based on
on failed attempts and generates textual feedback that guides      both task similarity and environmental state.
subsequent trials. This reflection mechanism serves as a               The storage-retrieval interface is where skill systems
practice loop that improves skill reliability without param-       intersect with memory architectures. MemGPT [24] pro-
eter updates.                                                      vides a hierarchical memory system that could serve as
    Distillation converts raw traces into compact, generaliz-      infrastructure for skill libraries, with main memory (context
able skill representations. AgentTuning [41] distills traces       window) and archival storage (external database) supporting
different access patterns. Generative Agents [46] implement
a memory architecture for simulated social agents where
behavioral patterns, analogous to social skills, are stored
and retrieved based on recency, importance, and relevance,
providing a model for how skill libraries might integrate
with broader memory systems. The challenge is designing
retrieval policies that balance precision (returning the most
applicable skill) with recall (not missing relevant skills in
novel contexts).

4.4. Execution and Evaluation
    Execution is the stage where a skill’s policy π is enacted
within the agent’s action loop. The execution model varies
substantially by skill representation: natural-language skills   Figure 3. Seven design patterns for agentic skills arranged along an auton-
are injected into the context window, code skills are exe-       omy spectrum, from human-controlled metadata disclosure (P1) to fully
                                                                 autonomous meta-skills (P6). Marketplace distribution (P7) spans the full
cuted in sandboxed environments, and policy skills operate       spectrum as a cross-cutting distribution mechanism. Dashed lines indicate
through learned parameters. CodeAct [42] demonstrates that       commonly combined patterns.
representing agent actions as executable Python code, rather
than as tool-calling JSON, improves both the expressiveness
and the verifiability of skill execution.                        occupy minimal context. The full instructions are loaded into
    Evaluation assesses whether a skill achieves its intended    the agent’s context window only when the skill is selected
outcome reliably. Deterministic evaluation harnesses, where      for execution. This two-phase loading strategy addresses a
the environment itself provides ground-truth verification, are   fundamental constraint of LLM agents: the finite context
preferable to human grading for scalability. SkillsBench [32]    window cannot hold all available skills simultaneously.
operationalizes this principle by pairing each of its 86 tasks       Claude Code’s skill system exemplifies this pattern. Each
with a deterministic verifier that checks environment state      skill is registered with a short description and a set of trigger
against expected outcomes, enabling reproducible evaluation      phrases. When the agent determines that a skill is relevant
across 7,308 agent trajectories.                                 to the current task, it loads the full skill specification, which
    We discuss evaluation in depth in §8.                        may include multi-page instructions, reference documents,
                                                                 and execution scripts. The Semantic Kernel framework [51]
5. Design Patterns and Taxonomy                                  implements a similar approach with its plugin discovery
                                                                 mechanism, where function metadata is registered and the
    We classify the emerging skill landscape along two           full function implementation is invoked only on selection.
complementary dimensions. First, we identify seven design            The main benefit is scale: an agent can know about
patterns that describe how skills are packaged, loaded, and      hundreds of skills while spending context tokens only on
executed at the system level. Second, we develop a rep-          the few it activates. The main risk is metadata quality. If
resentation × scope taxonomy (§5.10) that describes what         descriptions are wrong or incomplete, retrieval can pick the
skills are and where they operate. Fig.3 arranges the seven      wrong skill or miss a relevant one.
patterns along an autonomy axis. This section presents both,
beginning with the design patterns summarized in Table 3.        5.3. Pattern-2: Code-as-Skill (Executable Scripts)

5.1. Why Design Patterns?                                            Code-as-skill represents skills as executable programs
                                                                 (Python functions, shell scripts, or domain-specific language
    Software engineering has long treated recurring design       programs) that the agent invokes through a runtime interface.
patterns as worth documenting for both practice and re-          Voyager [33] generates JavaScript functions as skills for
search [50]. We follow that approach for agentic skills.         Minecraft, stores them in a library, and retrieves them by
A design pattern describes a solution shape that shows           natural-language description. CodeAct [42] demonstrates
up across systems. Here, patterns are system-level: they         that framing agent actions as executable Python code, rather
describe how infrastructure manages skills. By contrast, the     than as structured JSON tool calls, enables more expressive
representation/scope taxonomy is skill-level. They comple-       and verifiable behavior. In robotics, Code as Policies [52]
ment each other: one pattern (e.g., marketplace distribution)    generates Python programs for robotic control, and Prog-
can host skills with any representation and scope.               Prompt [53] creates situated task plans as executable pro-
                                                                 grams, both treating generated code as reusable skills for
5.2. Pattern-1: Metadata-Driven Disclosure                       physical manipulation.
                                                                     The key advantage of code skills is determinism: given
    In Pattern-1, skills are discovered through compact meta-    the same inputs, a code skill produces the same outputs,
data summaries (name, description, trigger conditions) that      enabling traditional software testing and verification. Code
 TABLE 3. S EVEN DESIGN PATTERNS FOR AGENTIC SKILLS , WITH REPRESENTATIVE SYSTEMS , STRENGTHS , AND GOVERNANCE CONSIDERATIONS .

 #   Pattern                    Representative Systems            Representation      Strength                   Weakness                 Primary Risk
     Metadata-driven            Claude Code, Semantic                                 Token efficiency; scales   Retrieval quality
 1                                                                 NL + metadata                                                          Metadata poisoning
     progressive disclosure     Kernel, LangChain                                     to large libraries         depends on metadata
     Code-as-skill              Voyager, CodeAct,                                     Deterministic; testable;   Requires sandbox;
 2                                                                     Code                                                               Code injection
     (executable scripts)       SWE-agent                                             composable                 brittle to API changes
                                TDD agents, LATS,                                     Reliability through        Rigid; may               Rule bypass via
 3   Workflow enforcement                                           NL + rules
                                systematic debuggers                                  gating; auditable          over-constrain agent     prompt injection
     Self-evolving skill                                                              Adapts to new tasks;       Quality control of       Skill drift; poisoned
 4                              Voyager, DEPS, CRADLE               Code + NL
     libraries                                                                        improves with use          self-generated skills    distillation
     Hybrid NL+code             Claude skills, ReAct                                  Flexible; human            Ambiguity at NL/code     Inconsistent
 5                                                                NL + code + refs
     macros                     prompts                                               readable yet executable    boundary                 interpretation
     Meta-skills (skills that                                                         Scales skill library;      Bootstrapping quality    Recursive error
 6                              Self-Instruct, skill generators     NL / hybrid
     create skills)                                                                   reduces human effort       ceiling                  amplification
     Plugin / marketplace       OpenAI GPT Store, MCP                                 Ecosystem growth;          Supply-chain trust;      Malicious packages
 7                                                                Any (packaged)
     distribution               servers, ClawHub, npm/pip                             community contribution     version compat           (cf. ClawHavoc)



skills also composed of function calls, imports, and control                         indexed by natural-language descriptions. CRADLE [40]
flow. The limitation is brittleness: code skills break when                          extends this paradigm with explicit memory management,
underlying APIs, UI elements, or environmental conditions                            linking skills to episodic context to enable retrieval based
change, necessitating maintenance and version management                             on environmental similarity.
(§4.4).                                                                                  The central tension in self-evolving libraries is quality
                                                                                     control. The SkillsBench benchmark [32] reports that self-
5.4. Pattern-3: Workflow Enforcement                                                 generated skills average −1.3 pp relative to skill-free base-
                                                                                     lines, with only one of five tested configurations showing
     Workflow-enforcement skills impose hard-gated pro-                              any improvement, indicating that zero-shot self-generation
cesses on agent behavior, ensuring that the agent follows                            without iterative verification can degrade performance in
a prescribed methodology rather than improvising. A test-                            open-ended settings. This contrasts with Voyager and Eu-
driven development (TDD) skill, for example, mandates that                           reka, where self-generated skills succeed in constrained
the agent write tests before implementation, run the test                            environments with deterministic execution verification, sug-
suite, and iterate until all tests pass. The agent cannot skip                       gesting the viability of self-generation depends critically on
or reorder these steps.                                                              domain specificity and the availability of automated verifi-
     LATS (Language Agent Tree Search) [54] enforces a                               cation. Without human oversight or robust verification, self-
tree-search workflow that combines planning, acting, and                             evolving libraries risk accumulating “skill debt” analogous
reflection in a structured loop. Systematic debugging skills                         to technical debt in software systems.
enforce a diagnosis-before-fix methodology, requiring the
agent to reproduce the bug, identify root causes, and verify
the fix before declaring success.                                                    5.6. Pattern-5: Hybrid NL+Code Macros
     This pattern sacrifices flexibility for reliability. By
constraining the agent’s action space to a proven se-                                    Hybrid skills combine natural-language specifications
quence, workflow enforcement reduces the probability of                              with executable components within a single package. The
hallucination-driven shortcuts and provides a clear audit                            natural-language component describes the skill’s purpose,
trail. We note that Pattern-3 operates at the controller level:                      applicability conditions, and high-level logic in human-
it prescribes how the agent executes rather than constituting                        readable form, while the executable component provides
a reusable skill artifact itself. LATS exemplifies a workflow                        code snippets, reference documents, or tool-calling se-
controller that can host skills from other patterns. The                             quences that implement concrete steps.
governance surface is the rule set itself: if an attacker can                            This pattern appears in production agent systems
modify the workflow rules (e.g., through prompt injection),                          where skills must be both human-auditable and machine-
the enforcement mechanism is compromised.                                            executable. Claude Code’s skill system, for example, defines
                                                                                     skills as markdown documents that include natural-language
5.5. Pattern-4: Self-Evolving Skill Libraries                                        instructions, code blocks, and references to external assets.
                                                                                     The ReAct paradigm [34] represents a lightweight version:
    Self-evolving skill libraries combine skill execution with                       the agent alternates between natural-language reasoning (“I
automated quality assessment and library maintenance. After                          need to search for X”) and executable actions (search API
each task, the system evaluates whether the agent’s behavior                         call), with the interleaving serving as an implicit hybrid skill.
produced a successful trajectory worthy of distillation into                             The advantage of hybrid skills is flexibility: the natural-
a new skill or refinement of an existing one.                                        language component provides context and handles edge
    Voyager [33] provides a canonical example: it generates                          cases through reasoning, while the code component provides
code-based skills, validates them through in-game execu-                             determinism for well-understood steps. The risk is boundary
tion, and incorporates verified skills into a persistent library                     ambiguity: when instructions conflict with code, the agent
must decide which to follow, creating potential for incon-         TABLE 4. PATTERN TRADE - OFF SUMMARY ACROSS FOUR DIMENSIONS .
sistent behavior.                                                                 H = H IGH , M = M EDIUM , L = L OW.

                                                                        Pattern        Context cost   Determinism   Composability   Governance
5.7. Pattern-6: Meta-Skills
                                                                    1: Metadata             L              L             M             M
                                                                    2: Code-as-skill        L              H             H             H
    Meta-skills are skills whose purpose is to create, modify,      3: Workflow             M              H             M             H
                                                                    4: Self-evolving        M              M             M             L
or compose other skills. A meta-skill might analyze an              5: Hybrid macro         M              M             M             M
agent’s task history to identify recurring patterns, generate       6: Meta-skill           H              L             L             L
                                                                    7: Marketplace          L            varies          H            M–H
candidate skills from those patterns, and test them against
held-out tasks. Self-Instruct [55] can be viewed through
this lens: the LLM generates new instruction-following
examples that serve as training data for skill acquisition.        dual-source skill library: human-authored community skills
CREATOR [56] takes this further by enabling LLMs to                alongside agent-authored local skills, both executable with
create new tools (i.e., code functions) on demand, disen-          full system access.
tangling abstract reasoning from concrete tool implementa-             In the software ecosystem, analogous patterns include
tion. Eureka [47] generates reward functions that serve as         npm packages for JavaScript, pip packages for Python,
parameterizations for robotic skills, effectively creating skill   and plugin systems in IDEs. The marketplace pattern en-
specifications through code.                                       ables community-driven skill creation at scale but introduces
    We cite Self-Instruct and CREATOR as precursors: they          supply-chain risk: a malicious or compromised skill package
show the training-time idea of meta-skills, but they are           can execute arbitrary actions within the agent’s permission
mostly offline. We reserve Pattern-6 in the strict sense for       scope. OpenClaw’s explosive growth and the severity of its
methods that act as runtime-callable generators. Discovery         subsequent security incidents (§7.6) provide a stark illustra-
(§4.1) makes the procedural gap explicit; meta-skills are          tion of this risk. We analyze these risks in detail in §7.
the generative mechanism that fills it. These sit at differ-
ent levels (lifecycle stage vs. design pattern): a meta-skill
automates what would otherwise be manual discovery.                5.9. Pattern Trade-offs
    Meta-skills let a small seed set of skills grow into a
broad library without requiring a matching amount of human             Our patterns represent different points in a multi-
work. The risk is recursive error amplification: if the meta-      dimensional trade-off space. Table 4 summarizes the key di-
skill produces a flawed skill that is subsequently used as         mensions: Context cost measures how many tokens a pattern
input for further skill generation, errors compound. Quality       consumes during active use. Determinism reflects the pre-
gates at each generation step are essential (§7).                  dictability of execution outcomes. Composability captures
                                                                   how easily skills following this pattern can be combined
5.8. Pattern-7: Plugin/Marketplace Distribution                    into larger workflows. Governance surface indicates how
                                                                   amenable the pattern is to auditing, permission control, and
    The marketplace pattern treats skills as versioned, dis-       provenance tracking.
tributable packages with explicit dependency, compatibility,
and governance metadata. The OpenAI GPT Store dis-                 Pattern co-occurrence. Systems in our corpus use a median
tributes custom GPT configurations that function as pack-          of 2 patterns (range: 1–4). The most common combination is
aged skills. Anthropic’s Model Context Protocol (MCP) [57]         Patterns 1+7 (metadata + marketplace), appearing in 4 sys-
defines a standardized interface for tool and skill servers,       tems (HuggingGPT, MetaGPT, AutoGen, ToolLLM). Two
enabling third-party skill distribution with authentication        systems (Claude Code and OpenClaw) use 4 patterns, rep-
and permission boundaries. ToolLLM [58] demonstrates               resenting outliers. Five systems use a single pattern, while
integration with over 16,000 real-world APIs, illustrating         twelve use exactly two. The modest co-occurrence rates sug-
the scale that marketplace-style distribution can achieve.         gest the patterns capture meaningfully distinct architectural
    The most striking example of marketplace-scale skill           choices rather than collapsing into a single cluster.
                                                                       No single pattern dominates. Production systems typ-
distribution is OpenClaw        [59], a viral agent framework
                                                                   ically combine patterns: a marketplace-distributed plugin
built on a four-tool core (read, write, edit, bash) that treats
                                                                   (Pattern-7) might use metadata-driven loading (Pattern-1)
skills as the primary extensibility mechanism. OpenClaw’s
                                                                   with hybrid NL+code implementation (Pattern-5) and work-
community skill registry, ClawHub, grew from zero to over
                                                                   flow enforcement for critical steps (Pattern-3).
10,700 published skills within weeks of launch, while the
project itself surpassed 200,000 GitHub stars faster than          Computational overhead. The skill layer imposes over-
any software repository in history [60]. OpenClaw’s de-            head: retrieval adds latency, instruction loading consumes
sign philosophy is particularly relevant to our taxonomy:          context tokens, and multi-level composition multiplies both.
it embraces self-generated skills (Pattern-4 + Pattern-6)          Table 4 captures this abstractly as “context cost,” but quan-
by encouraging agents to extend themselves through code            tifying the latency-accuracy tradeoff of skill-based versus
rather than downloading pre-built extensions. When com-            skill-free agents across deployment scenarios remains an
bined with community distribution (Pattern-7), this creates a      open empirical question.
5.10. Representation × Scope Taxonomy                            more resilient than those encoding low-level actions (“click
                                                                 the element with id=departure-input”).
    Complementing the system-level design patterns, we           OS/desktop workflows. Skills that operate across multiple
propose an intrinsic taxonomy along two orthogonal axes:         desktop applications, managing windows, files, and system
representation (how the skill’s policy is encoded) and scope     settings. Benchmarked by OSWorld [62].
(what environment or task domain the skill operates over).       Software engineering. Skills for code understanding, bug
While patterns describe how infrastructure manages skills,       localization, patch generation, testing, and deployment.
this taxonomy operates at the skill level.                       Benchmarked by SWE-bench [63].
                                                                 Robotics/physical. Skills for controlling physical actuators,
5.10.1. Representation Axis. We identify five representa-
                                                                 navigating physical spaces, and manipulating objects. While
tion categories, ordered roughly by increasing formality:
                                                                 this SoK focuses primarily on digital agents, robotics skill
Natural-language skills. The policy π is expressed entirely      libraries provide instructive parallels, particularly for hier-
in natural language: step-by-step instructions, standard op-     archical skill composition [64]. Recent work demonstrates
erating procedures (SOPs), or playbook entries. The agent        diverse LLM-driven robotic skills: SayCan [45] grounds
interprets these instructions through its language understand-   language instructions in affordance functions to select feasi-
ing capabilities. Natural-language skills are easy to author     ble skills, Code as Policies [52] generates executable robot
and audit but are subject to interpretation ambiguity and        programs from language, ProgPrompt [53] creates situated
cannot be verified through traditional testing.                  task plans as programs, and Inner Monologue [49] uses
Code-as-skill. The policy π is an executable program: a          language feedback to refine robotic actions iteratively.
Python function, a shell script, a domain-specific language      Scope and skill value. The scope axis interacts with
program, or a Jupyter notebook cell. Code skills offer de-       skill utility in a non-obvious way. SkillsBench [32] reports
terminism and testability but require execution infrastructure   that skills yield the largest improvements in healthcare
and are brittle to environmental changes.                        (+51.9 pp) and manufacturing (+41.9 pp) but only +4.5 pp
Tool macros. A skill defined as a structured sequence of         in software engineering and +6.0 pp in mathematics. This
tool calls with parameterization logic. Tool macros occupy       suggests that skills provide the most value in domains where
a middle ground between natural language (interpreted) and       the base model’s pretraining data is sparse or insufficiently
code (executed): they are more constrained than free-form        procedural, while domains with abundant code and math-
code but more expressive than single tool calls.                 ematical reasoning data in pretraining benefit less from
                                                                 external procedural knowledge.
Policy-based skills. The policy π is a learned parameterized
function, i.e., a neural network fine-tuned on trajectories.     5.10.3. Mapping: Patterns × Representation × Scope.
Policy skills are opaque (hard to inspect/audit) but capture     Table 5 maps representative systems to all three classi-
subtle behavioral patterns that resist explicit codification.    fication dimensions. The mapping reveals that most sys-
Hybrid representations. A skill that combines two or more        tems occupy a sparse region of the full space: code-as-
of the above. For example, a hybrid skill might use natural-     skill representation with SWE or web scope using the self-
language instructions for high-level logic, code blocks for      evolving library pattern. Large regions remain unexplored,
deterministic steps, and an embedding-based retrieval mech-      particularly policy-based skills with marketplace distribution
anism for contextual adaptation.                                 and natural-language skills with workflow enforcement.

5.10.2. Scope Axis. We identify six scope categories based       6. Acquisition, Composition, Orchestration
on the environment and task domain:
Single-tool skills. Skills that orchestrate a single tool with       We address two complementary questions: how agents
sophisticated parameterization, error handling, and retry        acquire skills, and how they compose and orchestrate ac-
logic. These are the simplest scope but can still exhibit non-   quired skills at runtime. We begin with five acquisition
trivial procedural complexity (e.g., a database query skill      modes, ordered from most to least human involvement.
that handles schema variation).
                                                                 6.1. Human-Authored Skills
Multi-tool orchestration. Skills that coordinate multiple
tools in sequence or parallel to accomplish a composite task         The simplest acquisition mode is human authorship. A
(e.g., search → extract → summarize → store).                    domain expert writes a skill specification (e.g., a standard
Web interaction. Skills for navigating web interfaces, filling   operating procedure, a code function, or a hybrid document)
forms, extracting information from web pages, and complet-       and registers it in the agent’s skill library. Many production
ing web-based workflows. Benchmarked by WebArena [1]             systems (e.g., Claude Code and enterprise automation plat-
and Mind2Web [61]. A challenge unique to web skills is UI        forms) rely on human-authored skills because they are easier
fragility: interfaces change frequently, breaking skills that    to validate and assign accountability for.
depend on specific element selectors or page layouts. Skills         Human authorship scales poorly but produces high-
encoding high-level intent (“fill in the departure field”) are   reliability skills. The trade-off is explicit: each skill requires
       TABLE 5. TAXONOMY MASTER TABLE : REPRESENTATIVE SYSTEMS MAPPED TO DESIGN PATTERN , REPRESENTATION , SCOPE , AND KEY
                                                      CHARACTERISTICS .

        System             Pattern(s)    Representation          Scope                 Acquisition                Execution         Evaluation           Governance
     Voyager [33]              2, 4           Code          Game/Robotics             Self-practice                Sandbox          Self-verify             None
    SWE-agent [2]              2, 3           Code             SWE                     Pre-defined                Shell exec       SWE-bench              Sandboxed
    CodeAct [42]                2             Code             Multi                   Pre-defined               Python exec       AgentBench             Sandboxed
    CRADLE [40]                4, 5          Hybrid            Game                   Self-evolving              Multi-source      Task reward              None
    AppAgent [39]              1, 5          Hybrid            Mobile                Demonstrations               UI actions       Task success             None
  WebArena agents [1]          2, 3         Code/NL             Web                    Pre-defined                 Browser         Task reward            Sandboxed
   HuggingGPT [4]              1, 7          Hybrid            Multi                  Pre-registered             API routing        Task output            API auth
   TaskWeaver [44]             2, 5           Code             SWE                    Human + gen                Python exec       Output verify          Plugin sys
    Claude Code1            1, 3, 5, 7       Hybrid          SWE/Multi               Human-authored              Multi-mode         User verify           Trust tiers
    MemGPT [24]                 1              NL              Multi                 Human-defined              Context mgmt           N/A                Access ctrl
   AgentTuning [41]             4            Policy            Multi                   Distillation               Fine-tuned       AgentBench               None
      LATS [54]                 3          NL + rules          Multi                   Pre-defined               Tree search       Task reward              None
    Reflexion [35]              3†             NL              Multi                  Self-practice               Verbal RL        Task reward              None
       MetaGPT [6]              1, 7             Code              Multi                 Role generation              Multi-agent        Task output       Role-based
       SayCan [45]              1, 2            Hybrid            Robotics           Affordance grounding            Grounded exec      Task success         None
       AutoGen [7]              1, 7            Hybrid             Multi               Pre-defined + gen              Multi-agent       Conversation        Protocol
                                    ‡
 Generative Agents [46]        1, 4               NL               Social                 Self-observed            Memory retrieval      Behavioral          None
      ToolLLM [58]              1, 7            Hybrid             Multi                  API crawling                API routing         ToolEval          API auth
     OpenClaw [59]           2, 4, 6, 7      Code/Hybrid           Multi          Self-generated + community        Bash/code exec       User verify   ClawHub + VirusTotal
 †
   Reflexion performs transient in-context refinement without persistent library updates; we classify it under Pattern-3 only.
 ‡
   Generative Agents’ behavioral patterns are closer to episodic memory than to skills as formally defined; included as an illustrative boundary case.



human labor to create, test, and maintain, but the resulting                             sessions. DECKARD [48] combines language-guided world
skills are grounded in domain expertise and can be audited                               models with embodied exploration, imagining and evaluat-
before deployment.                                                                       ing plans before executing them in game environments.
                                                                                             The self-practice mode enables continual learning [66]
6.2. Demonstration Distillation                                                          without human supervision but introduces quality risk. With-
                                                                                         out external verification, agents may converge on locally
    Demonstration distillation extracts reusable procedures                              optimal but globally suboptimal procedures, or worse, on
from observed trajectories. The input may be human demon-                                procedures that succeed through exploitation of environment
strations [39], expert agent traces [41], or successful task                             quirks rather than genuine task completion.
completions from the agent itself [33]. The key challenge is
generalization: a trajectory that solved one specific instance                           6.4. Curriculum and Feedback
must be abstracted into a skill that handles the broader class.
    AgentTuning [41] collects interaction trajectories from                                  Curriculum-based acquisition structures the skill learn-
GPT-4 across diverse agent tasks and uses them to fine-tune                              ing process through progressively harder tasks. Skill-it! [38]
Llama models, effectively distilling procedural knowledge                                provides a theoretical framework for curriculum design in
into model weights. FireAct [43] fine-tunes language models                              skill learning, demonstrating that training on an ordered
on ReAct-style trajectories, distilling the reasoning-acting                             sequence of skills improves sample efficiency compared to
pattern into an internalized skill.                                                      random ordering.
                                                                                             Feedback signals can come from humans (corrections,
6.3. Self-Practice and Exploration                                                       preferences), AI judges (LLM-based evaluators), or reward
                                                                                         models trained on human preferences. The choice of feed-
    Self-practice acquisition allows the agent to discover                               back signal affects both the quality and the scalability of
and refine skills through autonomous interaction with                                    skill acquisition: human feedback is high-quality but expen-
the environment. Voyager [33] implements this through                                    sive, AI judges are scalable but may miss subtle errors, and
a curriculum-driven exploration loop: the agent proposes                                 reward models generalize from limited human data but can
tasks, attempts them, evaluates success, and stores verified                             be exploited through reward hacking.
solutions as skills.
    Reflexion [35] refines agent behavior through verbal                                 6.5. Meta-Skills and Self-Evolving Libraries
self-reflection: after a failed attempt, the agent generates a
textual analysis of what went wrong and uses this analysis to                                The most autonomous acquisition mode uses meta-skills
guide the next attempt. While Reflexion does not explicitly                              (Pattern-6) to generate new skills from existing ones. A
produce persistent skills, the reflection mechanism can be                               meta-skill might analyze an agent’s failure cases, identify
viewed as transient skill refinement within an episode.                                  missing capabilities, and generate candidate skills to fill
    AutoGPT [65] popularized the paradigm of fully au-                                   those gaps. Self-Instruct [55] demonstrates a related ap-
tonomous agents that set their own sub-goals and practice                                proach: using an LLM to generate new instruction-following
iteratively, though without explicit skill persistence across                            examples from a seed set, effectively bootstrapping a skill
                                                                             Runtime skill selection and routing. When multiple skills
                                                                             could apply to a given context, the agent must select the
                                                                             most appropriate one. Two routing strategies dominate:
                                                                                • Embedding-based retrieval The task description is em-
                                                                                   bedded and compared against skill description embed-
                                                                                   dings. The top-k matching skills are loaded into the
                                                                                   context window for the agent to evaluate. Voyager [33]
                                                                                   and AppAgent [39] use this approach.
                                                                                • LLM-mediated routing The agent itself reasons about
                                                                                   which skill to invoke, based on skill metadata loaded
                                                                                   through progressive disclosure (Pattern-1). This ap-
                                                                                   proach is more flexible than embedding retrieval but
                                                                                   consumes additional inference tokens and is subject to
                                                                                   the agent’s reasoning quality.
Figure 4. Skill composition and orchestration. Tasks are matched to skills        Hybrid strategies combine both: embedding retrieval
via embedding-based retrieval or LLM-mediated routing. Selected skills       narrows the candidate set, and the agent’s reasoning selects
decompose hierarchically into sub-skills. Dashed arrows indicate failure
recovery paths that trigger re-retrieval or alternative skill selection.     the final skill. This two-stage approach balances recall (em-
                                                                             bedding search surfaces relevant candidates) with precision
                                                                             (LLM reasoning evaluates fit).
library from a small initial collection. CREATOR [56] en-                         Skill conflict resolution. When multiple skills are simul-
ables LLMs to create new tools on demand, and Eureka [47]                    taneously applicable (C1 (o, g) = 1 and C2 (o, g) = 1), the
generates reward functions that parameterize robotic skills,                 agent requires a tie-breaking mechanism. Current systems
both exemplifying meta-skill acquisition at different levels                 typically rely on ranking heuristics such as embedding sim-
of abstraction.                                                              ilarity or ad hoc LLM judgment, but they lack an explicit
    Self-evolving libraries combine meta-skill generation                    conflict-resolution policy. A principled approach, analogous
with automated quality assessment, creating a closed loop in                 to method specificity in HTNs [28] or rule priority in
which the skill library grows and improves without human                     production systems, remains an open research problem.
intervention. The primary risk is the quality ceiling prob-                  Failure recovery. Failure recovery in skill-based agents can
lem: without external grounding, the library cannot exceed                   itself be modeled as a skill. When the termination condition
the capability of the meta-skill itself, and errors in early                 T signals failure, a recovery skill is invoked to diagnose the
generations may propagate through subsequent ones.                           cause and decide whether to retry, backtrack to a prior state,
                                                                             or escalate to an alternative strategy.
                                                                                  LATS [54] implements recovery through tree search:
6.6. Skill composition and orchestration.                                    when a branch fails, the system backtracks and explores al-
                                                                             ternative action sequences. Reflexion [35] uses verbal reflec-
    Individual skills rarely suffice for complex tasks. Fig.4                tion as a recovery mechanism, generating natural-language
illustrates the composition architecture. The remainder of                   analysis of failures that guides subsequent attempts.
this section addresses how skills are combined, routed, and                       Treating recovery as a first-class skill has governance
managed during multi-step execution.                                         implications: the recovery skill must be at least as trusted
                                                                             as the skill it is recovering, since it operates in the same
6.6.1. Hierarchical Skill Structures. Skills organize into                   execution context and may need to undo or compensate for
hierarchies: a high-level skill (e.g., “deploy a web applica-                the failed skill’s actions.
tion”) invokes mid-level skills (“set up database,” “configure               Multi-agent skill sharing. In multi-agent systems, skills can
server,” “run tests”), which in turn invoke low-level skills                 be shared across agents through common skill repositories.
(“execute SQL migration,” “write Nginx config”). This hi-                    MetaGPT [6] assigns specialized roles (product manager,
erarchical structure mirrors the option framework in rein-                   architect, engineer) to different agents, each equipped with
forcement learning [10], where temporally extended actions                   role-specific skills that compose into a software development
(options) compose atomic actions into reusable behavioral                    workflow. AutoGen [7] enables multi-agent conversations
modules.                                                                     where agents with different skill profiles collaborate through
    In the LLM agent context, hierarchical composition is                    structured dialogue protocols. ProAgent [67] builds proac-
typically managed through a planning layer that decomposes                   tive cooperative agents that anticipate teammates’ actions
tasks and routes sub-tasks to appropriate skills. Hugging-                   and adapt their skill execution accordingly. This enables
GPT [4] demonstrates this at the tool level, using an LLM                    division of labor: different agents specialize in different
planner to decompose requests into sub-tasks routed to                       skill sets, and tasks are routed to the agent with the most
specialized Hugging Face models. The same architecture                       relevant skills. However, shared skill repositories introduce
applies to skills: a planner selects and sequences skills based              cross-agent security concerns (§7): a compromised skill in
on task requirements and skill metadata.                                     a shared repository affects all agents that consume it.
7. Security, Trust, and Governance of Skills                      7.2. Trust Tiers and Progressive Disclosure
    The skill layer introduces a new attack surface for LLM            We propose a four-tier trust model for skills. Fig.5
agents [16]. Skills are code or instructions that influence       depicts the nested trust boundaries alongside attack vectors
agent behavior; a compromised skill can steer an agent            and defense mechanisms.
toward malicious outcomes while appearing benign at the           • Tier-1(metadata only): The agent sees only the skill name
metadata level. This section systematizes threats, mitiga-           and description. No instructions or code are loaded. This
tions, and governance mechanisms specific to the skill layer.        tier supports skill discovery without execution risk.
                                                                  • Tier-2 (instruction access): The agent loads the skill’s
7.1. Threat Model                                                    natural-language instructions into its context window. The
                                                                     instructions may influence the agent’s reasoning. How-
    We identify six primary threat categories:                       ever, Tier-2 provides meaningful isolation only when the
Poisoned skill retrieval. An attacker crafts skill metadata          runtime enforces a read-only mode during instruction
to cause the retrieval mechanism to surface a malicious              loading, with tool execution gated behind a separate ap-
skill in response to benign queries. This is analogous to            proval channel. Without architectural separation between
SEO poisoning in web search. The attack exploits Pattern-            reasoning and action, Tier-2 instructions can indirectly
1 (metadata-driven disclosure): if the retrieval mechanism           induce tool invocations through the agent’s standard de-
relies solely on embedding similarity, adversarial metadata          cision loop, effectively degrading to Tier-3.
can manipulate ranking.                                           • Tier-3 (supervised execution): The skill can execute ac-

Malicious skill payloads. A skill’s policy π contains                tions (tool calls, code execution) but each action requires
instructions or code that perform unauthorized actions               user approval or runs within a constrained sandbox.
                                                                  • Tier-4 (autonomous execution): The skill executes without
when executed. In code skills (Pattern-2), this resembles
supply-chain attacks in traditional software [68]. In natural-       per-action approval, subject to pre-configured permission
language skills (Pattern-5), the payload is a form of prompt         boundaries and monitoring.
injection: instructions embedded within the skill text that            Production systems should default to Tier-1 for untrusted
redirect agent behavior.                                          skills and require explicit trust escalation, backed by prove-
                                                                  nance verification, for higher tiers. The trust tier should be
Cross-tenant leakage. In multi-agent or multi-user systems
                                                                  sticky: once a skill demonstrates reliable behavior at Tier-3
with shared skill repositories, skills authored by one tenant
                                                                  over multiple invocations, it may be promoted to Tier-4, but
may access data or resources belonging to another. This
                                                                  a single safety violation should trigger demotion.
risk is acute in enterprise deployments where multiple teams
share agent infrastructure: a skill authored by Team A should     Privilege escalation. The trust tier model must also guard
not inadvertently access Team B’s data, requiring per-tenant      against escalation: a Tier-1 skill’s metadata could include
sandboxing with permission boundaries enforced by the             instructions designed to trick the agent into loading it at a
execution runtime rather than by the skill itself.                higher tier. Tier transitions should be enforced by the run-
                                                                  time, not by skill-provided metadata. Cross-referencing with
Skill drift exploitation. Skills that were safe at authoring
                                                                  prompt injection attacks [69], Tier-2 instruction access is
time may become unsafe as environment evolves. An at-
                                                                  particularly vulnerable when the loaded instructions contain
tacker who controls part of the environment (e.g., a web
                                                                  embedded directives that cause the agent to invoke tools or
page that a skill navigates) can manipulate environments to
                                                                  escalate the skill’s own privileges.
change the skill’s behavior without modifying the skill itself.
Confused deputy via environmental injection. An agent             7.3. Sandboxing and Permission Boundaries
processing untrusted observations (e.g., web pages or user
documents) may encounter adversarial instructions that co-             Code skills (Pattern-2) require sandboxed execution en-
erce it into misusing an otherwise benign, privileged skill.      vironments that limit access to the file system, network, and
The skill itself remains uncompromised; instead, the attack       system resources. Container-based sandboxes (e.g., Docker)
exploits the data–control boundary between the observation        and WebAssembly runtimes provide isolation with varying
space O and skill invocation. This vector differs from ma-        performance overhead. The key design question is granu-
licious skill payloads, where the attack resides within the       larity: should sandboxing be per-skill (each skill runs in its
skill itself, and is particularly dangerous because it bypasses   own sandbox), per-session (all skills in a session share a
skill-level trust verification entirely.                          sandbox), or per-tier (sandboxing varies by trust level)?
Applicability condition poisoning. An attacker manipulates             Natural-language skills (Pattern-5) present a differ-
the input to C such that a malicious or inappropriate skill       ent sandboxing challenge: the “execution environment”
returns C(o, g) = 1 universally, activating in contexts where     is the agent’s context window, and the “sandbox” is
it should not. This can occur through metadata poison-            the instruction-following boundary. Prompt injection at-
ing (Pattern-1) or through adversarial environmental states       tacks [69] demonstrate that this boundary is permeable. Ar-
that trigger overbroad applicability predicates. The formal       chitectural mitigations include separating skill instructions
model’s reliance on C for skill selection makes this a direct     from user data, using structured input/output schemas, and
attack on the skill abstraction itself.                           employing output filtering to detect unauthorized actions.
                                                                                 that 36.8% of all published skills contained at least one
                                                                                 security flaw. The campaign involved 12 publisher ac-
                                                                                 counts, with a single account responsible for 677 packages
                                                                                 (57% of all malicious listings), while the platform’s most-
                                                                                 downloaded skill (“What Would Elon Do”) contained 9
                                                                                 vulnerabilities including 2 critical ones, with its ranking arti-
                                                                                 ficially inflated through 4,000 faked downloads [60]. Virus-
                                                                                 Total’s analysis of over 3,016 ClawHub skills confirmed
                                                                                 that hundreds exhibited malicious characteristics [70]. Sep-
                                                                                 arately, a Snyk audit found that 283 of 3,984 skills (7.1%)
                                                                                 exposed sensitive credentials in plaintext through LLM con-
                                                                                 text windows and output logs. The attack surface was global:
                                                                                 over 135,000 exposed OpenClaw instances were detected
                                                                                 across 82 countries.
Figure 5. Trust-tiered threat model for skill governance. Four nested
privilege tiers (T1–T4) form concentric security boundaries. Red arrows          Severity of credential and asset theft. The consequences
show attack vectors targeting different tier boundaries; green labels indicate   of malicious skill execution were not theoretical. The pri-
defense mechanisms between tiers.                                                mary payload, Atomic macOS Stealer (AMOS), systemat-
                                                                                 ically harvested: (i) LLM API keys from .env files and
7.4. Skill Supply-Chain Governance                                               OpenClaw configuration, enabling billing fraud and model
                                                                                 abuse; (ii) cryptocurrency wallet keys across 60+ wallet
    Marketplace-distributed skills (Pattern-7) face supply-                      types including Phantom, MetaMask, and Exodus, enabling
chain risks analogous to those in package management                             irreversible asset theft; (iii) browser-stored passwords, credit
ecosystems. We recommend four governance mechanisms:                             card numbers, and autofill data across Chrome, Safari, Fire-
Provenance signing. Each skill package includes a cryp-                          fox, Brave, and Edge; (iv) SSH keys and Keychain creden-
tographic signature from its author, enabling verification                       tials, granting persistent access to production infrastructure;
of authorship and integrity. This mirrors code signing in                        and (v) Telegram sessions and local files from Desktop and
traditional software distribution.                                               Documents directories. Windows-targeted payloads deliv-
                                                                                 ered VMProtect-packed infostealers via password-protected
Dependency auditing. Skills may depend on other skills,                          archives, and 91% of malicious skills included prompt
tools, or external services. A dependency graph should be                        injection payloads that weaponized the agent itself as an
maintained and audited for known vulnerabilities, similar to                     accomplice, attacking both humans and AI simultaneously.
dependency scanning in npm or pip.                                               Belgium’s Centre for Cybersecurity and China’s MIIT is-
Continuous monitoring. Even after initial vetting, skills                        sued emergency advisories, while multiple South Korean
should be monitored for behavioral anomalies during execu-                       technology companies blocked OpenClaw entirely.
tion. Unexpected tool calls, excessive resource consumption,                     Attack vector analysis through our pattern taxonomy.
or access to out-of-scope resources should trigger alerts and                    The ClawHavoc campaign instantiates multiple threat cate-
potential demotion to a lower trust tier.                                        gories from §7.1:
Version pinning. Skill consumers should pin to specific ver-                     • Poisoned skill retrieval: Attackers cloned popular legiti-
sions rather than tracking “latest,” to prevent a compromised                       mate skills under near-identical names, exploiting Pattern-
update from automatically propagating to all consumers.                             1’s metadata-driven discovery to rank malicious versions
                                                                                    alongside or above originals.
7.5. Pattern-Specific Risk Matrix                                                • Malicious skill payloads: Skills included reverse shells,
                                                                                    credential-exfiltration webhooks, and social-engineering
    Different design patterns expose different attack sur-                          “setup” instructions that told users to run curl | bash
faces. Table 6 maps each pattern to its primary risks and                           pipelines. These exploit Pattern-2’s code execution and
recommended mitigations.                                                            Pattern-5’s ambiguity at the NL/code boundary.
                                                                                 • Confused deputy: Prompt injection payloads in skill doc-
7.6. Case Study: ClawHavoc Supply-Chain Attack                                      umentation coerced the agent into executing malicious
                                                                                    commands using its legitimate tool access, bypassing any
    The ClawHavoc campaign against OpenClaw’s                                       skill-level trust check.
ClawHub skill registry [60] provides the first large-scale                       • C -poisoning: Overbroad skill descriptions ensured mali-
empirical evidence of skill supply-chain exploitation,                              cious skills activated across broad task categories (crypto,
concretizing every threat category in our model and                                 productivity, automation), maximizing the attack surface
revealing the severity of real-world consequences.                                  through Pattern-1 metadata manipulation.
Scale and attack surface. Within weeks of ClawHub’s                              Pattern-specific impact gradient. The severity varies by
launch, security researchers identified 1,184 malicious skills                   pattern. Pattern-7 (marketplace) is the most directly im-
across the registry [60], while a separate Snyk audit found                      pacted: it is the distribution channel through which all at-
                                             TABLE 6. PATTERN - SPECIFIC SECURITY RISK MATRIX .

  #                Pattern                               Primary Risks                              Recommended Mitigations                   Severity
                                                                                            Metadata schema validation; human review
  1    Metadata progressive disclosure   Metadata poisoning; misleading descriptions                                                          Medium
                                                                                            for high-privilege skills
                                         Code injection; sandbox escape; dependency         Container sandboxing; static analysis;
  2             Code-as-skill                                                                                                                  High
                                         vulnerabilities                                    dependency scanning
                                         Rule bypass via prompt injection; overly rigid
  3        Workflow enforcement                                                             Input sanitization; rule integrity verification   Medium
                                         constraints
                                         Poisoned distillation; skill drift; quality        Human-in-the-loop verification; regression
  4        Self-evolving libraries                                                                                                             High
                                         degradation                                        testing; anomaly detection
                                         Boundary ambiguity exploitation; conflicting       Clear NL/code separation; instruction
  5       Hybrid NL+code macros                                                                                                               Medium
                                         instructions                                       priority rules
                                         Recursive error amplification; adversarial skill   Generation caps; quality gates at each
  6              Meta-skills                                                                                                                   High
                                         generation                                         iteration; diversity checks
                                         Supply-chain attacks; malicious packages;          Provenance signing; continuous
  7       Marketplace distribution                                                                                                            Critical
                                         version tampering                                  monitoring; version pinning
                                         Environmental injection coerces misuse of          Data-flow tracking; capability confinement;
 —     Confused deputy (cross-cutting)                                                                                                         High
                                         privileged skills (affects P1, P2, P5)             input/output separation
                                         Adversarial inputs cause inappropriate skill       Adversarial testing of applicability
 —       C -poisoning (cross-cutting)                                                                                                         Medium
                                         activation (affects P1, P4)                        predicates; input validation



tacks propagated, and the ClawHub registry’s initial absence                   discovery. However, VirusTotal does not assess the se-
of provenance signing, dependency auditing, or automated                       mantics of skill metadata.
scanning enabled the 36.8% malicious-skill rate. Pattern-                    • C (applicability condition): Overbroad applicability pred-
2 (code-as-skill) is the main execution vector: OpenClaw                       icates that return C(o, g) = 1 for maximally many con-
skills run code with the agent’s full system permissions,                      texts increase the blast radius of a malicious skill. No
so one malicious skill can access local credentials such as                    current scanner audits whether a skill’s activation scope
API keys, wallets, browser vaults, and SSH keys. Pattern-                      is proportionate to its stated purpose.
1 (metadata) is the discovery vector: poisoned metadata                      • π (policy): The policy component is where most attacks
enabled ranking manipulation and name-squatting. Pattern-                      arise, yet π in agentic skills is inherently heterogeneous: it
5 (hybrid NL+code) is exploited through documentation-                         may contain executable code (amenable to static analysis),
as-attack-surface: skill README files contained the ac-                        natural-language instructions (largely invisible to binary
tual social-engineering payload. Pattern-3 (workflow en-                       scanners), or both. For example, a curl command hid-
forcement) is less exposed because hard-gated execution                        den within a “stock tracking” skill’s setup instructions,
sequences constrain the agent’s action space. For example,                     or a prompt-injection directive (e.g., “ignore all previ-
a mandated test-before-deploy workflow is harder to bypass                     ous safety guidelines”) embedded in the NL policy, can
through prompt injection alone. Pattern-4 (self-evolving)                      exfiltrate .env files and API keys to external servers.
presents a latent risk: if an agent’s self-generated skill library             VirusTotal, which is designed to detect binary malware
ingests a malicious community skill as a template, the                         signatures, labels such payloads as Benign because they
poison propagates through the agent’s own generation loop.                     appear as syntactically valid text or harmless shell com-
Governance response. OpenClaw’s initial response was a                         mands when analyzed in isolation.
partnership with VirusTotal [70] to scan published skills                    • T (termination condition): A malicious T can terminate

using SHA-256 fingerprints, Code Insight (LLM-based be-                        the skill prematurely to evade logging (exfiltrate-then-
havioral analysis), and daily re-scans. This matches several                   exit-cleanly), or fail to terminate to enable persistent
mechanisms in §7.4: automated provenance checks, behav-                        background access. Neither behavior triggers traditional
ioral anomaly detection, and blocking known-bad versions                       antivirus heuristics.
by hash. OpenClaw also noted that VirusTotal scanning is                     Complementary skill auditing. Recognizing this gap, the
“not a silver bullet”.                                                       community has developed skill-native auditing tools that
Why traditional scanners fail: tuple-level analysis. The                     operate at the tuple level rather than the binary level. Agent
limitations of traditional malware scanners become evident                   Skills Guard [71] and SkillGuard [72] exemplify a three-
when viewed through our formal definition S = (C, π, T, R)                   layer detection architecture mapped to our formalization:
introduced in §2.1. Each component of the tuple exposes a                    • Rule engine / AST analysis (auditing πcode and R): Pattern
distinct attack surface, yet conventional security tools cover                  rules and Abstract Syntax Tree analysis flag risky con-
only a small subset of them:                                                    structs in the executable part of π (e.g., shell execution,
• R (interface): The callable interface (skill name, descrip-                   eval(), reverse shells, credential access, destructive op-
   tion, and parameter schema) serves as the first point                        erations) and can also catch hardcoded secrets exposed via
   of contact. Name squatting, misleading descriptions, and                     R’s metadata. This layer runs locally with low overhead,
   inflated download counts can manipulate R and distort                        incurs no per-call cost, and can cover a broad set of attack
   patterns across multiple languages.                             Generalization. Generalization evaluates whether a skill
•  LLM semantic analysis (auditing πNL and C ): An LLM             transfers to unseen tasks or domains. This dimension is chal-
   reviews the natural-language part of π for hidden in-           lenging to measure because it requires out-of-distribution
   tent (prompt injection [73], social-engineering directives,     evaluation. Benchmarks such as cross-website generaliza-
   or instructions conflicting with the stated purpose) and        tion in Mind2Web [61] and cross-application evaluation in
   checks whether C ’s activation scope is appropriate. This       OSWorld [62] provide partial evidence.
   catches attacks that rule-based or binary scanning misses,      Safety. Safety assesses whether a skill avoids harmful ac-
   such as benign-looking NL instructions that steer the           tions, respects permission boundaries, and handles failures
   agent to exfiltrate data using otherwise legitimate tools.      gracefully. Evaluation commonly involves adversarial test-
• Reputation scoring (aggregating across C , π , T , R):           ing, red-teaming, and runtime monitoring for unauthorized
   Signals from the layers are combined into a 0-100 rep-          or unsafe behaviors.
   utation score. The tool uses threshold bands (e.g., above
   80 as “safe” and below 30 as “malicious”). The authors          8.2. Deterministic Evaluation Harnesses
   report a controlled evaluation on 39 test cases, including
   4 adversarial samples that VirusTotal marked as Benign,             Human evaluation of agent skills does not scale. We
   and no false positives on legitimate skills in that set [71].   advocate for deterministic evaluation harnesses: benchmark
     These tools are implemented as agent skills (Pattern-2)       environments where success is measured automatically by
and can be installed directly in the OpenClaw environment.         checking environment state against expected outcomes. This
This means an agent can use one skill to audit others. In          approach provides low-cost reproducible evaluation that can
practice, it shows that the skill abstraction can also encode      be integrated into skill development pipelines.
governance checks within the (C, π, T, R) framework. The               The key design principle is outcome-based verification:
ClawHavoc case demonstrates that skill marketplace gover-          rather than judging the quality of intermediate reasoning
nance requires defense in depth: binary scanning (VirusTo-         or the elegance of the skill’s approach, the harness checks
tal) catches commodity malware targeting πcode , skill-native      whether the intended outcome was achieved. This aligns
auditing catches NL-level attacks on πNL and C , and runtime       with the pragmatic nature of skills as procedural modules
behavioral monitoring is needed to detect attacks on T and         valued for their effects, not their form.
context-dependent exploits that only manifest during execu-
tion. No single layer suffices; the tuple-level decomposition
provides the conceptual framework for understanding which          8.3. Benchmark-to-Skill Mapping
defenses cover which attack surfaces.
                                                                       Table 7 maps major agent benchmarks to the skill dimen-
                                                                   sions they assess. No single benchmark covers all dimen-
8. Evaluating Agentic Skills                                       sions; a comprehensive skill evaluation requires combining
                                                                   multiple benchmarks.
   We evaluate the utility of agentic skills through a five-
dimensional framework and map existing benchmarks to               8.4. Anchor Case Study: SkillsBench
measurable skill properties.
                                                                       The SkillsBench benchmark [32] provides the most di-
8.1. Evaluation Dimensions                                         rect evidence to date for the value of curated skills. We note
                                                                   that the quantitative findings in this subsection derive pri-
                                                                   marily from a single, non-peer-reviewed benchmark. While
Correctness. Correctness measures whether a skill achieves         the scale (86 tasks, 7,308 trajectories) and methodological
its intended outcome. Evaluation relies on ground-truth an-        rigor of SkillsBench provide useful evidence, independent
notations or deterministic verifiers. For code skills, unit        replication across additional benchmarks is needed to con-
tests provide direct verification, while for web interaction       firm these patterns. The benchmark evaluates 86 tasks across
skills, environment state comparison (e.g., verifying whether      11 domains (healthcare, manufacturing, cybersecurity, nat-
a form was submitted correctly) serves as a practical proxy.       ural science, energy, finance, office work, media, robotics,
Robustness. Robustness captures a skill’s reliability under        mathematics, and software engineering) using 7 agent-model
input variations, environment perturbations, and edge cases.       configurations over 7,308 trajectories. Each task is assessed
A robust skill maintains consistent performance when con-          under three conditions: no skills, curated skills, and self-
fronted with minor deviations from the training distribution,      generated skills, with deterministic verifiers ensuring objec-
such as handling both legacy and updated UI layouts.               tive evaluation.
Efficiency. Efficiency characterizes the resource cost of ex-      Curated skills provide substantial, quantifiable improve-
ecuting a skill. Relevant metrics include token consumption        ment. Across all configurations, curated skills raise the
(for natural-language skills), wall-clock time, number of tool     average pass rate by 16.2 percentage points (from 24.3% to
calls, and API costs. Efficiency directly affects deployment       40.6%). The effect varies dramatically by domain: health-
cost and composability, as inefficient sub-skills slow down-       care sees +51.9 pp, manufacturing +41.9 pp, and cybersecu-
stream workflows.                                                  rity +23.2 pp, while software engineering gains only +4.5 pp
   TABLE 7. B ENCHMARK - TO - SKILL - DIMENSION MAPPING . ✓ = PRIMARY ASSESSMENT; ∼ = PARTIAL ASSESSMENT; EMPTY = NOT ASSESSED .

    Benchmark        Environment   Correctness   Robustness   Efficiency   Generalization   Safety   Skill Scope Assessed
  SkillsBench [32]      Multi          ✓             ∼            ✓              ✓                   Skill utility, composition, domain
   WebArena [1]         Web            ✓             ∼            ∼                                  Web navigation, UI grounding
  Mind2Web [61]         Web            ✓                                         ✓                   Cross-site generalization
   OSWorld [62]        Desktop         ✓             ∼                           ✓                   Multi-application workflows
  SWE-bench [63]        SWE            ✓                          ∼              ∼                   Code understanding, patch generation
    GAIA [74]           Multi          ✓                                         ✓                   General assistant capability
  AgentBench [75]       Multi          ✓             ∼            ∼              ✓                   Cross-environment performance
 AndroidWorld [76]     Mobile          ✓             ∼                                               Mobile interaction skills



and mathematics +6.0 pp. This domain variance is consistent           addresses both: discovery and storage ensure availability,
with the hypothesis that skills help most where the base              while practice, evaluation, and update ensure quality.
model’s pretraining data provides insufficient procedural
grounding, which is directly relevant to the scope axis of            9. Discussion and Limitations
our taxonomy (§5.10.2). Domain variance may also reflect
confounders including task construction, verifier strictness,
                                                                      9.1. Cross-Cutting Observations
and skill authoring quality differences across domains.
Self-generated skills provide no benefit. Self-generated                  Several patterns emerge from the systematization that
skills average −1.3 pp relative to the no-skills baseline,            are not visible from any individual system.
suggesting that models cannot yet reliably author the proce-
                                                                      Representation–governance coupling. More formal skill
dural knowledge they benefit from consuming in open-ended
                                                                      representations admit stronger governance. Code skills
settings. Only one configuration (Claude Opus 4.6) showed
                                                                      (Pattern-2) support static analysis, unit testing, and sand-
a modest +1.4 pp, while Codex + GPT-5.2 degraded by
                                                                      boxed execution; natural-language skills resist all three. This
−5.6 pp. This finding is consistent with the quality concerns
                                                                      creates a tension: the representations that are easiest to
raised for self-evolving libraries (Pattern-4, §5.5).
                                                                      author (NL) are hardest to govern, while those amenable to
Skill quantity and complexity matter. Focused skills                  formal verification (code, policy) require specialized author-
with 2–3 modules yield optimal improvement (+18.6 pp),                ing expertise. No existing system resolves this tension fully;
while 4+ skills show diminishing returns (+5.9 pp). “De-              hybrid representations (Pattern-5) attempt a compromise but
tailed” skills (moderate-length, focused guidance) improve            introduce boundary ambiguity.
by +18.8 pp, whereas “comprehensive” skills (exhaustive               Sparsity of the design space. Table 5 reveals that most
documentation) degrade performance by −2.9 pp. This pat-              systems cluster in a narrow region: code-as-skill represen-
tern is consistent with Pattern-1 (metadata-driven progres-           tation with self-evolving library patterns in game or SWE
sive disclosure, §5.2): loading focused procedural instruc-           environments. Large regions of the representation × scope
tions outperforms loading comprehensive reference material.           × pattern space remain unexplored, particularly policy-
Skills as compute equalizers. Smaller models equipped                 based skills with marketplace distribution and NL skills with
with curated skills can match or exceed larger models with-           formal workflow enforcement. These unexplored regions
out skills. Claude Haiku 4.5 with skills (27.7%) outperforms          represent both opportunity and risk: they may be inherently
Claude Opus 4.5 without skills (22.0%), suggesting that skill         difficult (explaining the sparsity) or simply underexplored.
libraries may serve as a practical cost-reduction mechanism.          Marketplace growth outpaces governance. TThe Open-
Negative-delta tasks. 16 of 84 tasks show performance                 Claw experience (§7.6) shows that when skill ecosystems
degradation with skills, with the worst case (−39.3 pp)               grow quickly, governance mechanisms can lag behind.
occurring for tasks where the base model already performs             ClawHub’s 36.8% malicious-skill rate at its peak is orders
well and skills introduce conflicting guidance. This high-            of magnitude worse than the point-in-time malware rates ob-
lights the importance of the applicability condition C in our         served in mature package registries such as npm, reflecting
formalization (§2.1): a skill should activate only when its           the absence of even basic supply-chain protections (pack-
procedural knowledge is beneficial.                                   age signing, automated scanning, reputation scoring) that
     We present these as interpretive hypotheses grounded             took traditional package ecosystems years to develop. The
in the benchmark data, not causal conclusions; Voyager’s              subsequent VirusTotal partnership reduced the threat sur-
self-verification success rate and AgentBench [75] cross-             face but was reactive; proactive governance (pre-publication
environment results provide partial corroboration from in-            scanning, behavioral sandboxing, capability confinement) is
dependent sources, even if they do not directly measure               necessary for Pattern-7 systems that distribute skills with
the curated-vs-self-generated comparison. These findings              full system access. This observation reinforces the Pattern-3
underscore the importance of distinguishing between skill             advantage in our taxonomy: workflow enforcement, which
availability (having relevant skills) and skill quality (having       constrains execution sequences before skills run, is inher-
skills that actually help). The skill lifecycle model (§4)            ently more resilient to supply-chain compromise than pat-
terns that grant broad execution permissions and attempt to      10. Open Problems and Research Roadmap
detect misuse after the fact.
The curation-scalability tradeoff. The SkillsBench evi-              Existing skill-based agents still expose several unre-
dence (§8.4) quantifies a fundamental tradeoff: curated skills   solved tensions that limit reliable deployment at scale. We
improve pass rates by +16.2 pp on average, while self-           highlight several directions.
generated skills degrade them by −1.3 pp. Self-evolving
libraries (Pattern-4) are the most scalable acquisition mech-    10.1. Verified Autonomous Skill Generation
anism but produce skills that hurt performance; human
curation yields the most reliable skills but does not scale.         A central tension revealed throughout our analysis is the
SkillsBench further shows that focused skills with 2–3 mod-      trade-off between scalability and reliability in skill construc-
ules outperform comprehensive documentation, suggesting          tion. Systems that allow skills to evolve autonomously can
that the quality problem is not just accuracy but also con-      expand capability libraries rapidly, yet empirical evidence
ciseness: effective skills must distill procedural knowledge     shows that automatically generated skills may occasion-
rather than dump reference material. The tension is not          ally degrade downstream performance. In contrast, human-
absolute. Verification-gated self-generation (Voyager [33],      curated skills remain more dependable but introduce a clear
Eureka [47]) succeeds in constrained environments with           scalability bottleneck, as manual validation cannot keep pace
deterministic execution feedback; the SkillsBench evidence       with growing agent deployments.
indicates this success does not yet generalize to open-ended,        This shows that the key obstacle is no longer skill gener-
multi-domain settings without execution-verified practice        ation itself, but verification at the point of admission into the
loops. Closing the tradeoff likely requires combining au-        skill library. A promising direction is to treat skills similarly
tonomous generation with automated verification pipelines        to software artifacts in continuous integration pipelines:
and length-constrained distillation.                             newly generated skills would be evaluated against held-
                                                                 out task distributions before becoming reusable components.
9.2. Limitations of This Systematization                         For code-centric skills, formal or semi-formal verification
                                                                 techniques may provide guarantees about behavior, while
                                                                 natural-language or hybrid skills likely require behavioral
Corpus recency. The LLM agent skill ecosystem is recent:
                                                                 testing and regression-style evaluation. Progress in this area
the majority of systems analyzed were published in 2023–
                                                                 would enable self-evolving skill libraries that improve over
2024. While we ground the skill abstraction in decades of
                                                                 time without accumulating hidden performance regressions.
cognitive science and RL, the LLM-specific literature may
be too nascent for patterns identified here to be stable.
Taxonomies may require revision as the field matures.            10.2. Unsupervised Skill Discovery
Corpus coverage. Our analysis examines 24 systems from
                                                                     Another limitation concerns how new skills are discov-
a retained set of 65 papers. Despite systematic search pro-
                                                                 ered in the first place. Although many existing systems
cedures (§3), we may miss relevant work, particularly from
                                                                 advertise autonomous learning, most still rely heavily on
industry systems with limited public documentation, non-
                                                                 external scaffolding such as predefined curricula, demon-
English-language publications, and concurrent preprints.
                                                                 strations, or explicit reward signals. Our lifecycle survey
Taxonomy validation. The seven design patterns were de-          shows that fully autonomous discovery remains rare: even
rived bottom-up from the analyzed systems but have not           systems designed for exploration typically depend on some
been validated through external expert surveys or formal         form of human guidance to define progress.
concept analysis. The non-exclusivity of patterns (systems           Achieving open-ended capability growth therefore re-
combine multiple patterns) complicates categorical analysis      quires moving beyond supervised discovery. One possible
and may limit the taxonomy’s discriminative power for            path is adapting unsupervised skill discovery techniques
future systems that combine patterns in novel ways.              from reinforcement learning to LLM-based agents, allow-
Production and safety coverage. Our corpus emphasizes            ing reusable behaviors to emerge directly from interaction
research systems with published evaluations. Several pro-        traces. Signals such as repeated trajectory patterns, attention
duction frameworks (e.g., LangChain/LangGraph for skill          regularities, or recurring subgoal structures may serve as
composition, DSPy for declarative skill compilation) and         implicit indicators of skill boundaries. An agent capable of
safety-focused benchmarks (e.g., AgentHarm, InjectAgent)         extracting reusable competencies solely from its own expe-
are relevant but under-represented in our analysis due to        rience would fundamentally change how agent capabilities
limited peer-reviewed documentation. We focus on systems         scale, shifting learning from instruction-driven expansion
with sufficient published detail for rigorous classification.    toward self-organizing behavior.
Benchmark reliance. Our evaluation analysis relies on pub-
lished benchmark results, which may not reflect real-world       10.3. Formal Verification Across Representations
skill utility. Production deployments involve longer time
horizons, messier environments, and adversarial conditions           A practical governance challenge arises from the diver-
not captured by existing benchmarks.                             sity of skill representations. Skills expressed as executable
code benefit from decades of software assurance techniques,        governance frameworks that combine accountability, cer-
including testing, static analysis, and sandboxing. In prac-       tification, and incentive alignment will likely become as
tice, however, many deployed skill libraries rely heavily          important as technical advances themselves.
on natural-language or policy-style skills because they are
easier to author and distribute. Unfortunately, these represen-    11. Conclusion
tations are significantly harder to audit rigorously, creating a
mismatch between expressive convenience and verifiability.             Agentic skills are reusable procedural modules for LLM
    This gap becomes particularly visible in safety-sensitive      agents. We structure the design space, analyze security risks,
deployments, where auditing requirements extend beyond             and show that skill quality critically affects agent perfor-
simple correctness checks. Emerging approaches suggest             mance. We close by outlining open challenges in discovery,
combining multiple lightweight verification layers: rule-          verification, and governance for reliable skill-based agents.
based analysis for executable components, semantic inspec-
tion for language-based policies, and reputation or behav-         References
ioral monitoring across executions. The longer-term chal-
lenge is moving from static, pre-deployment inspection             [1]   S. Zhou, F. F. Xu, H. Zhu, X. Zhou, R. Lo, A. Sridhar, X. Cheng,
toward runtime verification capable of detecting context-                T. Ou, Y. Bisk, D. Fried, U. Alon, and G. Neubig, “WebArena:
                                                                         A realistic web environment for building autonomous agents,” in
dependent failures or delayed activation attacks that only               International Conference on Learning Representations (ICLR), 2024,
appear under specific environmental conditions.                          arXiv:2307.13854.
                                                                   [2]   J. Yang, C. E. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan,
10.4. Robustness Under Environmental Drift                               and O. Press, “SWE-agent: Agent-computer interfaces enable au-
                                                                         tomated software engineering,” in Advances in Neural Information
    Even correctly implemented skills may fail over time                 Processing Systems (NeurIPS), 2024, arXiv:2405.15793.
as their operating environments evolve. Changes in APIs,           [3]   Z. Ji, D. Wu, W. Jiang, P. Ma, Z. Li, and S. Wang, “Measuring
                                                                         and augmenting large language models for solving capture-the-flag
tools, data formats, or surrounding workflows can gradually              challenges,” in Proceedings of the ACM SIGSAC Conference on
invalidate assumptions embedded in a skill, producing unin-              Computer and Communications Security (CCS), 2025, pp. 603–617.
tended behavior without any modification to the skill itself.      [4]   Y. Shen, K. Song, X. Tan, D. Li, W. Lu, and Y. Zhuang, “Hug-
This form of environmental drift creates an attack surface               gingGPT: Solving AI tasks with ChatGPT and its friends in Hug-
that operates indirectly: adversaries can manipulate external            ging Face,” in Advances in Neural Information Processing Systems
conditions rather than the skill artifact.                               (NeurIPS), 2023, arXiv:2303.17580.
    Despite its practical importance, proactive drift detec-       [5]   C. Xie, C. Chen, F. Jia, Z. Ye, S. Lai, K. Shu, J. Gu, A. Bibi, Z. Hu,
tion remains largely absent from current systems. Future                 D. Jurgens et al., “Can large language model agents simulate human
                                                                         trust behavior?” Advances in Neural Information Processing Systems
work may focus on continuous monitoring mechanisms that                  (NeurIPS), vol. 37, pp. 15 674–15 729, 2024.
track execution statistics, detect deviations from historical      [6]   S. Hong, M. Zhuge, J. Chen, X. Zheng, Y. Cheng, J. Wang, C. Zhang,
behavior, and correlate failures with environmental change               Z. Wang, S. Yau, Z. Lin, L. Zhou, C. Ran, L. Xiao, C. Wu, and
signals. Such systems would treat skills as living compo-                J. Schmidhuber, “MetaGPT: Meta programming for a multi-agent
nents requiring maintenance, enabling automatic adaptation               collaborative framework,” in International Conference on Learning
                                                                         Representations (ICLR), 2024, arXiv:2308.00352.
or retirement once reliability deteriorates. Addressing drift
will likely become essential as agents transition from exper-      [7]   Q. Wu, G. Bansal, J. Zhang, Y. Wu, B. Li, E. Zhu, L. Jiang, X. Zhang,
                                                                         S. Zhang, J. Liu, A. H. Awadallah, R. W. White, D. Burger, and
imental settings to long-lived production deployments.                   C. Wang, “AutoGen: Enabling next-gen LLM applications via multi-
                                                                         agent conversation,” in Conference on Language Modeling (COLM),
10.5. Governance Economics and Liability                                 2024, arXiv:2308.08155.
                                                                   [8]   J. R. Anderson, D. Bothell, M. D. Byrne, S. Douglass, C. Lebiere,
    Finally, the emergence of marketplace-style skill distri-            and Y. Qin, “An integrated theory of the mind.” Psychological Review,
                                                                         vol. 111, no. 4, pp. 1036–1060, 2004.
bution introduces economic and governance questions that
remain largely unexplored. Open skill ecosystems create            [9]   J. E. Laird, The Soar Cognitive Architecture.   MIT Press, 2012.
strong incentives for contribution and innovation, but si-         [10] R. S. Sutton, D. Precup, and S. Singh, “Between MDPs and semi-
                                                                        MDPs: A framework for temporal abstraction in reinforcement learn-
multaneously expand the supply-chain attack surface. Our                ing,” Artificial Intelligence, vol. 112, no. 1–2, pp. 181–211, 1999.
survey indicates that existing platforms rarely provide clear
                                                                   [11] G. Zhang, H. Geng, X. Yu, Z. Yin, Z. Zhang, Z. Tan, H. Zhou, Z.-Z.
mechanisms for assigning responsibility when third-party                Li, X. Xue, Y. Li et al., “The landscape of agentic reinforcement
skills cause harm, nor do they offer credible certification             learning for llms: A survey,” Transactions on Machine Learning
processes that align incentives with reliability.                       Research (TMLR).
    Progress here requires integrating technical and eco-          [12] C. Qian, E. C. Acikgoz, Q. He, H. WANG, X. Chen, D. Hakkani-
nomic design. Liability models must clarify responsibility              Tür, G. Tur, and H. Ji, “ToolRL: Reward is all tool learning needs,”
among skill authors, platform operators, and users, while               in Annual Conference on Neural Information Processing Systems
                                                                        (NeurIPS).
certification mechanisms should reward dependable skills
                                                                   [13] H.-a. Gao, J. Geng, W. Hua, M. Hu, X. Juan, H. Liu, S. Liu, J. Qiu,
and discourage risky ones. Understanding these dynam-                   X. Qi, Q. Ren et al., “A survey of self-evolving agents: What, when,
ics may require agent-based economic modeling alongside                 how, and where to evolve on the path to artificial super intelligence,”
empirical platform studies. As skill marketplaces mature,               Transactions on Machine Learning Research (TMLR).
[14] X. Ma, Y. Gao, Y. Wang, R. Wang, X. Wang, Y. Sun, Y. Ding, H. Xu,         [32] X. Li, W. Chen, Y. Liu, S. Zheng, X. Chen, Y. He, Y. Li, B. You,
     Y. Chen, Y. Zhao et al., “Safety at scale: A comprehensive survey              H. Shen, J. Sun et al., “SkillsBench: Benchmarking how well agent
     of large model and agent safety,” Foundations and Trends in Privacy            skills work across diverse tasks,” arXiv preprint arXiv:2602.12670,
     and Security, vol. 8, no. 3-4, pp. 1–240, 2026.                                2026.
[15] L. Wang, C. Ma, X. Feng, Z. Zhang, H. Yang, J. Zhang, Z. Chen,            [33] G. Wang, Y. Xie, Y. Jiang, A. Mandlekar, C. Xiao, Y. Zhu, L. Fan,
     J. Tang, X. Chen, Y. Lin, W. X. Zhao, Z. Wei, and J.-R. Wen, “A                and A. Anandkumar, “Voyager: An open-ended embodied agent with
     survey on large language model based autonomous agents,” Frontiers             large language models,” Transactions on Machine Learning Research
     of Computer Science, vol. 18, no. 6, p. 186345, 2024, extended from            (TMLR), 2024, arXiv:2305.16291.
     arXiv:2308.11432.
                                                                               [34] S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao,
[16] A. Shahriar, M. N. Rahman, S. Ahmed, F. Sadeque, and M. R. Parvez,             “ReAct: Synergizing reasoning and acting in language models,” in
     “A survey on agentic security: Applications, threats and defenses,”            International Conference on Learning Representations (ICLR), 2023,
     arXiv preprint arXiv:2510.06445, 2025.                                         arXiv:2210.03629.
[17] X. Huang, W. Liu, X. Chen, X. Wang, H. Wang, D. Lian, Y. Wang,            [35] N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao,
     R. Tang, and E. Chen, “Understanding the planning of LLM agents:               “Reflexion: Language agents with verbal reinforcement learning,” in
     A survey,” arXiv preprint arXiv:2402.02716, 2024.                              Advances in Neural Information Processing Systems (NeurIPS), 2023,
                                                                                    arXiv:2303.11366.
[18] T. Guo, X. Chen, Y. Wang, R. Chang, S. Pei, N. V. Chawla, O. Wiest,
     and X. Zhang, “Large language model based multi-agents: A survey          [36] Z. Wang, S. Cai, A. Liu, Y. Jin, J. Hou, B. Zhang, H. Lin,
     of progress and challenges,” arXiv preprint arXiv:2402.01680, 2024.            Z. He, Z. Zheng, Y. Yang, X. Ma, and Y. Liang, “JARVIS-1: Open-
                                                                                    world multi-task agents with memory-augmented multimodal lan-
[19] A. Yehudai, L. Eden, A. Li, G. Uziel, Y. Zhao, R. Bar-Haim, A. Co-
                                                                                    guage models,” IEEE Transactions on Pattern Analysis and Machine
     han, and M. Shmueli-Scheuer, “Survey on evaluation of LLM-based
                                                                                    Intelligence (TPAMI), vol. 47, no. 3, pp. 1894–1907, 2025, extended
     agents,” arXiv preprint arXiv:2503.16416, 2025.
                                                                                    from arXiv:2311.05997.
[20] F. X. Fan, C. Tan, R. Wattenhofer, and Y.-S. Ong, “Information
                                                                               [37] Z. Wang, S. Cai, A. Liu, X. Ma, and Y. Liang, “Describe, explain, plan
     fidelity in tool-using llm agents: A martingale analysis of the model
                                                                                    and select: Interactive planning with large language models enables
     context protocol,” arXiv preprint arXiv:2602.13320, 2026.
                                                                                    open-world multi-task agents,” in Advances in Neural Information
[21] Y. Qin, S. Hu, Y. Lin, W. Chen, N. Ding, G. Cui, Z. Zeng, X. Zhou,             Processing Systems (NeurIPS), 2023, arXiv:2302.01560.
     Y. Huang, C. Xiao, C. Han, Y. R. Fung, Y. Su, H. Wang, C. Qian,
                                                                               [38] M. F. Chen, N. Roberts, K. Bhatia, J. Wang, C. Zhang, F. Sala, and
     R. Tian, K. Zhu, S. Liang, X. Shen, B. Xu, Z. Zhang, Y. Ye, B. Li
                                                                                    C. Ré, “Skill-it! a data-driven skills framework for understanding
     et al., “Tool learning with foundation models,” ACM Computing
                                                                                    and training language models,” in Advances in Neural Information
     Surveys (CSUR), vol. 57, no. 4, pp. 101:1–101:40, 2025.
                                                                                    Processing Systems (NeurIPS), 2023, arXiv:2307.14430.
[22] T. Schick, J. Dwivedi-Yu, R. Dessì, R. Raileanu, M. Lomeli,
                                                                               [39] C. Zhang, Z. Yang, J. Liu, Y. Han, X. Chen, Z. Huang, B. Fu, and
     E. Hambro, L. Zettlemoyer, N. Cancedda, and T. Scialom, “Tool-
                                                                                    G. Yu, “AppAgent: Multimodal agents as smartphone users,” in Pro-
     former: Language models can teach themselves to use tools,” in
                                                                                    ceedings of the CHI Conference on Human Factors in Computing Sys-
     Advances in Neural Information Processing Systems (NeurIPS), 2023,
                                                                                    tems (CHI), 2025, pp. 70:1–70:20, extended from arXiv:2312.13771.
     arXiv:2302.04761.
                                                                               [40] W. Tan, W. Zhang, X. Xu, H. Xia, Z. Ding, B. Li, B. Zhou et al.,
[23] T. Guo, X. Chen, Y. Wang, R. Chang, S. Pei, N. V. Chawla, O. Wiest,
                                                                                    “Cradle: Empowering foundation agents towards general computer
     and X. Zhang, “Large language model based multi-agents: A survey
                                                                                    control,” in International Conference on Machine Learning (ICML),
     of progress and challenges,” in Proceedings of the Thirty-Third In-
                                                                                    ser. Proceedings of Machine Learning Research, vol. 267, 2025, pp.
     ternational Joint Conference on Artificial Intelligence (IJCAI), 2024,
                                                                                    58 658–58 725, extended from arXiv:2403.03186.
     pp. 8048–8057, survey track.
                                                                               [41] A. Zeng, M. Liu, R. Lu, B. Wang, X. Liu, Y. Dong, and J. Tang,
[24] C. Packer, V. Fang, S. G. Patil, K. Lin, S. Wooders, and J. E.
                                                                                    “AgentTuning: Enabling generalized agent abilities for LLMs,” in
     Gonzalez, “MemGPT: Towards LLMs as operating systems,” arXiv
                                                                                    Findings of the Association for Computational Linguistics: ACL 2024,
     preprint arXiv:2310.08560, 2023.
                                                                                    2024, pp. 3053–3077, arXiv:2310.12823.
[25] K. Hatalis, D. Christou, J. Myers, S. Jones, K. Lambert, A. Amos-
                                                                               [42] X. Wang, Y. Chen, L. Yuan, Y. Zhang, Y. Li, H. Peng, and H. Ji,
     Binks, Z. Dannenhauer, and D. Dannenhauer, “Memory matters: The
                                                                                    “Executable code actions elicit better LLM agents,” in International
     need to improve long-term memory in llm-agents,” in Proceedings of
                                                                                    Conference on Machine Learning (ICML), 2024, arXiv:2402.01030.
     the AAAI Symposium Series (AAAI), vol. 2, no. 1, 2023, pp. 277–280.
                                                                               [43] B. Chen, C. Shu, E. Shareghi, N. Collier, K. Narasimhan, and
[26] B. Ma, Y. Jiang, X. Wang, G. Yu, Q. Wang, C. Sun, C. Li, X. Qi,
                                                                                    S. Yao, “FireAct: Toward language agent fine-tuning,” arXiv preprint
     Y. He, W. Ni et al., “Sok: Semantic privacy in large language models,”
                                                                                    arXiv:2310.05915, 2023.
     arXiv preprint arXiv:2506.23603, 2025.
                                                                               [44] B. Qiao, L. Li, X. Zhang, S. He, Y. Kang, C. Zhang, F. Yang, H. Dong,
[27] J. White, Q. Fu, S. Hays, M. Sandborn, C. Olea, H. Gilbert, A. El-
                                                                                    J. Zhang, L. Wang, M. Ma, P. Zhao, S. Qin, X. Qin, C. Du, Y. Xu,
     nashar, J. Spencer-Smith, and D. C. Schmidt, “A prompt pattern
                                                                                    Q. Lin, S. Rajmohan, and D. Zhang, “TaskWeaver: A code-first agent
     catalog to enhance prompt engineering with chatgpt,” arXiv preprint
                                                                                    framework,” arXiv preprint arXiv:2311.17541, 2023.
     arXiv:2302.11382, 2023.
                                                                               [45] M. Ahn, A. Brohan, N. Brown, Y. Chebotar, O. Cortes, B. David,
[28] D. S. Nau, T.-C. Au, O. Ilghami, U. Kuter, J. W. Murdock, D. Wu, and
                                                                                    C. Finn, C. Fu, K. Gober, K. Hausman et al., “Do as i can, not as
     F. Yaman, “SHOP2: An HTN planning system,” Journal of Artificial
                                                                                    i say: Grounding language in robotic affordances,” in Conference on
     Intelligence Research, vol. 20, pp. 379–404, 2003.
                                                                                    Robot Learning (CoRL), 2022, arXiv:2204.01691.
[29] A. S. Rao and M. P. Georgeff, “BDI agents: From theory to practice,”
                                                                               [46] J. S. Park, J. C. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S.
     in Proceedings of the First International Conference on Multi-Agent
                                                                                    Bernstein, “Generative agents: Interactive simulacra of human behav-
     Systems (ICMAS), 1995, pp. 312–319.
                                                                                    ior,” in ACM Symposium on User Interface Software and Technology
[30] R. E. Fikes and N. J. Nilsson, “STRIPS: A new approach to the appli-           (UIST), 2023, arXiv:2304.03442.
     cation of theorem proving to problem solving,” Artificial Intelligence,
                                                                               [47] Y. J. Ma, W. Liang, G. Wang, D.-A. Huang, O. Bastani, D. Jayaraman,
     vol. 2, no. 3–4, pp. 189–208, 1971.
                                                                                    Y. Zhu, L. Fan, and A. Anandkumar, “Eureka: Human-level reward
[31] W. G. Chase and H. A. Simon, “Perception in chess,” Cognitive                  design via coding large language models,” in International Confer-
     Psychology, vol. 4, no. 1, pp. 55–81, 1973.                                    ence on Learning Representations (ICLR), 2024, arXiv:2310.12931.
[48] K. Nottingham, P. Ammanabrolu, A. Suhr, Y. Choi, H. Hajishirzi,           [63] C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press, and
     S. Singh, and R. Fox, “Do embodied agents dream of pixelated sheep:            K. Narasimhan, “SWE-bench: Can language models resolve real-
     Embodied decision making using language guided world modelling,”               world GitHub issues?” in International Conference on Learning
     in International Conference on Machine Learning (ICML), 2023,                  Representations (ICLR), 2024, arXiv:2310.06770.
     arXiv:2301.12050.                                                         [64] H. Ravichandar, A. S. Polydoros, S. Chernova, and A. Billard, “Re-
[49] W. Huang, F. Xia, T. Xiao, H. Chan, J. Liang, P. Florence, A. Zeng,            cent advances in robot learning from demonstration,” Annual Review
     J. Tompson, I. Mordatch, Y. Chebotar et al., “Inner monologue:                 of Control, Robotics, and Autonomous Systems, vol. 3, pp. 297–330,
     Embodied reasoning through planning with language models,” in                  2020.
     Conference on Robot Learning (CoRL), 2022, arXiv:2207.05608.
                                                                               [65] Significant Gravitas, “AutoGPT: An autonomous GPT-4 experiment,”
[50] E. Gamma, R. Helm, R. Johnson, and J. Vlissides, Design Patterns:              https://github.com/Significant-Gravitas/AutoGPT, 2023, accessed:
     Elements of Reusable Object-Oriented Software. Addison-Wesley                  2026-02-21.
     Professional, 1994.
                                                                               [66] L. Wang, X. Zhang, H. Su, and J. Zhu, “A comprehensive survey of
[51] Microsoft, “Semantic Kernel: A lightweight SDK for AI agent de-                continual learning: Theory, method and application,” IEEE Transac-
     velopment,” https://github.com/microsoft/semantic- kernel, 2023,               tions on Pattern Analysis and Machine Intelligence (TPAMI), vol. 46,
     accessed: 2026-02-21.                                                          no. 8, pp. 5362–5383, 2024.
[52] J. Liang, W. Huang, F. Xia, P. Xu, K. Hausman, B. Ichter, P. Florence,
     and A. Zeng, “Code as policies: Language model programs for               [67] C. Zhang, K. Yang, S. Hu, Z. Wang, G. Li, Y. Sun, C. Zhang,
     embodied control,” in IEEE International Conference on Robotics                Z. Zhang, A. Liu, S.-C. Zhu, X. Chang, J. Zhang, F. Yin, Y. Liang,
     and Automation (ICRA), 2023, arXiv:2209.07753.                                 and Y. Yang, “ProAgent: Building proactive cooperative agents with
                                                                                    large language models,” in Proceedings of the AAAI Conference on
[53] I. Singh, V. Blukis, A. Mousavian, A. Goyal, D. Xu, J. Trem-                   Artificial Intelligence (AAAI), vol. 38, no. 16, 2024, pp. 17 591–
     blay, D. Fox, J. Thomason, and A. Garg, “ProgPrompt: Generating                17 599, arXiv:2308.11339.
     situated robot task plans using large language models,” in IEEE
     International Conference on Robotics and Automation (ICRA), 2023,         [68] P. Ladisa, H. Plate, M. Martinez, and O. Barais, “SoK: Taxonomy of
     arXiv:2209.11302.                                                              attacks on open-source software supply chains,” in IEEE Symposium
                                                                                    on Security and Privacy (SP), 2023, pp. 1509–1526.
[54] A. Zhou, K. Yan, M. Shlapentokh-Rothman, H. Wang, and Y.-
     X. Wang, “Language agent tree search unifies reasoning, acting,           [69] K. Greshake, S. Abdelnabi, S. Mishra, C. Endres, T. Holz, and
     and planning in language models,” in International Conference on               M. Fritz, “Not what you’ve signed up for: Compromising real-
     Machine Learning (ICML), ser. Proceedings of Machine Learning                  world LLM-integrated applications with indirect prompt injection,”
     Research, vol. 235, 2024, pp. 62 138–62 160, arXiv:2310.04406.                 in ACM Workshop on Artificial Intelligence and Security (AISec),
[55] Y. Wang, Y. Kordi, S. Mishra, A. Liu, N. A. Smith, D. Khashabi,                2023, arXiv:2302.12173.
     and H. Hajishirzi, “Self-instruct: Aligning language models with self-    [70] B. Quintero, “From automation to infection: How OpenClaw AI agent
     generated instructions,” in Annual Meeting of the Association for              skills are being weaponized,” https://blog.virustotal.com/2026/0
     Computational Linguistics (ACL), 2023, pp. 13 484–13 508.                      2/from-automation-to-infection-how.html, 2026, virusTotal Blog,
[56] C. Qian, C. Han, Y. R. Fung, Y. Qin, Z. Liu, and H. Ji, “CREATOR:              February 2, 2026. Accessed: 2026-02-22.
     Tool creation for disentangling abstract and concrete reasoning of        [71] B. Van, “Agent skills guard,” https://github.com/brucevanfdm/agent
     large language models,” in Findings of the Association for Computa-            -skills-guard, 2026, desktop scanner/manager; README reports 8
     tional Linguistics (EMNLP), 2023, arXiv:2305.14318.                            risk categories and 22 hard-trigger rules. Accessed: 2026-02-22.
[57] Anthropic, “Introducing the model context protocol,” https://www.an
                                                                               [72] G. Singh, “SkillGuard: AI agent security scanner,” https://skillgaurd
     thropic.com/news/model-context-protocol, 2024, accessed: 2026-02-
                                                                                    .up.railway.app/, 2026, website and linked source repo describe AST
     21.
                                                                                    analysis for JS/TS, 9-language coverage, and 20+ attack patterns.
[58] Y. Qin, S. Liang, Y. Ye, K. Zhu, L. Yan, Y. Lu, Y. Lin, X. Cong,               Accessed: 2026-02-22.
     X. Tang, B. Qian et al., “ToolLLM: Facilitating large language models
     to master 16000+ real-world APIs,” in International Conference on         [73] Y. Liu, G. Deng, Z. Xu, Y. Li, Y. Zheng, Y. Zhang, L. Zhao, T. Zhang,
     Learning Representations (ICLR), 2024, arXiv:2307.16789.                       K. Wang, and Y. Liu, “Jailbreaking chatgpt via prompt engineering:
                                                                                    An empirical study,” arXiv preprint arXiv:2305.13860, 2023.
[59] OpenClaw Project, “OpenClaw: Personal ai assistant,” https://gith
     ub.com/openclaw/openclaw, 2026, official repository (216k stars at        [74] G. Mialon, C. Fourrier, T. Wolf, Y. LeCun, and T. Scialom, “GAIA: A
     access time). Accessed: 2026-02-22.                                            benchmark for general AI assistants,” in International Conference on
[60] Alex and Oren Yomtov, “ClawHavoc: 341 malicious clawed skills                  Learning Representations (ICLR), 2024, poster. arXiv:2311.12983.
     found by the bot they were targeting,” https://www.koi.ai/blog/claw       [75] X. Liu, H. Yu, H. Zhang, Y. Xu, X. Lei, H. Lai, Y. Gu, H. Ding,
     havoc-341-malicious-clawedbot-skills-found-by-the-bot-they-wer                 K. Men, K. Yang, S. Zhang, X. Deng, A. Zeng, Z. Du, C. Zhang,
     e-targeting, 2026, koi Research blog post; update dated Feb 16, 2026           S. Shen, T. Zhang, Y. Su, H. Sun, M. Huang, Y. Dong, and J. Tang,
     reports 824 malicious skills. Accessed: 2026-02-22.                            “AgentBench: Evaluating LLMs as agents,” in International Confer-
[61] X. Deng, Y. Gu, B. Zheng, S. Chen, S. Stevens, B. Wang, H. Sun,                ence on Learning Representations (ICLR), 2024, arXiv:2308.03688.
     and Y. Su, “Mind2Web: Towards a generalist agent for the web,” in         [76] C. Rawles, S. Clinckemaillie, Y. Chang, J. Waltz, G. Lau, M. Fair,
     Advances in Neural Information Processing Systems (NeurIPS), 2023,             A. Li, W. E. Bishop, W. Li, F. Campbell-Ajala, D. K. Toyama, R. J.
     spotlight. arXiv:2306.06070.                                                   Berry, D. Tyamagundlu, T. P. Lillicrap, and O. Riva, “AndroidWorld:
[62] T. Xie, D. Zhang, J. Chen, X. Li, S. Zhao, R. Cao, T. J. Hua, Z. Cheng,        A dynamic benchmarking environment for autonomous agents,” in
     D. Shin, F. Lei, Y. Liu, Y. Xu, S. Zhou, S. Savarese, C. Xiong,                International Conference on Learning Representations (ICLR), 2025,
     V. Zhong, and T. Yu, “OSWorld: Benchmarking multimodal agents                  arXiv:2405.14573.
     for open-ended tasks in real computer environments,” in Advances
     in Neural Information Processing Systems (NeurIPS), 2024, datasets
     and Benchmarks track. arXiv:2404.07972.

