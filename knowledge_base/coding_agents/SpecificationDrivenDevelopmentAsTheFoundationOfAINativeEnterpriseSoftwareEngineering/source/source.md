# Specification-Driven Development as the Foundation of AI-Native Enterprise Software Engineering
Source: https://arxiv.org/abs/2607.16680
Kind: pdf
Fetched: 2026-12-09T12:45:38.891408+00:00
Tool: pdfparse

## SPECIFICATION-DRIVEN DEVELOPMENT AS THE FOUNDATION OF AI-NATIVE ENTERPRISE SOFTWARE ENGINEERING

**Mamdouh Alenezi**
Saudi Data and Artificial Intelligence (SDAIA)

Riyadh, Saudi Arabia


July 21, 2026


**ABSTRACT**


Large language models (LLMs) and agentic AI systems are shifting software engineering from manual coding toward intent specification, architecture, verification, and governance. Two contrasting paradigms have emerged: vibe coding, a conversational, intuition-driven approach where AIgenerated artifacts are accepted primarily by observed behavior, and Specification-Driven Development (SDD), which treats structured, machine-readable specifications as the authoritative source of
truth from which implementations are generated and verified. This article makes three contributions.
First, drawing on a systematically verified corpus of peer-reviewed and preprint literature, it identifies recurring failure modes of ungoverned conversational generation, including the productivityreliability paradox, architectural erosion from limited model context, increased security exposure,
and accumulating technical debt. Second, it introduces the Specification Governance Reference
Model (SGRM), a tool-independent framework that defines four-component specification contracts,
constrains stochastic generation within deterministic validation, formalizes three specification rigor
levels, and integrates generation, verification, and governance into a closed-loop architecture. Third,
it evaluates SGRM against ISO/IEC 25010, mapping quality characteristics to governance mechanisms and supporting empirical evidence, including enterprise studies reporting a 73% reduction
in security defects under constitutional specification constraints and a 50% reduction in time-tomarket through specification-governed agentic delivery. The analysis argues that while vibe coding
is valuable for ideation and prototyping, enterprise-grade software requires specification governance
to transform probabilistic AI generation into deterministic, auditable engineering. Boundary conditions, threats to validity, and future research directions are discussed.


_**K**_ **eywords** Specification-Driven Development _·_ AI-Native Software Engineering _·_ Vibe Coding _·_ Large Language
Models _·_ Software Quality _·_ ISO/IEC 25010 _·_ Software Architecture _·_ Verification and Validation


**1** **Introduction**


The traditional software development lifecycle treated source code as the definitive blueprint and ultimate source of
truth for an application: requirements were translated by human hands into syntax, and that syntax constituted the
durable, version-controlled asset around which testing, review, and maintenance were organized. The maturation of
large language models (LLMs) and multi-agent systems has disrupted this hierarchy by separating cognitive architectural design from syntactic implementation. In the emerging model, developers declare intent and interface constraints
while autonomous systems synthesize code as a downstream—and, in the limit, transient—byproduct [1, 2]. Researchers have framed this transition as the arrival of _AI-native_ _software_ _engineering_, sometimes labeled Software
Engineering 3.0, in which AI acts as a collaborative agent integrated into every phase of the lifecycle rather than as
an auxiliary autocomplete tool [1, 3]. In this regime, code transitions from a scarce, laboriously crafted artifact to
an abundant, disposable commodity, and the discipline must reorganize around strategic orchestration of multi-agent
workflows, rigorous verification of AI-generated outputs, and structured human–AI collaboration [4].

A PREPRINT - JULY 21, 2026


This shift is not automatically benign. The speed of AI-assisted generation can compromise the structural integrity of
the resulting systems if it is not governed by methodological frameworks designed for the new division of labor [5,6].
Practice has polarized around two archetypes. The first, colloquially termed _vibe coding_ after a widely circulated post
by Karpathy [7], is a conversational, intuition-driven mode of AI-assisted development in which software emerges
through iterative natural-language dialogue, often without systematic review of the generated artifacts [6, 8]. The
second, _Specification-Driven Development_ (SDD), inverts the traditional workflow by elevating structured, machinereadable specifications to the position of authoritative source of truth, from which implementations are generated,
regenerated, and verified [2].


The empirical literature on these two practices has grown rapidly but remains fragmented across venues, publication
types, and levels of maturity: controlled experiments on productivity [9, 10], grey-literature studies of practitioner
behavior [6], security benchmarks and user studies [11–14], methodological treatments of SDD [2,15], and enterprise
case studies [16]. What is missing is a unifying, formally articulated account of _why_ specification governance addresses
the documented failure modes of ungoverned generation, and a systematic assessment of that account against the
quality-attribute demands that define enterprise-grade software.


This article addresses that gap. It is guided by three research questions:


    - **RQ1.** What failure modes of ungoverned, conversational AI code generation does the verifiable empirical
evidence identify with respect to enterprise quality attributes?


    - **RQ2.** Through which formal mechanisms does specification governance address these failure modes, and
how can those mechanisms be consolidated into a tool-independent reference model?


    - **RQ3.** To what extent does the published empirical evidence support specification-driven development as the
foundation of AI-native enterprise software engineering, and what are its boundary conditions?


In answering these questions, the article makes four contributions:


1. _An_ _evidence-based_ _failure-mode_ _analysis_ (Section 4) that consolidates the verified empirical record on ungoverned AI-assisted development into four recurring failure modes—the productivity–reliability paradox, architectural erosion, security exposure, and technical-debt accumulation—each traced to its underlying causal
mechanism.


2. _The_ _Specification_ _Governance_ _Reference_ _Model_ _(SGRM)_ (Section 5), a formal, tool-independent reference
model for AI-native development that (i) defines specifications as four-component contracts over functional obligations, quality constraints, constitutional constraints, and architectural structure; (ii) positions the
stochastic generator inside a deterministic validation boundary; (iii) formalizes the three tiers of specification
rigor identified in the practitioner literature [2]; and (iv) organizes these elements into a layered architecture
with a closed-loop regeneration algorithm and six falsifiable design propositions.


3. _An analytical evaluation against ISO/IEC 25010_ (Section 6) that maps each product quality characteristic of
the standard [17] to the documented risk it faces under ungoverned generation, the SGRM mechanism that
addresses it, and the published evidence supporting that mechanism, explicitly including counter-evidence
and unreplicated results.


4. _A_ _critical_ _discussion_ _and_ _research_ _agenda_ (Section 7) that identifies the boundary conditions under which
SDD is and is not warranted, the implications for the competency model of the enterprise engineer, and the
open empirical questions on which the argument’s weakest links depend.


Methodologically, the article follows a design-science structure [18,19]: the reference model is the designed artifact,
constructed from a systematically verified evidence corpus and evaluated by informed argument against an external
quality standard using only published empirical results (Section 3). The position defended is deliberately conditional
rather than absolutist: vibe coding is a legitimate and valuable instrument for ideation, prototyping, learning, and
accessibility [6, 8], and SDD carries authoring and maintenance costs that simpler contexts do not repay [2]. The
claim is that _where_ enterprise-grade quality attributes—testability, scalability, security, maintainability, traceability,
and regulatory compliance—are required, specification governance is the mechanism by which they are obtained from
stochastic generators.


The remainder of the article is organized as follows. Section 2 reviews the conceptual foundations of vibe coding and
SDD and their historical lineages. Section 3 describes the research method. Section 4 answers RQ1, Section 5 answers
RQ2, and Section 6 answers RQ3. Section 7 discusses implications and open questions, Section 8 examines threats to
validity, and Section 9 concludes.


2

A PREPRINT - JULY 21, 2026


**2** **Background and Related Work**


**2.1** **The AI-Native Paradigm Shift**


The intersection of LLMs and software engineering has produced what a growing body of literature characterizes as
a structural transformation of the discipline, reshaping development processes, required competencies, professional
roles, and educational outcomes [1, 20, 21]. Systematic reviews document substantial gains in implementation-phase
throughput across code generation, completion, repair, testing, and documentation tasks [20,21], while vision papers
argue that the next phase of the discipline—AI-native software engineering—will integrate trustworthy and efficient
AI as a first-class collaborator across the lifecycle [3]. The redistribution of cognitive labor is a consistent theme: engineers migrate from syntax production toward formal requirement specification, systematic verification, and system
orchestration [1,4,8]. It is precisely this redistribution that gives the specification a new centrality: when implementation is delegated, the artifact that expresses _what_ _is_ _to_ _be_ _implemented_ becomes the primary locus of engineering
judgment.


**2.2** **Vibe Coding:** **Definition and Conceptual Foundations**


