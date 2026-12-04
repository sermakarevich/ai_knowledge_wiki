> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Contracts, Soundness and Reliability of Composed Execution

**In one sentence:** By giving every node and handoff a typed correctness contract and an explicit cost, Raven proves that a compatible plan is correct when all steps succeed, that its success probability is at least 1 minus the summed per-step error bounds (with no independence assumption), and that this can deliver tasks no single agent solves.

## Key points
- Costs are charged once: edge transformation and transport go to the edge, receiver assembly goes to the node, and "other computation requires an explicit node". At a source, Φv uses only the input d.
- Correctness is specified by typed predicates: node precondition Pv(x,s), node output/state-transition Qv(x,s,y,s′), and transfer contract Je(y,s,m,s′). Predicates may inspect the analytical reference part of the state s, executors cannot, and "a judge's acceptance is not the definition of Qv".
- A plan is *compatible* (Definition 1) if invariants Ij satisfy: Ij−1 ⟹ Aj (enabling), Ij−1 ∧ Dj ⟹ Ij (preservation), and IKop ⟹ Vt(ref(s), recπ(ℓ,s)) = 1 (terminal correctness). This is Hoare-style induction; the result is proved for the serial order λ and extends to parallel runs only with a certified linearization. "A DAG or disjoint output filenames alone do not establish this property."
- Resource feasibility is bH + Σv bv + Σe be ≤ B (Eq. 11). The final cost is CSH = CH + ΣCj, and final delivery is charged to the last operation (delivery failure = failure of that operation).
- Lemma 1 (deterministic soundness): if every operation succeeds, planning costs at most bH and Eq. (11) holds, the protocol delivers a correct record within budget B and terminates.
- Theorem 1 (reliability): for a valid planning pair (ζ,π), the conditional success probability is qt(ζ,π) ≥ [1 − ϵ(ζ,π)]+, where ϵ = Σj ϵj = Σv ϵv + Σe ϵe. "No independence assumption is required"; correlated errors are allowed through conditional entry laws and kernels.
- Proposition 1 (host level): if P(Gt) ≥ 1 − ηH and the error envelope is ϵ̄, then pSH(t;B) ≥ (1 − ηH)(1 − ϵ̄). Additional nodes can reduce subtask difficulty but raise handoff cost and error.
- Corollary 1: if (1−ηH)(1−ϵ̄) ≥ 1−δ > max over agents of pa(t;B), the task lies in the new-capability set C^new. A parity construction with two bits shows this with pSH = 1 versus at most 1/2 for each individual agent.
- Corollary 2: if ηH ≤ η⋆, ϵ̄ ≤ ϵ⋆ and η⋆ + (1−η⋆)ϵ⋆ ≤ δ uniformly on a task family T⋆, then T⋆ ⊆ CSH(B,δ).

---

## 2.3 (cont.) Contracts, ledger and compatibility
- Accounting: edge transfers first produce messages under their contracts; Φv then assembles them into the receiving node's input. Both stages may use typed projections or serialization.
- Contracts (Eqs. 6–7): Pv : Xv × S → {0,1}; Qv : Xv × S × Yv × S → {0,1}; Je : Yu × S × Me × S → {0,1}, e = (u,v).
- Operation λj has entry predicate Aj(s,ℓ) and transition predicate Dj(s,ℓ,s′,ℓ′).
  - Node entry: incoming messages and Pv(xv,s). Node transition: recorded actual input equals prescribed input, a fresh output record, and Qv(xv,s,yv,s′).
  - Handoff entry: its source artifact. Handoff transition: a fresh message record and Je(yu,s,me,s′).
  - Both transitions preserve earlier ledger records; missing or ill-typed records make the transition predicate false. The ledger stores actual inputs as well as outputs (exact predicates in Appendix A.2).
