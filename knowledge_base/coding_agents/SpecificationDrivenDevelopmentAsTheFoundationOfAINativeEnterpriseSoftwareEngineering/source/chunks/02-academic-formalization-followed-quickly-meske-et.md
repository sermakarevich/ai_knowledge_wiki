# Academic formalization followed quickly. Meske et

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
