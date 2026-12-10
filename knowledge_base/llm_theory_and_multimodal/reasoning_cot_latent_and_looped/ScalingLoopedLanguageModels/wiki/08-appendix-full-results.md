[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix E: Full Results
**In one sentence:** Appendix E reports the complete training-loss, validation-loss, held-out-loss, and benchmark trajectories for all five models across the SFT, continued-pretraining, and from-scratch runs.
## Key points
- Table E.1 tracks the SFT run at 27B, 40B, 54B, 67B, and 87B training tokens, reporting training loss, validation loss, held-out loss, and DeepSWE, AutomationBench, and internal-benchmark pass rates side by side.
- In the SFT run, all looped variants beat vanilla on DeepSWE by large margins (e.g., at 87B: upcycling 45.1%, expert-tied loop 44.0%, model loop 37.2% vs vanilla 23.0%), while layer loop stalls at 22.7% by 67B.
- In the SFT run, expert-tied loop attains the lowest held-out loss at 54B–87B (1.700, 1.699, 1.699) and the highest internal-benchmark score at 87B (49.7%), ahead of upcycling (47.2%) and vanilla (40.5%).
- Table E.2 tracks the continued-pretraining run at 27B–162B tokens (1.1–6.9 readings of the repeated data), splitting validation loss into repeated-data sources versus other sources plus held-out loss.
- In continued pretraining, upcycling reaches the lowest training loss at 162B (0.680) but the highest validation loss on repeated sources (1.437) and other sources (1.440), while expert-tied loop holds lower validation losses (1.357 and 1.437) and held-out loss (2.114 vs 2.145).
- Table E.3 tracks the from-scratch run on the same token/reading grid, adding an 18-layer model comparison, with model loop attaining the lowest validation loss on repeated sources at 162B (1.402) and the lowest held-out loss (2.310).
- Training loss is the mean over the 31 steps centered on the checkpoint (Table E.1) or the 101 steps centered on the checkpoint (Tables E.2–E.3), and over the last 100 steps at the end; "–" marks evaluations not run, and the SFT layer loop has no checkpoint after 67B tokens.
---
## Table E.1 — SFT run over training
**Covers:** Appendix E, Table E.1 (SFT run: 27B–87B tokens)

Training tokens: 27B, 40B, 54B, 67B, 87B (left block: losses; right block: pass rates).

|  | Training loss (27B / 40B / 54B / 67B / 87B) | DeepSWE % (27B / 40B / 54B / 67B / 87B) |
|---|---|---|
| Vanilla | 0.494 / 0.444 / 0.407 / 0.368 / 0.333 | 4.7 / 12.7 / 17.1 / 18.9 / 23.0 |
| Upcycling | 0.482 / 0.436 / 0.402 / 0.365 / 0.330 | 19.2 / 33.9 / 42.8 / 41.3 / 45.1 |
| Expert-tied loop | 0.485 / 0.442 / 0.412 / 0.379 / 0.347 | 21.8 / 30.4 / 35.1 / 41.0 / 44.0 |
| Model loop | 0.492 / 0.447 / 0.416 / 0.382 / 0.350 | 19.5 / 33.0 / 33.6 / 38.9 / 37.2 |
| Layer loop | 0.493 / 0.447 / 0.414 / 0.377 / – | 7.7 / 22.1 / 23.0 / 22.7 / – |

|  | Validation loss (27B / 40B / 54B / 67B / 87B) | AutomationBench % (27B / 40B / 54B / 67B / 87B) |
|---|---|---|
| Vanilla | 0.562 / 0.574 / 0.586 / 0.614 / 0.643 | – / – / – / 36.5 / 35.8 |
| Upcycling | 0.528 / 0.530 / 0.539 / 0.552 / 0.573 | – / – / 39.8 / 42.7 / 44.8 |
| Expert-tied loop | 0.529 / 0.529 / 0.535 / 0.551 / 0.571 | – / – / 40.5 / 42.7 / 44.3 |
| Model loop | 0.537 / 0.537 / 0.542 / 0.560 / 0.582 | – / – / 40.7 / 40.3 / 40.5 |
| Layer loop | 0.552 / 0.559 / 0.569 / 0.587 / – | – / – / – / 38.0 / – |

|  | Held-out loss (27B / 40B / 54B / 67B / 87B) | Internal benchmark % (27B / 40B / 54B / 67B / 87B) |
|---|---|---|
| Vanilla | 1.753 / 1.750 / 1.754 / 1.755 / 1.756 | – / – / – / 40.2 / 40.5 |
| Upcycling | 1.710 / 1.702 / 1.702 / 1.702 / 1.702 | – / – / 48.0 / 47.8 / 47.2 |
| Expert-tied loop | 1.710 / 1.702 / 1.700 / 1.699 / 1.699 | – / – / 48.5 / 48.0 / 49.7 |
| Model loop | 1.728 / 1.713 / 1.712 / 1.711 / 1.710 | – / – / 43.8 / 48.0 / 48.2 |
| Layer loop | 1.742 / 1.737 / 1.739 / 1.738 / – | – / – / – / 43.0 / – |

> "Table E.1 All models of the SFT run over training: losses (left) and pass rates (right). Training loss is the mean over the 31 steps centered on the checkpoint, and over the last 100 steps at the end. Differences quoted in the text are computed before rounding. "–" marks evaluations that were not run; the layer loop has no checkpoint after 67B tokens."

## Table E.2 — Continued-pretraining run over training
**Covers:** Appendix E, Table E.2 (continued-pretraining run: 27B / 54B / 81B / 107B / 134B / 162B tokens; 1.1 / 2.3 / 3.4 / 4.6 / 5.7 / 6.9 readings)

|  | Training loss (27B / 54B / 81B / 107B / 134B / 162B) | Validation loss, sources of the repeated data (same grid) |
|---|---|---|
| Vanilla | 1.158 / 1.080 / 1.014 / 0.946 / 0.873 / 0.796 | 1.187 / 1.198 / 1.231 / 1.278 / 1.328 / 1.417 |
| Upcycling | 1.129 / 1.035 / 0.953 / 0.868 / 0.776 / 0.680 | 1.154 / 1.152 / 1.184 / 1.261 / 1.349 / 1.437 |
| Expert-tied loop | 1.137 / 1.056 / 0.989 / 0.921 / 0.849 / 0.772 | 1.159 / 1.154 / 1.184 / 1.214 / 1.277 / 1.357 |
| Model loop | 1.143 / 1.061 / 0.995 / 0.928 / 0.856 / 0.780 | 1.164 / 1.156 / 1.195 / 1.220 / 1.281 / 1.363 |
| Layer loop | 1.149 / 1.068 / 1.001 / 0.932 / 0.858 / 0.781 | 1.169 / 1.171 / 1.207 / 1.252 / 1.317 / 1.382 |

|  | Validation loss, other sources (same grid) | Held-out loss (same grid) |
|---|---|---|
| Vanilla | 1.458 / 1.461 / 1.465 / 1.469 / 1.469 / 1.476 | 2.151 / 2.169 / 2.236 / 2.264 / 2.278 / 2.290 |
| Upcycling | 1.432 / 1.427 / 1.427 / 1.437 / 1.440 / 1.440 | 2.055 / 2.051 / 2.099 / 2.148 / 2.167 / 2.145 |
| Expert-tied loop | 1.436 / 1.430 / 1.432 / 1.430 / 1.433 / 1.437 | 2.071 / 2.068 / 2.112 / 2.108 / 2.132 / 2.114 |
| Model loop | 1.440 / 1.434 / 1.439 / 1.437 / 1.439 / 1.445 | 2.096 / 2.073 / 2.134 / 2.136 / 2.163 / 2.152 |
| Layer loop | 1.445 / 1.443 / 1.448 / 1.452 / 1.455 / 1.455 | 2.106 / 2.110 / 2.159 / 2.190 / 2.209 / 2.188 |

> "Table E.2 The continued-pretraining run over training; in parentheses, how many times the repeated data have been read. Training loss is the mean over the 101 steps centered on the checkpoint, and over the last 100 steps at the end."

## Table E.3 — From-scratch run over training
**Covers:** Appendix E, Table E.3 (from-scratch run: 27B / 54B / 81B / 107B / 134B / 162B tokens; 1.1 / 2.3 / 3.4 / 4.6 / 5.7 / 6.9 readings)

|  | Training loss (27B / 54B / 81B / 107B / 134B / 162B) | Validation loss, sources of the repeated data (same grid) |
|---|---|---|
| Vanilla | 1.513 / 1.298 / 1.193 / 1.099 / 0.997 / 0.883 | 1.478 / 1.313 / 1.277 / 1.303 / 1.349 / 1.456 |
| 18-layer model | 1.493 / 1.255 / 1.130 / 1.011 / 0.877 / 0.729 | 1.460 / 1.282 / 1.254 / 1.291 / 1.411 / 1.561 |
| Expert-tied loop | 1.511 / 1.278 / 1.168 / 1.072 / 0.969 / 0.851 | 1.472 / 1.292 / 1.247 / 1.264 / 1.314 / 1.419 |
| Model loop | 1.495 / 1.267 / 1.161 / 1.068 / 0.967 / 0.854 | 1.456 / 1.276 / 1.238 / 1.255 / 1.305 / 1.402 |
| Layer loop | 1.515 / 1.284 / 1.174 / 1.079 / 0.976 / 0.860 | 1.478 / 1.299 / 1.263 / 1.278 / 1.327 / 1.435 |

|  | Validation loss, other sources (same grid) | Held-out loss (same grid) |
|---|---|---|
| Vanilla | 1.836 / 1.653 / 1.598 / 1.581 / 1.573 / 1.580 | 2.738 / 2.399 / 2.354 / 2.352 / 2.373 / 2.407 |
| 18-layer model | 1.817 / 1.622 / 1.566 / 1.550 / 1.555 / 1.559 | 2.723 / 2.360 / 2.297 / 2.302 / 2.373 / 2.385 |
| Expert-tied loop | 1.832 / 1.635 / 1.572 / 1.551 / 1.542 / 1.548 | 2.722 / 2.365 / 2.290 / 2.274 / 2.293 / 2.316 |
| Model loop | 1.821 / 1.624 / 1.563 / 1.543 / 1.535 / 1.540 | 2.703 / 2.318 / 2.255 / 2.242 / 2.271 / 2.310 |
| Layer loop | 1.839 / 1.641 / 1.581 / 1.559 / 1.550 / 1.556 | 2.737 / 2.386 / 2.321 / 2.305 / 2.315 / 2.346 |

> "Table E.3 The from-scratch run over training, as in Table E.2."