The term _vibe_ _coding_ was coined informally by Karpathy in February 2025, describing a free-form conversational
style of producing software with LLMs in which the developer “gives in to the vibes” and largely ceases to inspect
the generated code [7]. The practice rests on the demonstrated capacity of neural models to synthesize code from
natural-language intent: Codex solved a substantial fraction of programming problems from docstring descriptions
alone [22], and AlphaCode achieved approximately median-human performance in competitive programming [23],
validating natural language as a viable programming interface.


Academic formalization followed quickly. Meske et al. define vibe coding as “a software development paradigm
where humans and generative AI engage in collaborative flow to co-create software artifacts through natural language
dialogue,” and analyze it as a _reconfiguration_ _of_ _intent_ _mediation_ : across nine decades of computing, the mediation
of developer intent has evolved from manual hardware manipulation through structured languages to the present shift
from deterministic instruction to probabilistic inference [8]. Fawzy et al. characterize the practice operationally:
coders—including novices and non-developers—rely on AI code generation through intuition and trial-and-error,
without necessarily understanding the underlying code or conducting rigorous review and testing [6]. Two properties explain both the appeal and the risk of the paradigm. First, it redistributes effort from syntax production toward
intent formulation and output evaluation, with acceptance decided by immediate behavioral observation—the “vibe”
of the current execution—rather than by verification against a pre-defined blueprint [6,8]. Second, it democratizes software creation, dramatically lowering the barrier to exploratory programming for non-developers [6]. These properties
make vibe coding a genuine socio-technical innovation for ideation, rapid prototyping, learning, and experimentation;
whether they extend to enterprise-grade systems is the question this article addresses.


**2.3** **Specification-Driven Development**


Specification-Driven Development extends classical software engineering by treating structured specifications, rather
than source code, as the authoritative source of truth. Piskala, in the most comprehensive treatment to date, defines
SDD as an inversion of the traditional workflow: specifications become the primary artifact, and code is generated or
verified as a secondary, derived artifact [2]. Requirements, architecture, acceptance criteria, API contracts, business
rules, and quality constraints are expressed as machine-readable specifications that guide autonomous generation; instead of repeatedly prompting an LLM with informal requests, developers continuously refine executable specifications
from which implementations can be regenerated on demand. Piskala formalizes the methodology along two axes: a
maturity model of _specification rigor_ comprising three tiers (spec-first, spec-anchored, and spec-as-source, formalized
in Section 5.2), and a four-phase workflow— _Specify,_ _Plan,_ _Implement,_ _Validate_ —that ties intent to implementation
through automated checks at each transition [2]. The framework maps onto real tooling: behavior-driven development frameworks, API-contract ecosystems, and AI-assisted toolkits such as GitHub Spec Kit, with case studies in
API-first microservices, enterprise feature development, and model-based embedded software [2]. Marri extends the
methodology with _Constitutional Spec-Driven Development_ (CSDD), in which a versioned, machine-readable “constitution” encodes non-negotiable security constraints derived from CWE weakness classes and regulatory frameworks
and governs all subsequent generation [15].


Methodologically, SDD adapts the foundational logic of test-driven development by positioning the governing artifact
further upstream: the specification serves as the comprehensive source from which both executable code and its
verification suites are synthesized [2, 16]. By elevating the primary artifact from code to contract, SDD establishes
a deterministic boundary that constrains the stochastic output of generative models: the model may propose any


3

A PREPRINT - JULY 21, 2026


implementation, but only implementations that satisfy the specification’s contracts, invariants, and acceptance tests
survive validation [2,15].


**2.4** **Historical Lineages**


SDD is not a de novo invention of the LLM era; it adapts several mature research traditions, and recognizing this
lineage matters for both intellectual credit and methodological transfer.


**Program** **synthesis.** The idea of generating software from specifications has deep roots in deductive synthesis and
formal methods. Program _sketching_ demonstrated that a programmer-provided partial specification, combined with
constraint solving, could automatically complete low-level implementation details, yielding correct-by-construction
programs [24]. Surveying the field, Gulwani et al. established that specification-driven techniques can guarantee functional correctness but historically struggled with scalability and expressiveness [25]—precisely the two dimensions on
which LLMs excel. SDD can therefore be read as a synthesis of the two traditions: LLM fluency amalgamated with
specification rigor.


**Model-driven engineering.** A second lineage runs through model-driven engineering (MDE), in which models rather
than code serve as primary artifacts and transformations derive implementations from them. Among the grand challenges of MDE is the need for AI-augmented model transformations that preserve semantic fidelity from specification
to executable system [26]. SDD realizes a version of this program: the specification is an operational artifact from
which agents synthesize code, derive tests, and generate deployment descriptors, with the persistent machine-readable
specification anchoring design–implementation consistency across iterations.


**Design** **by** **contract.** Meyer introduced the formal specification of software behavior through preconditions, postconditions, and invariants attached to interfaces, arguing that contracts make correctness a checkable property rather
than an aspiration [27]. Contemporary SDD extends this tradition directly: contract-like constraints—functional, security, and regulatory—are applied to AI code generation, and CSDD explicitly grounds its constitution in Meyer’s
contracts [15].


**Requirements** **economics.** Decades of requirements-engineering research established that early investment in requirements and specification decreases downstream defect and maintenance costs, a classical result whose canonical
economic formulation traces to Boehm [28]. AI-assisted development strengthens rather than weakens this argument,
because LLMs perform substantially better within well-defined contextual boundaries than when inferring unstated assumptions from conversational prompts [2,29]. The observation also echoes Brooks’s distinction between essence and
accident [30]: generation automates the accidental labor of syntax, leaving the essential complexity of specification
untouched—and therefore newly load-bearing.


**2.5** **Positioning**


Relative to this literature, the present article occupies a distinct position. The empirical studies cited above each
examine one facet—productivity [9,10], practitioner behavior [6], security [11,12,14], test adequacy [31]—while the
methodological treatments [2, 15] articulate SDD from the practitioner’s perspective without situating it against the
full quality-attribute demands of the enterprise. No prior work, to the best of our knowledge, provides a formal, toolindependent reference model of specification governance together with a systematic, standard-anchored assessment of
the empirical evidence for and against it. That is the contribution attempted here.


**3** **Research Method**


The study follows a design-science structure [18, 19]: a designed artifact—the Specification Governance Reference
Model—is constructed from a body of prior knowledge and evaluated against explicit criteria. Because the evidence base for AI-native development practices is young and spans both peer-reviewed venues and preprints, the
knowledge-base construction adapts the guidance of systematic and multivocal review methodology [32, 33] with a
strict verification discipline. The method comprises four stages.


**Stage** **1:** **Corpus** **assembly** **and** **verification.** Candidate sources were assembled from (i) systematic literature reviews of LLM-based software engineering [20,21], (ii) the citation graphs of the foundational SDD and vibe-coding
treatments [2, 6, 8], and (iii) targeted searches for empirical studies of AI-assisted development quality, security, and
maintainability. Every candidate reference was verified against a primary source—an arXiv abstract page, publisher
page, DBLP record, or official proceedings—before inclusion. Claims for which no verifiable source could be located
were excluded rather than attributed to unverifiable citations; this discipline is itself a response to a documented failure
mode of LLM-assisted scholarship. The resulting corpus comprises 44 verified sources spanning controlled exper

4

A PREPRINT - JULY 21, 2026


iments, user studies, grey-literature reviews, benchmark studies, enterprise case studies, methodological treatments,
standards, and foundational works (Table 1).


Table 1: Composition of the verified evidence corpus.


**Category** **n** **Representative sources**


Controlled experiments & user studies 5 [9,10,12,13,31]
Empirical/benchmark studies at scale 5 [11,14,34–36]
Grey-literature / practitioner evidence 2 [6,7]
Enterprise case studies 2 [15,16]
Systematic reviews & surveys 5 [1,20,21,25,29]
Methodological & vision treatments 8 [2–5,8,26,37,38]
Foundational neural code generation 3 [22,23,39]
Standards & foundational works 10 [17,24,27,28,30,40–44]
Methodology guidance 4 [18,19,32,33]


**Stage** **2:** **Failure-mode** **analysis** **(RQ1).** The empirical sources were coded for reported quality outcomes of AIassisted development and grouped into recurring failure modes by the quality attribute affected and the causal mechanism implicated. A failure mode was admitted only if supported by at least two independent verified sources, and
counter-evidence was explicitly recorded rather than discarded (Section 4).


**Stage 3:** **Reference-model construction (RQ2).** The SGRM was constructed by (i) formalizing the specification and
validation concepts recurring across the SDD literature [2,15,16] into definitions with explicit semantics; (ii) mapping
each RQ1 failure mode to the mechanism intended to interdict it; and (iii) expressing the model’s empirical commitments as six falsifiable design propositions. Formalization here serves precision and falsifiability, not mathematical
depth: the definitions fix what is meant by specification governance so that the evaluation cannot equivocate.


