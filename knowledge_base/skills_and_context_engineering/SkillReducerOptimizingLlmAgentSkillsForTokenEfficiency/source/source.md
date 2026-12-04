# SkillReducer: Optimizing LLM Agent Skills for Token Efficiency
Source: https://arxiv.org/abs/2603.29919v2
Kind: pdf
Fetched: 2026-10-19T08:19:11.621964+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                                SkillReducer: Optimizing LLM Agent Skills for
                                                               Token Efficiency
                                                          Yudong Gao1 , Zongjie Li1 , Yuanyuan Yuan2 , Zimo Ji1 , Pingchuan Ma3 , Shuai Wang1
                                            1                                                                 2                           3
                                                The Hong Kong University of Science and Technology                Tsinghua University         Zhejiang University of Technology
                                                 {ygaodj, zligo, zjiag, shuaiw}@cse.ust.hk                    yyyuan@mail.tsinghua.edu.cn                pma@zjut.edu.cn



                                             Abstract—LLM-based coding agents rely on skills, pre-                upon invocation. Because context tokens are expensive, this
                                         packaged instruction sets that extend agent capabilities, yet            injection incurs significant costs. At current API pricing, a
                                         every token of skill content injected into the context window            10,000-token skill costs $0.03 to $0.15 per invocation, and
                                         incurs both monetary cost and attention dilution. To under-
                                         stand the severity of this problem, we conduct a large-scale             teams with frequent agent usage can spend hundreds of




arXiv:2603.29919v2 [cs.SE] 24 Jun 2026
                                         empirical study of 55,315 publicly available skills and find             dollars monthly on skill content alone. Our analysis of 55,315
                                         systemic inefficiencies: 26.4% lack routing descriptions entirely,       publicly available skills reveals that this cost is systematically
                                         over 60% of body content is non-actionable, and reference                mismanaged across both components. At the routing layer,
                                         files can inject tens of thousands of tokens per invocation.             26.4% of skills lack descriptions entirely, breaking the routing
                                         Motivated by these findings, we present S KILL R EDUCER, a two-
                                         stage optimization framework. Stage 1 optimizes the routing              mechanism and forcing agents to evaluate bodies blindly.
                                         layer by compressing verbose descriptions and generating missing         Within the bodies, over 60% of the content consists of non-
                                         ones via adversarial delta debugging. Stage 2 restructures skill         actionable background or examples. Furthermore, reference-
                                         bodies through taxonomy-driven classification and progressive            heavy skills can inject tens of thousands of tokens when only
                                         disclosure, separating actionable core rules from supplementary          a fraction is task-relevant. This phenomenon of skill bloat,
                                         content loaded on demand, validated by faithfulness checks and
                                         a self-correcting feedback loop. Evaluated on 600 skills and the         analogous to software bloat [3], inflates token costs without
                                         SkillsBench benchmark, S KILL R EDUCER achieves 48% descrip-             improving agent performance.
                                         tion compression and 39% body compression while improving                   To address these inefficiencies, we present S KILL R EDUCER,
                                         functional quality by 2.8%, revealing a less-is-more effect where        a skill debloating framework that systematically removes
                                         removing non-essential content reduces distraction in the context        unnecessary content while preserving functional quality. The
                                         window. These benefits transfer across five models from four
                                         families with a mean retention of 0.965, and generalize to an            design of S KILL R EDUCER is directly driven by the bipar-
                                         independent agent framework.                                             tite structure of skills, resulting in a two-stage optimization
                                             Index Terms—LLM agents, skills, prompt optimization, token           pipeline. Stage 1 targets the routing layer. Since routing
                                         efficiency                                                               equivalence is query-dependent and cannot be verified by
                                                                                                                  a fixed test suite, this stage applies delta debugging [4]
                                                               I. I NTRODUCTION                                   with an adversarially constructed oracle to simulate routing
                                            Large language model (LLM) based coding agents, such                  decisions. This process compresses verbose descriptions to
                                         as Claude Code [1], Cursor [2], and Windsurf, have become                their 1-minimal form and generates missing ones to restore
                                         essential tools for software development. To customize agent             routing functionality. Stage 2 targets the skill body. Unlike
                                         behavior, these platforms support skills. A skill is a pre-              source code, skill content is free-form natural language without
                                         packaged instruction set containing domain-specific rules,               syntactic boundaries to guide reduction. Therefore, we adapt
                                         code templates, and reference documentation. The design                  program slicing principles using a taxonomy-driven classifier
                                         rationale behind skills is to save tokens: rather than repeat-           to structurally segment the text. This stage separates actionable
                                         ing instructions in every conversation, a skill encapsulates             core rules, which are always loaded, from examples and back-
                                         reusable knowledge that the agent loads on demand. A grow-               ground context, which are converted into on-demand modules
                                         ing ecosystem has emerged, with marketplaces like SkillHub               via progressive disclosure. This restructuring is validated by
                                         hosting curated collections and community forums sharing                 faithfulness checks and a task-based evaluation featuring a
                                         thousands more. Skills thus represent an emerging class of               self-correcting feedback loop.
                                         software artifacts: they are authored, versioned, shared via                We evaluate our framework on 600 skills alongside the
                                         marketplaces, and maintained by developers, yet they lack                external SkillsBench benchmark, yielding several key findings.
                                         the mature optimization ecosystem that traditional source code           S KILL R EDUCER achieves significant token savings, with a
                                         enjoys.                                                                  48% mean compression rate for descriptions and a 39% mean
                                            Ironically, skills as currently authored often increase rather        reduction for body tokens. The optimization preserves func-
                                         than decrease token consumption. A typical skill consists                tional quality effectively, maintaining an 86.0% pass rate on
                                         of two primary functional components: a brief description                task-based evaluations and a 100% pass rate on SkillsBench.
                                         used by the agent runtime to route user queries, and a main              Counter-intuitively, the compressed skills improve functional
                                         body of instructions that is injected into the context window            quality by 2.8% over the originals, suggesting a less-is-more
effect where removing non-essential content reduces distrac-         B. Context Window Constraints and Prompt Compression
tion in the context window, particularly for longer and more            LLMs operate within a fixed context window (typically
verbose skills. In a controlled baseline comparison at equiva-       128K–200K tokens) that must accommodate all inputs: system
lent token budgets, S KILL R EDUCER significantly outperforms        prompts, skill content, conversation history, and codebase con-
LLMLingua [5], direct LLM compression, truncation, and               text. A skill with a large body and references can consume tens
random removal. Furthermore, the functional benefits transfer        of thousands of tokens per invocation, and when multiple skills
across five models from four families and an independent agent       are active simultaneously, their cumulative cost can dominate
framework, confirming the robustness of the optimized skills.        the context budget. Several families of techniques reduce the
   Contributions. In summary, this paper makes the following         token footprint of LLM inputs: token-level pruning meth-
contributions:                                                       ods such as LLMLingua [5] remove low-perplexity tokens,
   • An empirical study of 55,315 skills identifying systemic        embedding-level approaches such as Gisting [7] compress
      inefficiencies in the routing and body layers of the current   prompts into learned soft tokens, and summarization-based
      LLM agent ecosystem (Section III).                             methods use an LLM to directly rewrite content into shorter
   • A two-stage optimization framework, S KILL R EDUCER ,           form. However, skill content presents a distinct challenge:
      that combines delta-debugging-based description com-           unlike free-form text, skills mix actionable rules, illustrative
      pression with taxonomy-driven progressive disclosure to        examples, and explanatory background within a single docu-
      mitigate skill bloat (Section IV).                             ment, and compression must preserve both routing correctness
   • A comprehensive evaluation demonstrating substantial            and task performance. These constraints motivate a structure-
      token reduction with preserved or improved functional          aware approach rather than uniform token-level or sentence-
      quality, highlighting a less-is-more effect in LLM context     level pruning.
      management (Section V).
   • An open-source tool implementing the full debloating            C. Delta Debugging
      pipeline, intended as a build-time preprocessing step for         Delta debugging [4] is a test-case minimization algorithm
      skill authors (to be released upon acceptance).                originally designed to isolate failure-inducing inputs in soft-
                                                                     ware. Given a set of changes U and a monotone predicate
                      II. BACKGROUND
                                                                     O, the DDMIN algorithm finds a 1-minimal subset U ∗ ⊆ U
A. LLM Agent Skills                                                  such that O(U ∗ ) holds and no proper subset of U ∗ satisfies
   Modern LLM-based coding agents support a skill mecha-             O. The algorithm works by binary partitioning: it splits U
nism that lets users extend agent behavior with pre-packaged         into halves, tests whether each half alone satisfies O, and
instructions. A skill s consists of four components. The             recursively discards unnecessary elements. The result is a
description (s.d) is a short text used by the agent runtime to       minimal set where every remaining element is individually
decide whether to invoke the skill for a given user request,         necessary. Stage 1 of S KILL R EDUCER adapts this technique
serving as the routing layer. The body (s.b) is the main             by treating semantic clauses in a routing description as changes
instruction document, typically a Markdown file, injected into       and routing correctness as the predicate (Section IV-A). This
the agent’s context window upon invocation. References (s.R)         formulation is natural because a skill description, like a failing
are optional files such as documentation, code templates, or         test case, can be decomposed into independent semantic units,
API specifications loaded alongside the body. Scripts are            and the goal is to find the smallest subset that preserves routing
executable code that the agent can invoke as tools; they do          behavior.
not consume context tokens in the same way and are out of
                                                                                        III. E MPIRICAL S TUDY
