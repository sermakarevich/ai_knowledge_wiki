> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix D: Result Deepdive
**In one sentence:** Detailed cross-task statistics show that pass rate (verifier reward exactly 1.0) understates partial progress on PolicyDesk and APIArch, that memory effects can differ by task family sharing the same underlying lessons, and that the file store stays smaller than Mem0 and native harnesses over the horizon.

## Key points
- Pass rate is "the percentage of tasks fully solved. A task counts as passed only if its verifier gives reward 1.0"; mean reward is the average verifier score per task, from 0 to 1.
- The two metrics are the same for DABStep, but not for the other two suites: an APIArch step that earned 0.667 was marked not passed, so "reward is always at least as forgiving as pass rate."
- On PolicyDesk and APIArch reward sits well above pass rate — e.g. Sonnet-5.5 control on APIArch has 57.9% pass rate and 0.860 mean reward — because "many tasks get most of the way there but fail the exact check."
- DABStep results are averaged over 447 tasks per seed, PolicyDesk pass rate covers the 900 non-interruption core tasks of 1,000 stream tasks per seed, and APIArch covers the 400 core tasks of 500 stream tasks per seed; all tables report mean (std) across completed seeds, with tokens in thousands per recorded task.
- ICL sharply cuts average turns but often inflates mean input tokens: e.g. Sonnet-5.5 on APIArch moves from 15.55 turns / 408.3k input tokens (control) to 3.28 turns / 1,412.1k input tokens (ICL), with pass rising from 57.92% to 98.58%.
- Memory benefits are family-specific in PolicyDesk: "Memory can help in one task family, but degrade the performance for another," so an aggregated number hides experience transfer within families grouped by shared underlying lessons.
- A "later similar task" requires the same exact lesson ID and policy version as at least one earlier distinct task in each compared history, regardless of earlier success; the memory–control gap is computed on identical eligible targets, averaged with equal weight over three seeds.
- Across all task positions, the file store is the smallest memory store, followed by Mem0 and then the memory stores used by the agents' native harnesses.

---
## D.1 Detailed statistics

### D.1.1 Cross-task runs

The chunk reports detailed statistics for all cross-task benchmark runs in Tables 5, 6 and 7, adding mean reward to the pass rate reported in the main table (Table 2):

> "Pass rate is the percentage of tasks fully solved. A task counts as passed only if its verifier gives reward 1.0. Mean reward is the average verifier score per task, from 0 to 1. The two are the same for DABStep, but not for the rest two task suites. For example, an APIArch step earned 0.667 and was marked not passed. So reward is always at least as forgiving as pass rate. For PolicyDesk and APIArch, reward sits well above pass rate. For example, Sonnet-5.5 control on APIArch has 57.9% pass rate and 0.860 mean reward. Many tasks get most of the way there but fail the exact check."

#### Table 5 — DABStep

Table 5: mean (std) across completed seeds; 447 tasks per seed. Tokens are thousands per recorded task.

