> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Resource and Error Recurrences (Appendix A end, B, C start)

**In one sentence:** Compiled Raven plans have simple additive node/edge/cost/error counts (sequence adds one handoff, parallel adds two nodes and four handoffs), which, under a correct-planning event and uniform per-node and per-edge bounds, prove that a whole bounded task family is covered with budget B and failure risk δ; the chunk then begins the implementation appendix (interfaces, defaults, protocol provenance, skill source prior) and evaluation details.

## Key points
- For a primitive occurrence: nnode = 1, nedge = 0, cost = b_p, err = ε_p; repeated occurrences may carry different allocations, and an occurrence at the plan's exit includes final delivery.
- Sequence: nnode and nedge add, plus one handoff (nedge +1); cost adds b_hd_ϕ and error adds ε_ϕ (Eq. 100–101).
- Parallel: nnode = n1 + n2 + 2 (fork and join), nedge = e1 + e2 + 4; cost and error add fork, join, and four handoff terms (Eq. 102–104).
- These sums yield reliability bounds only if declared contract realizations apply to every invocation law induced by the compiled graphs; typing and structural induction do not establish this (e.g., a join input assembled from earlier outputs may have a different law than standalone inputs).
- Corollary 3: if P(B_ψ) ≥ 1−η⋆, and b_H + n0·b_V^max + r0·b_E^max ≤ B and η⋆ + (1−η⋆)(n0·ε_V^max + r0·ε_E^max) ≤ δ < 1, then T_{n0,r0} ⊆ CS_H(B, δ).
- Proof: p_SH(t_ψ;B) ≥ E[I[B_ψ] q] ≥ (1−η⋆)(1−ε⋆) ≥ 1−δ, with ε⋆ = n0·ε_V^max + r0·ε_E^max; this is only a sufficient lower bound, other planning outcomes can add success.
- Table 10 defaults include DAG concurrency 8 (fallback 5), dispatch budget 30/hour, 2 extra continuations per node, 600 s decision deadline, 128,000-character output cap, skill routing weights 1.0/0.9/0.85 (local/memory/SkillHub).
- Table 11: harness self-evolution with frozen Qwen3.6-27B raises held-out Pass@1 on all seven benchmarks, from +5.1 (SWE-bench Verified) to +15.4 (AppWorld).

---

## Resource and Error Recurrences
Let n_node(ψ), n_edge(ψ) count expanded nodes and handoffs; cost(ψ) sums allocated costs (excluding host planning); err(ψ) sums conditional error allocations.

| Construct | n_node | n_edge | cost | err |
|---|---|---|---|---|
| Primitive p | 1 | 0 | b_p | ε_p |
| Sequence ψ1;ψ2 | n1 + n2 | e1 + e2 + 1 | c1 + c2 + b_hd_ϕ | err1 + err2 + ε_ϕ |
| Parallel | n1 + n2 + 2 | e1 + e2 + 4 | c1 + c2 + b_fork + b_join + Σ_{k=1..4} b_hd_k | err1 + err2 + ε_fork + ε_join + Σ_{k=1..4} ε_hd_k |

"The fresh-copy construction gives these equalities by counting each fork, join, and input/output transfer as an explicit operation." The bounds are only valid if the "stated entry-law membership condition" covers every induced invocation law.

## An Independent Bounded Task Family
Specifications, constructor rules, root projections and laws defining t_ψ are fixed independently of observed agent success. T_{n0,r0} = {t_ψ : ψ admitted root, n_node ≤ n0, n_edge ≤ r0} (Eq. 105): bounded graph size, possibly infinitely many tasks.

B_ψ is the (Z, Π)-measurable event that planning finishes within b_H, returns Compile(ψ) up to consistent identifier renaming, and uses the declared serial protocol (or its certified parallel implementation). Correct root binding must hold: the packet supplies x_ref, θ_ψ(Σ0) = u_ref, references and fresh identifiers are preserved, fragment interfaces instantiated as specified. Future success is not part of B_ψ.

**Corollary 3 (Coverage through correct compilation).** Conditions as in Key points (Eq. 106). Proof: correct binding and Proposition 4 give semantic compatibility on B_ψ; the resource envelope gives feasibility (B_ψ ⊆ G_tψ); local realization and consistency give successful-prefix bounds; Theorem 1 gives q ≥ 1−ε⋆ on B_ψ; averaging gives ≥ 1−δ. Corollary 2 still applies to any host meeting its valid-plan and reliability premises.

## B Method Implementation Details
Records interfaces, defaults and protocol provenance for Sections 3–6.

**B.1 Notation.** Table 7 (runtime and memory: G_rt/G_ann, prompt templates, scenes, memory cells, RRF caps, MemContext, fences) and Table 8 (harness evolution and skills: K_att, N_keep, R_round, archive cells, λ_screen, paired gains, gene bank, skill pool caps, qual/χ).

**B.2 Graph and prompt contracts (Table 9).**
- Graph call: nonblank task_summary and nodes array; optional booleans background, confirm.
- Node: required id, subagent, node_summary, prompt_template; optional depends_on, inputs, instance.
- Input value: exactly one of a literal string, {"file": "path"}, {"node": "id"}.
- Node verdict: accomplished or not_accomplished; negative-verdict fields category, what_is_missing, evidence. Categories: missing_user_input, missing_credential, tool_failure, dependency_output_unusable, output_limit, other.
- Node resolution: run_id, node_id, decision; continue and replan need a message; replan also needs nonempty successor nodes; abandon needs neither.
- Query rewriting: need_retrieval (bool), rewritten_query (string or null).
- Skill selection: plan (rationale) and skills (source-qualified identifiers, possibly empty); rationale may be omitted.