scope for this work.
   When a user issues a request, the agent runtime matches              To motivate S KILL R EDUCER, we conduct an empirical
it against all available skill descriptions and selects the best-    study across three skill sources: (1) Wild—55,315 user-
matching skill. Upon selection, the skill’s body and references      created skills crawled from public GitHub repositories (filtered
are injected into the context window, consuming tokens for the       for valid SKILL.md files, deduplicated by content hash);
duration of the interaction.                                         (2) SkillHub—100 curated skills from the SkillHub market-
   Skills can follow a monolithic architecture, where all content    place, each with editorial review; (3) Community—620 skills
resides in a single file and is loaded at once, or a tiered          shared on developer forums and social platforms. Detailed
architecture, where a compact core is always loaded and sup-         dataset statistics are provided in Appendix C.
plementary modules are fetched on demand via tool calls such
as read_file. The tiered pattern follows the principle of            A. Description Quality
progressive disclosure [6]: only essential instructions occupy          The description serves as the primary routing signal: the
the context window by default, while examples and back-              agent runtime matches user requests against descriptions to
ground remain available when needed. Stage 2 of S KILL R E -         select which skill to invoke. We tokenize all descriptions
DUCER automates the transformation from monolithic to tiered         and bodies using the cl100k_base tokenizer and report
architecture (Section IV-B).                                         distributions in Figure 1.
                           Wild            Community                   SkillHub                                                      TABLE I
        400
                                                                                                               D ISTRIBUTION OF CONTENT TYPES ACROSS SKILL BODIES .
                                                        100
                                                                                                                       Core Rule   Background      Example   Template    Redundant
Count   200                                     Count                                                Count               5,817           6,156      1,948     1,141          45
                                                        50
                                                                                                     %                    38.5            40.7       12.9      7.6           0.3

          0                                              0         2        3          4        5
              0     50    100     150   200                   10       10         10       10
              (a) Description Length (tokens)             (b) Body Length (tokens, log scale)
                                                                                                                            Example              Template        Core Rule
                                                                                                                            Background           Redundant
Fig. 1. Token-length distributions of descriptions and skill bodies across three
sources.


   Our analysis reveals a bimodal quality problem. On one


                                                                                                          UMAP Dim 2
end, 26.4% of 55,315 Wild skills have no description at all,
and 44.1% are either missing or under 20 tokens. These
descriptions are still loaded into the router’s candidate pool
on every invocation, consuming tokens, yet the router can
never match them to relevant user requests, so the tokens are
wasted on every call. On the other end, many descriptions
that do exist are unnecessarily verbose: SkillHub descriptions
average 47.78 tokens, but manual inspection reveals substantial                                                                              UMAP Dim 1
non-routing content such as exhaustive feature lists, redundant
trigger phrase enumerations, and usage examples that do not                                         Fig. 2. UMAP projection of skill body items with GMM clustering (k = 5).
help the router distinguish the skill from competitors.                                             Five content clusters emerge, suggesting that body content naturally separates
                                                                                                    into the taxonomy categories (silhouette = 0.393).
  Finding: Descriptions are poorly calibrated: 26.4% are
  missing or too short, causing routing failure and wasted
  token budget; many others contain verbose non-routing                                              Finding: Only 38.5% of skill body content is actionable
  content that can be trimmed without affecting routing                                              core rules. Over 60% is background, examples, or templates
  accuracy.                                                                                          that is injected into the context window regardless of task
                                                                                                     relevance.
B. Body Content Taxonomy
   Even when correctly routed, a skill’s full body is injected
into the context window. Following established content analy-                                       C. File Composition
sis methodology [8], we draw a stratified sample of 90 skills
                                                                                                       Skills may bundle reference files and scripts alongside the
(30 per source), exceeding the saturation threshold of 12–30
                                                                                                    main body. Among 55,315 Wild skills, 67.5% consist of a
samples per stratum identified in prior empirical work [9].
                                                                                                    single SKILL.md, but 14.8% include reference files and 8.3%
This yields n=15,107 paragraph-level items, which we clas-
                                                                                                    include scripts. For the SkillHub skills with references, the cost
sify into five categories: core rule (actionable instructions),
                                                                                                    is substantial: 100 skills collectively contain 505 files totaling
background (explanations, rationale), example (code snippets,
                                                                                                    1.67M tokens, meaning a single skill invocation can inject tens
I/O pairs), template (boilerplate), and redundant (repeated
                                                                                                    of thousands of reference tokens even when only a fraction is
content). Classification uses an LLM classifier (DeepSeek-
                                                                                                    relevant.
V3 at temperature 0) with structured output, followed by a
cross-validation pass where each item’s label is re-evaluated                                        Finding: While most skills are single-file, the 14.8% with
in context of its neighbors’ labels (up to 2 rounds).                                                references can inject massive token volumes (1.67M tokens
   Table I shows the aggregate results: only 38.5% of items                                          across 100 skills) regardless of whether the current task
are core rules, while 40.7% are background and 12.9% are                                             needs them.
examples. To validate this taxonomy, we embed all 15,107
items and apply GMM clustering (k = 5, selected by silhouette                                       These three findings share a common root cause: the absence
score; see Appendix B for the model selection analysis).                                            of separation of concerns in skill authoring. Authors mix
Figure 2 shows the UMAP projection: five well-separated                                             specification (core rules), documentation (background and
clusters emerge that align with our LLM-assigned categories,                                        examples), and data (templates and references) into monolithic
suggesting that the distinction between content types is struc-                                     files, with no layered architecture to distinguish what the agent
turally grounded in the text rather than purely an artifact of                                      must know from what it might need. Section IV frames this
the classifier (though we note the silhouette score of 0.393                                        as an automated separation-of-concerns problem and addresses
indicates moderate separation).                                                                     each manifestation with a targeted optimization stage.
                        IV. A PPROACH                               can cause routing confusion, while dissimilar skills pose no
   Guided by the three findings in Section III, we propose          challenge to the router. To further stress-test the description,
S KILL R EDUCER, a skill debloating framework inspired by es-       we additionally generate sadv via an LLM: a “shadow” skill
tablished SE practices. Just as software debloating [3] removes     that is topically similar but functionally distinct, designed to
unused code paths to reduce attack surface and binary size,         be confusable when the description is vague. Concretely, the
S KILL R EDUCER removes non-essential content from skills to        LLM is prompted with the target’s name and description and
reduce token cost. Table II summarizes how each empirical           asked to produce a plausible skill in the same domain but with
finding drives a specific design requirement.                       a different purpose (e.g., given a “JWT authentication” skill,
   The key challenge across all three requirements is that skill    generating an “OAuth 2.0 token refresh” skill); Section V-C
content is natural language with implicit structure: unlike code    validates that this adversarial construction meaningfully in-
where syntax enables precise slicing, skill bodies interleave       creases oracle difficulty. The oracle returns 1 if and only if
rules, examples, and explanations in free-form Markdown.            the routing model consistently selects the target skill for every
S KILL R EDUCER addresses each finding with a targeted op-          query in Q. To ensure this selection is based on semantic merit
timization stage (Figure 3). First, Stage 1 applies delta-          rather than positional bias, the order of candidates in C is
debugging-based description minimization to produce mini-           randomized for each query.
mally sufficient routing descriptions (Section IV-A). Second,          Using this oracle, we apply delta debugging [4] over seman-
Stage 2 employs taxonomy-driven content classification and          tic clauses U = {u1 , . . . , un }, where an LLM segments the
type-specific compression to separate core rules from non-          description so that each clause captures one coherent routing-
actionable content (Section IV-B). Finally, Stage 2 further         relevant concept (e.g., “JWT authentication”, “OAuth 2.0
performs cross-file deduplication and reference annotation to       support”). Unlike sentence-level splitting, which is too coarse
eliminate body–reference overlap and enable task-dependent          (a single sentence may bundle multiple independent signals),
loading (Section IV-B).                                             or word-level splitting, which is too fine (individual words
   Before detailing each stage, we formalize the optimization       rarely carry standalone routing meaning), semantic clauses
objective. A skill s consists of a description s.d, a body s.b,     provide a natural granularity that balances precision with
and optional reference files s.R = {r1 , . . . , rm }. The total    tractability. The DDMIN algorithm then follows a partition-
token cost of invoking s is:                                        and-test process: it recursively splits the clause set, tests
                                          X                         whether each subset alone still passes the oracle, and discards
               Cost(s) = |s.d| + |s.b| +       |r|            (1)   unnecessary clauses until the remaining set U ∗ ⊆ U is 1-
                                         r∈s.R                      minimal, meaning every clause is individually necessary for
where | · | denotes token count. S KILL R EDUCER produces an        correct routing. This process requires O(n log n) oracle calls
optimized skill s′ with Cost(s′ ) ≪ Cost(s) (Eq. 1), subject to     rather than O(2n ) for exhaustive search. Each retained unit
two constraints: (1) routing equivalence: s′ is selected for the    is then individually paraphrased to a shorter form (accepted
same queries as s; (2) functional retention: an agent using s′      only if routing still passes), followed by a polish step for
achieves the same task performance as with s.                       grammatical coherence.
                                                                       Notably, the simulated oracle has an inherent limitation: it
