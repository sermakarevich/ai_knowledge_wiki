[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Examination of the Strongest Quantified Evidence
**In one sentence:** Every ISO/IEC 25010 enterprise quality characteristic faces a documented risk under ungoverned AI generation for which the SGRM supplies a targeted, evidence-backed mechanism, but the strongest pro-SDD quantifications rest on unreplicated case studies, so the thesis holds conditionally — only where enterprise-grade quality demands are present.
## Key points
- Passing unit tests alone does not make software enterprise-grade: AI-generated code frequently succeeds locally while omitting dependency management, structured logging, resilience patterns, concurrency control, and operational monitoring unless explicitly demanded in _Q_ and Σ.
- The SGRM maps structurally to ISO/IEC 25010: each characteristic has a designated place to be demanded (_F_, _Q_, _K_, Σ) and a designated validator to be checked, all discharged by the same closed loop (Algorithm 1).
- Constitutional governance reduced security defects by 73% relative to unconstrained AI generation in Marri's CSDD banking-microservices case (ten critical CWE classes, full traceability from principles to code) while maintaining developer velocity.
- A one-staff-engineer plus four-agent SDD workflow at a large Brazilian financial institution delivered a four-person-squad initiative in half the planned time, with 90% first-review acceptance, full integration-test pass rates, and >85% direct staffing-cost reduction.
- The binding constraint under specification governance was not model capability but the directing engineer's institutional knowledge and upstream specification quality; the most consistent gain came from collapsing inter-discipline coordination overhead via a shared specification as single referent.
- Evidence maturity is uneven: replicated experimental findings (productivity effect, ~40% vulnerable-generation risk) are established, correctness-gap and vibe-coding unreliability rest on single rigorous studies, and the 73% and one-person-squad multipliers are unreplicated preprint case evidence the argument does not rest its weight on.
- Specification governance is warranted conditionally: vibe/conversational generation for ideation and prototyping, lightweight spec-first for short-lived tools, continuous spec-anchored validation for sustained products, and spec-anchored to spec-as-source with constitutional constraints for enterprise/regulated/safety-critical systems.
---
## 6.1 Systematic Mapping to ISO/IEC 25010
**Covers:** Section 6.1, Table 4

> "Passing unit tests alone does not qualify software as enterprise-grade; an implementation functionally correct in the narrow sense of satisfying happy-path tests may fail every systemic criterion of the standard."

> "AI-generated code exhibits a characteristic profile in this respect: it frequently succeeds at localized functionality while omitting architectural concerns—dependency management, structured logging, resilience patterns, concurrency control, operational monitoring—unless these are explicitly demanded [1, 6]."

The natural place to demand them under the SGRM is _Q_ and Σ, "where quality constraints sit alongside functional requirements as first-class, machine-checkable obligations."

Table 4 records for each characteristic the risk under ungoverned generation (with Section 4 failure mode), the SGRM mechanism (with design proposition), and verified evidence:

| Characteristic | Risk under ungoverned generation | SGRM mechanism | Evidence |
|---|---|---|---|
| Functional suitability | Correctness gap: passes casual tests, fails rigorous suites (F1) | Specification-derived test augmentation and contract checks in _V_ test, _V_ contract (DP3) | [31,35,36] |
| Security | ~40% vulnerable generations; overconfident acceptance; weaknesses in production repos (F3) | Constitutional constraints _K_ enforced in _V_ stat; security by construction; formal exclusion of vulnerability classes (DP1, DP3) | [11,12,14,15,44] |
| Maintainability | Debt accumulation; intent never externalized; drift (F4) | _S_ as durable intent record; spec-anchored continuous validation; regeneration as continuous refactoring (DP2, DP5) | [2,6,10,41] |
| Performance efficiency & scalability | Locally correct artifacts failing under load; cross-cutting properties unrepresented (F2) | Quality thresholds in _Q_; architectural structure Σ with conformance checking _V_ arch (DP4) | [1,2,39,40] |
| Reliability | Latent defects invisible to observational sampling (F1) | Layered verification; N-version differential assessment across generated versions (DP1, DP3) | [31,34,37] |
| Compatibility & interoperability | Interface drift across conversationally generated components (F2, F4) | API contracts in _F_ validated continuously; single shared referent for humans and agents (DP2, DP4) | [2,16] |
| Flexibility (incl. adaptability) | Fragmented, tightly coupled implementations resisting change (F2) | Modular Σ; regeneration on specification change (DP4, DP5) | [2,40] |
| Safety & compliance (context of use) | No navigable chain from regulation to code; decisions buried in chat histories (F4) | Traceability spine _T_ by construction; audit reduces to spec coverage + pipeline enforcement (DP6) | [15,42,43] |

Three observations follow from the mapping:

1. Coverage is structural, not incidental: "because _S_ has a component for each family of obligations (_F_, _Q_, _K_, Σ), each characteristic of the standard has a designated place to be _demanded_ and a designated validator component to be _checked_."
2. The mechanisms compose: "the same closed loop (Algorithm 1) discharges all rows, so adopting the model for one attribute yields the machinery for the others."
3. "The evidence column is heterogeneous in maturity—a point developed in Section 6.4."

## 6.2 Quantified Evidence and Enterprise Case Studies
**Covers:** Section 6.2, Figure 3

> "Figure 3 summarizes the strongest quantified findings from the corpus. The figure juxtaposes heterogeneous metrics from heterogeneous designs and is therefore an evidence map, not a meta-analysis; each bar must be interpreted within its study's scope."

Figure 3 caption (verbatim): "Selected quantified findings from the verified corpus [9–11,15,16]. Metrics are heterogeneous across studies (speedups, defect rates, reductions) and are shown together only as an evidence map. The Pearce et al. bar is a _risk_ finding for ungoverned generation; the Marri and Vilas Boas et al. bars are outcomes reported _under_ specification governance in single case studies (Section 6.4)."

Reported magnitudes (%) shown together in the figure, in order of the listed findings — median completion-time reduction [Borg et al.], vulnerable programs generated [Pearce et al.], time-to-market reduction under SDD [Vilas Boas et al.], task speedup in Copilot experiment [Peng et al.], staffing-cost reduction for one-person squad [Vilas Boas et al.], security-defect reduction under CSDD [Marri], first-review acceptance of agent code [Vilas Boas et al.] — are 30.7, 40, 50, 55.8, 85, 73, 90.

**Security under constitutional governance.** "Marri's CSDD case study is the most direct quantified test of DP1 and DP3 in the security dimension: in a banking-microservices application addressing ten critical CWE classes with full traceability from constitutional principles to code locations, constitutional constraints reduced security defects by 73% relative to unconstrained AI generation while maintaining developer velocity [15]."

This "instantiates the general pattern the formal-methods lineage predicts: when specifications are expressed in a form automated checkers can enforce, entire vulnerability classes become excludable rather than merely detectable [44]." Read jointly with F3 evidence — "vulnerability-prone generation [11, 14] and overconfident acceptance [12]" — it supports "the proposition that proactive security specification outperforms reactive security verification in AI-assisted workflows."

**Enterprise delivery under specification governance.** "Vilas Boas et al. report a practitioner-researcher case study at a large Brazilian financial institution—a regulated, brownfield environment—in which a single staff engineer, supported by four specialized AI agents operating under an SDD workflow, delivered a product initiative originally scoped for a four-person cross-functional squad: delivery in half the planned time, a 90% first-review acceptance rate for AI-generated code, full integration-test pass rates, and an above-85% reduction in direct staffing cost [16]."

Two interpretive findings matter more than headline multipliers:

1. "The binding constraint on AI-augmented delivery was not model capability but the directing engineer's institutional knowledge and the quality of specifications produced upstream—direct enterprise confirmation that under specification governance, the bottleneck of software velocity migrates from generation to specification clarity (DP2)."
2. "The most consistent gain came from collapsing the outer loop of inter-discipline coordination: with a shared specification as single referent, the communication overhead conventional squads spend aligning requirements, architecture, implementation, testing, and compliance largely disappears [16]—the organizational-scale reading of DP2 and DP4."

## 6.3 Maintainability and the Economics of Regeneration
**Covers:** Section 6.3

"The maintainability row of Table 4 deserves elaboration because it is where governed and ungoverned practice diverge over time. As organizations report that large fractions of new code are AI-generated, the volume of code entering maintenance grows rapidly, making maintainability more important, not less [10]."

Under the spec-anchored invariant, "drift between intent and implementation is detected at edit time rather than discovered archaeologically; under spec-as-source, maintenance becomes specification change plus regeneration, keeping the implementation permanently synchronized with design intent [2]." Regeneration bounded by _V_ is "in effect, continuous refactoring at low marginal human cost (DP5)."

Counter-evidence: "the null maintainability result of [10] was obtained under conventional review discipline, which is itself a (human-enforced) governance regime; the finding is therefore consistent with the SGRM's central claim that governance, not the presence of AI, is the moderating variable—while underscoring that the claim's causal form has not yet been isolated experimentally."

## 6.4 Weighting the Evidence
**Covers:** Section 6.4

> "The evidence supporting the design propositions is uneven in maturity, and a credible evaluation must say so."

Three tiers:

- _Replicated experimental findings_: "the productivity effect of AI assistance [9, 10] and the security risk of unreviewed generation [11–14] rest on multiple independent designs and can be treated as established."
- _Single rigorous studies_: "the correctness gap [31], the practitioner-perceived unreliability of vibe coding [6], and the null maintainability result [10] each rest on one strong design awaiting replication."
- _Unreplicated case evidence_: "the most striking pro-SDD quantifications—the 73% security-defect reduction [15] and the one-person-squad multipliers [16]—derive from single case studies on preprint servers; they are verifiable as sources but not yet replicated as findings, and the argument of this article does not rest its weight on them."

> "What the argument does rest on is the conjunction of the replicated tiers: generation is fast and fallible in specific, documented ways (F1–F4), and the SGRM mechanisms are targeted interdictions of exactly those documented ways."

## 6.5 Boundary Conditions and Answer to RQ3
**Covers:** Sections 6.5–7.1, Table 5

"Specification governance carries authoring and maintenance costs of its own; Piskala's decision framework exists precisely because simpler approaches sometimes suffice [2]."

Table 5: Boundary conditions — when specification governance is and is not warranted:

| Context | Dominant need | Indicated practice |
|---|---|---|
| Ideation, prototyping, learning, creative exploration, MVP assembly | Speed, accessibility, low ceremony | Vibe coding / conversational generation [6,8] |
| Standalone utilities, internal scripts, short-lived tools | Reproducibility, maintainability | Spec-first (lightweight specs, one-shot validation) [2] |
| Multi-developer products with sustained evolution | (sustained evolution) | Spec-anchored (continuous validation) [2] |
| Enterprise, regulated, or safety-critical systems | Security, compliance, auditability, longevity | Spec-anchored to spec-as-source with constitutional constraints [15,43] |

**Answer to RQ3 (verbatim):** "The published evidence supports specification-driven development as the foundation of AI-native _enterprise_ software engineering in the following precise sense: every enterprise quality characteristic of ISO/IEC 25010 faces a documented risk under ungoverned generation, and for every such risk the SGRM supplies a targeted mechanism grounded in at least one verified line of evidence, with the strongest quantifications (security-defect reduction, enterprise delivery outcomes) currently resting on unreplicated case studies. Outside the enterprise regime—ideation, prototyping, learning—the same evidence base affirms conversational generation as legitimate and valuable. The thesis is therefore conditional, and its condition is the presence of enterprise-grade quality-attribute demands."
