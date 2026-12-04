> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix A.2–A.5: Serial Execution, Finite-Budget Limit, Workflow Reliability, Typed Task Grammar

**In one sentence:** The appendix finishes the serial-execution model, proves a finite-query limit on blind search, shows that local provider guarantees (conditioned on successful prefixes) compose into a workflow reliability bound without independence, and proves that a typed Seq/Par task grammar compiles soundly into a compatible plan.

## Key points
- Serial execution starts from the post-planning state (Σ0, L0); operation λj runs only after its predecessors completed and were accepted, and final delivery (with its cost and possible failure) belongs to the last operation.
- Extending to concurrent protocols needs a "trace-preservation" premise: every concurrent run must have a measurable serial representation with the same inputs/outputs, state transitions, acceptance outcomes, terminal record and total cost. Standalone serial error rates cannot be substituted; footprint separation alone does not guarantee this.
- Ledger extension: a fragment reads only its own record identifiers and declared interface, so adding a disjoint ledger with unread keys leaves resolvers and entry predicates unchanged and its invariants lift. No claim is made for predicates inspecting the global ledger's size or unrelated contents.
- Proposition 2 (finite-query coverage limit): any randomized, adaptive algorithm with n_qry < N_pos distinct queries on a 0/1 oracle satisfies (1/N_pos) Σ_z P_A(x̂ = z | f_z) ≤ n_qry/N_pos, so some target has success probability at most n_qry/N_pos. A host plus workers sharing n_qry queries obeys the same bound; an unevaluated final guess raises it to min{1, (n_qry+1)/N_pos}.
- Lemma 2 (local-to-workflow consistency): if the actual outcome kernel matches the local experiment (Eq. 86), then P(Ok_j^c | R_{j−1}=ϱ, F_{j−1}, Z=ζ, Π=π) ≤ ϵ_j. Conditioning on prior correctness is necessary: with a fair bit U, Ok1={U=0}, Ok2={U=1}, P(Ok2^c | R1)=1/2 but P(Ok2^c | R1, F1)=1, and joint success is zero.
- Workflow bound (Eq. 89): P(F_Kop | Z=ζ, Π=π) ≥ Π(1−ϵ_j) ≥ 1 − Σϵ_j, with no independence required. With plans of at most n0 nodes and r0 handoffs, a sufficient envelope is b_H + n0·b_V^max + r0·b_E^max ≤ B, giving p_SH(t;B) ≥ (1−η⋆)[1 − n0·ϵ_V^max − r0·ϵ_E^max]_+.
- Proposition 3 (eligible assignments): choosing σ(v) ∈ R_v per node gives Eq. (15) and Theorem 1's bound if contracts and context conditions hold; if ∩_v R_v = ∅, no constant (single-executor) assignment realizes all node contracts under the same allocations and law families.
- Proposition 4 (sound compilation): for any admitted root expression ψ, serial compilation yields a finite plan compatible with t_ψ and every I_ψ(x,u); each successful prefix enables the next operation, and complete success establishes the declared input/output relation. It is proved for serial execution only; parallel needs the trace-preservation premise.

---

## A.2 (end) Serial execution and concurrency

Transfer predicates for an edge e = (u, v) with put y_u = out(ℓ[u]):
- A_e(s, ℓ) ⇔ e ∉ dom(ℓ) ∧ u ∈ dom(ℓ)
- D_e(s, ℓ, s′, ℓ′) ⇔ ∃m : ℓ′ = ℓ[e ↦ m] ∧ J_e(y_u, s, m, s′)   (Eq. 84)

Costs and acceptance are outcome fields, so successful completion also requires acceptance and compliance with the allocation. D_v, D_e express semantic correctness independently of those fields. Schedule correspondence: (A_j, D_j) = (A_{λj}, D_{λj}), ϵ_v = ϵ_{λ⁻¹(v)}, ϵ_e = ϵ_{λ⁻¹(e)}.

Serial protocol: start from (Σ0, L0); λj is attempted only after predecessors completed and were accepted; its outcome supplies (Σj, Lj), cost Cj and acceptance. The protocol need not observe the truth of D_j. "A rejection, crash, timeout, or nontermination can prevent plan completion." If all succeed, the final record rec_π(L_Kop, Σ_Kop) is delivered in the final operation and the protocol terminates; the success event includes any delay or failure of final delivery.

