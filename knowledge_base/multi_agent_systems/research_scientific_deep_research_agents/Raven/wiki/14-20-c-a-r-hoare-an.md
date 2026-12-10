> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References [20]–[81] and Appendix A.1–A.2 (Additional Theory Details)

**In one sentence:** This chunk finishes the Raven reference list (entries [20]–[81], pages 61–64) and opens Appendix A, which fixes the notation (Table 6) and the execution semantics (immutable ledger, entry and transition predicates) used by the paper's theory.

## Key points
- The chunk is mostly the bibliography tail: entries [20] Hoare (axiomatic basis, CACM 1969) through [81] SkillRouter (arXiv:2603.22455, 2026), spread over pages 61–64.
- Cited work clusters into agent benchmarks (SWE-bench, SWE Refactor Bench, AgentBench, Terminal-Bench, BrowseComp, GDPval, AppWorld, JobBench, SkillsBench, xbench-DeepSearch-2510), agent memory systems (MemGPT, MemOS, MIRIX, A-MEM, Zep, EverMemOS, Memory OS of AI agent), and automated harness/workflow design (ADAS, AgentSquare, AFlow, Darwin Gödel Machine, HarnessBank, HarnessDev).
- Formal-methods foundations are cited too: Hoare's axiomatic basis [20], Kwiatkowska et al. assume-guarantee verification for probabilistic systems [32], O'Hearn's local reasoning [45], and Wolpert–Macready No Free Lunch [68].
- Appendix A.1 introduces Table 6 of principal notation: harness `Hi`, host controller `H`, pool `A`, composed system `H[A]`, budget `B`, tolerated failure probability `δ`, DAG `G`, ledger `ℓ`, and many contract predicates.
- All task, state, contract, and probability objects refer to fixed system versions and a stated input law; in conditional arguments the planning values (ζ, π) are fixed while execution randomness remains.
- Conditional probabilities are used only for conditioning events with positive probability; a countable encoding convention makes conditioning unambiguous without probability densities.
- Appendix A.2 defines the ledger as a finite map whose existing records are immutable; extension `ℓ[k ↦ r]` is defined only when `k ∉ dom(ℓ)`.
- Node entry `Av` and transition `Dv` predicates (eqs. 82–83) require that inputs exist, the precondition holds, and the new record's input equals the assembled input `xv`; every `Dv`/`De` also requires `ref(s′) = ref(s)`, so the task reference stays read-only.

---

## References [20]–[81] (pp. 61–64)

Selected entries, grouped by theme (as listed in the chunk):

| Theme | Entries |
|---|---|
| Formal / theory | [20] Hoare, "An axiomatic basis for computer programming", CACM 12(10):576–580, 1969; [32] Kwiatkowska, Norman, Parker, Qu, assume-guarantee verification for probabilistic systems (TACAS, LNCS 6015, 2010); [43] Mouret & Clune, mapping elites (arXiv:1504.04909); [45] O'Hearn, "Resources, concurrency, and local reasoning" (TCS 375, 2007); [68] Wolpert & Macready, No free lunch theorems (IEEE TEVC 1(1), 1997) |
| Benchmarks | [21] SWE Refactor Bench (arXiv:2608.23564); [26] SWE-bench (ICLR 2024); [36] JobBench (arXiv:2605.26329); [38] AgentBench (ICLR 2024); [40] data-agent benchmark (arXiv:2603.20576); [41] Terminal-Bench (ICLR 2026); [50] GDPval (ICLR 2026); [53] QwenClawBench (April 2026); [59] WorkBuddy Bench; [60] AppWorld (ACL 2024); [66] BrowseComp (arXiv:2504.12516); [71] xbench-DeepSearch-2510 (100 Chinese deep-search questions); [76] ArtifactsBench |
| Leaderboards / reports | [44] SWE Refactor Bench leaderboard; [46] OpenAI SWE-bench Verified (Aug 13, 2024); [61] Vals AI SWE-bench Verified (updated Sept 1, 2026); [59] WorkBuddy Bench code subset ("three runs averaged") |
| Agent memory | [23] EverMemOS; [25] Memory in the age of AI agents (arXiv:2512.13564); [27] Memory OS of AI agent; [33] Letta, agent memory blog (July 7, 2025); [37] MemOS (arXiv:2507.03724); [48] MemGPT (arXiv:2310.08560); [54] Zep (arXiv:2501.13956); [65] MIRIX (arXiv:2507.07957); [72] A-MEM (NeurIPS vol. 38) |
| Harness / agent-design search | [24] Automated design of agentic systems; [34] Grow the harness, not the context (arXiv:2609.26760); [39] HarnessBank (arXiv:2607.13683); [56] AgentSquare; [67] Lilian Weng, "Harness engineering for self-improvement" (July 4, 2026); [70] HarnessDev (arXiv:2609.01437); [77] Darwin Gödel Machine; [78] AFlow (arXiv:2410.10762) |
| Multi-agent systems | [22] MetaGPT (ICLR 2024); [30] Towards a science of scaling agent systems (arXiv:2512.08296); [52] Scaling LLM-based multi-agent collaboration; [58] MiroFlow (arXiv:2602.22808); [69] AutoGen (arXiv:2308.08155); [75] MasRouter (ACL 2025) |
| Skills | [35] SkillsBench (arXiv:2602.12670); [64] SkillCorpus (arXiv:2607.15557); [80] SkillWeaver (arXiv:2504.07079); [81] SkillRouter (arXiv:2603.22455) |
| Agents, tools, retrieval | [28] Karpathy nanochat; [29] Karpathy autoresearch; [31] Fact, Fetch, and Reason (NAACL 2025); [42] MiroThinker-1.7 and H1 (arXiv:2603.15726); [47] InstructGPT (NeurIPS 35); [49] Generative agents; [51] Perplexity Sonar Deep Research; [55] Toolformer; [57] OpenClaw; [62] Voyager; [63] survey of LLM autonomous agents; [73] SWE-agent; [74] ReAct (ICLR 2023); [79] ExpeL |