**Stage 4: Analytical evaluation (RQ3).** The model is evaluated by _informed argument_ [18] against the ISO/IEC 25010
product quality model [17]: each quality characteristic is traced to the documented risk it faces under ungoverned generation, the SGRM mechanism addressing that risk, and the published empirical evidence bearing on the mechanism—
including null results and unreplicated findings, which are weighted accordingly. No new experimental data are collected; the evaluation’s strength derives from the breadth and verification discipline of the corpus, and its limits are
examined in Section 8.


**4** **Failure Modes of Ungoverned Generation (RQ1)**


This section consolidates the verified empirical record into four recurring failure modes of ungoverned, conversational
AI code generation. “Ungoverned” is used precisely: the failure modes attach to generation practices in which acceptance is decided by observational sampling of behavior rather than by verification against an explicit contract—the
defining property of vibe coding [6, 8]—not to AI assistance as such. Table 2 summarizes the failure modes, their
causal mechanisms, and the supporting evidence; the counter-evidence is treated in Section 4.5.


Table 2: Failure modes of ungoverned AI code generation identified from the verified evidence corpus.


**Failure mode** **Causal mechanism** **Key evidence**



F1: Productivity–reliability paradox Speed and flow incentivize acceptance on observed
behavior; QA practice thin or absent; correctness gap
between “appears to work” and “is correct”


F2: Architectural erosion Generator optimizes the localized prompt context;
cross-cutting system properties are invisible from within
a single generation; local errors compound directionally


F3: Security exposure Vulnerability-prone generation compounded by
overconfident human acceptance; weaknesses reach
production repositories


F4: Technical-debt accumulation Reasoning behind generated code never externalized
into reviewable artifacts; entanglement and drift between
intent and implementation


5




[6,31,34]


[1,2,6,34]


[11–14]


[6,34,41]

A PREPRINT - JULY 21, 2026


**4.1** **F1:** **The Productivity–Reliability Paradox**


The productivity benefits of AI-assisted development are among the best-replicated findings in the recent empirical
literature. In a controlled experiment with GitHub Copilot, developers with AI assistance completed a standardized
implementation task approximately 55.8% faster than a control group [9]. A preregistered two-phase controlled experiment with 151 participants (95% professional developers) observed a 30.7% median reduction in completion time
for AI-assisted feature development, with habitual AI users showing an estimated 55.9% speedup [10]. Large-scale
surveys document substantial implementation-phase gains across the lifecycle [20,21].


Against this promise stands what Fawzy et al. empirically identify as a speed–quality trade-off paradox [6]. Their
systematic grey-literature review of 101 practitioner sources, from which 518 firsthand behavioral accounts were extracted, found that vibe coders are motivated primarily by speed and accessibility and frequently experience rapid
“instant success” and flow—yet most perceive the resulting code quality as unreliable, and quality-assurance practice is thin or absent. A common experience is unstructured prompt iteration: cycles of prompt adjustment and
code refinement, sometimes requiring dozens or hundreds of iterations, substituting trial-and-error for systematic design [6]. Related work sharpens the reliability side of the paradox. The EvalPlus framework demonstrated that many
LLM-generated solutions passing the simple test suites of standard benchmarks fail under rigorously augmented,
specification-derived test suites, substantially reducing measured pass rates and exposing a _correctness gap_ between
apparent and actual correctness [31]. A large-scale comparison of human-written and AI-generated code documents
systematic differences across defects, vulnerabilities, and complexity that unreviewed acceptance would import directly into a codebase [34]. The verified record thus supports a precise proposition: unreviewed conversational generation is empirically associated with defects and vulnerabilities that simple local execution does not reveal, and its
immediate productivity gains are offset by downstream quality liabilities [6,11,31,34].


**4.2** **F2:** **Cognitive Limits of Localized Generation and Architectural Erosion**


The fundamental technical vulnerability of conversational generation lies in the mismatch between a language model’s
localized context and the global requirements of a large system. LLMs excel at optimizing isolated snippets and selfcontained modules; they are far weaker at evaluating multi-layered architectural trade-offs—horizontal scaling, cache
consistency, database replication, cross-service transactional integrity—that span a distributed system and are invisible
from within a single prompt’s context [1,2]. Representational capacity is not architectural judgment: models can learn
rich representations over large codebases [39], yet because generation optimizes the localized context it is given,
conversational workflows without systemic framing tend to introduce duplicated logic, missing input validation, and
subtle logical defects that escape local execution [6,34].


Over time, localized errors compound. Whereas individual generation errors behave like random noise, the acceptance
of AI-generated code without checking its systemic impact introduces architectural fragmentation that conflicts with
broader enterprise patterns and hinders future refactoring [6]—a directional decay consistent with the long-established
phenomenon of architectural erosion. This failure mode has a classical explanation: modularity criteria and information hiding are _system-level_ design decisions [40], and quality attributes are emergent, cross-cutting properties;
no sequence of locally optimal generations converges on them by accident. The practical consequence is that casual
natural-language prompting works well for standalone utilities and initial experiments but is insufficient for complex
systems, which require an explicit, durable representation of the architecture against which every generated increment
can be checked. Providing that representation is precisely the function of specification governance (Section 5).


**4.3** **F3:** **Security Exposure**


Security is the domain in which the evidence against unstructured generation is most direct and most quantified. In the
landmark “Asleep at the Keyboard?” study, GitHub Copilot was evaluated across scenarios relevant to MITRE’s highrisk weakness categories; approximately 40% of the generated programs contained exploitable vulnerabilities [11].
The risk propagates through the human in the loop: participants with access to an AI assistant wrote significantly less
secure code than controls while being _more_ likely to believe their code was secure [12], and a security-focused user
study of LLM code assistants documented the conditions under which assistant use affects vulnerability introduction in
low-level code [13]. At repository scale, an empirical analysis of security weaknesses in Copilot-generated code found
in real GitHub projects confirms that benchmark-measured vulnerability rates materialize in production artifacts [14],
and the large-scale human-versus-AI comparison extends the picture across defect and vulnerability classes [34]. The
combination is what makes this failure mode sharp: vulnerability-prone generation _and_ overconfident acceptance
jointly imply that, absent structural controls, AI-generated code accepted without systematic review imports security
debt.


6

A PREPRINT - JULY 21, 2026


**4.4** **F4:** **Technical-Debt Accumulation**


Maintainability is the dimension along which the difference between governed and ungoverned generation compounds
over time. The foundational warning predates LLMs: machine-learning systems accumulate _hidden technical debt_ entanglement, undeclared dependencies, configuration sprawl, glue code—whose carrying cost dwarfs initial development savings [41]. The lesson transfers directly: quick-prompted functions can entangle logic in ways that make
future change costly, precisely because the reasoning that produced them was never externalized into a reviewable
artifact. The vibe-coding literature supplies contemporary evidence: practitioners themselves perceive vibe-coded
output as unreliable and hard to maintain, with quality assurance deferred or skipped, and debt accumulation is a core
theme of the extracted behavioral accounts [6]; measured complexity and defect differences between human-written
and AI-generated code corroborate the mechanism at scale [34].


**4.5** **Counter-Evidence and the Moderating Variable**


Intellectual honesty requires recording a significant counterpoint. Borg et al., in the controlled experiment cited
above, did _not_ detect systematic code-level maintainability disadvantages when new developers later evolved code
co-developed with AI assistants, within the scope of their tasks and measures [10]. This preregistered result cautions against overclaiming that AI assistance _per se_ degrades maintainability. The reconciliation of the two bodies of
evidence is itself informative and motivates the reference model: the experimental conditions in [10] involved conventional professional review discipline, whereas the debt evidence attaches to _unstructured, unreviewed_ generation [6].
The moderating variable, on the present reading, is not the presence of AI but the presence of _governance_ : AI assistance embedded in disciplined engineering practice appears maintainability-neutral or better, while AI generation
substituting for disciplined practice accumulates debt. This reading is a hypothesis consistent with both datasets rather
than a directly tested finding—a status revisited in Sections 7 and 8. Open risks flagged by the experimenters—code
bloat from excessive generation and cognitive debt from mental offloading—remain open empirical questions [10].


**Answer to RQ1.** The verified evidence identifies four recurring failure modes of ungoverned AI code generation—the
productivity–reliability paradox (F1), architectural erosion (F2), security exposure (F3), and technical-debt accumulation (F4)—sharing a common causal structure: a stochastic generator optimizing localized context, coupled to an
acceptance criterion (observed behavior) that is strictly weaker than the quality attributes the enterprise requires.


**5** **The Specification Governance Reference Model (RQ2)**