Concurrent protocols: each run needs a measurable serial representation respecting λ with the same invocation inputs/outputs, state transitions, acceptance outcomes, terminal record and total charged cost. Probability bounds use the law induced by the actual concurrent runs. Footprint separation [45] helps prove such premises but does not alone guarantee preservation of timing-sensitive service responses, acceptance or cost. The grammar compilation result is proved for the serial protocol only.

**Ledger Extension.** A compiled fragment reads only its own record identifiers and declared input interface. With a disjoint ledger ℓ_ext none of whose keys the fragment reads, resolvers and entry predicates are unchanged; transitions lift by retaining the extra records in ℓ and ℓ′ (substitution in Eqs. 82–84). Invariants lift by restricting the larger ledger to the fragment's identifiers and interface records.

## A.3 A Finite-Budget Information Limit

Setting (consistent with no-free-lunch results [68]): X has N_pos ≥ 2 positions; unknown target z; oracle f_z(x) = 0 at x = z, else 1. Algorithm A has no side information, its seed is independent of z, and it returns an evaluated position x̂ after at most n_qry distinct queries, 1 ≤ n_qry < N_pos.

**Proposition 2** (Eq. 85): (1/N_pos) Σ_{z∈X} P_A(x̂ = z | f_z) ≤ n_qry / N_pos. Thus some target has success probability at most n_qry/N_pos.

Proof sketch: fix the seed and follow the all-1 branch, which queries at most n_qry positions. If z lies outside this set, the real transcript follows that branch, so the returned evaluated position cannot be the target; so at most n_qry targets permit success per seed. Average over uniform target and seed; at least one target is at or below the mean.

Consequences:
- If n_qry/N_pos < 1 − δ, reliable coverage of every target is impossible.
- A host and workers sharing n_qry queries form another adaptive algorithm with the same bound, since parallel queries can be serialized without adding observations.
- With an unevaluated final guess, the bound becomes min{1, (n_qry+1)/N_pos}.
- It does not exclude advantages from structured priors or from exhaustive search with enough queries.

## A.4 From Local Experiments to Workflow Reliability

Setup: actual law P = P_{t,SH,B}, valid planning pair (ζ, π). For host-visible prefix value ϱ, H_{j,ϱ} = F_{j−1} ∩ {R_{j−1}=ϱ, Z=ζ, Π=π}, ν_{j,ϱ}(c_cfg) = P(Ξ_j = c_cfg | H_{j,ϱ}). The configuration Ξ_j holds the operation's entry state and ledger.

**Lemma 2** (Local-to-workflow consistency). If provider κ_j realizes (A_j, D_j; b_λj, ϵ_j) over L_j, and for each positive-probability H_{j,ϱ} we have ν_{j,ϱ} ∈ L_j and P(O_j = o | Ξ_j = c_cfg, H_{j,ϱ}) = K_κj(o | c_cfg) (Eq. 86), then P(Ok_j^c | R_{j−1}=ϱ, F_{j−1}, Z=ζ, Π=π) ≤ ϵ_j (Eq. 87), and Eq. (15) follows.

Proof idea: the successful-prefix part of Lemma 1 gives A_j at entry; P(Ok_j | H_{j,ϱ}) = Σ ν·K·ok = Pr_{ν,κ}(ok_{Dj,bλj}) ≥ 1 − ϵ_j by contract realization. Averaging over ϱ with weights w_j(ϱ) gives Σ w_j(ϱ)P(Ok_j^c | H_{j,ϱ}) ≤ ϵ_j (Eq. 88).

Kernel consistency: configurations may retain full relevant history or latent state. If planning or earlier outcomes change the conditional law of an omitted variable, a kernel calibrated only on visible inputs may violate Eq. (86); the configuration must then include the missing information, or the outcome model be refined. These representations leave the worker's permitted observations unchanged.

**Why condition on prior correctness (counterexample).** U fair bit, R1 constant, Ok1 = {U=0}, Ok2 = {U=1}. Then P(Ok2^c | R1) = 1/2 but P(Ok2^c | R1, F1) = 1, joint success is zero. So the conditional bound cannot omit F1, and joint success cannot generally be obtained by multiplying marginal success probabilities. It does not refute Boole's bound with actual marginal failure rates, but isolated-provider error rates are not automatically actual marginals or successful-prefix rates of a selected workflow.

**Product and additive bound** (Eq. 89):
P(F_Kop | Z=ζ, Π=π) ≥ ∏_{j=1}^{Kop}(1 − ϵ_j) ≥ 1 − Σ_{j=1}^{Kop} ϵ_j (the outer [·]_+ applies). If all factors are positive, induction gives positive-probability prefixes; if a factor is zero the product bound is trivial. The last step uses (1−a)(1−b) ≥ 1 − a − b for a, b ∈ [0,1]. No independence is required.