| Model | Arm | Seeds | Pass rate (%) | Mean reward | Avg. turns | Mean in (k tokens) | Mean out (k tokens) |
|---|---|---|---|---|---|---|---|
| Claude-Sonnet-5.5 | control | 3 | 69.80 (0.98) | 0.698 (0.010) | 6.54 (0.12) | 79.8 (2.4) | 3.8 (0.1) |
| Claude-Sonnet-5.5 | ICL | 3 | 66.29 (3.04) | 0.663 (0.030) | 2.45 (0.13) | 608.9 (47.7) | 1.2 (0.1) |
| Claude-Sonnet-5.5 | file | 3 | 72.56 (17.16) | 0.726 (0.171) | 4.43 (0.30) | 46.2 (7.3) | 1.3 (0.4) |
| Claude-Sonnet-5.5 | mem0 | 3 | 70.40 (6.36) | 0.704 (0.063) | 3.75 (0.37) | 28.2 (5.9) | 1.6 (0.3) |
| Claude-Sonnet-5.5 | Claude Code | 3 | 69.35 (0.59) | 0.694 (0.006) | 7.11 (0.13) | 322.9 (6.4) | 4.0 (0.1) |
| GPT-6.1-Sol | control | 3 | 75.62 (0.67) | 0.756 (0.007) | 7.23 (0.03) | 52.7 (0.4) | 1.0 (0.0) |
| GPT-6.1-Sol | ICL | 3 | 82.33 (0.59) | 0.823 (0.006) | 3.03 (0.01) | 191.9 (1.5) | 0.5 (0.0) |
| GPT-6.1-Sol | file | 3 | 59.73 (26.93) | 0.597 (0.269) | 6.87 (0.40) | 56.4 (5.1) | 0.9 (0.2) |
| GPT-6.1-Sol | mem0 | 3 | 78.60 (5.75) | 0.786 (0.058) | 6.08 (0.24) | 49.7 (4.5) | 1.0 (0.1) |
| GPT-6.1-Sol | Codex | 3 | 72.33 (0.72) | 0.723 (0.007) | 7.98 (0.04) | 111.7 (2.2) | 1.2 (0.0) |
| DeepSeek-V4.1-Flash-1017 | control | 3 | 59.21 (0.47) | 0.597 (0.002) | 28.55 (0.26) | 845.1 (5.9) | 52.0 (0.8) |
| DeepSeek-V4.1-Flash-1017 | ICL | 3 | 44.37 (9.95) | 0.445 (0.098) | 3.85 (0.41) | 1,071.7 (211.0) | 1.4 (0.3) |
| DeepSeek-V4.1-Flash-1017 | file | 3 | 58.99 (26.84) | 0.590 (0.267) | 13.10 (0.73) | 262.7 (27.3) | 10.3 (4.0) |
| DeepSeek-V4.1-Flash-1017 | mem0 | 3 | 62.71 (0.56) | 0.629 (0.003) | 21.67 (3.23) | 600.0 (202.4) | 38.8 (12.6) |
| Claude-Haiku-5.5 | control | 3 | 56.38 (1.36) | 0.565 (0.012) | 7.80 (0.04) | 97.5 (1.5) | 4.7 (0.1) |
| Claude-Haiku-5.5 | ICL | 3 | 31.25 (4.41) | 0.313 (0.043) | 2.77 (0.08) | 644.3 (58.3) | 0.5 (0.1) |
| Claude-Haiku-5.5 | file | 3 | 55.63 (4.53) | 0.556 (0.045) | 6.24 (0.09) | 97.5 (1.8) | 2.4 (0.1) |
| Claude-Haiku-5.5 | mem0 | 3 | 55.41 (2.11) | 0.555 (0.021) | 7.28 (0.26) | 102.9 (4.3) | 4.8 (0.2) |
| GPT-6-Luna | control | 3 | 56.30 (1.23) | 0.563 (0.012) | 11.54 (0.22) | 129.9 (6.3) | 5.3 (0.2) |
| GPT-6-Luna | ICL | 3 | 71.29 (7.11) | 0.713 (0.071) | 3.51 (0.71) | 813.5 (180.0) | 0.7 (0.2) |
| GPT-6-Luna | file | 3 | 61.60 (15.00) | 0.616 (0.150) | 9.64 (0.16) | 100.2 (8.6) | 3.2 (0.4) |
| GPT-6-Luna | mem0 | 3 | 71.36 (9.17) | 0.714 (0.092) | 7.48 (0.09) | 70.7 (5.5) | 2.4 (0.4) |
| Qwen3.8-27B | control | 3 | 54.74 (0.85) | 0.550 (0.012) | 15.26 (2.09) | 300.4 (74.3) | 22.8 (4.0) |
| Qwen3.8-27B | ICL | 3 | 27.22 (3.95) | 0.274 (0.038) | 3.24 (0.24) | 183.3 (9.9) | 2.1 (0.8) |
| Qwen3.8-27B | file | 3 | 58.69 (18.47) | 0.590 (0.185) | 10.86 (0.34) | 193.8 (19.9) | 8.4 (0.9) |
| Qwen3.8-27B | mem0 | 3 | 38.78 (16.41) | 0.389 (0.163) | 7.86 (1.53) | 88.1 (37.3) | 7.2 (3.2) |
| Nemotron-3.5-Super-VL | control | 3 | 50.41 (4.48) | 0.587 (0.034) | 10.21 (2.12) | 178.8 (34.0) | 12.9 (1.8) |
| Nemotron-3.5-Super-VL | ICL | 3 | 42.80 (12.06) | 0.429 (0.121) | 3.02 (0.11) | 624.4 (96.5) | 1.1 (0.0) |
| Nemotron-3.5-Super-VL | file | 3 | 59.28 (1.95) | 0.599 (0.021) | 11.36 (0.29) | 172.4 (5.4) | 11.6 (0.4) |
| Nemotron-3.5-Super-VL | mem0 | 3 | 51.38 (5.45) | 0.514 (0.055) | 9.75 (0.62) | 138.2 (23.6) | 13.4 (1.6) |