The common causal structure of the RQ1 failure modes suggests a common remedy: replace acceptance-byobservation with acceptance-by-verification against an explicit, durable contract. This section consolidates that remedy
into the _Specification Governance Reference Model_ (SGRM), a tool-independent formalization of specification-driven
development synthesized from the methodological literature [2,15,16] and the historical lineages of Section 2.4. The
model comprises formal definitions (Section 5.1), a rigor-tier formalization (Section 5.2), a layered architecture (Section 5.3), a closed-loop regeneration algorithm (Section 5.4), and six falsifiable design propositions (Section 5.5).


**5.1** **Formal Model**


**Definition 1 (Specification)** _A specification is a machine-readable tuple S_ = ( _F, Q, K,_ Σ) _, where F_ _is a set of_ functional obligations _(interface_ _signatures_ _with_ _preconditions,_ _postconditions,_ _and_ _invariants_ _in_ _the_ _sense_ _of_ _design_ _by_
_contract [27], acceptance scenarios, and behavioral examples); Q is a set of_ quality constraints _(measurable thresh-_
_olds_ _over_ _the_ _quality_ _characteristics_ _of_ _ISO/IEC_ _25010_ _[17],_ _e.g.,_ _latency_ _budgets,_ _availability_ _targets,_ _complexity_
_bounds);_ _K_ _is_ _a_ _set_ _of_ constitutional constraints _(non-negotiable_ _security,_ _privacy,_ _and_ _regulatory_ _rules,_ _e.g.,_ _prohi-_
_bitions derived from CWE weakness classes [15]);_ _and_ Σ _is an_ architectural structure _(module boundaries, bounded_
_contexts, interface contracts, and dependency rules [40])._


**Definition 2 (Generator)** _A_ _generator_ _is_ _a_ _stochastic_ _function_ _G_ : ( _S, C_ ) _�→_ _I_ _that,_ _given_ _a_ _specification_ _S_ _and_
_a_ _context_ _C_ _(codebase_ _excerpts,_ _diagnostics,_ _conversation_ _history),_ _samples_ _an_ _implementation_ _artifact_ _I_ _from_ _a_
_probability_ _distribution_ _pG_ ( _I_ _|_ _S, C_ ) _._ _Nondeterminism_ _is_ _intrinsic:_ _repeated_ _invocation_ _with_ _identical_ _inputs_ _yields_
_materially different artifacts [8,29]._


**Definition 3 (Validator)** _A validator is a deterministic, decidable procedure V_ ( _S, I_ ) _∈{⊤, ⊥} decomposed as V_ =
_V_ stat _∧_ _V_ test _∧_ _V_ contract _∧_ _V_ arch _, where V_ stat _applies static analysis and constitutional checks against K; V_ test _executes_
_test_ _suites_ _derived_ _from_ _F_ _(including_ _specification-derived_ _augmentation_ _in_ _the_ _sense_ _of_ _EvalPlus_ _[31]);_ _V_ contract
_checks_ _interface_ _contracts_ _and,_ _where_ _F_ _admits_ _formal_ _semantics,_ _invokes_ _proof_ _obligations_ _[44];_ _and_ _V_ arch _checks_


7

A PREPRINT - JULY 21, 2026


_conformance of dependencies and module boundaries against_ Σ _._ _The_ acceptance set _of a specification is A_ ( _S_ ) = _{I_ _|_
_V_ ( _S, I_ ) = _⊤}._


**Definition 4 (Specification governance)** _A_ _development_ _process_ _is_ specification-governed _iff_ _(i)_ _every_ _artifact_ _inte-_
_grated_ _into_ _the_ _system_ _belongs_ _to_ _A_ ( _S_ ) _for_ _the_ _current_ _specification_ _S,_ _and_ _(ii)_ _every_ _intended_ _change_ _to_ _system_
_behavior is initiated by a change to S, never by direct mutation of I_ _alone._


This vocabulary makes the contrast with vibe coding precise. In vibe coding, the specification is _latent_ : it exists only as
an implicit intent distributed across working memory and conversation history [6,8]. Since no explicit _S_ exists, _A_ ( _S_ )
is undefined, and acceptance degenerates to _observational sampling_ —executing the artifact on a handful of inputs and
judging the “vibe” of the result. Observational sampling is a strictly weaker acceptance criterion than membership
in _A_ ( _S_ ): it examines finitely many behaviors of a single sampled artifact, whereas the validator checks obligations
quantified over _F_, _Q_, _K_, and Σ. Every RQ1 failure mode exploits this gap: F1 because sampled behavior conceals
the correctness gap [31]; F2 because Σ is never represented, so erosion is invisible; F3 because _K_ is never checked
and human confidence substitutes for verification [12]; F4 because intent is never externalized, so drift between intent
and implementation cannot be detected, let alone repaired.


**5.2** **Rigor Tiers**


Piskala’s maturity model [2] distinguishes three tiers of specification rigor, which the SGRM formalizes as progressively stronger process invariants over the pair ( _S, I_ ) (Table 3, Figure 1).


Table 3: The three rigor tiers of specification-driven development, formalized as process invariants. Tiers follow
Piskala [2]; the invariant formulation is contributed here.


**Tier** **Human-edited artifact** **Process invariant** **Maintenance semantics**



Spec-first _S_ then _I_ _S_ authored before _I_ ; _V_ ( _S, I_ ) = _⊤_ at
integration time only


Spec-anchored _S_ and _I_ _V_ ( _S, I_ ) = _⊤_ maintained
_continuously_ ; any edit to either
artifact re-triggers validation


Spec-as-source _S_ only Human edit operations restricted to
_S_ ; _I_ regenerated s.t. _I_ _∈A_ ( _S_ )



_I_ evolves independently; the
_S_ - _I_ bond may decay


Divergence detected
immediately; spec and code
co-evolve


Maintenance = specification
change + regeneration











_acceptance by observation_ _acceptance by verification_


_increasing authority of the specification; shrinking, better-characterized acceptance set A_ ( _S_ )


Figure 1: The rigor continuum from vibe coding to spec-as-source development. Moving right, the specification gains
authority over the implementation and the acceptance criterion strengthens from observational sampling to verified
membership in _A_ ( _S_ ).


The tiers are not a ranking of virtue but a costed design space: each step rightward buys stronger guarantees at
higher specification-authoring and tooling cost, and Piskala’s decision framework makes tier selection an explicit
engineering trade-off [2]. The evaluation in Section 6 shows that the enterprise quality attributes load principally on
the spec-anchored invariant—continuous validation—while spec-as-source additionally transforms the economics of
maintenance (Section 6.3).


**5.3** **Layered Architecture**


Figure 2 organizes the model into four horizontal layers crossed by a vertical traceability spine.


**L1:** **Specification layer.** The specification _S_ of Definition 1 is the version-controlled source of truth. Its four components are jointly authored by humans (with AI assistance) but are the _only_ artifacts whose semantics bind the system.


8

A PREPRINT - JULY 21, 2026



![](../images/source-p9-1.png)















Figure 2: The Specification Governance Reference Model (SGRM). Solid arrows denote the generation-andverification flow; dashed arrows denote feedback (validator diagnostics as corrective context; governed evolution
of the specification). The traceability spine links every specification element to the artifacts that realize it.


Externalizing intent here is what converts “the model misunderstood me” from an unfalsifiable complaint into a checkable divergence between artifact and contract [2,42].


**L2:** **Generation layer.** One or more stochastic generators—general-purpose LLMs or specialized agents for implementation, test synthesis, review, and compliance [16]—produce candidate artifacts from _S_ and context. The layer is
deliberately agnostic about models and tools; the reference model constrains only the interface: generators consume
specifications and diagnostics, and emit candidates.


**L3:** **Verification** **layer.** The validator of Definition 3 is the deterministic boundary around the stochastic core. Its
components instantiate verified techniques: specification-derived test augmentation exposes the correctness gap [31];
automated unit-test generation supplies coverage machinery [35], with LLM assistance escaping coverage plateaus
when guided by clear context [36]; constitutional checks enforce _K_ mechanically [15]; formal contract obligations,
where applicable, exclude entire vulnerability classes [44]; and N-version differential assessment exploits generation
itself, evaluating quality through comparative analysis across independently sampled versions so that reliability rests
on version diversity rather than trust in any single artifact [37].


**L4:** **Governance** **layer.** Humans retain accountability: specification review, integration gates, audit trails, and escalation when the regeneration budget is exhausted. Traceability is restored _by_ _construction_ : because every artifact
enters the system through validation against _S_, the relation _T_ linking specification elements to realizing artifacts is a
byproduct of the process rather than an after-the-fact reconstruction—inverting the classical economics of traceability,
in which links are recovered manually at high cost [42]. A persistent specification artifact is likewise what certification
regimes in safety-critical domains require [43].


