> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Specification Governance Reference Model (SGRM)
**In one sentence:** The chunk defines specification-governed development and builds the Specification Governance Reference Model — three rigor tiers, a four-layer generation-and-verification architecture, and a rejection-sampling closed loop — whose six falsifiable design propositions claim to interdict the RQ1 failure modes F1–F4.
## Key points
- A development process is specification-governed only if (i) every integrated artifact belongs to the acceptance set A(S) = {I | V(S,I) = ⊤} for the current specification S, and (ii) every intended behavior change starts with a change to S, never by direct mutation of I alone.
- Vibe coding is formalized as having only a latent specification distributed across working memory and conversation history, so A(S) is undefined and acceptance degenerates to observational sampling over finitely many behaviors — strictly weaker than validator-checked obligations quantified over F, Q, K, and Σ.
- The three rigor tiers are costed process invariants: spec-first (S authored before I; V(S,I) = ⊤ at integration only; S–I bond may decay), spec-anchored (V(S,I) = ⊤ maintained continuously with re-validation on any edit; divergence detected immediately), and spec-as-source (human edits restricted to S; I regenerated so I ∈ A(S); maintenance = specification change + regeneration).
- The SGRM has four horizontal layers crossed by a vertical traceability spine: L1 specification layer (version-controlled source of truth S), L2 generation layer (stochastic LLMs/agents consuming S and diagnostics), L3 verification layer (deterministic validator boundary), and L4 governance layer (human review, gates, audit trails, escalation when regeneration budget is exhausted).
- Traceability is restored by construction: because every artifact enters through validation against S, the relation T linking specification elements to realizing artifacts is a process byproduct rather than after-the-fact reconstruction, which is also what safety-critical certification regimes require.
- The operational core (Algorithm 1) is a rejection-sampling loop over budget B: sample candidate Ii ∼ pG(·|S,C), compute r ← V(S,Ii) over static ∧ test ∧ contract ∧ architectural conformance, integrate on r = ⊤ with trace links recorded, else add diagnostics(r) to context C; on budget exhaustion escalate to L4 instead of silently lowering the bar.
- The loop is self-correcting by design (the same S drives generation and the oracle), monotone in the validator (strengthening any component of V shrinks A(S) without touching the generator), and degrades safely; the six design propositions DP1–DP6 commit to determinism boundary, reproducibility, verification by construction, architectural integrity via explicit Σ, maintenance economics, and audit-ready traceability — mapping to F4, F2, F1, and F3 in the Answer to RQ2.
---
## Specification governance and the vibe-coding contrast
**Covers:** Definition 4; RQ1 failure-mode mapping (F1–F4)

The chunk defines conformance of dependencies and module boundaries against Σ, with the acceptance set of a specification as `A(S) = {I | V(S,I) = ⊤}`.

> **Definition 4 (Specification governance)** "A development process is specification-governed iff (i) every artifact integrated into the system belongs to A(S) for the current specification S, and (ii) every intended change to system behavior is initiated by a change to S, never by direct mutation of I alone."

This vocabulary makes the contrast with vibe coding precise:

- In vibe coding, the specification is *latent*: implicit intent distributed across working memory and conversation history.
- Since no explicit S exists, A(S) is undefined, and acceptance degenerates to *observational sampling* — executing the artifact on a handful of inputs and judging the "vibe" of the result.
- Observational sampling is strictly weaker than membership in A(S): it examines finitely many behaviors of a single sampled artifact, whereas the validator checks obligations quantified over F, Q, K, and Σ.
- Every RQ1 failure mode exploits this gap: F1 because sampled behavior conceals the correctness gap; F2 because Σ is never represented so erosion is invisible; F3 because K is never checked and human confidence substitutes for verification; F4 because intent is never externalized so intent–implementation drift cannot be detected or repaired.

## Rigor tiers
**Covers:** Section 5.2 (Table 3, Figure 1)

Piskala's maturity model distinguishes three tiers of specification rigor, formalized here as progressively stronger process invariants over the pair (S, I):

| Tier | Human-edited artifact | Process invariant | Maintenance semantics |
|---|---|---|---|
| Spec-first | S then I | S authored before I; V(S,I) = ⊤ at integration time only | I evolves independently; the S–I bond may decay |
| Spec-anchored | S and I | V(S,I) = ⊤ maintained continuously; any edit to either artifact re-triggers validation | Divergence detected immediately; spec and code co-evolve |
| Spec-as-source | S only | Human edit operations restricted to S; I regenerated s.t. I ∈ A(S) | Maintenance = specification change + regeneration |

Acceptance moves from *acceptance by observation* to *acceptance by verification*, with increasing authority of the specification and a shrinking, better-characterized acceptance set A(S).

The tiers are "not a ranking of virtue but a costed design space: each step rightward buys stronger guarantees at higher specification-authoring and tooling cost," with tier selection an explicit engineering trade-off. The Section 6 evaluation is said to show that enterprise quality attributes load principally on the spec-anchored invariant (continuous validation), while spec-as-source additionally transforms maintenance economics (Section 6.3).

## Layered architecture
**Covers:** Section 5.3, Figure 2 (L1–L4 plus traceability spine)

Figure 2 organizes the model into four horizontal layers crossed by a vertical traceability spine.

![The Specification Governance Reference Model (SGRM): generation-and-verification flow with feedback and traceability spine](images/source-p9-1.png)

*Figure 2: The Specification Governance Reference Model (SGRM). Solid arrows denote the generation-and-verification flow; dashed arrows denote feedback (validator diagnostics as corrective context; governed evolution of the specification). The traceability spine links every specification element to the artifacts that realize it.*