**Resource envelope.** For plans with at most n0 nodes and r0 handoffs, allocations at most b_V^max, b_E^max, conditional errors at most ϵ_V^max, ϵ_E^max ∈ [0,1]; sufficient design-time condition:

| Item | Equation |
|---|---|
| Envelope (90) | b_H + n0·b_V^max + r0·b_E^max ≤ B |
| Lower bound (91) | p_SH(t;B) ≥ (1 − η⋆)[1 − n0·ϵ_V^max − r0·ϵ_E^max]_+ |

Valid planning has probability at least 1 − η⋆. The envelope is sufficient for resource feasibility; a large error sum weakens the bound without establishing an actual performance decrease.

**Proposition 3** (Eligible assignments). Fix a decomposition with nonempty eligible sets R_v and choose σ(v) ∈ R_v. If the assignment and instance bindings give a compatible, feasible plan, transfers realize their contracts, and actual contexts satisfy Eq. (86) and entry-law membership, then at every valid planning pair the plan satisfies Eq. (15), hence Theorem 1's bound. If ∩_v R_v = ∅, no constant assignment realizes all node contracts under those allocations and law families. Proof: membership in R_v gives node realization; with transfer realization and context conditions Lemma 2 gives all successful-prefix bounds; a constant realizing assignment would need an executor in every R_v. Caveats: actual invocation laws can depend on the whole assignment, so nonempty eligible sets alone do not certify context membership; the result does not exclude other ways a single agent might solve the whole task.

## A.5 A Typed Task Grammar and Its Compilation

Purpose: constructively establish compatible-plan existence. Primitive specifications, input distributions and composition rules are fixed before observing the host's success.

**Primitives and syntax.** A primitive p ∈ P has types (X_p, Y_p), precondition P_p(x,s), postcondition Q_p(x,s,y,s′), an assigned executor in A, and a declared state footprint. Its relational specification is the set of tuples with P_p = 1 and Q_p = 1; a separate realization bound quantifies executor ability. Syntax (Eq. 92): ψ ::= p | Seq_ϕ(ψ1, ψ2) | Par_{pfork,pjoin}(ψ1, ψ2), with p_fork, p_join explicit fork/join primitives. ψ : X ⇝ Y means input type X, output type Y. Admitted expressions are the least class containing primitives and closed under the two guarded rules.

**Sequential rule.** ϕ : Y1 → X2 is a typed projection/serialization from the wiring library. Admitted only if P_ψ1(x,s) ∧ Q_ψ1(x,s,y1,s1) ⟹ P_ψ2(ϕ(y1), s1) (Eq. 93). Then P_ψ = P_ψ1 and Q_ψ(x,s,y,s′) ⇔ ∃y1,s1 : Q_ψ1(x,s,y1,s1) ∧ Q_ψ2(ϕ(y1),s1,y,s′) (Eq. 94). The handoff requires exactly ϕ(y1), preserves mutable state, and has explicit cost and error. Any content transformation outside the wiring library, including deterministic computation, must be another primitive.

**Parallel rule and state separation.** Requires p_fork : X ⇝ (X1 × X2) and p_join : (Y1 × Y2) ⇝ Y, plus a common state decomposition S = S_sh × S_1 × S_2 × S_rest.
- The shared component is read-only during the branches; a branch's accesses are confined to the shared and its own component, and it may change only its own.
- Local predicates exist so that P_ψk(x,s) = P̃_k(x, s[sh], s[k]) (Eq. 95) and Q_ψk(x,s,y,s′) ⇔ Q̃_k(x, s[sh], s[k], y, s′[k]) ∧ s′[sh] = s[sh] ∧ s′[¬k] = s[¬k] (Eq. 96).
- Nested partitions refine the parent branch's mutable component, may inherit only its read-only shared components, and cannot expose a sibling's mutable state.
- The fork must establish both branch preconditions (Eq. 97); logical serialization uses order ψ1 then ψ2; the join condition (Eq. 98) requires compatibility between branch outputs; P_ψ = P_pfork and Q_ψ is the existential composition fork → ψ1 → ψ2 → join (Eq. 99).
- This admits the serial fork–join constructor; shared mutable interactions need extra compatibility rules, and parallel execution keeps the trace-preservation obligation of A.2.