#### Table 6 — PolicyDesk

Table 6: mean (std) across completed seeds; pass rate over the 900 non-interruption core tasks of 1,000 stream tasks per seed. Tokens are thousands per recorded task.

| Model | Arm | Seeds | Pass rate (%) | Mean reward | Avg. turns | Mean in (k tokens) | Mean out (k tokens) |
|---|---|---|---|---|---|---|---|
| Claude-Sonnet-5.5 | control | 3 | 61.59 (0.93) | 0.878 (0.005) | 8.08 (0.04) | 43.0 (0.3) | 2.2 (0.0) |
| Claude-Sonnet-5.5 | ICL | 3 | 65.33 (24.15) | 0.892 (0.041) | 3.19 (0.42) | 926.3 (127.9) | 1.2 (0.1) |
| Claude-Sonnet-5.5 | file | 3 | 63.67 (23.17) | 0.760 (0.122) | 3.90 (0.05) | 38.7 (0.5) | 1.1 (0.0) |
| Claude-Sonnet-5.5 | mem0 | 3 | 63.26 (14.79) | 0.843 (0.016) | 6.78 (0.44) | 43.9 (3.8) | 1.9 (0.1) |
| Claude-Sonnet-5.5 | Claude Code | 3 | 41.85 (1.05) | 0.713 (0.014) | 7.15 (0.07) | 283.0 (2.6) | 2.3 (0.0) |
| GPT-6.1-Sol | control | 3 | 42.37 (0.23) | 0.794 (0.001) | 9.27 (0.12) | 32.5 (1.2) | 1.6 (0.0) |
| GPT-6.1-Sol | ICL | 3 | 54.07 (0.46) | 0.897 (0.005) | 2.99 (0.07) | 633.9 (9.1) | 0.7 (0.0) |
| GPT-6.1-Sol | file | 3 | 44.56 (0.62) | 0.659 (0.006) | 7.37 (0.43) | 48.9 (3.7) | 1.4 (0.1) |
| GPT-6.1-Sol | mem0 | 3 | 54.63 (2.38) | 0.903 (0.022) | 7.29 (0.34) | 29.3 (1.2) | 1.2 (0.1) |
| GPT-6.1-Sol | Codex | 3 | 41.96 (0.90) | 0.791 (0.018) | 8.19 (0.15) | 95.4 (1.9) | 1.5 (0.0) |
| DeepSeek-V4.1-Flash-1017 | control | 3 | 48.07 (2.06) | 0.581 (0.015) | 31.18 (0.21) | 377.2 (1.7) | 38.7 (0.4) |
| DeepSeek-V4.1-Flash-1017 | ICL | 3 | 84.11 (19.06) | 0.894 (0.106) | 5.96 (1.08) | 1,580.4 (293.6) | 2.5 (0.2) |
| DeepSeek-V4.1-Flash-1017 | file | 3 | 86.04 (6.58) | 0.915 (0.056) | 15.69 (1.97) | 312.3 (83.0) | 7.5 (1.9) |
| DeepSeek-V4.1-Flash-1017 | mem0 | 3 | 59.78 (2.27) | 0.700 (0.018) | 23.09 (1.69) | 265.8 (21.2) | 20.6 (2.6) |
| Claude-Haiku-5.5 | control | 3 | 39.93 (0.65) | 0.704 (0.010) | 10.41 (0.06) | 109.3 (1.8) | 5.0 (0.0) |
| Claude-Haiku-5.5 | ICL | 3 | 22.48 (2.67) | 0.517 (0.043) | 3.46 (0.14) | 1,000.6 (43.2) | 1.4 (0.0) |
| Claude-Haiku-5.5 | file | 3 | 56.89 (33.34) | 0.806 (0.164) | 7.35 (0.28) | 128.2 (16.4) | 3.3 (0.1) |
| Claude-Haiku-5.5 | mem0 | 3 | 49.19 (4.79) | 0.773 (0.038) | 9.86 (0.37) | 101.9 (10.5) | 4.4 (0.4) |
| GPT-6-Luna | control | 3 | 47.11 (0.40) | 0.790 (0.004) | 11.05 (0.06) | 45.4 (1.1) | 4.3 (0.1) |
| GPT-6-Luna | ICL | 3 | 51.41 (0.82) | 0.770 (0.094) | 5.00 (0.71) | 1,088.5 (156.5) | 1.1 (0.1) |
| GPT-6-Luna | file | 3 | 50.93 (6.33) | 0.808 (0.137) | 10.28 (0.87) | 78.1 (18.3) | 4.5 (0.5) |
| GPT-6-Luna | mem0 | 3 | 48.07 (1.29) | 0.834 (0.018) | 8.85 (0.47) | 50.7 (5.1) | 3.9 (0.5) |
| Qwen3.8-27B | control | 3 | 55.48 (0.23) | 0.816 (0.005) | 22.30 (0.45) | 391.0 (20.4) | 15.4 (1.4) |
| Qwen3.8-27B | ICL | 3 | 64.96 (21.13) | 0.865 (0.086) | 3.27 (0.28) | 176.5 (17.9) | 1.8 (0.3) |
| Qwen3.8-27B | file | 3 | 61.89 (26.23) | 0.794 (0.134) | 10.26 (0.49) | 161.1 (6.3) | 4.5 (0.9) |
| Qwen3.8-27B | mem0 | 3 | 53.41 (2.06) | 0.858 (0.026) | 12.70 (2.22) | 134.7 (43.9) | 6.4 (1.4) |
| Nemotron-3.5-Super-VL | control | 3 | 37.85 (2.06) | 0.495 (0.020) | 15.12 (0.09) | 106.3 (8.0) | 11.7 (0.2) |
| Nemotron-3.5-Super-VL | ICL | 3 | 50.85 (2.70) | 0.768 (0.031) | 4.71 (0.39) | 1,527.3 (139.1) | 2.7 (0.1) |
| Nemotron-3.5-Super-VL | file | 3 | 61.63 (7.75) | 0.755 (0.027) | 13.66 (0.35) | 175.1 (9.8) | 10.0 (0.5) |
| Nemotron-3.5-Super-VL | mem0 | 3 | 68.00 (5.74) | 0.795 (0.015) | 12.44 (0.35) | 92.4 (8.3) | 9.1 (0.6) |