- **L1: Specification layer.** The specification S is the version-controlled source of truth. Its four components are jointly authored by humans (with AI assistance) but are the *only* artifacts whose semantics bind the system. "Externalizing intent here is what converts 'the model misunderstood me' from an unfalsifiable complaint into a checkable divergence between artifact and contract."
- **L2: Generation layer.** One or more stochastic generators — general-purpose LLMs or specialized agents for implementation, test synthesis, review, and compliance — produce candidate artifacts from S and context. The layer is deliberately model/tool-agnostic; the reference model constrains only the interface: generators consume specifications and diagnostics, and emit candidates.
- **L3: Verification layer.** The validator is the deterministic boundary around the stochastic core. Its components instantiate verified techniques: specification-derived test augmentation exposing the correctness gap; automated unit-test generation supplying coverage machinery, with LLM assistance escaping coverage plateaus when guided by clear context; constitutional checks enforcing K mechanically; formal contract obligations excluding entire vulnerability classes where applicable; and N-version differential assessment evaluating quality through comparative analysis across independently sampled versions so reliability rests on version diversity rather than trust in any single artifact.
- **L4: Governance layer.** Humans retain accountability: specification review, integration gates, audit trails, and escalation when the regeneration budget is exhausted. "Traceability is restored by construction: because every artifact enters the system through validation against S, the relation T linking specification elements to realizing artifacts is a byproduct of the process rather than an after-the-fact reconstruction," inverting the classical economics of manual traceability-link recovery. A persistent specification artifact is likewise what certification regimes in safety-critical domains require.

## The closed loop
**Covers:** Section 5.4, Algorithm 1

Algorithm 1 states the operational core: specification-governed generation is a rejection-sampling loop in which the deterministic validator filters the stochastic generator's proposals, and validation diagnostics feed back as corrective context.

> **Algorithm 1** Closed-loop specification-governed generation
> **Require:** specification S = (F, Q, K, Σ); generator G; validator V; budget B
> **Ensure:** verified artifact I ∈ A(S), or escalation to L4
> 1. C ← initial context (codebase excerpts, plan derived from S)
> 2. for i = 1 to B do
> 3. sample candidate Ii ∼ pG(· | S, C)
> 4. r ← V(S, Ii) { static ∧ test ∧ contract ∧ architectural conformance }
> 5. if r = ⊤ then
> 6. record traceability links T ← T ∪ { (e, Ii) : e ∈ elem(S) realized by Ii }
> 7. return Ii { integrate }
> 8. else
> 9. C ← C ∪ diagnostics(r) { failures become corrective context }
> 10. end if
> 11. end for
> 12. escalate to governance layer { human revises S, decomposes the task, or implements manually }

Three properties are emphasized:

1. *Self-correcting by design*: the same specification that drives generation also generates the oracle against which candidates are judged, closing the loop that vibe coding leaves open.
2. *Monotone in the validator*: strengthening any component of V shrinks A(S) and thus tightens the guarantee attached to every accepted artifact, without touching the generator — quality improvements compose through the deterministic boundary rather than through model retraining.
3. *Degrades safely*: budget exhaustion escalates to human governance rather than silently lowering the bar.

The loop "presupposes semantic limitations of current generators rather than wishing them away: because code models are trained overwhelmingly on the syntactic facet of software, their trustworthiness is lowest exactly where semantics matter; until semantically grounded ('Morescient') models mature, the gap between syntactic plausibility and semantic adequacy must be closed by process — by V — rather than assumed away."

## Design propositions and Answer to RQ2
**Covers:** Sections 5.5–6 (opening)

The SGRM's empirical commitments are summarized as six falsifiable design propositions, evaluated against the evidence in Section 6:

- **DP1 (Determinism boundary).** Bounding acceptance by a deterministic validator converts stochastic generation into a contract-based workflow whose output variance, over the properties expressed in S, is limited to A(S).
- **DP2 (Reproducibility).** An explicit S makes AI-assisted development reproducible and cumulative across sessions, team members, and model versions, where conversational prompting is none of these.
- **DP3 (Verification by construction).** Deriving tests, contracts, and constitutional checks from S yields systematically stronger defect and vulnerability detection than observational acceptance.
- **DP4 (Architectural integrity).** Representing Σ explicitly and checking V_arch continuously interdicts the erosion mechanism of F2.
- **DP5 (Maintenance economics).** At the spec-anchored tier and above, maintenance cost shifts from code archaeology to specification evolution; at spec-as-source, regeneration bounded by V acts as continuous refactoring at low marginal human cost.
- **DP6 (Traceability and compliance).** Specification governance yields audit-ready traceability as a process byproduct, reducing compliance demonstration to two checks: that S captures the applicable obligations, and that the pipeline enforces V.

> **Answer to RQ2.** "Specification governance addresses the RQ1 failure modes through a single structural intervention with four faces: externalizing intent as a machine-readable contract (interdicting F4), including architectural structure in that contract (interdicting F2), deriving verification from the contract (interdicting F1), and making constitutional constraints non-negotiable inputs to a deterministic validator (interdicting F3). The SGRM consolidates these mechanisms into a tool-independent reference model whose commitments are stated as falsifiable propositions."

Section 6 then opens the evidence-based evaluation against ISO/IEC 25010, whose product quality characteristics include functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility, and safety, proceeding in four steps beginning with a systematic mapping from quality characteristics to risks, mechanisms, and evidence (Section 6.1).