**B.3 Implementation defaults (Table 10).**

| Mechanism | Setting | Value |
|---|---|---|
| DAG execution | Shared concurrency / private fallback | 8 / 5 |
| DAG admission | Dispatch budget | 30 per hour |
| DAG verdict | Judge timeout / transcript tail | 180 s / 8,000 chars |
| DAG recovery | Extra continuations / decision deadline | 2 / 600 s |
| DAG output | Terminal-output cap | 128,000 chars |
| Clarification | Host autofill timeout | 20 s |
| EverOS clustering | Cosine threshold / time window | 0.65 / 7 days |
| EverOS user retrieval | RRF damping / facts per expansion / unchanged limit | 60 / 3 / 10 |
| Raven user recall | Result clamp / profile-text cap | 1–100 / 1,200 chars |
| Raven user recall | Timeout / default count | 5 s / 5 |
| Raven store queue | Session / global / in flight | 64 / 256 / 4 |
| Raven store retry | Attempts (waits 2, 5, 15, 30 s) | 5 |
| Skill rewriting | Request prefix | 2,000 chars |
| Skill routing | Over-fetch / gate pool / ungated pool | 2 / 10 / 2 |
| Skill routing | Local / memory / SkillHub weights | 1.0 / 0.9 / 0.85 |
| Skill routing | RRF damping | 10 |
| Skill selection | Normal cap / failure fallback | 2 / 5 |
| Skill selection | Description / body excerpt | 200 / 300 chars |
| SkillHub detail | Minimum parseable safety score | 0.7 |
| Case admission | Minimum quality θ_skip | 0.2 |
| Case clustering | Recall cap / direct-merge similarity | 30 / 0.85 |
| Skill extraction | Existing-skill cap / supporting-case cap | 10 / 9 |
| Skill extraction | Supporting summaries per existing skill | 3 |
| Skill extraction | Description / body prefix | 400 / 5,000 tokens |
| Skill extraction | Supporting-approach prefix | 200 tokens |

SkillHub detail policy: the safety threshold applies only if the detail score is present and parseable; missing or malformed scores do not trigger rejection. Detail checks also reject blocked skills and incompatible external-home-path references. Token-prefix budgets exclude omission markers.

**B.4 Harness evolution protocol.** The seven results come from HarnessBank v2 (Section 4, Table 1): frozen Qwen3.6-27B task model, Claude Opus 4.8 as evolver, three attempts per task, training-based selection then held-out testing. The source gives no complete per-run manifest (screening subset, proposal order, values of (n, J, N_keep, R_round, P), retry limits), so reconstructing runs requires their run records.

**B.5 Source prior for skill curation.**
- track(a) = (n_a·qual_a + K0·µ0) / (n_a + K0) (Eq. 107)
- p_src(a) = clip[0.30,1](0.95·track(a) + 0.05·lic_a + 0.10·I[a ∈ TrustedSrc]) (Eq. 108)
- K0 = 10, µ0 = 0.685, TrustedSrc = {anthropics, antigravity, karanb192}; empty source reduces track to µ0. Settings were fixed before downstream evaluation, not optimized on benchmark outcomes.

## C Evaluation Details
**C.1 Multi-agent orchestration scoring.** Follows the DAGbench scorer. Domain folding drops unrecognized agents, flags dangling dependencies, removes within-domain edges, unions duplicate inter-domain edges. Folding can introduce a cycle (a "projection conflict"): Node F1 stays defined, Edge F1, POA and Exact Match are unavailable. A cyclic prediction without that flag gets zero Node F1 and Edge F1 and false Exact Match; POA is zero if a shared pair exists, else unavailable. Acyclic: no shared node gives POA 0, one shared node gives POA 1; two empty edge sets give F1 1. The scorer picks the reference alternative with the largest lexicographic (Node F1, Edge F1, POA); ties keep the first. Each metric is the mean of defined values over scored multi-domain records; unavailable values are omitted, defined zeros stay. Repeated attempts are separate records, so "the nominal 140-task count alone does not determine" the denominators.

**C.2 Harness self-evolution (Table 11).** Held-out Pass@1 (%), frozen Qwen3.6-27B, as reported by HarnessBank:

| Benchmark | Initial | Evolved | Gain |
|---|---|---|---|
| Terminal-Bench-2 | 36.1 | 45.4 | +9.3 |
| LiveCodeBench | 58.1 | 71.8 | +13.7 |
| Omni-MATH | 54.3 | 66.0 | +11.7 |
| BrowseComp+ | 16.9 | 30.8 | +13.9 |
| GDPval | 43.7 | 52.9 | +9.2 |
| AppWorld | 41.3 | 56.7 | +15.4 |
| SWE-bench Verified | 47.4 | 52.6 | +5.1 |

**C.3 Raven-Research (start).** DeepResearch Mixed combines BrowseComp (English), FRAMES, Humanity's Last Exam (text-only exact match), and xBench-DeepSearch release 2510 (Chinese).

**Covers:** end of Appendix A (resource/error recurrences, Corollary 3, pp. 71–72), Appendix B (B.1–B.5, pp. 73–76), Appendix C through C.3 start (pp. 77).