A. Stage 1: Routing Layer Optimization                              tests routing in a controlled candidate pool rather than in the
   The routing layer matches user requests against skill de-        real agent runtime, and may therefore be overly optimistic
scriptions to decide which skill to invoke. Finding 1 (Sec-         about which clauses can be safely removed. However, its
tion III-A) reveals a bimodal problem: descriptions that are        speed (∼2s per call) makes it practical as a fast screening
too short or missing cause routing failure and token waste,         mechanism for DDMIN’s iterative search. To address this,
while verbose descriptions consume tokens on non-routing            Phase 2 performs real-environment validation that catches
content. Stage 1 addresses both ends: generating descriptions       cases where the simulated oracle is too optimistic.
for skills that lack them, and compressing verbose ones to their    Phase 2: Real-Environment Validation. To bridge the gap
minimally sufficient form, retaining only the content necessary     between simulated and real routing, Phase 2 validates the
to distinguish the skill from competitors. The compression          compressed description by testing whether the actual agent
pipeline uses a two-phase design: a fast simulated oracle drives    runtime triggers the skill for the same queries. We deploy
delta debugging, followed by real-environment validation with       the skill with its compressed description into the agent’s skill
selective recovery (Algorithm 1).                                   directory and issue each query through the Claude Code CLI,
Phase 1: Delta Debugging with Simulated Oracle. Central             parsing stream events to detect whether the agent invokes the
to Phase 1 is a simulated routing oracle O(d, Q, C) → {0, 1}        skill.
that tests whether description d enables correct skill selec-          We first establish a baseline: queries that trigger with the
tion. The oracle takes test queries Q = {q1 , . . . , qk } and a    original description form the validation set Qval ⊆ Q. If
candidate pool C containing the target skill, four distractors      the compressed description triggers for all q ∈ Qval , it is
selected by TF-IDF cosine similarity (name + description),          accepted. Otherwise, we perform selective restore: from the
and one adversarial skill sadv . The distractors are chosen by      units deleted by DDMIN, we greedily add back the unit that
similarity because in practice, only semantically close skills      most improves the trigger rate, repeating until all queries
                                                                              TABLE II
                                                          F ROM EMPIRICAL FINDINGS TO DESIGN REQUIREMENTS .

      F1    Symptom: 26.4% of descriptions missing or too short; others contain verbose non-routing content. Consequence: Too short → router
            never selects the skill (tokens wasted on every call); too long → non-routing filler wastes tokens. Requirement: Minimally sufficient
            descriptions: generate missing ones; compress verbose ones to only routing-essential content. → Stage 1
      F2    Symptom: Only 38.5% of body content is actionable core rules; 60%+ is background, examples, or templates. Consequence: Non-core
            content wastes tokens and can distract the agent from core instructions. Requirement: Content-aware separation: core rules always loaded;
            non-core deferred to on-demand modules. → Stage 2
      F3    Symptom: Reference files loaded in full regardless of task relevance (up to 1.67M tokens across 100 skills). Consequence: Massive token
            injection even when only a fraction is needed for the current task. Requirement: Task-dependent loading: deduplicate body–reference
            overlap; add routing metadata for selective loading. → Stage 2


                                                                   STAGE 1: Routing Layer Optimization
                                              Phase 1: Simulated Oracle + Delta Debugging                                       Phase 2: Real Validation

                         Routing Oracle               Segment                  ddmin                 Rewrite           Real Trigger Test    Selective Restore
       skill.md
      description


                      TF-IDF + LLM adversaria {�� , �� , . . . , �� }   1 − minimal {�� , �� }   ensure coherence    by CLI (Claude Code)     {�� , �� , �� , �� }

                                                       STAGE 2: Body Restructuring via Progressive Disclosure

                          Redundancy                 Compress                                                       Quality Gates

                          Core Rules                                       b*: Core Body               Gate 1             Gate 2               Feedback
        skill.md                                   Compress Core
                                                                           Always loaded            Faithfulness         Task Eval               Loop
         body
                           Examples                                                                                             code                  promote
      Deduplication                                Compress All            R*: Reference                Concept
                          Background                                                                                           rubric                 to core
       Reference                                  with s.R (dedup)          On-Demand                   Coverage
                           Templates
         (add)

Fig. 3. Overview of S KILL R EDUCER. Stage 1 (top) compresses routing descriptions via simulated-oracle-driven delta debugging followed by real-environment
validation. Stage 2 (bottom) classifies body content, applies type-specific compression, deduplicates references, and validates through faithfulness and task-
based quality gates with a feedback loop.



in Qval trigger (or a maximum of three restore steps). If                                   plates, background documentation) directly in the body rather
restore fails, the original description is used as fallback. In                             than separating it into dedicated reference files. Stage 2
Algorithm 1, R EALT RIGGER(q, d) returns 1 iff deploying                                    automatically identifies and separates such content, effectively
description d as a skill and issuing query q through the Claude                             transforming monolithic skills into the tiered architecture
Code CLI causes the agent to invoke the skill (detected via                                 described in Section II-A. Stage 2 restructures each skill
stream event parsing).                                                                      from a monolithic document into a core module b∗ (always
   Section V-C evaluates this two-phase design on 600 skills,                               loaded) and on-demand reference modules R∗ = {r1∗ , . . . , rn∗ }
where the selective restore mechanism achieves 100% routing                                 (loaded only when the agent explicitly requests them via a
preservation across all non-obsolete skills.                                                read_file tool call). The optimized cost becomes:
Description Generation. The two-phase pipeline above han-                                                                              X
                                                                                                         Cost′ (s) = |s′ .d| + |b∗ | +     |r|           (2)
dles skills with existing descriptions. For the 26.4% of skills                                                                                ∗
                                                                                                                                            r∈Rused
with missing or short descriptions (≤40 tokens), we instead
                                                                                                      ∗
generate a description from the skill body. The LLM extracts                                where Rused   ⊆ R∗ are only the references the agent actually
three routing signals from the body, each in 20–40 tokens:                                  loads for a given task. Algorithm 2 describes the full pipeline.
(1) primary capability, (2) trigger condition, and (3) unique                               Content Classification. The first step segments each skill
identifiers (library names, API endpoints, etc.). The generated                             body into paragraph-level items and classifies them into five
description is validated through Phase 1’s simulated oracle                                 categories from our taxonomy (Table I): core rule (actionable
before acceptance; Phase 2 real-trigger validation is applied                               instructions the agent must follow), background (explanations
to a sampled subset (Section V-C).                                                          and rationale), example (illustrative code snippets), template
                                                                                            (boilerplate for copy-paste), and redundant (repeated content).
B. Stage 2: Body Restructuring via Progressive Disclosure                                   Only core rules remain in the always-loaded module; the other
   Even after routing optimization, the full skill body is in-                              categories are separated into on-demand reference modules