**5.4** **The Closed Loop**


Algorithm 1 states the operational core of the model: specification-governed generation is a rejection-sampling loop
in which the deterministic validator filters the stochastic generator’s proposals, and validation diagnostics feed back as
corrective context.


Three properties of the loop deserve emphasis. First, it is _self-correcting by design_ : the same specification that drives
generation also generates the oracle against which candidates are judged, closing the loop that vibe coding leaves
open [2, 15, 16]. Second, it is _monotone_ _in_ _the_ _validator_ : strengthening any component of _V_ shrinks _A_ ( _S_ ) and
thus tightens the guarantee attached to every accepted artifact, without touching the generator—quality improvements
compose through the deterministic boundary rather than through model retraining. Third, it _degrades safely_ : budget


9

A PREPRINT - JULY 21, 2026


**Algorithm 1** Closed-loop specifcation-governed generation
**Require:** specification _S_ = ( _F, Q, K,_ Σ); generator _G_ ; validator _V_ ; budget _B_
**Ensure:** verified artifact _I_ _∈A_ ( _S_ ), or escalation to L4

1: _C_ _←_ initial context (codebase excerpts, plan derived from _S_ )
2: **for** _i_ = 1 **to** _B_ **do**
3: sample candidate _Ii_ _∼_ _pG_ ( _· | S, C_ )
4: _r_ _←_ _V_ ( _S, Ii_ ) _{_ static _∧_ test _∧_ contract _∧_ architectural conformance _}_
5: **if** _r_ = _⊤_ **then**
6: record traceability links _T_ _←_ _T_ _∪{_ ( _e, Ii_ ) : _e ∈_ elem( _S_ ) realized by _Ii}_
7: **return** _Ii_ _{_ integrate _}_
8: **else**
9: _C_ _←_ _C ∪_ diagnostics( _r_ ) _{_ failures become corrective context _}_
10: **end if**
11: **end for**
12: **escalate** to governance layer _{_ human revises _S_, decomposes the task, or implements manually _}_


exhaustion escalates to human governance rather than silently lowering the bar. The loop presupposes semantic limitations of current generators rather than wishing them away: because code models are trained overwhelmingly on
the syntactic facet of software, their trustworthiness is lowest exactly where semantics matter [38]; until semantically
grounded (“Morescient”) models mature, the gap between syntactic plausibility and semantic adequacy must be closed
by process—by _V_ —rather than assumed away.


**5.5** **Design Propositions**


The SGRM’s empirical commitments are summarized as six falsifiable design propositions, evaluated against the
evidence in Section 6.


    - **DP1 (Determinism boundary).** Bounding acceptance by a deterministic validator converts stochastic generation into a contract-based workflow whose output variance, over the properties expressed in _S_, is limited
to _A_ ( _S_ ).


    - **DP2** **(Reproducibility).** An explicit _S_ makes AI-assisted development reproducible and cumulative across
sessions, team members, and model versions, where conversational prompting is none of these.


    - **DP3** **(Verification** **by** **construction).** Deriving tests, contracts, and constitutional checks from _S_ yields
systematically stronger defect and vulnerability detection than observational acceptance.


    - **DP4** **(Architectural** **integrity).** Representing Σ explicitly and checking _V_ arch continuously interdicts the
erosion mechanism of F2.


    - **DP5** **(Maintenance** **economics).** At the spec-anchored tier and above, maintenance cost shifts from code
archaeology to specification evolution; at spec-as-source, regeneration bounded by _V_ acts as continuous
refactoring at low marginal human cost.


    - **DP6** **(Traceability** **and** **compliance).** Specification governance yields audit-ready traceability as a process
byproduct, reducing compliance demonstration to two checks: that _S_ captures the applicable obligations, and
that the pipeline enforces _V_ .


**Answer to RQ2.** Specification governance addresses the RQ1 failure modes through a single structural intervention
with four faces: externalizing intent as a machine-readable contract (interdicting F4), including architectural structure
in that contract (interdicting F2), deriving verification from the contract (interdicting F1), and making constitutional
constraints non-negotiable inputs to a deterministic validator (interdicting F3). The SGRM consolidates these mechanisms into a tool-independent reference model whose commitments are stated as falsifiable propositions.


**6** **Evidence-Based Evaluation Against ISO/IEC 25010 (RQ3)**


This section evaluates the SGRM analytically against the product quality model of ISO/IEC 25010 [17], which codifies
the characteristics—functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility, and safety—against which enterprise software is assessed. The evaluation proceeds
in four steps: a systematic mapping from quality characteristics to risks, mechanisms, and evidence (Section 6.1); an


10

A PREPRINT - JULY 21, 2026


examination of the strongest quantified evidence, including the enterprise case studies (Section 6.2); an explicit weighting of counter-evidence and evidence maturity (Section 6.4); and the boundary conditions of the resulting claim (Section 6.5). Passing unit tests alone does not qualify software as enterprise-grade; an implementation functionally correct
in the narrow sense of satisfying happy-path tests may fail every systemic criterion of the standard. AI-generated code
exhibits a characteristic profile in this respect: it frequently succeeds at localized functionality while omitting architectural concerns—dependency management, structured logging, resilience patterns, concurrency control, operational
monitoring—unless these are explicitly demanded [1, 6]. Under the SGRM, the natural place to demand them is _Q_
and Σ, where quality constraints sit alongside functional requirements as first-class, machine-checkable obligations.


**6.1** **Systematic Mapping to ISO/IEC 25010**


Table 4 presents the mapping. Each row records a quality characteristic, the documented risk it faces under ungoverned
generation (with the failure mode from Section 4), the SGRM mechanism that addresses the risk (with the design
proposition it instantiates), and the verified evidence bearing on the mechanism.


Table 4: Analytical evaluation of the SGRM against the ISO/IEC 25010 product quality characteristics [17].


**Characteristic** **Risk under ungoverned generation** **SGRM mechanism** **Evidence**



Functional suitability Correctness gap: passes casual tests,
fails rigorous suites (F1)


Security _∼_ 40% vulnerable generations;
overconfident acceptance; weaknesses
in production repos (F3)


Maintainability Debt accumulation; intent never
externalized; drift (F4)




[31,35,36]


[11,12,14,15,44]


[2,6,10,41]


[1,2,39,40]


[31,34,37]


[2,16]


[2,40]


[15,42,43]



Performance
efficiency &
scalability



Locally correct artifacts failing under
load; cross-cutting properties
unrepresented (F2)



Reliability Latent defects invisible to observational
sampling (F1)



Compatibility &
interoperability


Flexibility (incl.
adaptability)


Safety & compliance
(context of use)



Interface drift across conversationally
generated components (F2, F4)


Fragmented, tightly coupled
implementations resisting change (F2)


No navigable chain from regulation to
code; decisions buried in chat histories
(F4)



Specification-derived test augmentation and
contract checks in _V_ test, _V_ contract (DP3)


Constitutional constraints _K_ enforced in
_V_ stat; security by construction; formal
exclusion of vulnerability classes (DP1, DP3)


_S_ as durable intent record; spec-anchored
continuous validation; regeneration as
continuous refactoring (DP2, DP5)


Quality thresholds in _Q_ ; architectural
structure Σ with conformance checking _V_ arch
(DP4)


Layered verification; N-version differential
assessment across generated versions (DP1,
DP3)


API contracts in _F_ validated continuously;
single shared referent for humans and agents
(DP2, DP4)


Modular Σ; regeneration on specification
change (DP4, DP5)


Traceability spine _T_ by construction; audit
reduces to spec coverage + pipeline
enforcement (DP6)



Three observations follow from the mapping. First, the coverage is structural, not incidental: because _S_ has a component for each family of obligations ( _F_, _Q_, _K_, Σ), each characteristic of the standard has a designated place to be
_demanded_ and a designated validator component to be _checked_ . Second, the mechanisms compose: the same closed
loop (Algorithm 1) discharges all rows, so adopting the model for one attribute yields the machinery for the others.
Third, the evidence column is heterogeneous in maturity—a point developed in Section 6.4.


**6.2** **Quantified Evidence and Enterprise Case Studies**


Figure 3 summarizes the strongest quantified findings from the corpus. The figure juxtaposes heterogeneous metrics
from heterogeneous designs and is therefore an evidence map, not a meta-analysis; each bar must be interpreted within
its study’s scope.