- A plan is well-typed when input, output and message records have the declared types and all identifier references resolve. Compatibility is stronger: it preserves assertions needed later, including about mutable state.
- Setup: a set I ⊆ S × L of admitted initial state–ledger pairs; predicates Ij : S × L → {0,1} for j = 0..Kop; and a projection recπ(ℓ,s) into the final execution record that "serializes actual stored artifacts, actions, and state, including the planning record, without computing an additional artifact".
- Example (research–code–design): the ledger preserves scoped claim, evidence, implementation and test outcomes; an invariant before design records which claims were validated, and the design contract must preserve that distinction. "Passing a file path alone does not establish the enabling or terminal implications."

## Execution protocol and budget
- The allocation vector b = (bH, (bv), (be)) has nonnegative entries for planning, node calls and transfers.
- The protocol attempts λ1..λKop in order. An operation succeeds if it finishes, is accepted, satisfies Dj, and respects its allocation bλj. Records after abandonment are padded with ⊥.
- Node costs include assembly, verification, continuations and assigned control work. The last operation also includes serialization and delivery.
- After all Kop successes: YSH = recπ(LKop, ΣKop), CSH = CH + Σj Cj.
- Lemma 1 proof: I0 holds initially; Eq. (8) gives the precondition, Eq. (9) gives Ij without assuming later success, Eq. (10) gives correctness at j = Kop; summing costs proves the budget claim.

## 2.4 Reliability of Composed Execution
- A provider κ (a worker call or handoff implementation incl. assembly, control, acceptance) has an outcome kernel Kκ(o | ccfg) over configurations (entry state, ledger, input, prior/latent information) and outcomes (new state and ledger, acceptance flag, cost, or ⊥). It may depend on full history; agents are not assumed memoryless.
- Local experiment (Eq. 12): Pr(ok) = Σ ν(ccfg) Kκ(o|ccfg) ok(ccfg,o), where ok = 1 exactly for accepted completion in finite time satisfying D at cost ≤ b.
- Definition 2 (contract realization): κ ⊨L (A,D;b,ϵ) if inf over ν∈L of Pr(ok) ≥ 1 − ϵ (Eq. 13). "An isolated benchmark average does not establish that relationship."
- Planning variables: Z is the finite planning transcript (incl. observations and cost), Π the selected annotated plan. Abandoned planning gives Π = ⊥; nonterminating planning gives Z = ⊥; direct fallback is a one-node plan for a0 with earlier planning costs retained.
- A planning pair is valid if planning cost ≤ bH, the plan satisfies Eq. (11), its protocol has serial or certified parallel semantics, and it is compatible with Iζ,π. Gt = {(Z,Π) valid} (Eq. 14) is determined by the planning variables; validity "need not be decidable by the runtime".
- Success events: Okj = {ok(Ξj,Oj) = 1}, F0 = Ωtr, Fj = ∩k≤j Okk. Reliability premise (Eq. 15): P(Okjᶜ | Fj−1, Z=ζ, Π=π) ≤ ϵj.
- "Locally covered": each provider realizes its contract and, conditional on the visible record Rj−1 = ϱ (messages, artifacts, statuses, observed costs, no hidden reference truth), Fj−1, Z, Π, its entry law lies in Lj and its kernel is Kκj. Fj−1 is retained because visible records do not necessarily reveal objective correctness.
- System success (Eq. 16): St = {Vt(ω,YSH) = 1, CSH ≤ B}, qt(ζ,π) = P(St | Z=ζ, Π=π), accounting for incurred planning cost and the host-selected input distribution.
- Theorem 1 proof: Lemma 1 gives F_Kop ⟹ St; the disjoint events Fj−1 ∩ Okjᶜ partition the complement of F_Kop, each with probability ≤ ϵj; summing and complementing gives the bound.
- Proposition 1 proof: pSH ≥ P(St ∩ Gt) = E[I[Gt] qt] ≥ (1−ϵ̄)P(Gt) ≥ (1−ϵ̄)(1−ηH). Π = ⊥ has zero success; invalid completed plans keep their actual success probability. Envelope: min{1, ϵ(ζ,π)} ≤ ϵ̄ ≤ 1 (Eq. 19).
- The bound requires a compatible plan, a host that finds one within budget, and providers that realize their contracts. Internal continuations are part of a node's realization. Recovery on failed paths preserves the lower bound if the first plan's all-success path still delivers and terminates within budget; quantifying recovery gains needs accounting for later plans and states.

