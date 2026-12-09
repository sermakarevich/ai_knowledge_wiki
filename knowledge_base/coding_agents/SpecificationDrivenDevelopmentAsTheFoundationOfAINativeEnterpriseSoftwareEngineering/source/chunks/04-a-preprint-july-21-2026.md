# A PREPRINT - JULY 21, 2026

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