**Security under constitutional governance.** Marri’s CSDD case study is the most direct quantified test of DP1 and
DP3 in the security dimension: in a banking-microservices application addressing ten critical CWE classes with full
traceability from constitutional principles to code locations, constitutional constraints reduced security defects by
73% relative to unconstrained AI generation while maintaining developer velocity [15]. The result instantiates the
general pattern the formal-methods lineage predicts: when specifications are expressed in a form automated checkers
can enforce, entire vulnerability classes become excludable rather than merely detectable [44]. Read jointly with
the F3 evidence—vulnerability-prone generation [11, 14] and overconfident acceptance [12]—the case supports the
proposition that proactive security specification outperforms reactive security verification in AI-assisted workflows.


11

Median completion-time reduction [Borg et al.]


Vulnerable programs generated [Pearce et al.]


Time-to-market reduction un
der SDD [Vilas Boas et al.]


Task speedup, Copilot experiment [Peng et al.]


Staffing-cost reduction, oneperson squad [Vilas Boas et al.]


Security-defect reduction under CSDD [Marri]


First-review acceptance of
agent code [Vilas Boas et al.]











A PREPRINT - JULY 21, 2026


|Col1|30.7<br>40<br>50<br>55.8<br>85<br>73<br>90|
|---|---|
|||
|||
|||
|||
|||
|||
|||



0 10 20 30 40 50 60 70 80 90 100


Reported magnitude (%)


Figure 3: Selected quantified findings from the verified corpus [9–11,15,16]. Metrics are heterogeneous across studies
(speedups, defect rates, reductions) and are shown together only as an evidence map. The Pearce et al. bar is a _risk_
finding for ungoverned generation; the Marri and Vilas Boas et al. bars are outcomes reported _under_ specification
governance in single case studies (Section 6.4).


**Enterprise delivery under specification governance.** Vilas Boas et al. report a practitioner-researcher case study at a
large Brazilian financial institution—a regulated, brownfield environment—in which a single staff engineer, supported
by four specialized AI agents operating under an SDD workflow, delivered a product initiative originally scoped
for a four-person cross-functional squad: delivery in half the planned time, a 90% first-review acceptance rate for
AI-generated code, full integration-test pass rates, and an above-85% reduction in direct staffing cost [16]. Two interpretive findings matter more than the headline multipliers. First, the binding constraint on AI-augmented delivery was
not model capability but the directing engineer’s institutional knowledge and the quality of specifications produced
upstream—direct enterprise confirmation that under specification governance, the bottleneck of software velocity migrates from generation to specification clarity (DP2). Second, the most consistent gain came from collapsing the
outer loop of inter-discipline coordination: with a shared specification as single referent, the communication overhead conventional squads spend aligning requirements, architecture, implementation, testing, and compliance largely
disappears [16]—the organizational-scale reading of DP2 and DP4.


**6.3** **Maintainability and the Economics of Regeneration**


The maintainability row of Table 4 deserves elaboration because it is where governed and ungoverned practice diverge
over time. As organizations report that large fractions of new code are AI-generated, the volume of code entering
maintenance grows rapidly, making maintainability more important, not less [10]. Under the spec-anchored invariant,
drift between intent and implementation is detected at edit time rather than discovered archaeologically; under specas-source, maintenance becomes specification change plus regeneration, keeping the implementation permanently
synchronized with design intent [2]. Regeneration bounded by _V_ is, in effect, continuous refactoring at low marginal
human cost (DP5). The counter-evidence is equally instructive: the null maintainability result of [10] was obtained
under conventional review discipline, which is itself a (human-enforced) governance regime; the finding is therefore
consistent with the SGRM’s central claim that governance, not the presence of AI, is the moderating variable—while
underscoring that the claim’s causal form has not yet been isolated experimentally.


**6.4** **Weighting the Evidence**


The evidence supporting the design propositions is uneven in maturity, and a credible evaluation must say so. Three
tiers can be distinguished. _Replicated_ _experimental_ _findings_ : the productivity effect of AI assistance [9, 10] and the
security risk of unreviewed generation [11–14] rest on multiple independent designs and can be treated as established.
_Single_ _rigorous_ _studies_ : the correctness gap [31], the practitioner-perceived unreliability of vibe coding [6], and the
null maintainability result [10] each rest on one strong design awaiting replication. _Unreplicated case evidence_ : the
most striking pro-SDD quantifications—the 73% security-defect reduction [15] and the one-person-squad multipliers

[16]—derive from single case studies on preprint servers; they are verifiable as sources but not yet replicated as


12

A PREPRINT - JULY 21, 2026


findings, and the argument of this article does not rest its weight on them. What the argument does rest on is the
conjunction of the replicated tiers: generation is fast and fallible in specific, documented ways (F1–F4), and the
SGRM mechanisms are targeted interdictions of exactly those documented ways.


**6.5** **Boundary Conditions**


The evaluation supports a conditional thesis, and the conditions matter. Specification governance carries authoring and
maintenance costs of its own; Piskala’s decision framework exists precisely because simpler approaches sometimes
suffice [2]. Table 5 summarizes the adoption decision surface implied by the analysis.


Table 5: Boundary conditions: when specification governance is and is not warranted.


**Context** **Dominant need** **Indicated practice**



Ideation, prototyping, learning,
creative exploration, MVP assembly


Standalone utilities, internal scripts,
short-lived tools


Multi-developer products with
sustained evolution


Enterprise, regulated, or
safety-critical systems



Speed, accessibility, low
ceremony



Reproducibility,
maintainability


Security, compliance,
auditability, longevity



Vibe coding / conversational
generation [6,8]



Adequacy under light use Spec-first (lightweight
specs, one-shot
validation) [2]



Spec-anchored (continuous
validation) [2]


Spec-anchored to
spec-as-source with
constitutional
constraints [15,43]



**Answer to RQ3.** The published evidence supports specification-driven development as the foundation of AI-native _en-_
_terprise_ software engineering in the following precise sense: every enterprise quality characteristic of ISO/IEC 25010
faces a documented risk under ungoverned generation, and for every such risk the SGRM supplies a targeted mechanism grounded in at least one verified line of evidence, with the strongest quantifications (security-defect reduction,
enterprise delivery outcomes) currently resting on unreplicated case studies. Outside the enterprise regime—ideation,
prototyping, learning—the same evidence base affirms conversational generation as legitimate and valuable. The thesis
is therefore conditional, and its condition is the presence of enterprise-grade quality-attribute demands.


**7** **Discussion**


**7.1** **Implications for Practice**


For engineering organizations, the analysis reframes the adoption question. The choice is not “AI or discipline” but
_where to place the discipline_ : upstream, in a machine-readable specification that governs generation, or downstream,
in reactive review of an ever-growing volume of generated code. The evidence on reviewer overconfidence [12] and on
the sheer throughput of generation [9,10] suggests that downstream-only discipline does not scale: humans reviewing
generated code at generation speed become the bottleneck and the weakest link simultaneously. The SGRM places
the scarce resource—human judgment—at the two points where it has the highest leverage: authoring the contract
(L1) and governing escalations (L4), while delegating the volume work of checking to the deterministic validator
(L3). Practically, organizations can adopt the model incrementally along the rigor continuum of Figure 1: introducing
specification templates and specification-derived tests (spec-first), then wiring continuous validation into integration
pipelines (spec-anchored), and reserving spec-as-source for components where regeneration economics justify it [2].
Tooling exists at every step: BDD frameworks and API-contract ecosystems, AI-assisted toolkits such as GitHub Spec
Kit [2], constitutional constraint engines [15], and multi-agent delivery pipelines [16].


**7.2** **Implications for the Competency Model of the Enterprise Engineer**


As automation assumes the burden of syntax production, professional competencies shift upstream. The AI-native era
does not diminish the need for human expertise; it raises the bar for high-level technical judgment, system design,
and verification [1, 4]. A systematic review of the field’s trajectory documents the reorganization of practice, education, and workforce demands around orchestration, verification, and structured human–AI collaboration [1], with the
pedagogical objective shifting from producing code to critically evaluating, integrating, and governing AI-generated


13

A PREPRINT - JULY 21, 2026


artifacts [4]. The intent-mediation analysis reaches a convergent conclusion: expertise reconstitutes as adaptive collaboration, valuing problem framing, output validation, and design thinking—the expert becomes an orchestrator who
steers co-creation rather than a producer of syntax [8]. The enterprise evidence adds a distributional warning: because
AI assistants multiply the throughput of engineers who can specify, steer, and verify, while offering less to those who
cannot yet perform oversight, expertise in specification authorship and verification becomes the scarce resource organizations must identify and cultivate [4, 16]. In SGRM terms, the engineer’s defining functions concentrate at L1
and L4: articulating ( _F, Q, K,_ Σ) precisely, and exercising accountable judgment when the loop escalates. Specification authorship—long treated as documentation overhead—becomes the discipline’s core craft, and curricula that still
equate programming competence with syntax fluency are training for the layer that has been automated.


