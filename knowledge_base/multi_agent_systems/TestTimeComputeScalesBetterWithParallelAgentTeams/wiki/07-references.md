> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References (L–Z) and Appendix A: Expected Best of Normal Samples
**In one sentence:** This chunk lists the L–Z bibliography entries (multi-agent, inference-scaling, and benchmark works) and derives the expected maximum of N standard-normal samples with its exact integral, Gumbel leading-order approximation, and Table 3 values.
## Key points
- The chunk contains bibliography entries from Lyu et al. (MLS-Bench, arXiv:2605.08678, 2026) through Zhou et al. (language agent tree search, ICML 2024), each ending with trailing page/citation markers such as "3", "9", or "3, 10, 19, 20".
- Cited multi-agent works include ChatDev (ACL 2024), Qian et al. scaling multi-agent collaboration (ICLR 2025), AutoGen (arXiv:2308.08155), CORAL (COLM 2026), Park et al. scaling discovery through test-time communication, and Pappu et al. on multi-agent teams holding experts back.
- Cited inference-scaling works include Snell et al. (arXiv:2408.03314), Wu et al. inference scaling laws (ICLR 2025), Zhang et al. sample compute allocation (NAACL 2025), self-consistency, tree of thoughts, mixture-of-agents, and debate strategies.
- Appendix A defines `a_N = E[max_i Z_i]` for independent standard normals with density φ and CDF Φ, and notes that for `X_i = µ + σZ_i` the expected maximum is `µ + σa_N`, so studying `a_N` suffices.
- The exact expression is `a_N = N ∫ z φ(z) Φ(z)^{N-1} dz` over (−∞, ∞) (Eq. 5); it has no closed form for general N, with `a_1 = 0` and `a_2 = 1/√π`, and is evaluated numerically by Gauss–Legendre quadrature on [−10, 10].
- The leading-order approximation locates the maximum near `u_N` with `N(1 − Φ(u_N)) = 1`, giving `u_N²/2 + ln u_N + (1/2)ln(2π) = ln N` (Eq. 6), a Gumbel limit with mean γ ≈ 0.577, and the leading term `a_N ≈ √(2 ln N)` (Eq. 8).
- Table 3 shows `√(2 ln N)` overestimates `a_N` at all used N while the Blom (1958) approximation `Φ⁻¹((N − 0.375)/(N + 0.25))` is accurate to within 0.03 (e.g. at N=100: exact 2.508, Blom 2.499, leading-order 3.035).
---
## Reference entries L–Z
**Covers:** bibliography entries from Lyu et al. through Zhou et al.

The chunk lists, in order: Lyu et al. MLS-Bench (arXiv:2605.08678, 2026); Meta FAIR KernelBench-Verified (commit 3fdf6fec, 2026); Novikov et al. AlphaEvolve (arXiv:2506.13131, 2025); OpenAI Codex CLI (2025); OpenAI GPT-5.6 system card (2026); Ouyang et al. KernelBench (arXiv:2502.10517, 2025); Pappu et al. multi-agent teams hold experts back (ICML 2026, arXiv:2602.01011); Park et al. scaling discovery through test-time communication (arXiv:2609.21032, 2026); Qian et al. ChatDev (ACL 2024, arXiv:2307.07924); Qian et al. scaling LLM-based multi-agent collaboration (ICLR 2025, arXiv:2406.07155); Qu et al. CORAL (COLM 2026, arXiv:2604.01658); Qwen Team Qwen3.8-27B (2026); Romera-Paredes et al. mathematical discoveries from program search (Nature, 2024); Schaeffer et al. large language monkeys laws (ICML 2025, arXiv:2502.17578); Shapiro and Wilk variance test for normality (Biometrika, 1965); Smit et al. multi-agent debate (ICML 2024, arXiv:2311.17371); Snell et al. scaling test-time compute (arXiv:2408.03314, 2024); Stroebl et al. limits of inference scaling through resampling (ICLR 2026); Wang et al. mixture-of-agents (arXiv:2406.04692, 2024); Wang et al. rethinking inference-time scaling (arXiv:2504.14047, 2025); Wang et al. self-consistency (ICLR 2023); Weng et al. conformity of LLMs (ICLR 2025, arXiv:2501.13381); Wijk et al. RE-bench (ICML 2025); Wu et al. large teams develop and small teams disrupt (Nature, 2019); Wu et al. AutoGen (arXiv:2308.08155, 2023); Wu et al. inference scaling laws (ICLR 2025, arXiv:2408.00724); Yao et al. tree of thoughts (NeurIPS 2023); Zhang et al. scaling inference with optimized sample compute allocation (NAACL 2025, arXiv:2410.22480); Zheng et al. SGLang (NeurIPS 2024); Zhou et al. language agent tree search (ICML 2024).

## Appendix A: Expected Best of Normal Samples
**Covers:** Appendix A text, Eqs. 5–8, and Table 3

### Exact expression
With `P(max_i Z_i ≤ z) = Φ(z)^N`, differentiating gives the maximum's density `Nφ(z)Φ(z)^{N-1}`, so:

> `a_N = N ∫ z φ(z) Φ(z)^{N-1} dz` (Eq. 5, integral from −∞ to ∞)

Verbatim from chunk: "This integral has no closed form for general N; a1 = 0 and a2 = 1/ π. We evaluate it numerically, by Gauss–Legendre quadrature on [−10, 10], for every curve and threshold in the paper."

### Leading-order approximation
The maximum lies near the level `u_N` that one sample in N exceeds: `N(1 − Φ(u_N)) = 1`. Using the tail `1 − Φ(u) = φ(u)/u (1 + O(u^{−2}))` gives Eq. 6, whose solution is `u_N = √(2 ln N − ln ln N + ln 4π + o((ln N)^{−1/2}))`. Fluctuations around `u_N` on scale `1/u_N` converge to `exp(−e^{−t})` (Eq. 7), described in the chunk as "a Gumbel distribution with mean γ ≈ 0.577", hence `a_N = u_N + γ/√(2 ln N) + o((ln N)^{−1/2})`, with leading term:

> `a_N ≈ √(2 ln N)` (Eq. 8)

Verbatim from chunk: "The correction terms are negative for all N we use, so √(2 ln N) overestimates a_N (Table 3). The approximation a_N ≈ Φ⁻¹((N − 0.375)/(N + 0.25)) of Blom (1958) is accurate to within 0.03 at these N and can replace numerical integration for quick estimates."

### Table 3: expected maximum values
Table caption verbatim: "Table 3 The expected maximum a_N of N samples from the standard normal distribution: exact values, the approximation of Blom (1958), and the leading-order approximation used in Section 4. These values apply to any team size k, with N denoting the number of independent samples."

| N | 2 | 10 | 20 | 100 | 200 |
|---|---|---|---|---|---|
| Exact a_N | 0.564 | 1.539 | 1.867 | 2.508 | 2.746 |
| Φ⁻¹((N − 0.375)/(N + 0.25)) (Blom 1958) | 0.589 | 1.547 | 1.868 | 2.499 | 2.735 |
| √(2 ln N) | 1.177 | 2.146 | 2.448 | 3.035 | 3.255 |

**Covers:** References Lyu et al. through Zhou et al. + Appendix A (Expected Best of Normal Samples, Eqs. 5–8, Table 3)
