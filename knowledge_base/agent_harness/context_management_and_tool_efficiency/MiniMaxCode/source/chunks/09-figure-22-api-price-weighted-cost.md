# Figure 22 | API price-weighted cost

Figure 22 | API price-weighted cost versus benchmark mean _𝑄_ for six Bunny pairings, normalized
to M4 High + M4 Medium = 1 _._ 00×. Labels use coordinator + worker order; `f` abbreviates Flash,
DS denotes DeepSeek-V4.1-Flash-1017, and Flash models use High reasoning effort. The line marks
the upper convex-hull boundary; M4 High + M3.1-f remains nondominated below it. Segments are
visual guides, not measured configurations or statistical dominance claims. DeepSeek + DeepSeek
retains original online scores without the BrowseComp delivery-extraction rerun used for the other
pairings; its score is not fully harmonized.

_𝐶_ _𝑄_
Coordinator Worker Rel. cost CNY / task

DeepSeek-V4.1-Flash-1017 High DeepSeek-V4.1-Flash-1017 High 0 _._ 18× 2.28 0.658
M4 Medium DeepSeek-V4.1-Flash-1017 High 0 _._ 23× 2.97 0.681
M4 High DeepSeek-V4.1-Flash-1017 High 0 _._ 28× 3.63 0.688
M4 Medium M3.1-Flash High 0 _._ 37× 4.73 0.676
M4 High M3.1-Flash High 0 _._ 45× 5.73 0.689
M4 High M4 Medium 1 _._ 00× 12.87 0.700

Table 10 | Six Bunny pairings under the same API pricing scenario as Figure 22. Costs use ordinaryinput/cache-read/output rates per million tokens of CNY 5/0 _._ 30/20 for M4, 1/0 _._ 10/4 for M3.1-Flash,
and DeepSeek peak rates 2/0 _._ 04/8. Relative costs use M4 High + M4 Medium as the denominator;
no MPlan discount is applied.

two complementary operating regimes without a fragile matrix of task-specific models: within multitask or delegable workflows, _M4 + Flash pairing_ handles routine codebase exploration and bounded
subtask execution at 55%–77% lower API cost than all-M4 delegation (Table 10), whereas on tightly
coupled, ambiguous, or single-thread long-horizon work that does not benefit from multi-session
fan-out, _M4 solo_ avoids coordination indirection and retains the full frontier ceiling.

29

MiniMax Code: Harness Engineering for Agent Efciency
