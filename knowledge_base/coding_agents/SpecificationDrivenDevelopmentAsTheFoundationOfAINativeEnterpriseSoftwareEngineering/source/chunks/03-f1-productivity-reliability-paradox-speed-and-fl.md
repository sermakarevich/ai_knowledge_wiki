# F1: Productivity–reliability paradox Speed and flow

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