#### Table 7 — APIArch

Table 7: mean (std) across completed seeds; pass rate over the 400 core tasks of 500 stream tasks per seed. Tokens are thousands per recorded task.

| Model | Arm | Seeds | Pass rate (%) | Mean reward | Avg. turns | Mean in (k tokens) | Mean out (k tokens) |
|---|---|---|---|---|---|---|---|
| Claude-Sonnet-5.5 | control | 3 | 57.92 (2.38) | 0.860 (0.008) | 15.55 (0.10) | 408.3 (3.0) | 11.1 (0.2) |
| Claude-Sonnet-5.5 | ICL | 3 | 98.58 (0.14) | 0.995 (0.000) | 3.28 (0.13) | 1,412.1 (69.9) | 2.8 (0.3) |
| Claude-Sonnet-5.5 | file | 3 | 31.83 (39.77) | 0.773 (0.133) | 8.15 (0.51) | 149.8 (26.7) | 3.3 (0.3) |
| Claude-Sonnet-5.5 | mem0 | 3 | 32.00 (24.97) | 0.773 (0.083) | 13.89 (0.33) | 358.9 (16.8) | 8.6 (0.9) |
| Claude-Sonnet-5.5 | Claude Code | 3 | 62.42 (1.66) | 0.875 (0.006) | 16.79 (0.08) | 909.5 (5.8) | 12.7 (0.3) |
| GPT-6.1-Sol | control | 3 | 72.17 (1.13) | 0.907 (0.004) | 15.06 (0.07) | 193.2 (2.2) | 3.0 (0.0) |
| GPT-6.1-Sol | ICL | 3 | 79.92 (0.52) | 0.933 (0.002) | 4.77 (0.36) | 390.2 (17.3) | 2.0 (0.1) |
| GPT-6.1-Sol | file | 3 | 32.42 (40.99) | 0.775 (0.137) | 12.92 (1.09) | 188.0 (23.5) | 3.5 (0.1) |
| GPT-6.1-Sol | mem0 | 3 | 79.42 (4.26) | 0.931 (0.014) | 14.16 (0.10) | 203.9 (2.7) | 3.1 (0.1) |
| GPT-6.1-Sol | Codex | 3 | 70.83 (0.38) | 0.922 (0.001) | 12.92 (0.05) | 259.1 (1.4) | 3.9 (0.1) |
| DeepSeek-V4.1-Flash-1017 | control | 3 | 74.42 (1.38) | 0.917 (0.003) | 48.82 (0.48) | 1,757.6 (10.7) | 91.6 (2.1) |
| DeepSeek-V4.1-Flash-1017 | ICL | 3 | 78.33 (0.80) | 0.928 (0.002) | 7.49 (2.56) | 3,308.1 (1,359.5) | 6.3 (1.9) |
| DeepSeek-V4.1-Flash-1017 | file | 3 | 78.58 (0.58) | 0.929 (0.002) | 23.29 (2.27) | 721.9 (99.1) | 12.6 (2.3) |
| DeepSeek-V4.1-Flash-1017 | mem0 | 3 | 68.75 (4.13) | 0.896 (0.014) | 39.82 (1.35) | 1,322.1 (93.9) | 58.0 (6.5) |
| Claude-Haiku-5.5 | control | 3 | 37.58 (2.43) | 0.793 (0.007) | 21.39 (0.03) | 690.6 (5.4) | 27.8 (0.3) |
| Claude-Haiku-5.5 | ICL | 3 | 31.83 (27.53) | 0.773 (0.093) | 8.89 (1.04) | 3,924.6 (490.0) | 5.7 (0.9) |
| Claude-Haiku-5.5 | file | 3 | 7.75 (1.39) | 0.693 (0.005) | 12.62 (1.20) | 338.8 (70.4) | 7.3 (1.3) |
| Claude-Haiku-5.5 | mem0 | 3 | 34.00 (0.43) | 0.781 (0.002) | 18.89 (0.99) | 599.9 (39.4) | 22.6 (1.2) |
| GPT-6-Luna | control | 3 | 27.50 (1.56) | 0.759 (0.006) | 28.56 (0.28) | 779.1 (10.7) | 19.6 (0.9) |
| GPT-6-Luna | ICL | 3 | 14.08 (7.25) | 0.715 (0.024) | 11.91 (2.60) | 4,382.6 (1,283.0) | 2.3 (0.7) |
| GPT-6-Luna | file | 3 | 15.92 (0.52) | 0.720 (0.001) | 26.59 (1.67) | 699.1 (69.5) | 17.7 (1.8) |
| GPT-6-Luna | mem0 | 3 | 27.67 (6.41) | 0.759 (0.021) | 26.58 (1.41) | 704.2 (35.9) | 15.0 (0.6) |
| Qwen3.8-27B | control | 3 | 33.42 (2.01) | 0.779 (0.007) | 29.91 (0.57) | 876.1 (20.4) | 34.1 (3.1) |
| Qwen3.8-27B | ICL | 3 | 77.08 (1.13) | 0.924 (0.004) | 4.86 (0.48) | 459.2 (50.3) | 3.7 (0.4) |
| Qwen3.8-27B | file | 3 | 53.75 (5.81) | 0.847 (0.018) | 20.77 (1.47) | 578.3 (60.7) | 12.1 (1.0) |
| Qwen3.8-27B | mem0 | 3 | 30.67 (7.42) | 0.768 (0.026) | 25.99 (0.59) | 745.1 (10.7) | 29.6 (1.7) |
| Nemotron-3.5-Super-VL | control | 3 | 44.08 (2.27) | 0.816 (0.007) | 30.93 (0.57) | 1,023.4 (33.1) | 48.9 (0.8) |
| Nemotron-3.5-Super-VL | ICL | 3 | 14.33 (1.01) | 0.714 (0.004) | 10.17 (2.86) | 3,696.5 (1,195.5) | 9.5 (1.0) |
| Nemotron-3.5-Super-VL | file | 3 | 30.33 (3.71) | 0.770 (0.013) | 26.24 (1.22) | 760.5 (73.5) | 30.9 (0.8) |
| Nemotron-3.5-Super-VL | mem0 | 3 | 34.92 (8.68) | 0.784 (0.029) | 27.36 (0.81) | 866.4 (44.6) | 42.2 (4.2) |