jected into the agent’s context upon invocation. Our taxonomy                               (examples.md, templates.md, background.md), and
analysis (Section III-B) shows that only 38.5% of body content                              redundant items are discarded. This separation is analogous
is actionable. In practice, most skills follow the monolithic                               to program slicing [10]: we identify which content items
pattern: authors embed reference-like content (examples, tem-                               directly affect task execution and defer the rest. Unlike clas-
Algorithm 1 Stage 1: Two-Phase Description Compression             Algorithm 2 Stage 2: Progressive Disclosure
Require: Skill s with description s.d, queries Q                   Require: Skill s with body s.b, references s.R
Ensure: Compressed description d∗                                  Ensure: Core body b∗ , reference modules R∗
             ▷ Phase 1: Fast compression (simulated oracle)                                       ▷ Step 1: Content Classification
 1: U ← S EGMENT(s.d)               ▷ Split into semantic units     1: I ← C LASSIFY(s.b)                ▷ Assign each item a type
 2: U ∗ ← DDMIN (U, Osim , Q)               ▷ 1-minimal subset      2: Icore ← {x ∈ I | x.type = core rule}
 3: for each ui ∈ U ∗ do                  ▷ Selective rewriting     3: Iex , Itp , Ibg ← items by type
 4:      Try shorter paraphrase; keep if Osim passes                                         ▷ Step 2: Type-Specific Compression
 5: end for                                                         4: b∗ ← C OMPRESS C ORE (Icore )
 6: dfast ← P OLISH(J OIN(U ∗ ))                                    5: rex ← D EDUP(Iex )                 ▷ 1 best example/concept
                    ▷ Phase 2: Validation (real agent trigger)      6: rtp ← D EDUP(Itp )
 7: Qval ← {q ∈ Q | R EALT RIGGER(q, s.d) = 1}                      7: rbg ← S UMMARIZE (Ibg )
 8: if ∀q ∈ Qval : R EALT RIGGER(q, dfast ) = 1 then                                           ▷ Step 3: Cross-File Deduplication
 9:      return dfast                 ▷ Compression validated       8: for each r ∈ s.R do
10: end if                                                          9:      r′ ← R EMOVE OVERLAP(r, s.b)
11: D ← U \ U ∗                                 ▷ Deleted units    10:      if |r′ | ≥ 30 then
12: for i = 1 to 3 do                        ▷ Selective restore   11:             Add C OMPRESS(r′ ) to R∗
13:      u+ ← arg maxu∈D T RIGGER R ATE(U ∗ ∪ {u}, Qval )          12:      end if
14:      U ∗ ← U ∗ ∪ {u+ }; D ← D \ {u+ }                          13: end for
15:      if all Qval trigger then                                  14: R∗ ← R∗ ∪ {rex , rtp , rbg }              ▷ Non-empty only
16:          return J OIN(U ∗ )                                                                    ▷ Step 4: Annotate References
17:      end if                                                    15: for each r ∈ R∗ do
18: end for                                                        16:      r.when ← G EN W HEN(r)                 ▷ Trigger clause
19: return s.d                           ▷ Fallback to original    17:      r.topics ← G EN T OPICS(r)             ▷ 3–5 keywords
                                                                   18: end for
                                                                                                          ▷ Step 5: Quality Gates
                                                                   19: if ¬G ATE 1(s.b, b∗ ) then                    ▷ Faithfulness
sical slicing, skill content lacks formal dependency graphs, so
                                                                   20:      Rollback failed content types
we approximate the analysis with a taxonomy-driven LLM
                                                                   21: end if
classifier and rely on the feedback loop (Section IV-B) to
                                                                   22: for i = 1 to 2 do                      ▷ Gate 2 + Feedback
empirically recover missed dependencies. If the LLM fails
                                                                   23:      ret ← G ATE 2(s, b∗ , R∗ )                  ▷ Task eval
to produce a valid classification after three retries, the item
                                                                   24:      if ret = 1.0 then
defaults to core rule as a conservative fallback.
                                                                   25:             break
Type-Specific Compression. After classification, each con-         26:      end if
tent type undergoes tailored compression. Core rules are           27:      P ← A NALYZE(failed tasks)                   ▷ Promote
merged by semantic similarity and tightened into concise           28:      Icore ← Icore ∪ P ; recompress b∗ , R∗
bullet points, with the constraint that the compressed core        29: end for
must be strictly shorter than the input. Examples are grouped      30: return b∗ , R∗
by concept, retaining only the most representative example
per concept and stripping comments and boilerplate, which
typically reduces example count by 60–70%. Templates are           write YAML configuration”) and 3–5 topic keywords extracted
deduplicated by concept in the same manner. Background con-        from the content. These annotations enable the agent to decide
tent is summarized into a concise paragraph while preserving       whether to load a reference without reading it first.
all unique factual claims such as numbers, thresholds, and API     Gate 1: Faithfulness Verification. After compression, we
endpoints.                                                         verify structural faithfulness (line 16): an LLM is given the
Cross-File Deduplication. For skills with external reference       original body and the compressed core, and checks whether
files s.R (14.8% of skills; Section III-C), we perform overlap     all key operational concepts are preserved. Gate 1 operates
detection between each reference r and the full original body      per content type: each type (core rules, examples, templates,
s.b (lines 8–12), removing content that is already captured in     background) is checked independently, and only failing types
either the core module or the body-derived reference modules.      are rolled back to their original content. Formally, let Cτ (b)
An LLM identifies concepts that appear in both, removes            denote the set of operational concepts of type τ in body b.
duplicated content from r, and compresses the remaining            Gate 1 requires:
unique content. References that shrink below 30 tokens are                                                  [
discarded as fully redundant. Each surviving reference is                       ∀τ : Cτ (s.b) ⊆ Cτ (b∗ ) ∪      Cτ (r)         (3)
annotated with routing metadata (lines 13–15): a “when”                                                   r∈R∗

clause describing the trigger condition (e.g., “you need to        where the union accounts for concepts moved from the core to
reference modules. This structural check is necessary but not        not re-run after promotion because the core set only grows
                                                                        (i)       (i+1)
sufficient, since a compressed body may preserve all concepts        (Icore ⊆ Icore ), so the faithfulness property (Eq. 3) is
yet still confuse an agent in practice (see Appendix D for the       maintained. Gate 2 is then re-run on the expanded core. This
full quality safeguard design).                                      loop executes at most twice; if retention remains below 1.0
Gate 2: Task-Based Evaluation. Gate 2 evaluates functional           after two iterations, the current best compression is used.
quality by testing whether an LLM agent can still complete              This self-correcting mechanism ensures that aggressive
real tasks using the compressed skill (lines 18–23). We gener-       compression does not silently degrade task performance: the
ate five diverse evaluation tasks per skill, mixing “core-only”      system trades a small increase in token cost (promoted items)
tasks (answerable from b∗ alone) and “needs-reference” tasks         for full functional retention.
                                                                                                                             (i)
(requiring at least one reference module). Each task includes           The loop is guaranteed to terminate: the core set Icore grows
                                                                                        (i)      (i+1)
a rubric of required criteria derived from the original body.        monotonically (Icore ⊆ Icore ) within a finite item set I,
                                                                                                             (0)
   The agent executes each task under three conditions:              reaching a fixpoint in at most |I| − |Icore | steps (formal proof
   • Condition D (lower bound): no skill content.                    in Appendix E). In practice, we cap the loop at two iterations
   • Condition A (baseline): original body s.b and all refer-        to bound computational cost.
      ences s.R.                                                     Running Example. We illustrate the full pipeline on the
                                               ∗
   • Condition C (compressed): core body b , with references         marketing-strategy-pmm skill (product marketing, po-
      R∗ accessible via read_file.                                   sitioning, GTM). Stage 1 compresses the description from
   Under Condition C, the agent is equipped with a                   87 to 32 tokens (63% reduction): DDMIN identifies that the
read_file tool, natively supported by the skill platform’s           trigger-phrase list is redundant because the router can infer
tiered architecture (Section II-A), that returns the content of a    triggers from the feature keywords alone. Stage 2 classifies the
requested reference module. The agent autonomously decides           2,543-token body into core rules (KPIs, methodology steps,
which (if any) references to load based on the when/topics           decision criteria), background (workflow explanations), ex-
annotations, up to a maximum of six tool calls per task.             amples (persona-specific messaging), and templates (HubSpot
   Responses are scored via two mechanisms depending on              configuration snippets). The core is compressed to 540 tokens
task type: code execution tasks (52.3% of all Gate 2 eval-           (79% reduction), and three on-demand reference modules are
uations) run the agent’s output as Python code and ver-              created: templates.md (327 tok), examples.md (684
ify correctness via assertion-based test scripts (analogous to       tok), and background.md (602 tok). End-to-end, invocation
pytest), while rubric tasks (47.7%) are scored by an LLM             cost drops from 12,019 to 540 tokens for core-only tasks, or
judge against the rubric criteria. This hybrid design ensures        to 7,231 tokens if all references are loaded. Gate 2 confirms
that over half of all assessments are deterministic and LLM-         scoreC =1.0 vs. scoreA =0.93, demonstrating the less-is-more
judge-independent. To further mitigate LLM evaluator bias,           effect. A detailed walkthrough with before/after excerpts is
we use separate models for compression (DeepSeek-V3) and             provided in Appendix A.
evaluation (Qwen3.5 [11]), and validate the LLM judge against
the deterministic verifier on 1,646 overlapping tasks (Cohen’s                              V. E VALUATION
κ=0.939; Section VII). We define the retention metric for task          We evaluate S KILL R EDUCER on 600 skills (87 official from
t as:                                                                SkillHub, 464 community, and 49 wild sampled from GitHub)
                    (
                      1.0                                           and one external benchmark. Our experiments answer four
   Retention(t) =                           if scoreA (t) = 0       research questions: RQ1: How much token reduction does
                            scoreC (t)
                      min scoreA (t) , 1.0   otherwise               S KILL R EDUCER achieve? RQ2: Does compression preserve
                                                               (4)   functional quality? RQ3: What components drive the quality
When scoreA = 0 (the original skill already fails), retention        preservation? RQ4: Do the results generalize across models
defaults to 1.0 since there is no baseline to degrade. 19.8% of      and frameworks?
skills are “ceiling” cases where D=A=C=1.0 (the task is too
easy for all conditions); these are excluded in our non-ceiling      A. Experimental Setup
analysis (Section V-C). A skill passes Gate 2 if Retention(t) =      Datasets. Unlike the empirical study (Section III), which
1.0 for all tasks t.                                                 analyzes 55,315 skills for distributional patterns, the evaluation
Feedback Loop. If Gate 2 reveals tasks where scoreC <                requires running each skill through the full compression and
scoreA (lines 22–23), the system analyzes the failed rubric          evaluation pipeline, which is substantially more expensive. We
criteria and identifies which non-core items (examples, back-        therefore curate a balanced evaluation set from three sources,
ground, or templates) are needed to satisfy them. These items        filtering out low-quality and duplicate content: (1) Official (87
are promoted to core rules: their classification is changed          evaluable skills from the 100 SkillHub skills; 13 excluded due
to core_rule and they are included in the always-loaded              to missing bodies or unparseable content), (2) Community (464
module. Crucially, promoted items are appended to the core           community-shared skills from the 620 in our empirical study;
in their original form without further compression, preserving       156 excluded due to empty bodies or duplicate content), and
the content that Gate 2 identified as necessary; only the non-       (3) Wild (49 skills sampled from the 55,315 GitHub skills,
promoted core items retain their compressed form. Gate 1 is          stratified by body length to cover the full size spectrum).
                          Stage 1: Description                                       Stage 2: Body           B. RQ1: Token Reduction
              50                            Original                                          Original
                                                                                                                Figure 4 summarizes the compression results across both
                                            Compressed                   1500                 Compressed
              40                                                                                             stages. Of the 600 skills, 171 had existing descriptions (>40


Mean Tokens                                                Mean Tokens
                                                                                    −39.0%
              30
                                                                                                             tokens) that were compressed directly, achieving 56.5% mean
                     −48.0%                      −44.6%                  1000
                                   −56.5%                                                                    reduction. The remaining 429 had missing or short descriptions
              20
                                                                                                   −74.1%
                                                                                                             (≤40 tokens): we first generate a description from the body,
                                                                          500
              10                                                                                             then compress it; the 44.6% reduction is measured relative
               0                                                           0
                                                                                                             to the generated (not original) description, reflecting addi-
                    Overall    Compress     Generate+                            Evaluation    SkillsBench   tional compressibility in LLM-generated text. Overall, Stage 1
                   (N=600)     Only (171) Compress (429)                        Set (N=600)     (17 tasks)
                                                                                                             achieves 48.0% mean description token reduction (median
                      Fig. 4. Token reduction achieved by S KILL R EDUCER.                                   59.0%, 95% CI: [45.2%, 50.8%]).
                                                                                                                Body compression achieves a mean token reduction of
                                                                                                             39.0% (median 43.0%, 95% CI: [36.2%, 41.8%]), saving an
Additionally, we use SkillsBench (87 tasks across 229 skills                                                 average of ∼1,000 tokens per skill. On SkillsBench (84 of 87
with deterministic pytest verifiers) as an independent external                                              tasks successfully compressed), body tokens drop from 359K
benchmark.                                                                                                   to 84K (75.0% mean per-task reduction), as these curated
                                                                                                             skills tend to have longer, more compressible bodies.
Conditions. We evaluate each task under three setups: Condi-
                                                                                                             Scalability to Wild Skills. To validate that compression
tion D establishes a lower bound by providing the agent with
                                                                                                             generalizes beyond our evaluation set, we apply Stage 2 Gate 1
no skill at all; Condition A serves as our baseline by providing
                                                                                                             (compression + faithfulness check, no task evaluation) to a
the original, uncompressed skill body and all references; and
                                                                                                             stratified sample of 200 skills drawn from the 55,315 Wild
Condition C tests S KILL R EDUCER by providing only the
                                                                                                             dataset (198 successful), stratified by body length and file
compressed core and loading references on demand.
                                                                                                             structure. The results confirm scalability: mean core reduction
Metrics. We report: (1) compression ratio = 1 − |b∗ |/|s.b|,                                                 is 77.5% (median 81.5%), with a clear length-dependent
(2) pass rate = fraction of skills where scoreC ≥ scoreA ,                                                   pattern: tiny skills (<500 tokens) achieve 58.8% reduction,
(3) improvement rate = fraction of skills where scoreC >                                                     medium skills (1–3K tokens) achieve 79.1%, large skills
scoreA , and (4) retention (Eq. 4). All intervals are bootstrap                                              (>3K tokens) achieve 89.1%, and extra-large skills (>10K to-
95% CIs (10,000 resamples). Since each skill is evaluated                                                    kens) reach 95.8%. Faithfulness verification passes for 74.7%
under both conditions A and C (paired design) and scores are                                                 (148/198) of sampled skills. The higher compression rates
bounded in [0, 1] with 19.8% ceiling cases (D=A=C=1.0),                                                      compared to the evaluation set (77.5% vs. 39%) are partly
we use the non-parametric Wilcoxon signed-rank test for                                                      due to the absence of Gate 2 feedback (which promotes
pairwise comparisons, with Cohen’s d as an approximate effect                                                items back to core, reducing compression) and partly due
size. The baseline comparison (Table IV) uses one-sided sign                                                 to the composition of wild skills: longer bodies offer more
tests due to the high proportion of ceiling ties.                                                            redundancy to remove.
Implementation. Stage 1 uses DeepSeek-V3 [12] for descrip-                                                   End-to-End Token Savings. Using our empirical core ratio
tion segmentation, compression, and adversarial skill genera-                                                ρ=0.383 and a reference loading rate p=0.3 (from Gate 2
tion, and DeepSeek-R1 [13] as the simulated routing oracle;                                                  tool-call logs; see Proposition 2 in Appendix E for the formal
Phase 2 real-trigger validation runs through the Claude Code                                                 derivation), the expected body cost is (ρ + p(1−ρ)) · |s.b| =
CLI [1]. Stage 2 uses DeepSeek-V3 for content classification,                                                0.568 · |s.b|, a 43.2% reduction before core compression. An
body compression, reference deduplication, and faithfulness                                                  end-to-end analysis confirms mean input savings of 26.8%
verification. Task generation, agent execution, and evaluation                                               in the best case, without inflating agent output (+1.7% mean,
use Qwen3.5 [11], an open-source model, under a separate API                                                 −0.3% median). S KILL R EDUCER requires ∼20–40 LLM calls
key and session to prevent information leakage between com-                                                  per skill; at the average rate of commonly-used low-cost open-
pression and evaluation. Section V-E further evaluates general-                                              source models (∼$0.3/M input tokens), compressing 600 skills
ization across five models from four families. All tokenization                                              costs ∼$14–18, a one-time expense amortized within a few
uses OpenAI’s cl100k_base encoder via tiktoken.                                                              hundred invocations per skill.

Scale. In total, the evaluation compresses 600 skills through                                                Finding: RQ1: S KILL R EDUCER achieves 48% description
both stages, generates and evaluates 3,000 tasks across three                                                compression and 39% body compression, with end-to-end
conditions (D/A/C), validates routing on 600 skills in real                                                  savings of 26.8%. Compression scales to wild skills (77.5%
agent environments, and tests generalization across 5 mod-                                                   on 198 samples) and is economically viable ($14–18 for
els from 4 families and an independent agent framework.                                                      600 skills).
Including ablation (50 skills × 6 conditions), baseline compar-
isons (4 methods), and wild-skill validation (198 skills), this                                              C. RQ2: Functional Quality
constitutes one of the largest evaluations of LLM agent skill                                                Routing Preservation (Stage 1). To validate that compressed
optimization to date.                                                                                        descriptions still trigger correctly, we deploy each skill with
                             TABLE III                                                                   TABLE V
                 G ATE 2 TASK EVALUATION (N=600).                                     S TAGE 1 REAL - TRIGGER VALIDATION (N=600).

                            D       A          C         pass rate                  Metric                                            Value
       All (600)           0.684   0.722     0.742        86.0%                     Direct pass (no recovery needed)            252 (42.0%)
       Official (87)       0.696   0.743     0.831          —                       Pass after selective restore                245 (40.8%)
       Community (464)     0.691   0.713     0.724          —                       Fallback to original description              39 (6.5%)
       Wild (49)           0.619   0.758     0.773          —                       Obsolescence (original fails too)            64 (10.7%)
       Non-ceiling (481)   0.606   0.653     0.678        82.5%
                                                                                    Total routing preserved               536/536 (100%)
       C vs. A: p=0.002**, d=0.107, C>A 25.3%, C<A 14.0%                            Description compression (passed)           65% mean
       C vs. D: p<0.001***, d=0.171

                                                                                                      TABLE VI
                         TABLE IV                                                       A BLATION STUDY (50 SKILLS × 5 TASKS ).
BASELINE COMPARISON (N=50, SAME TOKEN BUDGET ). O NE - SIDED SIGN
                  TESTS ON NON - TIED PAIRS .                               Cond.     Components                        Score      Ret.       ∆A
                                                                            D         (no skill)                        0.559     0.596   −0.380
    Method                 Score   Retention       W/T/L             p
                                                                            A         Original                          0.939     1.000    —
    A (Original)           0.921      —
                                                                            C         Full pipeline                     0.926     0.987   −0.012
    C (S KILL R EDUCER)    0.909     0.949           —            —
                                                                            C1        Desc. only                        0.925     0.985   −0.014
    P (LLMLingua)          0.767     0.820         28/16/6    <0.001        C2        Body compress (no classify)       0.882     0.940   −0.056
    L (LLM direct)         0.866     0.918         19/26/5    0.003         C3        Ref deduplication only            0.944     1.000   +0.005
    T (Truncation)         0.791     0.845         27/17/6    <0.001        C4        Compress all (no classify)        0.863     0.919   −0.076
    R (Random sent.)       0.694     0.750         38/10/2    <0.001


                                                                         DUCER significantly outperforms all four (p ≤ 0.003). LLM-
its compressed description and test whether the agent invokes            Lingua’s low retention (0.820) reflects a fundamental mis-
it for the same queries (Section IV-A). Table V shows the                match: perplexity-based pruning discards linguistically pre-
results across all 600 skills: 252 (42.0%) passed directly, 245          dictable but operationally critical tokens, while our taxonomy
(40.8%) required selective restore, and 39 (6.5%) fell back              preserves all core rules.
to the original description, yielding 536/536 (100%) routing             External Validation. As an independent check free of LLM
preservation among non-obsolete skills. The high restore rate            judges, we evaluate on SkillsBench [16] (87 tasks, determin-
confirms the two-phase design: Phase 1’s simulated oracle                istic pytest verifiers): all 87 pass under both A and C with
is fast but overly optimistic, and Phase 2 catches over a                zero regression, though condition D already passes 86/87,
third of over-compressed descriptions. The remaining 64 skills           indicating a ceiling effect. Our Gate 2 evaluation (where D
(10.7%) did not trigger even with the original description,              scores only 0.684) better captures the value of skill content.
suggesting skill obsolescence (Section V-E).
Task Evaluation (Stage 2). Table III shows the Gate 2 results            Finding: RQ2: Compression preserves quality (86.0% pass
across all 600 skills. The core result is that compression               rate, 87/87 on SkillsBench) and outperforms four base-
preserves functional quality: 86.0% of skills (95% CI: [83.1%,           lines (p ≤ 0.003). A less-is-more effect emerges where
88.7%]) have scoreC ≥ scoreA , with 25.3% improving and                  compression improves performance; only 4.7% are true
only 14.0% regressing. The advantage holds after excluding               compression failures.
ceiling-effect skills (N=481, p = 0.010). Counter-intuitively,
condition C outperforms condition A on average (0.742 vs.                D. RQ3: Component Contribution
0.722, p = 0.002, d = 0.107), suggesting a less-is-more                  Ablation Study. To quantify the contribution of each pipeline
effect where non-essential content distracts the agent from              component, we evaluate six conditions on 50 skills (Table VI).
core instructions [14], [15]. The effect scales with body length         Taxonomy-driven classification is the key component: without
(+11.8pp for official skills vs. +1.1pp for community). Among            it (C4), retention drops to 0.919, a 6.8pp gap versus the full
the 84 regression cases (14.0%), half are attributable to skill          pipeline. Reference deduplication is the safest component: C3
obsolescence (the agent performs equally well without the                achieves retention 1.000 and even outperforms the original
skill), 17% to evaluation noise, and only 33% to true com-               (0.944 > 0.939), since it keeps the full body untouched and
pression regression, accounting for only 4.7% of all skills. The         only removes redundant reference content, a pure less-is-more
recurring failure mode is example-as-specification: examples             gain. Description compression (C1) has negligible effect on
that implicitly define expected behavior are moved to reference          task performance (∆A = −0.014), as it operates on the routing
modules.                                                                 layer.
Baseline Comparison. We compare against four baselines at                   The Gate 2 feedback loop also contributes to quality: 38
the same token budget (Table IV): LLMLingua [5] (perplexity-             of 600 skills (6.3%) triggered at least one feedback iteration;
based pruning), LLM direct compression, truncation, and ran-             22 recovered in the first round, and 9 of the remaining
dom sentence removal (50 skills, 3–5 tasks each). S KILL R E -           16 recovered in the second (31/38 = 81.6% total recovery),
                             TABLE VII                                                        TABLE VIII
     S ENSITIVITY ANALYSIS : RETENTION BY COMPRESSION RATIO .           C ROSS - MODEL EVALUATION (N=30 SKILLS , 5 TASKS EACH ).

      Compression    N     Retention   Pass    C>A    C<A                     Model            scoreA   scoreC    retention
      <20%          248     0.956      87.5%    34      31                    GLM-5            0.926     0.962     0.986
      20–40%         58     0.939      84.5%    15       9                    DeepSeek-V3      0.936     0.963     0.978
      40–60%         86     0.910      81.4%    25      16                    Qwen3-max        0.931     0.930     0.955
      60–80%        126     0.931      85.7%    40      18                    GPT-OSS-120B     0.951     0.958     0.982
      >80%           82     0.942      87.8%    30      10                    Qwen2.5-7B       0.920     0.893     0.939
                                                                              Mean             0.933     0.941     0.965

suggesting diminishing returns beyond the first iteration. These
feedback-triggering skills are systematically harder: longer       Cross-Framework Validation. To verify that compressed
bodies (2,990 vs. 1,673 tokens) and lower core-rule proportion     skills transfer across agent frameworks, not just models, we
(43.2% vs. 51.1%).                                                 deploy 30 skills on OpenCode (v1.2.27), an open-source
Sensitivity to Compression Level. Table VII breaks down            coding agent with 120K+ GitHub stars, using its native skill
retention by compression ratio. Retention stays in the range       mechanism. OpenCode differs from our pipeline: it has its
0.910–0.956 from light (<20%) to aggressive (>80%) com-            own system prompt, tool registry, and skill routing via a
pression, with pass rates consistently above 80%, confirming       dedicated skill tool. We use DeepSeek-V3 as the backend
that aggressive compression does not systematically increase       and evaluate 3 tasks per skill under conditions A and C.
risk.                                                              Results on 30 skills show mean retention of 0.944, consistent
Finding: RQ3: Taxonomy classification is the key compo-            with the 0.949 observed in our main baseline comparison
nent (6.8pp gap without it). The feedback loop recovers            (Table IV). Compressed skills score 0.764 vs. originals at
82% of failing skills. Retention is stable across all com-         0.751, again exhibiting the less-is-more effect.
pression levels.                                                   Skill Obsolescence. As LLMs grow more capable, skills may
                                                                   become redundant: 10.7% of skills in Stage 1 did not trigger
                                                                   even with original descriptions, and condition D achieves
E. RQ4: Cross-Model and Cross-Framework Generalization             98.9% on SkillsBench. Yet skills remain essential for weaker
                                                                   models: Qwen2.5-7B shows the largest gap between conditions
   To test whether compression benefits transfer across models,    A and D, suggesting that smaller models benefit most from
we evaluate 30 skills on five models spanning four model           skill content. This tension motivates adaptive skill lifecycle
families: Qwen3-max [11] (strong, proprietary), DeepSeek-          management: Gate 2 can naturally identify candidates for
V3 [12] (the compression model), Qwen2.5-7B [17] (weak, 7B         retirement.
parameters), GLM-5 [18] (Zhipu family), and GPT-OSS-120B
(open-source, 120B parameters). All skills were compressed         Finding: RQ4: Compression transfers across four model
using DeepSeek-V3; the evaluation uses the full condition C        families (mean retention 0.965) and to an independent agent
setup with read_file tools for reference loading (flat in-         framework (OpenCode, retention 0.944). Model obsoles-
jection for GPT-OSS-120B, which lacks tool-calling support),       cence affects 10.7% of skills, motivating adaptive skill
and 5 tasks per skill.                                             lifecycle management.
   Table VIII shows retention ranging from 0.939 (Qwen2.5-
7B) to 0.986 (GLM-5), with a mean of 0.965 across four model
                                                                                       VI. R ELATED W ORK
families. The weak model (Qwen2.5-7B) achieves retention
0.939, confirming that compressions produced by a strong           Prompt Compression and Context Management. LLMLin-
model transfer to substantially smaller models. GPT-OSS-           gua [5], [19] and Selective Context [20] prune low-perplexity
120B achieves retention 0.982 despite using flat injection (no     tokens, Gisting [7] learns soft token embeddings, and RE-
tool-calling support), indicating compression is robust even       COMP [21] trains a compressor for retrieval-augmented gen-
without progressive disclosure. DeepSeek-V3 (the compres-          eration; see [22] for a comprehensive survey. Shi et al. [23]
sion model) achieves 0.978.                                        compress tool documentation (16×) but require task-specific
Cross-Compressor Validation. Table VIII fixes the                  training data. These methods treat the input as a flat token
DeepSeek-V3 compressor and varies the evaluator; here              sequence, which is effective for homogeneous text but cannot
we fix the evaluator and vary the compressor. We re-compress       distinguish actionable rules from supplementary examples
the same 30 skills using Qwen3-max and Qwen2.5-7B                  within a skill. On the context management side, RAG [24] and
instead of DeepSeek-V3. Retention remains stable: 0.897            planning frameworks [25] manage what enters the context win-
(Qwen3-max) and 0.874 (Qwen2.5-7B) vs. 0.896 (DeepSeek-            dow, while AgentCompress [26] compresses agent interaction
V3), indicating that the pipeline’s structure-aware design,        histories. Levy et al. [27] show that context inflation degrades
not the compression model’s capability, drives the quality         LLM performance by 13–85%, providing independent support
preservation.                                                      for our less-is-more finding. S KILL R EDUCER is training-free
and adapts classical SE techniques, including software debloat-               [4] A. Zeller and R. Hildebrandt, “Simplifying and isolating failure-inducing
ing [3], delta debugging [4], [28], and program slicing [10], to                  input,” IEEE Transactions on Software Engineering, vol. 28, no. 2, pp.
                                                                                  183–200, 2002.
exploit the internal structure of skills, applying type-specific              [5] H. Jiang, Q. Wu, C.-Y. Lin, Y. Yang, and L. Qiu, “Llmlingua: Com-
compression while reducing the initial context footprint and                      pressing prompts for accelerated inference of large language models,”
preserving access to full content on demand.                                      in Proceedings of the Conference on Empirical Methods in Natural
                                                                                  Language Processing, 2023, pp. 13 358–13 376.
Tool and Skill Ecosystems. ToolBench [29], API-Bank [30],                     [6] J. Nielsen, “Progressive disclosure,” Nielsen Norman Group,
and AgentBench [31] benchmark tool selection and agent                            2006.      [Online].    Available:     https://www.nngroup.com/articles/
capabilities, while Yang et al. [32] analyze 31K skills from                      progressive-disclosure/
                                                                              [7] J. Mu, X. Li, and N. Goodman, “Learning to compress prompts with gist
a security perspective. APE [33] and CodeAct [34] optimize                        tokens,” Advances in Neural Information Processing Systems, vol. 36,
prompts at authoring time. In contrast, S KILL R EDUCER op-                       pp. 19 327–19 352, 2023.
erates post-authoring as a build-time pass, complementing                     [8] J. M. Ford, “Content analysis: An introduction to its methodology,”
                                                                                  Personnel psychology, vol. 57, no. 4, p. 1110, 2004.
authoring-time and runtime approaches.
                                                                              [9] G. Guest, A. Bunce, and L. Johnson, “How many interviews are enough?
                                                                                  an experiment with data saturation and variability,” Field Methods,
                   VII. T HREATS TO VALIDITY                                      vol. 18, no. 1, pp. 59–82, 2006.
                                                                             [10] M. Weiser, “Program slicing,” IEEE Transactions on Software Engineer-
Internal Validity. LLM-based classification introduces ran-                       ing, vol. SE-10, no. 4, pp. 352–357, 1984.
domness; we mitigate this with temperature 0, conservative                   [11] Qwen Team, “Qwen3 technical report,” arXiv preprint
fallbacks, and the feedback loop. Gate 2 serves dual roles                        arXiv:2505.09388, 2025.
                                                                             [12] DeepSeek-AI, “DeepSeek-V3 technical report,” arXiv preprint
(feedback signal and evaluation criterion), so the 86.0%                          arXiv:2412.19437, 2024.
pass rate reflects optimization-to-criterion; the independent                [13] ——, “DeepSeek-R1: Incentivizing reasoning capability in LLMs via
SkillsBench (87/87) partially mitigates this. We use sepa-                        reinforcement learning,” arXiv preprint arXiv:2501.12948, 2025.
                                                                             [14] N. F. Liu, K. Lin, J. Hewitt, A. Paranjape, M. Bevilacqua, F. Petroni, and
rate models for compression (DeepSeek-V3) and evaluation                          P. Liang, “Lost in the middle: How language models use long contexts,”
(Qwen3.5 [11]), and validate the LLM judge against deter-                         Transactions of the Association for Computational Linguistics, vol. 12,
ministic code-execution verifiers (κ=0.939 on 1,646 tasks).                       pp. 157–173, 2024.
                                                                             [15] F. Shi, X. Chen, K. Misra, N. Scales, D. Dohan, E. H. Chi, N. Schärli,
External Validity. All 600 skills use the skill protocol pro-                     and D. Zhou, “Large language models can be easily distracted by
posed by Anthropic [1]; generalization to other platforms (Cur-                   irrelevant context,” in Proceedings of the International Conference on
sor, Windsurf) remains untested. The cross-model evaluation                       Machine Learning, 2023.
                                                                             [16] X. Li, W. Chen, Y. Liu, S. Zheng, X. Chen, Y. He, Y. Li, B. You, H. Shen,
covers five models from four families on 30 skills; additional                    J. Sun et al., “SkillsBench: Benchmarking how well agent skills work
families (e.g., Llama) remain untested. A stratified study on                     across diverse tasks,” arXiv preprint arXiv:2602.12670, 2026.
198 wild skills confirms compression scalability but lacks                   [17] Qwen Team, “Qwen2.5 technical report,” arXiv preprint
Gate 2 evaluation due to cost.                                                    arXiv:2412.15115, 2024.
                                                                             [18] GLM Team, “ChatGLM: A family of large language models from GLM-
                                                                                  130B to GLM-4 all tools,” arXiv preprint arXiv:2406.12793, 2024.
                        VIII. C ONCLUSION                                    [19] H. Jiang, Q. Wu, X. Luo, D. Li, C.-Y. Lin, Y. Yang, and L. Qiu,
                                                                                  “Longllmlingua: Accelerating and enhancing llms in long context sce-
   We studied 55,315 LLM agent skills and found sys-                              narios via prompt compression,” in Proceedings of the Annual Meeting
temic token inefficiencies across descriptions, bodies, and                       of the Association for Computational Linguistics, 2024, pp. 1658–1677.
references. S KILL R EDUCER addresses this through delta-                    [20] Y. Li, B. Dong, F. Guerin, and C. Lin, “Compressing context to enhance
                                                                                  inference efficiency of large language models,” in Proceedings of the
debugging-based routing compression (48%) and taxonomy-                           Conference on Empirical Methods in Natural Language Processing,
driven progressive disclosure (39% body reduction), achieving                     2023.
an 86% pass rate across 600 skills with a less-is-more effect                [21] F. Xu, W. Shi, and E. Choi, “Recomp: Improving retrieval-augmented
                                                                                  lms with compression and selective augmentation,” arXiv preprint
where compression improves performance. Results transfer                          arXiv:2310.04408, 2023.
across five models from four families (retention 0.965) and to               [22] Z. Li, Y. Liu, Y. Su, and N. Collier, “Prompt compression for large
an independent agent framework (retention 0.944). Only 4.7%                       language models: A survey,” arXiv preprint arXiv:2410.12388, 2024.
                                                                             [23] Y. Xu, Y. Feng, H. Mu, Y. Hou, Y. Li, X. Wang, W. Zhong, Z. Li, D. Tu,
of skills are true compression failures; the remainder stem                       Q. Zhu et al., “Concise and precise context compression for tool-using
from skill obsolescence, a broader ecosystem issue motivating                     language models,” arXiv preprint arXiv:2407.02043, 2024.
model-adaptive skill lifecycle management. We will release                   [24] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal,
                                                                                  H. Küttler, M. Lewis, W.-t. Yih, T. Rocktäschel et al., “Retrieval-
S KILL R EDUCER as an open-source build-time tool for skill                       augmented generation for knowledge-intensive NLP tasks,” in Advances
authors and the broader agent community.                                          in Neural Information Processing Systems, 2020.
                                                                             [25] X. Huang, W. Liu, X. Chen, X. Wang, H. Wang, D. Lian, Y. Wang,
                            R EFERENCES                                           R. Tang, and E. Chen, “Understanding the planning of LLM agents: A
                                                                                  survey,” arXiv preprint arXiv:2402.02716, 2024.
 [1] Anthropic, “Claude code docs,” 2025. [Online]. Available: https:        [26] Z. A. K. Taha, M. M. Uddin, and S. Alam, “Agentcompress: Task-aware
     //docs.anthropic.com/en/docs/claude-code                                     compression for affordable large language model agents,” arXiv preprint
 [2] H. He, C. Miller, S. Agarwal, C. Kästner, and B. Vasilescu, “Speed          arXiv:2601.05191, 2026.
     at the cost of quality: How cursor ai increases short-term velocity     [27] Y. Du, M. Tian, S. Ronanki, S. Rongali, S. Bodapati, A. Galstyan,
     and long-term complexity in open-source projects,” arXiv preprint            A. Wells, R. Schwartz, E. A. Huerta, and H. Peng, “Context length alone
     arXiv:2511.04427, 2025.                                                      hurts LLM performance,” arXiv preprint arXiv:2510.05381, 2025.
 [3] A. Quach, A. Prakash, and L. Yan, “Debloating software through piece-   [28] K. H. Levin, N. Van Kempen, E. D. Berger, and S. N. Freund, “Chatdbg:
     wise compilation and loading,” in Proceedings of the USENIX Security         Augmenting debugging with large language models,” Proceedings of the
     Symposium, 2018.                                                             ACM on Software Engineering, vol. 2, pp. 1892–1913, 2025.
[29] Y. Qin, S. Liang, Y. Ye, K. Zhu, L. Yan, Y. Lu, Y. Lin, X. Cong,                                               TABLE IX
     X. Tang, B. Qian et al., “ToolLLM: Facilitating large language models                B EFORE / AFTER COMPRESSION OF THE M A R K E T I N G - S T R A T E G Y - P M M
     to master 16000+ real-world APIs,” in Proceedings of the International                                           SKILL .
     Conference on Learning Representations, 2024.
[30] M. Li, Y. Zhao, B. Yu, F. Song, H. Li, H. Yu, Z. Li, F. Huang, and Y. Li,                      Component                    Original   Compressed      Reduction
     “API-Bank: A comprehensive benchmark for tool-augmented LLMs,”
     in Proceedings of the Conference on Empirical Methods in Natural                               Description                    87 tok         32 tok          63%
     Language Processing, 2023.                                                                     Body (always loaded)        2,543 tok        540 tok          79%
[31] X. Liu, H. Yu, H. Zhang, Y. Xu, X. Lei, H. Lai, Y. Gu, H. Ding, K. Men,                        References (on demand)      9,476 tok      6,691 tok          29%
     K. Yang et al., “Agentbench: Evaluating llms as agents,” in Proceedings                        Total if all loaded        12,019 tok      7,231 tok          40%
     of the International Conference on Learning Representations, 2024.                             Core-only invocation        2,543 tok        540 tok          79%
[32] Y. Liu, W. Wang, R. Feng, Y. Zhang, G. Xu, G. Deng, Y. Li, and
     L. Zhang, “Agent skills in the wild: An empirical study of security
     vulnerabilities at scale,” arXiv preprint arXiv:2601.10338, 2026.                                                  A PPENDIX B
[33] Y. Zhou, A. I. Muresanu, Z. Han, K. Paster, S. Pitis, H. Chan, and
     J. Ba, “Large language models are human-level prompt engineers,” in
                                                                                                                    GMM M ODEL S ELECTION
     Proceedings of the International Conference on Learning Representa-               Figure 5 shows the silhouette score analysis used to select
     tions, 2022.
[34] X. Wang, Y. Chen, L. Yuan, Y. Zhang, Y. Li, H. Peng, and H. Ji,
                                                                                    k = 5 for the GMM clustering. The silhouette score reaches
     “Executable code actions elicit better llm agents,” in Proceedings of          its first local peak at k = 5 (0.393), matching our five-category
     the International Conference on Machine Learning, 2024.                        taxonomy; higher values of k do not consistently improve
                                                                                    separation.
                    A PPENDIX A
    RUNNING E XAMPLE : M A R K E T I N G - S T R A T E G Y - P M M
                                                                                                0.40
   We       illustrate   the     full    pipeline    on      the
                                                                                                0.38


                                                                                 Silhouette Score
marketing-strategy-pmm skill (product marketing,
positioning, GTM strategy).
Stage 1: Description. (87 → 32 tokens, 63% reduction).
                                                                                                0.36
The original description enumerates every feature and trig-
ger phrase: “Product marketing, positioning, GTM strategy,
                                                                                                0.34
competitive intelligence. . . Use when developing positioning,
planning product launches, creating messaging, analyzing
                                                                                                0.32
                                                                                                                             k=5 (first local peak, sil=0.393)
competitors, entering new markets, enabling sales, or when                                      0.30
user mentions product marketing, positioning, GTM, go-to-                                                      2              4            6            8
market. . . ”. DDMIN identifies that the trigger-phrase list is                                                      Number of Components (k)
redundant because the router can infer triggers from the feature
keywords alone. The 1-minimal result: “Product marketing,                           Fig. 5. GMM model selection. k = 5 is the first local peak (silhouette =
positioning, GTM strategy, competitive intelligence. Tools:                         0.393), matching the five-category taxonomy.
ICP definition, April Dunford methodology, launch playbooks,
battlecards, market entry guides”.                                                                                        A PPENDIX C
Stage 2: Body. (2,543 → 540 tokens, 79% reduction). The                                                                DATASET S TATISTICS
classifier identifies table-of-contents entries and workflow                           Table X provides detailed statistics of all datasets used in
explanations as background, persona-specific messaging as                           this work.
examples, and HubSpot configuration snippets as templates.
The remaining core (KPIs, methodology steps, decision cri-                                                                     TABLE X
                                                                                                                           DATASET STATISTICS .
teria) is compressed into concise bullet points. Three body-
derived reference modules are created with routing metadata:                                         Dataset                          N     Body (tok)     Desc (tok)
templates.md (327 tok, when: “you need to WRITE Hub-
                                                                                                     Wild                         55,315          2,796         45.9
Spot configs”), examples.md (684 tok, when: “you need to                                             SkillHub                        100          5,922        47.78
SEE persona messaging”), background.md (602 tok, when:                                               Community                       620          1,400        27.21
“you need to understand positioning methodologies”).                                                 Evaluation (Official)             87           —             —
Stage 2: Original References. (9,476 → 6,691 tokens,                                                 Evaluation (Community)           464           —             —
                                                                                                     SkillsBench                 87 tasks           —             —
29% reduction). Four external reference files are deduplicated
against the core and annotated with routing metadata.
End-to-End. Invocation cost drops from 12,019 to 540 to-                                                                  A PPENDIX D
kens for core-only tasks (96%), or to 7,231 tokens if all                                                            Q UALITY S AFEGUARDS
references are loaded (40%). Gate 2 confirms scoreC =1.0 vs.                           S KILL R EDUCER’s pipeline is designed to maximize the
scoreA =0.93.                                                                       likelihood that scoreC ≥ scoreA through three mechanisms
   Table IX summarizes the end-to-end compression.                                  acting in sequence:
                                                                                                     (i)      (i+1)                        (i+1)
   1) Gate 1 (Faithfulness). After compression, an LLM ver-               this assumption, since Icore ⊆ Icore , we have scoreC          ≥
                                                                                (i)
       ifies that all key operational concepts from the original          scoreC .
       body are preserved in the compressed core (C(s.b) ⊆                   Note that the monotonicity assumption in (iii) does not
       C(b∗ )). If any concept is missing, the compression is             always hold in practice: adding content can distract the agent
       rolled back to the original for that content type.                 (our less-is-more finding). However, the promoted items P (i)
   2) Gate 2 + Feedback Loop. If scoreC < scoreA on                       are specifically selected to address failed rubric criteria, mak-
       any task, the system identifies which non-core items               ing distraction unlikely for these targeted additions. Empiri-
       caused the failure and promotes them to core. The                  cally, the loop improves retention for the majority of triggered
       body is recompressed and retested (up to two iterations).          skills: 71.1% (27/38) achieve scoreC ≥ scoreA after at most
       This monotonically increases |b∗ | until task performance          two iterations. The remaining 28.9% are cases where (iii)’s
       recovers.                                                          monotonicity assumption is violated; the promoted items in-
   3) Fallback. If the feedback loop fails to restore scoreC ≥            troduce distraction that offsets their informational benefit.
       scoreA after two iterations, the current best compression
       is kept (i.e., the version with the most promoted items),          B. Expected Cost Under Progressive Disclosure
       which represents the closest approximation to the orig-            Proposition 2 (Expected Invocation Cost). Let a skill s have
       inal.                                                              body s.b with |I| items, of which a fraction ρ are classified as
   This means the only case where scoreC < scoreA can                     core. After compression, the core module has ρ · |s.b| tokens
