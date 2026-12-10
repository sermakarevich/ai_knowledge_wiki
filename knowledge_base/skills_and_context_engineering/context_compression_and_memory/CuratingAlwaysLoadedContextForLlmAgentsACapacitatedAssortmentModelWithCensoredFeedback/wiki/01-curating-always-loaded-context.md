> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Curating Always-Loaded Context for LLM Agents
**In one sentence:** Always-loaded context files like AGENTS.md charge tokens every session and degrade compliance as they grow by appending, so the paper formulates curation as a capacitated assortment problem with setup costs, attention dilution, and censored feedback.
## Key points
- Every loaded token is re-charged in every later round of a session, and context files can raise inference cost by a fifth or more without matching gain in task success (Gloaguen et al., 2026).
- At high instruction density, the more instructions the file holds the less reliably the agent follows any one of them (Jaroslawicz et al., 2025; Harada et al., 2025), though small-range studies observe no drop (McMillan 2026; Zhang et al. 2026a).
- In practice files grow by appending: across 1,867 repositories such files more than double over their life, and deletions become rarer as the file ages (Chakrabarti, 2026).
- Every session is summarized into new candidate instructions, so the candidate pool grows without bound while the agent's attention does not.
- Feedback is censored: loaded instructions reveal compliance and whether compliance helped or hurt, while missing instructions are observable only when their absence causes harm.
- The curator solves max{R(S) : S ⊆ [N], C(S) ≤ B} with per-session value R(S) = R0(S) − κC(S) and R0(S) = Σ_{i∈S} w_i q_i(S), where w_i = p_i r_i and setup cost is κC(S).
- Compliance satisfies monotone dilution: q_i(S ∪ T) ≤ q_i(S) for every finite S, T and every i ∈ S, so adding an instruction never raises compliance of the others.
---
## Abstract
**Covers:** Abstract (arXiv:2610.11007v1 [cs.AI] 7 Oct 2026)

> "At the start of every session, LLM agents load a fixed context file, such as AGENTS.md. Each loaded token in the file is charged again in every later round of the session, and these files can degrade performance as they grow in size."

- Formulates context curation as a capacitated assortment problem: instructions consume tokens under finite attention capacity; adding an instruction never raises compliance of the others; retained instructions incur per-session setup cost.
- Claims proven upper bound on optimal file size regardless of number of candidate instructions, and that appending every instruction with positive standalone value can be arbitrarily worse than optimal subset.
- Claims token budget limits loss when token price is underestimated.
- Feedback is censored: benefits and harms of loaded instructions are observable, whereas missing instructions generate feedback only when absence causes harm.
- Claims deleting instructions ignored by agents can inevitably remove helpful ones; characterizes evidence needed before adding; bounds regret when reviewers inspect limited edits per period.
- Empirical experiments show irrelevant rules drawn from real context files reduce language-model compliance.

## 1 Introduction — motivating example and costs
**Covers:** Section 1 INTRODUCTION

- Example: coding agent reads package AGENTS.md with "run pytest after every edit", "add a CHANGELOG.md line", "use NumPy docstrings", "never commit to main", and "always use conda" — the last breaks the environment in a repository using uv.
- Even harmless instructions incur setup cost each session regardless of relevance; file remains part of prompt throughout session, occupying context space in every model call.
- Two questions posed: What should the file contain? How can a human or automated curator learn that from transcripts of past sessions?

## 2 Model — curation workflow and primitives
**Covers:** Section 2 MODEL (workflow, primitives, Eq. 1, Assumption 1)

- Workflow: agent runs sessions; after each session a summarizer (itself a language model) extracts candidate instructions; candidates join a pool; curator selects subset as file loaded at start of every later session. "The pool grows with every session; the file should not."
- Pool is [N] = {1,...,N}, viewed as first N items of endless list; every bound holds for all N. File is subset S ⊆ [N]. Instruction i has token cost c_i ≥ c_min > 0, and C(S) = Σ_{i∈S} c_i.
- Instruction i relevant with probability p_i; when relevant and followed, expected gain r_i (negative if harmful). w_i = p_i r_i; w̄ = max(0, sup_i w_i) < ∞.
- Given file S, agent follows relevant i ∈ S with probability q_i(S) ∈ [0,1), depending on whole file, not on N.
- Every loaded instruction charged once per session at start; later turns hit prompt cache. Token price κ > 0, setup cost κc_i per instruction, κC(S) per file.
- Per-session value: `R(S) = R0(S) − κC(S), R0(S) = Σ_{i∈S} w_i q_i(S)` (Eq. 1).
- Curator solves max{R(S) : S ⊆ [N], C(S) ≤ B} for budget B ≥ 0; empty file feasible, R(∅)=0, so optimum S* exists with R(S*) ≥ 0.
- Break-even compliance ρ = κc_min/w̄ (ρ = ∞ if w̄ = 0); if R({i}) > 0 then q_i({i}) > ρ.
- Assumption 1 (Monotone dilution): `q_i(S ∪ T) ≤ q_i(S)` for every finite S, T and every i ∈ S.

**Covers:** Abstract through Section 2 primitives and Assumption 1 (problem framing: always-loaded context cost and curation motivation)
