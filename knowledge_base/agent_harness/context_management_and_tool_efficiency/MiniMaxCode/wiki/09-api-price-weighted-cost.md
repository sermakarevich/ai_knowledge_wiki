> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Figure 22 | API Price-Weighted Cost
**In one sentence:** API price-weighted cost versus benchmark mean Q for six Bunny pairings shows M4 + Flash pairings delivering near-frontier quality at 55%–77% lower API cost than all-M4 delegation, with M4 High + M3.1-Flash remaining nondominated below the upper convex-hull boundary.
## Key points
- Figure 22 plots API price-weighted cost versus benchmark mean Q for six Bunny pairings, normalized to M4 High + M4 Medium = 1.00×.
- The cheapest pairing, DeepSeek-V4.1-Flash-1017 High + DeepSeek-V4.1-Flash-1017 High, costs 0.18× relative (2.28 CNY/task) at Q = 0.658.
- M4 Medium + DeepSeek-V4.1-Flash-1017 High costs 0.23× (2.97 CNY/task) at Q = 0.681, and M4 High + DeepSeek-V4.1-Flash-1017 High costs 0.28× (3.63 CNY/task) at Q = 0.688.
- M4 Medium + M3.1-Flash High costs 0.37× (4.73 CNY/task) at Q = 0.676, and M4 High + M3.1-Flash High costs 0.45× (5.73 CNY/task) at Q = 0.689.
- The reference M4 High + M4 Medium pairing costs 1.00× (12.87 CNY/task) at Q = 0.700, the highest quality but by far the highest cost.
- M4 + Flash pairings handle routine codebase exploration and bounded subtask execution at 55%–77% lower API cost than all-M4 delegation, while M4 solo retains the full frontier ceiling on tightly coupled, ambiguous, or single-thread long-horizon work.
- The DeepSeek + DeepSeek score is not fully harmonized because it retains original online scores without the BrowseComp delivery-extraction rerun used for the other pairings.
---
## Figure 22: cost versus quality
**Covers:** Figure 22 | API price-weighted cost versus benchmark mean Q

> "Figure 22 | API price-weighted cost versus benchmark mean 𝑄 for six Bunny pairings, normalized to M4 High + M4 Medium = 1.00×. Labels use coordinator + worker order; `f` abbreviates Flash, DS denotes DeepSeek-V4.1-Flash-1017, and Flash models use High reasoning effort. The line marks the upper convex-hull boundary; M4 High + M3.1-f remains nondominated below it. Segments are visual guides, not measured configurations or statistical dominance claims. DeepSeek + DeepSeek retains original online scores without the BrowseComp delivery-extraction rerun used for the other pairings; its score is not fully harmonized."

## Table 10: six Bunny pairings under Figure 22 pricing
**Covers:** Table 10 | Six Bunny pairings, relative cost and CNY/task

| Coordinator | Worker | Rel. cost | CNY / task | Q |
|---|---|---:|---:|---:|
| DeepSeek-V4.1-Flash-1017 High | DeepSeek-V4.1-Flash-1017 High | 0.18× | 2.28 | 0.658 |
| M4 Medium | DeepSeek-V4.1-Flash-1017 High | 0.23× | 2.97 | 0.681 |
| M4 High | DeepSeek-V4.1-Flash-1017 High | 0.28× | 3.63 | 0.688 |
| M4 Medium | M3.1-Flash High | 0.37× | 4.73 | 0.676 |
| M4 High | M3.1-Flash High | 0.45× | 5.73 | 0.689 |
| M4 High | M4 Medium | 1.00× | 12.87 | 0.700 |

> "Table 10 | Six Bunny pairings under the same API pricing scenario as Figure 22. Costs use ordinary input/cache-read/output rates per million tokens of CNY 5/0.30/20 for M4, 1/0.10/4 for M3.1-Flash, and DeepSeek peak rates 2/0.04/8. Relative costs use M4 High + M4 Medium as the denominator; no MPlan discount is applied."

## Two operating regimes
**Covers:** Complementary M4 + Flash vs M4 solo regimes

> "two complementary operating regimes without a fragile matrix of task-specific models: within multitask or delegable workflows, _M4 + Flash pairing_ handles routine codebase exploration and bounded subtask execution at 55%–77% lower API cost than all-M4 delegation (Table 10), whereas on tightly coupled, ambiguous, or single-thread long-horizon work that does not benefit from multi-session fan-out, _M4 solo_ avoids coordination indirection and retains the full frontier ceiling."