occur in practice is when the LLM-generated evaluation tasks              (before core-internal compression) and k reference modules
in Gate 2 do not cover the failure mode that manifests at                 R∗ = {r1∗ , . . . , rk∗ }. If each reference is loaded independently
deployment time, a limitation of any finite test suite, analogous         with probability pj , the expected invocation cost is:
to the incompleteness of software testing.                                                                                  k
                                                                                                                            X
   In our experiments, across 600 skills, 86.0% achieve                          E[Cost′ (s)] = |s′ .d| + α · ρ · |s.b| +         pj · |rj∗ |      (5)
scoreC ≥ scoreA . The 14.0% with regression are typically                                                                   j=1
skills with deeply interleaved content where examples serve as
                                                                          where α ∈ (0, 1] is the core-internal compression factor
implicit rules; the classifier moves them to reference modules,
                                                                          (merging and tightening of core rules).
but they are needed in the always-loaded core. This represents
a fundamental limitation of taxonomy-based classification:                Proof. The description s′ .d and compressed core α · ρ · |s.b|
when authors intentionally embed rules within examples,                   are always loaded. Each reference rj∗ is loaded only when the
automated separation can lose implicit dependencies.                      agent issues a read_file call, which occurs with probability
                                                                          pj . By linearity of expectation, the total expected cost follows.
                         A PPENDIX E
                    T HEORETICAL A NALYSIS
  We formalize two properties of S KILL R EDUCER: the con-                Instantiation with Empirical Values. From our evaluation:
