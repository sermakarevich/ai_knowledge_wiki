[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# MultihopQA ALCEAll Method LLM backbone Accuracy
**In one sentence:** The chunk is a results table reporting MultihopQA ALCEAll Accuracy, Recall, STRREC, STREM, and STRHIT for 14 methods across four LLM backbones, followed by a garbled Figure 18 chunk-size artifact and a Table 18 caption line.
## Key points
- The table covers 14 methods — ZeroShot, VanillaRAG, G-retriever, ToG, KGP, DALK, LLightRAG, GLightRAG, HLightRAG, FastGraphRAG, HippoRAG, LGraphRAG, RAPTOR, VGraphRAG — each tested with Llama-3-8B, Qwen-2.5-32B, Llama-3-70B, and GPT-4o-mini.
- The five reported metrics per row are Accuracy, Recall, STRREC, STREM, and STRHIT (column headers given as `Accuracy Recall STRREC STREM STRHIT`).
- The highest Accuracy values in the table are VGraphRAG with GPT-4o-mini at 68.193, VGraphRAG with Llama-3-70B at 67.567, and HippoRAG with GPT-4o-mini at 67.723.
- The highest Recall values in the table are VGraphRAG with Llama-3-70B at 68.445, RAPTOR with Llama-3-70B at 61.042, and DALK with GPT-4o-mini at 57.687.
- The highest STRHIT values in the table are VGraphRAG with GPT-4o-mini at 74.473, HippoRAG with GPT-4o-mini at 72.046, and KGP with Qwen-2.5-32B at 71.097.
- ToG shows the widest backbone spread in Accuracy, from 34.390 (Qwen-2.5-32B) to 41.862–42.762 (GPT-4o-mini, Llama-3-70B) up to 61.463 for KGP with Qwen-2.5-32B listed under the ToG block position in the extraction.
- The tail of the chunk is a garbled extraction artifact naming `Figure 18: Effect of chunk size` with panels `(a) MultihopQA (Accuracy)` through `(i) ALCEAll (STRHIT)` and chunk sizes 600, 1200, 2400, plus the caption line `Table 18: The size of each graph type across all datasets.`
---
## MultihopQA ALCEAll results table
**Covers:** MultihopQA ALCEAll Method / LLM backbone / Accuracy / Recall / STRREC / STREM / STRHIT rows

Verbatim header from chunk:

> MultihopQA ALCEAll
> Method LLM backbone Accuracy Recall STRREC STREM STRHIT

| Method | LLM backbone | Accuracy | Recall | STRREC | STREM | STRHIT |
|---|---|---:|---:|---:|---:|---:|
| ZeroShot | Llama-3-8B | 49.022 | 34.256 | 15.454 | 3.692 | 30.696 |
| ZeroShot | Qwen-2.5-32B | 45.070 | 33.332 | 30.512 | 10.127 | 56.118 |
| ZeroShot | Llama-3-70B | 55.908 | 52.987 | 31.234 | 7.170 | 61.920 |
| ZeroShot | GPT-4o-mini | 59.546 | 48.322 | 34.965 | 10.232 | 66.245 |
| VanillaRAG | Llama-3-8B | 50.626 | 36.918 | 29.334 | 8.228 | 56.329 |
| VanillaRAG | Qwen-2.5-32B | 56.299 | 47.660 | 39.490 | 14.873 | 69.937 |
| VanillaRAG | Llama-3-70B | 56.768 | 49.127 | 34.961 | 9.810 | 68.038 |
| VanillaRAG | GPT-4o-mini | 59.311 | 47.941 | 35.735 | 10.127 | 68.249 |
| G-retriever | Llama-3-8B | 42.019 | 43.116 | 13.061 | 2.848 | 26.160 |
| G-retriever | Qwen-2.5-32B | 43.075 | 33.864 | 34.678 | 13.608 | 60.338 |
| G-retriever | Llama-3-70B | 50.430 | 50.144 | 24.575 | 5.907 | 49.051 |
| G-retriever | GPT-4o-mini | 56.534 | 46.427 | 31.681 | 7.068 | 62.764 |
| ToG | Llama-3-8B | 41.941 | 38.435 | 15.909 | 3.059 | 33.755 |
| ToG | Qwen-2.5-32B | 34.390 | 35.566 | 19.167 | 4.430 | 39.662 |
| ToG | Llama-3-70B | 42.762 | 38.495 | 18.449 | 3.270 | 38.819 |
| ToG | GPT-4o-mini | 41.862 | 30.247 | 28.405 | 7.068 | 56.962 |
| KGP | Llama-3-8B | 48.161 | 36.272 | 27.551 | 7.806 | 52.637 |
| KGP | Qwen-2.5-32B | 61.463 | 57.340 | 40.608 | 14.873 | 71.097 |
| KGP | Llama-3-70B | 55.008 | 47.878 | 35.420 | 10.549 | 68.379 |
| KGP | GPT-4o-mini | 63.146 | 55.789 | 38.015 | 12.764 | 69.620 |
| DALK | Llama-3-8B | 53.952 | 47.232 | 21.327 | 4.430 | 43.987 |
| DALK | Qwen-2.5-32B | 32.003 | 20.158 | 16.653 | 4.430 | 33.333 |
| DALK | Llama-3-70B | 60.524 | 55.086 | 28.980 | 5.696 | 60.338 |
| DALK | GPT-4o-mini | 66.980 | 57.687 | 31.813 | 8.333 | 62.236 |
| LLightRAG | Llama-3-8B | 44.053 | 35.528 | 20.594 | 5.169 | 40.506 |
| LLightRAG | Qwen-2.5-32B | 48.552 | 45.387 | 31.549 | 9.916 | 59.177 |
| LLightRAG | Llama-3-70B | 57.081 | 54.510 | 28.636 | 8.228 | 56.013 |
| LLightRAG | GPT-4o-mini | 52.113 | 38.923 | 38.446 | 15.084 | 33.456 |
| GLightRAG | Llama-3-8B | 48.474 | 38.365 | 17.686 | 4.852 | 34.599 |
| GLightRAG | Qwen-2.5-32B | 52.582 | 48.236 | 27.961 | 9.599 | 53.165 |
| GLightRAG | Llama-3-70B | 55.986 | 51.713 | 23.553 | 5.807 | 45.992 |
| GLightRAG | GPT-4o-mini | 55.125 | 47.899 | 39.095 | 15.506 | 67.933 |
| HLightRAG | Llama-3-8B | 50.313 | 41.613 | 22.475 | 6.329 | 43.776 |
| HLightRAG | Qwen-2.5-32B | 53.678 | 51.403 | 34.168 | 10.971 | 63.819 |
| HLightRAG | Llama-3-70B | 57.081 | 54.510 | 29.548 | 8.228 | 57.911 |
| HLightRAG | GPT-4o-mini | 55.829 | 46.424 | 41.334 | 15.506 | 71.730 |
| FastGraphRAG | Llama-3-8B | 52.895 | 44.278 | 27.258 | 7.490 | 53.376 |
| FastGraphRAG | Qwen-2.5-32B | 46.088 | 50.370 | 31.387 | 10.021 | 59.388 |
| FastGraphRAG | Llama-3-70B | 54.069 | 55.787 | 35.658 | 12.236 | 65.612 |
| FastGraphRAG | GPT-4o-mini | 66.080 | 57.007 | 23.521 | 8.228 | 42.827 |
| HippoRAG | Llama-3-8B | 53.760 | 47.671 | 21.633 | 5.696 | 41.561 |
| HippoRAG | Qwen-2.5-32B | 48.083 | 40.488 | 37.419 | 13.397 | 66.245 |
| HippoRAG | Llama-3-70B | 57.277 | 57.736 | 32.904 | 9.916 | 32.534 |
| HippoRAG | GPT-4o-mini | 67.723 | 55.482 | 39.274 | 12.447 | 72.046 |
| LGraphRAG | Llama-3-8B | 55.360 | 50.429 | 27.785 | 8.017 | 52.954 |
| LGraphRAG | Qwen-2.5-32B | 49.531 | 52.113 | 35.406 | 12.553 | 63.924 |
| LGraphRAG | Llama-3-70B | 58.060 | 55.390 | 34.256 | 10.232 | 66.561 |
| LGraphRAG | GPT-4o-mini | 65.415 | 50.216 | 36.890 | 11.287 | 69.304 |
| RAPTOR | Llama-3-8B | 56.064 | 44.832 | 34.044 | 10.971 | 62.342 |
| RAPTOR | Qwen-2.5-32B | 60.485 | 56.359 | 39.267 | 13.924 | 70.359 |
| RAPTOR | Llama-3-70B | 63.028 | 61.042 | 37.286 | 12.236 | 68.671 |
| RAPTOR | GPT-4o-mini | 60.603 | 51.521 | 29.770 | 8.017 | 58.861 |
| VGraphRAG | Llama-3-8B | 59.664 | 50.893 | 35.213 | 11.603 | 64.030 |
| VGraphRAG | Qwen-2.5-32B | 57.277 | 55.151 | 39.234 | 14.557 | 69.831 |
| VGraphRAG | Llama-3-70B | 67.567 | 68.445 | 37.576 | 12.447 | 69.198 |
| VGraphRAG | GPT-4o-mini | 68.193 | 56.564 | 43.963 | 18.038 | 74.473 |

## Figure 18 and Table 18 artifact
**Covers:** Figure 18 chunk-size panels (a)–(i) and Table 18 caption line

Verbatim quotes from chunk:

> Figure 18: Effect of chunk size.
> Table 18: The size of each graph type across all datasets.

The artifact lists panels `(a) MultihopQA (Accuracy)`, `(b) MultihopQA (Recall)`, `(c) PopAll (Accuracy)`, `(d) PopAll (Recall)`, `(e) HotpotAll (Accuracy)`, `(f) HotpotAll (Recall)`, `(g) ALCEAll (STRREC)`, `(h) ALCEAll (STREM)`, `(i) ALCEAll (STRHIT)`, with axis values `600 1200 2400` and garbled numeric fragments (e.g. `30`, `60`, `50`, `25`, `45`, `20`, `40`, `15`, `35`, `10`) that do not form complete claims in this chunk.