Page footers in the chunk read "Raven: The Harness of Harnesses for Composable Agentic Intelligence", with page numbers 61–64.

## A Additional Theory Details

### A.1 Notation and Scope

Table 6 (principal notation): "States and correctness predicates are analytical objects. An executor receives only its permitted observations."

| Symbol | Meaning |
|---|---|
| ai, Mi, hi | Execution policy, underlying model, and harness |
| Hi, Ui, ∆ | Permitted histories, actions, and probability distributions |
| H, a0, A | Host controller, its nondelegating executor, and the pool including a0 |
| S, SH | A generic system (composed system or standalone agent), and the composed system H[A] |
| t, rt, µt, Et, Vt | Task, request, initial law, response kernel, objective correctness |
| ω, ref, s, ℓ, Y | Reference conditions, their read-only state projection, full state, immutable-record ledger, final record |
| B, CS, δ | Total resource budget, actual accrued cost, tolerated failure probability |
| pS, CS | Budgeted success probability and reliable task set |
| π, G, σ, λ | Annotated plan, DAG, executor assignment, expanded operation order |
| Kop, λj, Xv, Yv | Number of operations, jth operation, node input and output spaces |
| Φv, d, Dpkt, Me | Input assembly, authorized packet, packet space, edge message space |
| Pv, Qv, Je | Node precondition, node transition guarantee, handoff guarantee |
| Aj, Dj, Ij | Operation entry/transition predicates and the invariant after its prefix |
| Γ, b | Contract/invariant annotations and planning/node/edge allocations |
| κ, Kκ, ν | Operation provider, conditional outcome kernel, entry law |
| Zκ, Oκ, Prν,κ | Provider configuration and outcome spaces, and the local experiment |
| L, Ξj, Oj | Admissible entry laws and actual invocation configuration/outcome |
| Σj, Lj, Cj | State, ledger, and charged cost at operation j |
| Z, Π, Gt, St, qt | Planning transcript, selected plan, valid-planning event, success event, selected-plan success |
| Rj−1, Okj, Fj | Observable prefix, operation-success event, success through the current operation |
| ϵj, ϵ(ζ, π) | Local conditional failure bound and its sum for a selected plan |
| ηH, ϵ̄, η⋆, ϵ⋆ | Planning-failure bound, uniform valid-plan execution envelope, and their family-level bounds |
| Rv, Cnew, T⋆ | Eligible realizers, new-task coverage, a specified task family |
| recπ, I, L | Final-record projection, admitted initial pairs, ledger space |
| Ωtr, W, Yrec | Trace, reference-condition, and execution-record spaces |

Scope statement: "All task, state, contract, and probability objects refer to fixed system versions and a stated input law. In conditional arguments, the planning values (ζ, π) are fixed while execution randomness remains. Conditional probabilities are used only for conditioning events with positive probability. The countable encoding convention makes this conditioning unambiguous without requiring probability densities."

### A.2 Operation Records and Execution Semantics

- The ledger is a finite map whose existing records are immutable. `ℓ[k]` is the record under identifier k; `ℓ[k ↦ r]` extends it with a fresh identifier k, defined only when k ∉ dom(ℓ).
- A node record `rv` contains its actual input `in(rv)`, output `out(rv)`, and relevant invocation trace. "These fields record execution behavior independently of the worker's account of it."
- An edge record contains the delivered message. The root record contains the authorized packet and task-reference bookkeeping. Only permitted fields are exposed to an executor.
- For v ∈ V, `xv = Φv(d, (ℓ[e])e∈In(v))`. Entry and transition predicates from the main text:
  - (82) `Av(s, ℓ) ⇔ v ∉ dom(ℓ) ∧ In(v) ⊆ dom(ℓ) ∧ Pv(xv, s)`
  - (83) `Dv(s, ℓ, s′, ℓ′) ⇔ ∃rv : ℓ′ = ℓ[v ↦ rv] ∧ in(rv) = xv ∧ Qv(xv, s, out(rv), s′)`
- All referenced records must also have their declared types; otherwise the predicates are false.
- Every `Dv` and `De` additionally requires `ref(s′) = ref(s)`, preserving the read-only task reference. (The chunk ends mid-sentence at "For", page 65.)

**Covers:** References [20]–[81] (pp. 61–64) and Appendix A.1–A.2 up to the start of page 65's continuation.