**7.3** **Open Questions and Research Agenda**


The analysis exposes where the argument is thinnest, and each thin point is a research opportunity.


    - _Isolating_ _the_ _moderating_ _variable._ The reconciliation of the debt evidence [6] with the null maintainability result [10]—that governance, not AI, moderates quality outcomes—is a hypothesis consistent with both
datasets, not a tested finding. Longitudinal and controlled studies that manipulate review and specification
discipline directly are the single most valuable next experiment.

    - _Replication of SDD case results._ The 73% security-defect reduction [15] and the one-person-squad outcomes

[16] require replication across organizations, domains, and teams before they can carry prescriptive weight.

    - _Specification_ _languages._ The model presupposes specifications that are simultaneously human-authorable,
machine-verifiable, and LLM-legible; designing such languages—and measuring the authoring cost they
impose—is an open design problem descended from the expressiveness–tractability trade-off of program
synthesis [24,25].

    - _Verification-native generators._ Current models are trained overwhelmingly on syntax; semantically grounded
models that can participate in their own verification would shift work from L3 into L2 [38], and N-version
schemes suggest how generation diversity itself can be a verification resource [37].

    - _Skill_ _formation_ _and_ _cognitive_ _debt._ If routine implementation is delegated, how do engineers acquire the
judgment the model concentrates at L1 and L4? The cognitive-debt risk flagged experimentally [10] and the
pedagogy of specification authorship [4] are unresolved.

    - _Accountability._ Governance of the tooling layer itself—who is accountable when agents generate, modify, or
recommend code—is an emerging research area currently mediated through providers’ terms of service [4].


Beyond these, the deepest open question is economic: the SGRM relocates cost from implementation to specification,
and the discipline lacks measurement instruments for specification effort comparable to those it has for code. Brooks’s
essence–accident distinction predicts this is where the irreducible cost will pool [30]; quantifying it is prerequisite to
honest cost–benefit analysis of the tiers in Table 5.


**8** **Threats to Validity**


**Construct** **validity.** The central constructs—“vibe coding,” “specification governance,” “enterprise-grade”—are
young and contested. The article mitigates this by anchoring each to published definitions ( [6, 8] for vibe coding; [2] for the rigor tiers; ISO/IEC 25010 [17] for quality attributes) and by formalizing specification governance
(Definitions 1–4) so that the evaluation cannot equivocate between practices. Residual risk remains that practitioner
usage of these terms will drift from the definitions adopted here.


**Internal validity.** The evaluation is analytical: it argues from published findings to the adequacy of designed mechanisms, in the informed-argument mode of design science [18]. No causal claim in this article has been tested by an
experiment conducted for this article. The sharpest internal threat is the moderating-variable inference of Section 4.5:
the proposition that governance, not AI assistance, moderates quality outcomes is consistent with the evidence but not
isolated by it. The article marks this and the other unreplicated links explicitly (Section 6.4) rather than presenting
them as established.


**External** **validity.** The empirical corpus over-represents certain settings: controlled experiments with professional
developers on bounded tasks [9, 10], security benchmarks on scenario suites [11], one regulated financial enterprise

[16], and one banking-microservices case [15]. Generalization to other domains, organization sizes, and regulatory
regimes is plausible but unestablished. The grey-literature evidence [6], while systematically collected, inherits the
selection biases of practitioner self-report [33].


14

A PREPRINT - JULY 21, 2026


**Reliability** **of** **the** **corpus.** The field moves quickly, and several load-bearing sources are preprints under review.
Two disciplines limit the exposure: every reference was verified against a primary source before inclusion, with
unverifiable claims excluded outright; and the evidence-maturity weighting of Section 6.4 prevents unreplicated results
from carrying the argument. Nonetheless, conclusions drawn from single case studies must be expected to be revised
as replications arrive, and the reference model is deliberately stated so that such revisions bear on the strength, not the
structure, of its propositions.


**9** **Conclusion**


The future of software engineering is unlikely to abandon engineering in favor of unrestricted natural-language programming, and equally unlikely to retreat from AI-mediated generation. This article has argued, on the basis of
a systematically verified evidence corpus, that the resolution of this tension is neither “code-first” nor “promptfirst” but _specification-first_ . The verified record identifies four recurring failure modes of ungoverned conversational
generation—a productivity–reliability paradox, architectural erosion, quantified security exposure, and compounding
technical debt—sharing a single causal structure: a stochastic generator whose acceptance criterion, observed behavior, is strictly weaker than the quality attributes the enterprise requires (RQ1). The Specification Governance Reference
Model consolidates the remedy into a formal, tool-independent architecture: specifications as four-component contracts, a stochastic generator enclosed by a deterministic validation boundary, three progressively stronger rigor tiers, a
closed regeneration loop that degrades safely to human governance, and traceability as a byproduct of process (RQ2).
Evaluated analytically against ISO/IEC 25010, every enterprise quality characteristic maps to a documented risk of
ungoverned generation, a targeted SGRM mechanism, and at least one verified line of evidence—with replicated experimental findings carrying the argument’s weight and unreplicated case results (a 73% security-defect reduction
under constitutional constraints; halved time-to-market under spec-governed agentic delivery) marking its promising
but provisional frontier (RQ3).


The thesis is deliberately conditional. Vibe coding is a genuine socio-technical innovation—for ideation, prototyping,
learning, and the democratization of software creation, the evidence affirms it. But where testability, scalability, security, maintainability, traceability, and regulatory compliance are required, specification governance is the mechanism
by which the stochastic fluency of generative models is bound to deterministic, auditable engineering. In that regime,
the specification becomes the primary engineering artifact, AI agents automate implementation within its guardrails,
and the engineer’s defining work migrates to articulating contracts and exercising accountable judgment. The oldest insight of the discipline survives its newest technology intact: software quality is designed and demanded, never
merely emitted.


**References**


[1] Mamdouh Alenezi. The rise of AI-native software engineering: Implications for practice, education, and the

future workforce. _arXiv preprint arXiv:2606.12986_, 2026.


[2] Deepak Babu Piskala. Spec-driven development: From code to contract in the age of AI coding assistants. _arXiv_

_preprint arXiv:2602.00180_, 2026.


[3] Ahmed E. Hassan, Dayi Lin, Gopi Krishnan Rajbahadur, Keheliya Gallaba, Filipe R. Cˆogo, Boyuan Chen,

et al. Towards AI-native software engineering (SE 3.0): A vision and a challenge roadmap. _arXiv_ _preprint_
_arXiv:2410.06107_, 2024.


[4] Mamdouh Alenezi. Rethinking software engineering for agentic AI systems. _arXiv preprint arXiv:2604.10599_,

2026.


[5] Ipek Ozkaya. Application of large language models to software engineering tasks: Opportunities, risks, and

implications. _IEEE Software_, 40(3):4–8, 2023.


[6] Ahmed Fawzy, Amjed Tahir, and Kelly Blincoe. Vibe coding in practice: Motivations, challenges, and a future

outlook—a grey literature review. In _Proceedings of the 48th International Conference on Software Engineering:_
_Software Engineering in Practice (ICSE-SEIP ’26)_ . ACM, 2026. Preprint: arXiv:2510.00328.


[7] Andrej Karpathy. There’s a new kind of coding i call “vibe coding”. X (formerly Twitter) post, `[https://x.](https://x.com/karpathy/status/1886192184808149383)`

`[com/karpathy/status/1886192184808149383](https://x.com/karpathy/status/1886192184808149383)`, February 2025.


[8] Christian Meske, Tobias Hermanns, Esther von der Weiden, Kai-Uwe Loser, and Thorsten Berger. Vibe coding

as a reconfiguration of intent mediation in software development: Definition, implications, and research agenda.
_IEEE Access_, 13:213242–213259, 2025. DOI: 10.1109/ACCESS.2025.3645466.


15

A PREPRINT - JULY 21, 2026


[9] Sida Peng, Eirini Kalliamvakou, Peter Cihon, and Mert Demirer. The impact of AI on developer productivity:

Evidence from GitHub Copilot. _arXiv preprint arXiv:2302.06590_, 2023.

[10] Markus Borg, Dave Hewett, Nadim Hagatulah, No´emie Couderc, Emma S¨oderberg, Donald Graham, Uttam Kini,

and Dave Farley. Echoes of AI: Investigating the downstream effects of AI assistants on software maintainability.
_Empirical Software Engineering_, 31(6), 2026. Preprint: arXiv:2507.00788.

[11] Hammond Pearce, Baleegh Ahmad, Benjamin Tan, Brendan Dolan-Gavitt, and Ramesh Karri. Asleep at the

keyboard? assessing the security of GitHub Copilot’s code contributions. In _Proceedings_ _of_ _the_ _2022_ _IEEE_
_Symposium on Security and Privacy (SP)_, pages 754–768. IEEE, 2022.