**Task interpretation and root binding.** A root expression has a task-state projection θ_ψ : S → S_ψ through which its contract factors: P_ψ(x,s) = P̄_ψ(x, θ_ψ(s)), Q_ψ(x,s,y,s′) = Q̄_ψ(x, θ_ψ(s), y, θ_ψ(s′)). It includes every component relevant to the root specification; controller-private bookkeeping may be excluded only if the contract does not depend on it. For each root fix an input/reference law µ_ψ on (x_ref, u_ref) supported on P̄_ψ. Task t_ψ = (r_ψ, µ_ψ, E_ψ, V_ψ) with V_ψ((x_ref,u_ref), Y) = Q̄_ψ(x_ref, u_ref, y, θ_ψ(s′)); aborted and nonterminating records score zero. Planning must preserve the reference meaning: a correctly bound entry has θ_ψ(Σ0) = u_ref and authorized-packet input x_ref. Planning may change private bookkeeping but not the task state the relation depends on; necessary task-state mutations must be explicit primitive operations.

**Compilation with explicit interfaces.** Compile(ψ, ι) uses a resolver ι mapping the authorized packet and declared interface messages to X_ψ; it returns a graph with one entry and one exit. At top level ι(d) = x_ref. A primitive is a single node with Φ_p = ι. Embedded subgraphs get fresh identifiers with consistent renaming.
- Seq_ϕ(ψ1, ψ2): compile ψ1 with ι, add a handoff from its exit carrying m = ϕ(y1), compile ψ2 with a resolver reading that message (child entry consumes m, not the original packet input).
- Par: the fork receives the ι-resolved input and returns (x1, x2); two handoffs carry the projections; two exit handoffs carry y1, y2; the join's resolver builds the ordered pair (y1, y2) and is the new exit.
- Edge transformations and node assembly are distinct charged stages (Eq. 5). All added transfers preserve mutable task state on success.
- Child invariants use the corresponding input value and entry state, not the parent's original input. Providers access only declared packet fields and messages. Ledger extension lets a fragment run with unrelated records present, but instance bindings must separately satisfy its state footprint "because fresh names alone do not isolate memory."

**Serial schedule** (recursive, primitive call as base): sequence = first child, connecting handoff, second child; parallel = fork, outgoing handoffs, first child, second child, incoming handoffs, join. Fresh subgraphs preserve acyclicity. Only the whole plan's exit performs final delivery; internal exits return to their parent; root-delivery work belongs to the exit's allocation and provider model.

Initial set: I_ψ(x,u) = {(s, ℓ_root(x,u)) : ref(s) = (x,u), θ_ψ(s) = u, P̄_ψ(x,u) = 1}, where ℓ_root holds the bound packet and immutable reference record, all compiled identifiers initially fresh. Unrelated planning records may be added by ledger extension; the terminal projection extracts the delivered result and state and cannot replace the original reference with a post-planning one.

**Proposition 4** (Sound compilation of the task grammar). For an admitted root ψ, its serial compilation is a finite plan compatible with t_ψ and every I_ψ(x,u). Each nonterminal successful operation prefix enables its next operation, and complete successful execution establishes the fragment's declared input/output relation.

Proof by induction on the syntax tree, retaining input, entry state and interface binding (assertion covers enabling conditions, postcondition correctness, and ledger-extension preservation):
- Base: the resolver supplies the declared input; the precondition enables the node; its transition establishes the postcondition.
- Sequence: first child's assertion gives Q_ψ1(x,s,y1,s1); the transfer delivers ϕ(y1) and preserves s1; Eq. (93) enables the rebound second child; the actual (y1, s1) witnesses Eq. (94).
- Fork–join: fork establishes both preconditions (Eq. 97); outgoing transfers deliver inputs without changing task state; the first child's frame preserves the second's precondition; exit records enable incoming transfers, and ordered messages satisfy the join precondition (Eq. 98); the join gives Q_pjoin and intermediates witness Eq. (99). Disjoint ledger identifiers justify each child invocation.
- Graph level: I_k expresses reachability through the first k transitions satisfying D_j; prefix assertions establish Eq. (8), appending a specified transition gives Eq. (9), and Q_ψ(x,s0,y,s′) = Q̄_ψ(x,u,y,θ_ψ(s′)) since θ_ψ(s0) = u, i.e. V_ψ = 1 (Eq. 10). Finite syntax yields a finite graph.

This proves semantic compatibility for serial execution; a parallel implementation additionally requires the trace-preservation condition of A.2, beyond graph structure and state footprints.

**Covers:** Appendix A.2 (end: edge transfer predicates, serial/concurrent execution, ledger extension) through A.5 (typed task grammar and Proposition 4), paper pages ~66–71.
