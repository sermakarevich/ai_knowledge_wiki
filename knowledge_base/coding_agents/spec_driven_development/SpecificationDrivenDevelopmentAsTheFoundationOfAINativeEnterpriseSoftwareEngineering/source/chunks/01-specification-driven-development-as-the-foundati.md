# SPECIFICATION-DRIVEN DEVELOPMENT AS THE FOUNDATION OF AI-NATIVE ENTERPRISE SOFTWARE ENGINEERING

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