vergence guarantee of the feedback loop, and the expected                 ρ = 0.383, α ≈ 0.63 (core-internal compression from Gate 1
token cost under progressive disclosure.                                  data), k ≈ 2.1 reference modules per skill (mean), and p ≈
                                                                          0.30 (mean reference loading rate from Gate 2 tool-call logs).
A. Feedback Loop Convergence                                              Assuming uniform pj = p and mean reference size |rj∗ | ≈
Proposition 1 (Monotone Convergence of Gate 2 Feedback).                  0.617 · |s.b|/k (the non-core content, evenly split):
Let I = {x1 , . . . , xn } be the set of all items in a skill body, and
      (0)
let Icore ⊆ I be the initial core set produced by the classifier.          E[Cost′ (s)] ≈ |s′ .d| + (0.63 × 0.383 + 0.30 × 0.617) · |s.b|
At each feedback iteration i, the promotion operator P adds
                   (i)          (i+1)      (i)                                          = |s′ .d| + (0.241 + 0.185) · |s.b|
items from I\Icore to form Icore = Icore ∪P (i) , where P (i) ̸= ∅
whenever Gate 2 fails. Then:                                                            = |s′ .d| + 0.426 · |s.b|                                  (6)
                                                                 (0)
   (i) The core set is monotonically non-decreasing: Icore ⊆                This yields a 57.4% expected body cost reduction in the
          (1)
        Icore ⊆ · · ·                                                     best case (description cost is negligible: mean 45.9 tokens vs.
                                                      (0)
  (ii) The loop terminates in at most |I| − |Icore | iterations.          body mean 2,796 tokens). In a conservative scenario (α = 1.0,
 (iii) If Gate 2 is monotone in coverage (adding items never              no core-internal compression; p = 0.5, high reference usage),
                                          (i+1)           (i)
        decreases scoreC ), then scoreC          ≥ scoreC .               the reduction drops to 1 − (0.383 + 0.5 × 0.617) = 30.9%.
                                              (i)       (i+1)     (i)     Our empirical measurement of 26.8%–43.2% falls within this
Proof. (i) By construction, P (i) ⊆ I \ Icore , so Icore ⊇ Icore .
                (i+1)      (i)                           (i)              range, with the variance driven by heterogeneous skill lengths,
   (ii) Since |Icore | > |Icore | when P (i) ̸= ∅, and |Icore | ≤ |I|,    compression ratios, and reference loading patterns across the
                                                 (0)
the loop terminates after at most |I| − |Icore | iterations. In           490 analyzed skills.
practice, we cap at K = 2 iterations.
   (iii) The monotonicity assumption states that providing
more skill content to an agent cannot decrease task perfor-
mance, i.e., I ⊆ I ′ =⇒ scoreC (I ′ ) ≥ scoreC (I). Under