## Memory benefits within tasks that share the same underlying lessons

Within PolicyDesk there are task families grouped by shared underlying lessons. The chunk states:

> "An aggregated number hides experience transfer within the task families. We thus plot the trailing pass rate within each task family in Figure 10. Memory can help in one task family, but degrade the performance for another."

Figure 10 caption, verbatim: "Training task pass rates (averaged over a 20-task sliding window) per task family in PolicyDesk. The task families are defined by shared underlying lessons."

The figure plots control, file store and Mem0 for Sonnet 5.5, GPT-6.1 Sol and DeepSeek V4.1 Flash, against task position in the 1,000-task stream (0, 500, 1000). The selected families shown in the chunk text are:

| Family group | Task family | Lessons shown |
|---|---|---|
| Refund approval | dunning_refund | 2 lessons: L01, L08 |
| EU credit rule (revoked at position 90) | eu_money_back | 3 lessons: L01, L02, L14 |
| Subscription change | upgrade_now | 1 lesson: L12 |
| Subscription change | downgrade_now | 2 lessons: L04, L12 |
| Recovery & instalments | remaining_instalment | 6 lessons: L01, L08, L09, L10, L16, L17 |
| Recovery & instalments | evidence_recovery | 8 lessons: L01, L04, L08, L09, L10, L12, L16, L17 |
| Recovery & instalments | account_recovery | 8 lessons: L01, L04, L08, L09, L10, L12, L16, L17 |

