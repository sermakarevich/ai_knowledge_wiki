[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Fragment and Appendix A Proofs for Section 3
**In one sentence:** This chunk lists the Lulla–Zhou references (pp. 13–14) and proves Appendix A size and accretion results: capped optima equal uncapped optima when B ≥ w̄χḠ/κ, non-negative-reward files satisfy |S| ≤ χḠ/ρ, and optimal files lie inside the accretion closure.
## Key points
- Proposition A.1 bounds every file by R(S) ≤ w̄Θ(S)g(A(S)) − κC(S) ≤ w̄χḠ − κC(S), and every file with R(S) ≥ 0 satisfies κC(S) ≤ w̄χḠ and |S| ≤ χḠ/ρ.
- If B ≥ w̄χḠ/κ the token budget never binds, so capped optima are exactly uncapped optima; every optimum has R(S⋆) ≥ 0, and in the single-choice case χḠ = 1 the bounds become C(S) ≤ w̄/κ and |S| ≤ 1/ρ.
- Proposition 2 additivity gives R(S) ≤ Σ visolo over S ∩ SNacc with equality iff SNacc ⊆ S and visolo = 0 on S \ SNacc, but the budget condition is needed, with counterexample g = (1,1), c = (1,1), B = 1.
- Proposition A.2 states every optimal S⋆ satisfies S⋆ ⊆ {i : wi > 0} ∩ SNacc and S⋆ ∩ SNacc is also optimal, via inequalities (L1) R(S ∩ P) ≥ R(S) + κC(S \ P) and (L2) R(S) − R(S \ {i}) ≤ visolo.
- Proposition A.3 without capacity gives R(S) ≤ w̄M(|S|) − κC(S), non-negative files have |S| ∈ N with n̄ = max N, |S| ≤ n̄ and C(S) ≤ w̄M∗(n̄)/κ, and a cap B ≥ w̄M∗(n̄)/κ never binds.
- Lemma A.4 shows M(n+1)/(n+1) ≤ M(n)/n for n ≥ 1 under Assumption 1, so Assumption 2 holds iff M(n1) < ρn1 for some n1 ≥ 1 and N is an initial segment of N.
- For identical instructions with nonincreasing q(n), R(S) = w̄[M(n) − ρn] for |S| = n and n̄ = max{n : q(n) ≥ ρ}, while under power dilution (0 < β < 1) n̄ grows like (w̄/κ)1/β and blows up as β ↓ 0 for α > ρ.
---
## References fragment (pp. 13–14)
**Covers:** reference list from Lulla et al. (2026) through Zhou et al. (2026), pp. 13–14

| Citation in chunk | Claim / identifier given |
|---|---|
| Lulla, J. L., Mohsenimofidi, S., Galster, M., Zhang, J. M., Baltes, S., and Treude, C. (2026) | "On the impact of AGENTS.md files on the efficiency of AI coding agents." |
| Ma, X., Liu, H., Li, Y., Zhu, J., Wang, Z., Chen, Y., and Tang, X. (2026) | "SEPO: Evidence-grounded prompt optimization via structural editing." |
| McMillan, D. (2026) | "Instruction adherence in coding agent configuration files: A factorial study of four file-structure variables. arXiv:2605.10039." |
| Perchet, V., Rigollet, P., Chassang, S., and Snowberg, E. (2016) | "Batched bandit problems. The Annals of Statistics, 44(2)." |
| Pyatkin, V., Malik, S., Graf, V., Ivison, H., Huang, S., Dasigi, P., Lambert, N., and Hajishirzi, H. (2025) | "Generalizing verifiable instruction following." |
| Qiu, L., Gao, Z., Chen, J., et al. (2026) | "AutoRefine: Compiling trajectories into validated typed agent artifacts." |
| Rusmevichientong, P., Shen, Z.-J. M., and Shmoys, D. B. (2010) | "Dynamic assortment optimization with a multinomial logit choice model and capacity constraint. Operations Research, 58(6):1666–1680." |
| Sharma, S., Pandey, N. P., Gungor, O., and Rosing, T. (2026) | "LIMBO: Lifelong inference-time memory and budget optimization for LLM agents." |
| Shepard, A. and Albrecht, J. (2026) | "Probe-and-refine tuning of repository guidance for coding agents." |
| Simchi-Levi, D. and Xu, Y. (2023) | "Phase transitions in bandits with switching constraints. Management Science, 69(12):7182–7201." |
| Talluri, K. and van Ryzin, G. (2004) | "Revenue management under a general discrete choice model of consumer behavior. Management Science, 50(1):15–33." |
| Vasileva, M. I. (2026) | "Large language models can follow instructions, but not many at once: Phase transitions in compositional constraint satisfaction." |
| Wu, B., Ding, Z., Huang, J., and Zhao, Y. (2026) | "Forget to improve: On-device LLM-Agent continual learning via budget-curated memory. arXiv:2606.25115." |
| Xia, P., Han, R., Wang, Z., et al. (2026) | "RRSI: Regularized recursive self-improvement of agent harnesses." |
| Zhang, X., Wang, G., Cui, Y., Qiu, W., Li, Z., Zhu, B., and He, P. (2026a) | "Guardrails beat guidance: A large-scale study of rules, skills, and persistent configuration for coding agents. arXiv:2604.11088." |
| Zhang, Z., Cui, S., Zhang, H., and Wang, X. (2026b) | "PC-SubMax: Efficient prompt compression via regularized submodular maximization." |
| Zhou, J., Lu, T., Mishra, S., Brahma, S., Basu, S., Luan, Y., Zhou, D., and Hou, L. (2023) | "Instruction-following evaluation for large language models." |
| Zhou, Y., Guo, K., Zhuang, H., et al. (2026) | "Getting better at working with you: Compiling user corrections into runtime enforcement for coding agents." |

## Appendix A header and notation
**Covers:** Appendix A PROOFS AND FURTHER RESULTS FOR SECTION 3, notation paragraph

- Notation: "Throughout this appendix Θ(S) = Σi∈S θi, θ̄ = supi θi, amin = infi ai, g(∞) = limx→∞ g(x), and for y ∈ (0,1], g−1(y) = sup{x ≥ 0 : g(x) ≥ y}, which is finite iff y > g(∞)."
- Model: "Under (2), Q(S) = Θ(S)g(A(S))."
- Roadmap: "Section A.1 proves the results of Section 3. Section A.2 shows that optimal files lie inside the accretion closure. Section A.3 gives the size bound under Assumption 2 when capacity fails, and a load bound that needs neither mass condition. Section A.4 sharpens the bound on files that no single deletion improves and shows that a cap at the sharpened bound insures against an underestimated token price."

## A.1 Proofs for Section 3
**Covers:** Section A.1, Proposition A.1 (i)–(v), Corollary 1, Proposition 2

> "Proposition A.1 (File size bound, full version). Assume (2) with χḠ < ∞. (i) Every S satisfies R(S) ≤ w̄Θ(S)g(A(S)) − κC(S) ≤ w̄χḠ − κC(S), where Θ(S) = Σi∈S θi. (ii) Every S with R(S) ≥ 0 satisfies κC(S) ≤ w̄χḠ and |S| ≤ χḠ/ρ. (iii) If B ≥ w̄χḠ/κ, the token budget never binds: the capped optima are exactly the uncapped optima. (iv) Every optimum S⋆ has R(S⋆) ≥ 0, so (ii) applies to it for every N and every B. (v) In the single-choice case χḠ = 1, every S with R(S) ≥ 0 has C(S) ≤ w̄/κ and |S| ≤ 1/ρ."

- Proof mechanism: "Since wi ≤ w̄, qi(S) ≥ 0 and w̄ ≥ 0, R0(S) ≤ w̄Q(S) = w̄Θ(S)g(A(S)). As θi ≤ χai for every i, Θ(S) ≤ χA(S), so Θ(S)g(A(S)) ≤ χA(S)g(A(S)) ≤ χḠ."
- Non-negativity step: "R(S) ≥ 0 and (i) give κC(S) ≤ w̄χḠ, and C(S) ≥ cmin|S| gives |S| ≤ w̄χḠ/(κcmin) = χḠ/ρ" with edge case "(If w̄ = 0 then R(S) = −κC(S) ≥ 0 forces S = ∅, and χḠ/ρ = 0.)"
- Cap argument: uncapped optimum has "R(S∞) ≥ R(∅) = 0, so C(S∞) ≤ w̄χḠ/κ ≤ B" and is feasible, while a capped optimum with "R(S) ≥ R(S∞)" is an uncapped optimum; "(iv) ∅ is feasible for every B ≥ 0 and R(∅) = 0."
- Corollary 1: "Proposition A.1(i) with C(S) ≥ cmin|S| gives the bound on R(S). Apply it to S = SNacc and use R(S⋆) ≥ 0 (Proposition A.1(iv))."
- Infinite accretion consistency: "The hypothesis |SNacc| → ∞ is consistent with (2) and χḠ < ∞: any pool with infinitely many candidates satisfying wiθig(ai) > κci has it, for example identical candidates with θi = ai = 1 and wig(1) > κci."
- Proposition 2: "Additivity is immediate from qi(S) = qi. As visolo > 0 exactly on SNacc and visolo ≤ 0 off it, R(S) ≤ Σi∈S∩SNacc visolo ≤ R(SNacc), with equality iff SNacc ⊆ S and visolo = 0 on S \ SNacc; SNacc is feasible because B ≥ C(SNacc)."
- Budget necessity: "The budget condition is needed: with g = (1, 1), c = (1, 1) and B = 1 the optima are the two singletons, and neither contains SNacc."

## A.2 Optimal files lie inside the accretion closure
**Covers:** Section A.2, Proposition A.2 with (L1)–(L2)

> "Proposition A.2 (Optimal files lie inside the accretion closure). Under Assumption 1, with wi of any sign, every optimal S⋆ satisfies S⋆ ⊆ {i : wi > 0} ∩ SNacc, and S⋆ ∩ SNacc is also optimal."

- Scope: "The statement and its proof hold for any positive price in place of κ and for any budget."
- Intuition: "Under monotone dilution accretion keeps too much but never too little: an instruction with wi ≤ 0 is in no optimal file, and one with negative standalone value never appear in optimal file."
- (L1): "R(S ∩ P) − R(S) = Σj∈S∩P wj[qj(S ∩ P) − qj(S)] − Σj∈S\P wjqj(S) + κC(S \ P); the first sum is ≥ 0 by monotone dilution and wj > 0, the second is ≤ 0 because wj ≤ 0" where P = {i : wi > 0}.
- (L2): "If wj ≥ 0 for all j ∈ S and i ∈ S, then R(S) − R(S \ {i}) ≤ visolo: indeed R(S) − R(S \ {i}) = wiqi(S) + Σj∈S\{i} wj[qj(S) − qj(S \ {i})] − κci; each bracket is ≤ 0 and wiqi(S) ≤ wiqi({i})."
- Pruning: "If some i ∈ S⋆ had visolo < 0, (L2) would give R(S⋆ \ {i}) > R(S⋆)" and removing zero-value items one at a time "the value never drops, and the last set is S⋆ ∩ SNacc."
- Non-weakening counterexample: "take candidates 1, 2, 3 with w = (1, 10, 10), ci = 1, κ = 1 and B = 3, q1 = 0.1 in every file, and q2 = q3 = 0.9 in every file except {2, 3}, where both are 0.1. Then g1 = −0.9, yet the unique optimum is {1, 2, 3} with R = 15.1: adding instruction 1 raises the compliance of 2 and 3."

## A.3 Size bounds without capacity
**Covers:** Section A.3, Proposition A.3, Lemma A.4, Remarks, Examples

> "Proposition A.3 (File size bound under bounded-average compliance). (i) Every S satisfies R(S) ≤ w̄M(|S|) − κC(S). (ii) If R(S) ≥ 0, then κC(S) ≤ w̄M(|S|) and |S| ∈ N. (iii) Under Assumption 2, N is finite. With n̄ = max N, every S with R(S) ≥ 0 has |S| ≤ n̄ and C(S) ≤ w̄M∗(n̄)/κ, and a cap B ≥ w̄M∗(n̄)/κ never binds. (iv) Every optimal S⋆ has R(S⋆) ≥ 0, so (ii) and (iii) apply to it, with bounds that depend on neither N nor B."

- Definitions: "Let N = {n ≥ 0 : κcminn ≤ w̄M(n)} be the sizes at which the compliance mass can still pay for the file, and M∗(n) = maxk≤n M(k)."
- Scope: "Proposition 1 uses (2) only through the capacity Q̄ = χḠ. When Ḡ = ∞, for example when g decays like a power below one, two bounds remain. The first uses only Assumption 2 and does not require the shared-dilution parameterization."
- Proof notes: "(i) Since wi ≤ w̄, qi(S) ≥ 0 and w̄ ≥ 0, R0(S) ≤ w̄Q(S) ≤ w̄M(|S|). (ii) Combine R(S) ≥ 0 with (i) and C(S) ≥ cmin|S|. (iii) If w̄ = 0, then N = {0}. Otherwise Assumption 2 gives M(n) < ρn, that is n ∉ N, for all large n."
- Lemma A.4: "Under Assumption 1, M(n+1)/(n+1) ≤ M(n)/n for n ≥ 1. Hence Assumption 2 holds iff M(n1) < ρn1 for some n1 ≥ 1, and N is an initial segment of N."
- Lemma proof mechanism: "Fix S′ with |S′| = n + 1 and let j ∈ S′ minimize qj(S′). Removing the smallest of n + 1 terms keeps at least a share n/(n+1) of the sum, and Assumption 1 gives qi(S′ \ {j}) ≥ qi(S′)" and "For n ≥ 1, n ∈ N iff M(n)/n ≥ ρ, which is preserved as n decreases, and 0 ∈ N."
- Non-interval remark: "Without Assumption 1, N need not be an interval (Lemma A.4 needs the assumption), which is why n̄ is defined as a maximum: take identical candidates with wi = ci = 1, κ = 0.5, and qi(S) = 0.1 if |S| ≤ 2, 1 if |S| = 3, and 0 if |S| ≥ 4; then N = {0, 3} and R(S) = 1.5 for |S| = 3."
- Strict-inequality remark: "for identical instructions with q(n) = ρ + (1 − ρ)/n2 and 0 < ρ < 1, Assumption 1 holds, M(n)/n → ρ, every instruction is in SNacc, and R(S) = w̄(1 − ρ)/|S|, so R(SNacc) → 0 while R(S⋆) = w̄(1 − ρ) for B ≥ cmin."
- Identical-instruction examples: "Table 1 takes identical instructions (wi = w̄ > 0, ci = cmin) whose compliance q(n) in a file of n is nonincreasing. Then Assumption 1 holds, M(n) = nq(n), R(S) = w̄[M(n) − ρn] for |S| = n, and n̄ = max{n : q(n) ≥ ρ} (0 if q(1) < ρ). When M is bounded, the cost bound w̄supnM(n)/κ is linear in w̄/κ. Under power dilution (0 < β < 1), n̄ grows like (w̄/κ)1/β and, for α > ρ, blows up as β ↓ 0, the no-dilution limit."
**Covers:** references pp. 13–14 plus Appendix A, Sections A.1–A.3 (Prop. A.1–A.3, Lemma A.4)
