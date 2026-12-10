> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Identical instructions compliance table (Table 1)
**In one sentence:** Table 1 gives closed-form compliance q(n), gross value M(n), and break-even size n̄ for four identical-instruction dilution rows, plus the unimodal M(n) − ρn optimal-size maximizers n* clipped at 0.
## Key points
- Table 1 is stated for a file of n identical instructions with compliance q(n), where 0 < α ≤ 1, b, u > 0, 0 < β < 1, u = v/v0, and ⌊y⌋₊ = max(0, ⌊y⌋).
- Assumption 2 holds in the first three rows for every ρ, and in the last row if and only if α < ρ.
- The n̄ column assumes w̄ > 0; if w̄ = 0, then N = {0} and n̄ = 0.
- When the budget does not bind, the optimal size maximizes M(n) − ρn, which is unimodal in each row, so it is ⌊n*⌋ or ⌈n*⌉ for the continuous maximizer n*, clipped at 0.
- The continuous maximizers are n* = (u/ρ − 1)/u for single choice, (1 − W₀(eρ/α))/b with W₀ the principal Lambert branch for exponential, ((1 − β)α/ρ)^{1/β} for power, and ∞ if α > ρ for the no-dilution row.
- In the power row the optimal size is about a fraction n*/n̄ ≈ (1 − β)^{1/β} < 1/e of n̄ as ρ → 0.
- Power dilution with β ≥ 1 is excluded from the table because M(n) = αn^{1−β} is nonincreasing for n ≥ 1, so the optimal size is 1 if α > ρ, 0 if α < ρ, and both 0 and 1 are optimal if α = ρ.
---
## Table 1 rows as given in the chunk
| Row | q(n) | M(n) | n̄ |
|---|---|---|---|
| Single choice | 1 + nu [as transcribed; dilution form garbled in chunk] | < 1 [as transcribed] | ⌊1/ρ − 1/u⌋₊ |
| Exponential | αe^{−bn} | ≤ beα [as transcribed] | ⌊ln(α/ρ)/b⌋₊ |
| Power (β < 1) | αn^{−β} | αn^{1−β} | ⌊(α/ρ)^{1/β}⌋ |
| None | α | αn | ∞ if α ≥ ρ, else 0 |

**Covers:** Table 1 identical-instructions compliance comparison