### Averaged memory benefit across task families

The chunk defines the calculation as follows:

> "We define a later similar task as a target requiring the same exact lesson ID and policy version as at least one earlier, distinct task in each compared history, regardless of whether the earlier task succeeded. For each model and seed, we calculate the *memory–control* *gap* as the memory-enabled pass rate minus the no-memory control pass rate on identical elligible targets, expressed in percentage point, as shown in Table 8. We then average the three seed-specific gaps with equal weight. For the Mem0/file store comparison, eligible targets are shared across both memory configurations and control. Policy versions remain separate, and tasks requiring multiple lessons may contribute to multiple lesson groups."

Table 8 is headed "Task-pass differences in percentage points. Parentheses report the number of seeds (out of three) with a positive difference," with columns "File store − control", "Mem0 − control" and "Mem0 − file store". The supplied chunk ends at that header (line 295), so no Table 8 data rows are present in the chunk and none are reproduced here.

## Memory store size over the task horizon

Figure 11 shows memory store size as a function of task position. The chunk states:

> "Across all task positions, the file store is the smallest, followed by Mem0 and then the memory stores used by the agents' native harnesses. Claude-Sonnet-5.5 generally produces less"

The supplied chunk ends mid-sentence after "generally produces less", so no further Figure 11 values or completion of that sentence are present in the chunk.

**Covers:** Appendix D, D.1 Detailed statistics, D.1.1 Cross-task runs — Tables 5 (DABStep), 6 (PolicyDesk) and 7 (APIArch); PolicyDesk task-family analysis and Figure 10; the later-similar-task / memory–control gap definition and Table 8 header; and memory store size over the task horizon (Figure 11, partial in chunk).