## 2.5 Capabilities Beyond Individual Agents
- A decomposition fixes (G, Φ, Γ, λ, b) with node law families and error allocations. Providers compared at a node share a common configuration space Zv but keep their own permitted-observation projection and kernel.
- Eligible realizers (Eq. 21): Rv = {ai ∈ A : κv,i ⊨Lv (Av, Dv; bv, ϵv)}.
- Definition 3 (complementary local capabilities): Rv ≠ ∅ for every v ∈ V, and ∩v Rv = ∅ (Eq. 22). The first ensures each node has an eligible executor; the second excludes assigning one executor to every node.
- New-task coverage: C^new(B,δ) := CSH(B,δ) \ ∪a Ca(B,δ). An independent upper bound on individual end-to-end performance is needed because a different single-agent strategy may still solve the task.
- Corollary 1 condition (Eq. 23): (1−ηH)(1−ϵ̄) ≥ 1−δ > max_a pa(t;B), giving t ∈ C^new(B,δ) (Eq. 24); the strict inequality excludes t from every individual capability set.

### An explicit complementary construction
| Element | Setup |
|---|---|
| Task | U, W independent fair bits; request asks for parity without revealing them; Vt checks the returned bit equals U ⊕ W |
| Agents | A = {a0, a1, a2}: a1 can natively read only U, a2 only W, a0 neither |
| Transcripts (Eq. 25) | T0 = f0(ξ0), T1 = f1(U,ξ1), T2 = f2(W,ξ2) |
| Individual bound (Eq. 26) | P(Ŷ1 = U⊕W \| U, ξ1) ≤ 1/2; symmetric for a2; no-input argument for a0; every pai(t;B) ≤ 1/2 |
| Composed plan | three nodes (indexed 1, 2, 0) with two exact-copy handoffs; a1 returns U, a2 returns W, a0 returns their parity exactly; zero error, zero planning error |
| Budget | if bH + b1 + b2 + b0 + b(1,0) + b(2,0) ≤ B then pSH(t;B) = 1, and Corollary 1 applies for δ < 1/2 |

- The read-U and read-W eligible sets are disjoint, while the copying policies realize them; with a0 at synthesis this also witnesses Definition 3. The same input law and budget are used for every comparator.
- Caveats, verbatim in spirit: the gain comes from making complementary interface results available through costed messages; "a single agent equipped with both read interfaces could also solve the task"; the construction "does not assert superiority over that different harness".
- It does not establish strict set inclusion or an average-performance improvement. Retaining the whole union of individual capability sets needs feasible single-agent paths and a selector preserving their reliability. Empirical tests need strong individual-agent baselines with comparable models, tools, initial information and total cost; "the research–code–design workflow is a candidate for such a comparison, not evidence of a gain by itself."

## 2.6 Reliable Task-Family Coverage and Implications for Raven
- Appendix A.5 defines a typed grammar of primitive, sequential and fork–join tasks with relational semantics, and builds compatible finite DAGs by structural induction; forking, joining and transferring artifacts are explicit costed operations. It proves plan existence; the compiler-based specialization (Corollary 3) turns correct input binding and compilation into valid planning, while the general result allows other valid plans.
- Corollary 2 (Eq. 27–28): fix T⋆ ⊆ T, B ≥ 0, 0 ≤ δ < 1; if Proposition 1 holds for every t ∈ T⋆ with ηH ≤ η⋆, ϵ̄ ≤ ϵ⋆ and η⋆ + (1−η⋆)ϵ⋆ ≤ δ, then T⋆ ⊆ CSH(B,δ).
- Proof: pSH ≥ (1−η⋆)(1−ϵ⋆) = 1−η⋆−(1−η⋆)ϵ⋆ ≥ 1−δ.

**Covers:** end of Section 2.3 (contracts, compatible plans, Lemma 1) through Sections 2.4, 2.5 and 2.6 (Theorem 1, Proposition 1, Corollaries 1–2), paper pages 8–12.
