> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Table 5: GPU Rental Prices Used
**In one sentence:** The paper estimates training costs from an equal-weight mean of Vast.ai, RunPod, AutoDL, and Lambda per-GPU-hour quotes, under which a 7B PocketRL ActGRA run on a cheap RTX 5090 costs $7.01 versus $24.79 on an H100 SXM.
## Key points
- Table 5 rates are USD per GPU-hour, with the final Mean column as the equal-weight mean of the available provider quotes.
- RTX 5090 32 GB mean rate is $0.645/hr (0.760 Vast.ai median, 0.690 RunPod Community, 0.486 AutoDL, Lambda unavailable).
- H100 SXM 80 GB mean rate is $3.282/hr (2.267 Vast.ai, 2.690 RunPod, 4.890 Lambda), roughly 5x the RTX 5090 mean.
- Released-model costs use author-disclosed dollar totals when available, else disclosed GPU counts × runtimes × Table 5 rates, with PRIME-Zero proxied by PRIME's three-day runtime.
- When runtime is not reported, the authors profile the released repository and extrapolate to its training schedule.
- At 7B, PocketRL ActGRA takes an estimated 7.6 h on one H100 SXM versus 8.1 h for PocketRL LoRA, and fits on one RTX 5090 at 21.5 GiB (28.0 GiB for LoGRA).
- Switching the 7B ActGRA run from H100 SXM to RTX 5090 increases time 44% (7.6 to 10.9 h) but cuts estimated cost 72% ($24.79 to $7.01), the cheapest 7B option.
---
## Table 5 rental prices
**Covers:** Table 5: GPU rental prices used for cost estimation

> "Table 5: GPU rental prices used for cost estimation. Prices are USD per GPU-hour. The final column is the equal-weight mean of the available provider quotes."

| GPU | Vast.ai median | RunPod Community | AutoDL | Lambda | Mean |
|---|---|---|---|---|---|
| RTX 5090 32 GB | 0.760 | 0.690 | 0.486 | – | 0.645 |
| H100 SXM 80 GB | 2.267 | 2.690 | – | 4.890 | 3.282 |
| H100 PCIe 80 GB | 2.667 | 1.990 | – | 3.790 | 2.816 |
| A100 SXM 80 GB | 1.031 | 1.390 | – | 3.190 | 1.870 |
| A100 PCIe 80 GB | 0.867 | 1.190 | – | – | 1.028 |
| A100 PCIe 40 GB | – | – | 0.518 | – | 0.518 |

## How the rates are used for released models
**Covers:** Released-models cost-estimation paragraph following Table 5

> "We use author-disclosed dollar totals when available; otherwise, we multiply disclosed GPU counts and runtimes by the rates in Table 5."

- For PRIME-Zero, the authors use "the authors' three-day runtime for PRIME as a proxy."
- "When runtime is not reported, we profile the released repository and extrapolate to its training schedule."

## Memory and time profile behind the cost comparison
**Covers:** Appendix D.1 Memory and Time Profiles and Figure 6 (7B cost comparison only)

- Method: "We profiled ten updates on a single GPU and linearly extrapolated the measured time to estimate the training hours for a complete run (Figure 6)."
- At 7B: "PocketRL ActGRA takes an estimated 7.6 h on one H100 SXM, compared with 8.1 h for PocketRL LoRA."
- Memory fit: "Weight sharing also lowers memory usage, allowing 7B LoGRA and ActGRA in PocketRL to fit on a single RTX 5090 at 28.0 and 21.5 GiB, respectively."
- Cost tradeoff: "Switching to an RTX 5090 increases training time by 44%, from 7.6 to 10.9 h. However, the lower price of the RTX 5090 cuts the estimated cost by 72%, from $24.79 to $7.01, making it the cheapest 7B option."
- Figure 6 note: "At 7B, LoRA runs out of memory on one RTX 5090 in both codebases" and the Dense PocketRL 7B profile "uses BF16 optimizer moments for the weight matrices to fit on one H100."