[12] Neil Perry, Megha Srivastava, Deepak Kumar, and Dan Boneh. Do users write more insecure code with AI

assistants? In _Proceedings_ _of_ _the_ _2023_ _ACM_ _SIGSAC Conference_ _on Computer_ _and Communications_ _Security_
_(CCS ’23)_, pages 2785–2799. ACM, 2023.

[13] Gustavo Sandoval, Hammond Pearce, Teo Nys, Ramesh Karri, Siddharth Garg, and Brendan Dolan-Gavitt. Lost

at C: A user study on the security implications of large language model code assistants. In _Proceedings of_ _the_
_32nd USENIX Security Symposium_, pages 2205–2222. USENIX Association, 2023.

[14] Yujia Fu, Peng Liang, Amjed Tahir, Zengyang Li, Mojtaba Shahin, Jiaxin Yu, and Jinfu Chen. Security weak
nesses of copilot-generated code in GitHub projects: An empirical study. _ACM Transactions on Software Engi-_
_neering and Methodology_, 2025.

[15] Sudheer Reddy Marri. Constitutional spec-driven development: Enforcing security by construction in AI-assisted

code generation. _arXiv preprint arXiv:2602.02584_, 2026.

[16] Marcelo Vilas Boas, Gustavo Pinto, Edward Roberto Monteiro, Vinicius Fernandes Carida, and Danilo Ribeiro.

One developer is all you need: A case study of an AI-augmented one-person squad in a brownfield enterprise.
_arXiv preprint arXiv:2605.18461_, 2026.

[17] ISO/IEC. ISO/IEC 25010:2023 — systems and software engineering — systems and software quality require
ments and evaluation (SQuaRE)   - product quality model. International Organization for Standardization,
Geneva, 2023.

[18] Alan R. Hevner, Salvatore T. March, Jinsoo Park, and Sudha Ram. Design science in information systems

research. _MIS Quarterly_, 28(1):75–105, 2004.

[19] Roel J. Wieringa. _Design_ _Science_ _Methodology_ _for_ _Information_ _Systems_ _and_ _Software_ _Engineering_ . Springer,

Berlin, Heidelberg, 2014.

[20] Xinyi Hou, Yanjie Zhao, Yue Liu, Zhou Yang, Kailong Wang, Li Li, Xiapu Luo, David Lo, John Grundy,

and Haoyu Wang. Large language models for software engineering: A systematic literature review. _ACM_
_Transactions on Software Engineering and Methodology_, 33(8):220:1–220:79, 2024.

[21] Angela Fan, Beliz Gokkaya, Mark Harman, Mitya Lyubarskiy, Shubho Sengupta, Shin Yoo, and Jie M. Zhang.

Large language models for software engineering: Survey and open problems. In _Proceedings of the IEEE/ACM_
_International Conference on Software Engineering:_ _Future of Software Engineering (ICSE-FoSE)_, pages 31–53.
IEEE, 2023.

[22] Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan, et al.

Evaluating large language models trained on code. _arXiv preprint arXiv:2107.03374_, 2021.

[23] Yujia Li, David Choi, Junyoung Chung, Nate Kushman, Julian Schrittwieser, R´emi Leblond, et al. Competition
level code generation with AlphaCode. _Science_, 378(6624):1092–1097, 2022.

[24] Armando Solar-Lezama. _Program Synthesis by Sketching_ . PhD thesis, University of California, Berkeley, 2008.

[25] Sumit Gulwani, Oleksandr Polozov, and Rishabh Singh. Program synthesis. _Foundations_ _and_ _Trends_ _in_ _Pro-_

_gramming Languages_, 4(1–2):1–119, 2017.

[26] Antonio Bucchiarone, Jordi Cabot, Richard F. Paige, and Alfonso Pierantonio. Grand challenges in model-driven

engineering: An analysis of the state of the research. _Software and Systems Modeling_, 19(1):5–13, 2020.

[27] Bertrand Meyer. Applying “design by contract”. _Computer_, 25(10):40–51, 1992.

[28] Barry W. Boehm. _Software Engineering Economics_ . Prentice-Hall, Englewood Cliffs, NJ, 1981.

[29] Daoguang Zan, Bei Chen, Fengji Zhang, Dianjie Lu, Bingchao Wu, Bei Guan, Yongji Wang, and Jian-Guang

Lou. Large language models meet NL2Code: A survey. In _Proceedings_ _of_ _the_ _61st_ _Annual_ _Meeting_ _of_ _the_
_Association for Computational Linguistics (ACL 2023)_, pages 7443–7464. ACL, 2023.

[30] Frederick P. Brooks. No silver bullet: Essence and accidents of software engineering. _Computer_, 20(4):10–19,

1987.


16

A PREPRINT - JULY 21, 2026


[31] Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, and Lingming Zhang. Is your code generated by ChatGPT really

correct? rigorous evaluation of large language models for code generation. In _Advances in Neural Information_
_Processing Systems 36 (NeurIPS 2023)_, 2023.

[32] Barbara Kitchenham and Stuart Charters. Guidelines for performing systematic literature reviews in software

engineering. Technical Report EBSE-2007-01, Keele University and Durham University, 2007.

[33] Vahid Garousi, Michael Felderer, and Mika V. M¨antyl¨a. Guidelines for including grey literature and conducting

multivocal literature reviews in software engineering. _Information and Software Technology_, 106:101–121, 2019.

[34] Domenico Cotroneo, Cristina Improta, and Pietro Liguori. Human-written vs. AI-generated code: A large-scale

study of defects, vulnerabilities, and complexity. _arXiv preprint arXiv:2508.21634_, 2025.

[35] Stephan Lukasczyk, Florian Kroiß, and Gordon Fraser. An empirical study of automated unit test generation for

Python. _Empirical Software Engineering_, 28(2):36, 2023.

[36] Caroline Lemieux, Jeevana Priya Inala, Shuvendu K. Lahiri, and Siddhartha Sen. CodaMosa: Escaping cover
age plateaus in test generation with pre-trained large language models. In _Proceedings_ _of_ _the_ _45th_ _IEEE/ACM_
_International Conference on Software Engineering (ICSE ’23)_, pages 919–931. IEEE, 2023.

[37] Marcus Kessel and Colin Atkinson. N-version assessment and enhancement of generative AI. _IEEE Software_,

42(2):76–83, 2025. Preprint: arXiv:2409.14071.

[38] Marcus Kessel and Colin Atkinson. Morescient GAI for software engineering. _ACM Transactions on Software_

_Engineering and Methodology_, 2025. DOI: 10.1145/3709354.

[39] Rafael-Michael Karampatsis, Hlib Babii, Romain Robbes, Charles Sutton, and Andrea Janes. Big code != big

vocabulary: Open-vocabulary models for source code. In _Proceedings_ _of_ _the_ _ACM/IEEE_ _42nd_ _International_
_Conference on Software Engineering (ICSE ’20)_, pages 1073–1085. ACM, 2020.

[40] David L. Parnas. On the criteria to be used in decomposing systems into modules. _Communications of the ACM_,

15(12):1053–1058, 1972.

[41] D. Sculley, Gary Holt, Daniel Golovin, Eugene Davydov, Todd Phillips, Dietmar Ebner, Vinay Chaudhary,

Michael Young, Jean-Franc¸ois Crespo, and Dan Dennison. Hidden technical debt in machine learning systems.
In _Advances in Neural Information Processing Systems 28 (NIPS 2015)_, pages 2503–2511, 2015.

[42] Jane Cleland-Huang, Orlena C. Z. Gotel, Jane Huffman Hayes, Patrick M¨ader, and Andrea Zisman. Software

traceability: Trends and future directions. In _Future of Software Engineering Proceedings (FOSE 2014, ICSE)_,
pages 55–69. ACM, 2014.

[43] Hrvoje Belani, Marin Vukovic, and Zeljka Car. [ˇ] Requirements engineering challenges in building AI-based com
plex systems. In _Proceedings of the 27th IEEE International Requirements Engineering Conference Workshops_
_(REW)_, pages 252–255. IEEE, 2019.

[44] Karthikeyan Bhargavan, Antoine Delignat-Lavaud, C´edric Fournet, Anitha Gollamudi, Georges Gonthier, Nadim

Kobeissi, Natalia Kulatova, Aseem Rastogi, Thomas Sibut-Pinote, Nikhil Swamy, and Santiago ZanellaB´eguelin. Formal verification of smart contracts: Short paper. In _Proceedings_ _of_ _the_ _2016_ _ACM_ _Workshop_
_on Programming Languages and Analysis for Security (PLAS ’16)_, pages 91–96. ACM, 2016.


17

