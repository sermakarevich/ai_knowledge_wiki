> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Strategy Assignments, RL Execution, and Cross-Model Transfer
**In one sentence:** Certified strategy assignments expose restricted nonterminal actions per workflow, RL training of the executor under frozen assignments improves adherence and evidence-responsiveness, and the Qwen3-8B-derived workflow map transfers to Qwen3-32B and GPT-5.4 with F1 gains and cost reductions.
## Key points
- Figure 10 reports learned strategy profiles: assignment proportions of no intervention plus five verified strategies (Query repair, Multi-hop completion, Evidence denoising, Contradiction resolution, Lightweight confirmation), macro-averaged over NQ, HotpotQA, and 2WikiMultiHopQA.
- Each workflow exposes a restricted deployed nonterminal action mask (Retrieve, Rewrite, Rerank, Compress, Decompose, Verify), with common initial probe and terminal actions excluded from the mask display.
- Under fixed verified assignments, GRPO training of only the executor raises strategy adherence from 91.4% to 96.8% (+5.4 points), evidence-responsive actions from 74.8% to 82.6% (+7.8 points), and evidence-dependent termination from 79.6% to 87.1% (+7.5 points), with test F1 rising from 0.528 to 0.551.
- Cross-model transfer freezes the Qwen3-8B library, evidence encoder, E5 index, tree, thresholds, and leaf actions; only Conf is recomputed on the target executor, and neither Qwen3-32B nor GPT-5.4 contributes to construction of the transferred map.
- The frozen 8B-derived map yields F1 gains of 8.0 points (Qwen3-8B in-domain), 6.2 points (Qwen3-32B), and 5.3 points (GPT-5.4), with cost reductions of 23.9%, 29.3%, and 34.9% respectively on the same 3,000-question evaluation.
- As mean Conf rises from 0.41 to 0.60 across Qwen3-8B, Qwen3-32B, and GPT-5.4, no-intervention routing rises from 24.3% to 30.0% to 34.0% through Conf-gated regions, while evidence-gated share stays at 47.5% because SNR, Cov, and Con remain fixed.
- GPT-5.4 accounting gives US$28.19/21.90 per 1,000 queries (22.3% lower expenditure) and 15.330/10.202 seconds end-to-end latency (33.5% lower) for bare protocol versus REMEDY-RAG under the stated component model.
---
## Learned strategy profiles (Figure 10)
**Covers:** Figure 10 (a)–(b), p. 46

> "Figure 10: **Learned strategy profiles.** **(a)** Assignment proportions of no intervention and the five verified strategies. **(b)** Deployed nonterminal action masks. Each marked cell denotes one operation exposed to that workflow. The common initial probe and terminal actions are excluded. Assignment proportions are macro-averaged over NQ, HotpotQA, and 2WikiMultiHopQA."

- Panel (a) shows share of test queries (%) from 0 to 20 across six categories: No intervention plus Query repair, Multi-hop completion, Evidence denoising, Contradiction resolution, and Lightweight confirmation.
- Panel (b) is a mask with rows for the deployed nonterminal actions (Query repair, Multi-hop completion, Evidence denoising, Contradiction resolution, Lightweight confirmation, No intervention) against columns Retrieve, Rewrite, Rerank, Compress, Decompose, Verify; each marked cell (rendered as "on" in the extracted table) denotes one operation exposed to that workflow.

![Learned strategy profiles: assignment proportions](images/source-p46-1.png)

![Deployed nonterminal action masks per workflow](images/source-p46-2.png)

## RL execution under verified strategies (C.7)
**Covers:** Appendix C.7, Table 34

> "We freeze the library, tree, certified assignments, and per-question routing, and train only the executor."

- Development-trace diagnostics are excluded from rewards, tree construction, and certification.
- An episode adheres if it uses only exposed actions and satisfies at least one assigned dependency.
- An evidence-responsive action "reduces its targeted deficiency by at least 0.05 in the next measured state or directly produces a supported terminal answer."
- Termination is evidence-dependent if the executor "answers after the last useful evidence update or abstains when no available operation improves the audited continuation return."

Table 34 — **Execution quality under fixed verified assignments.** Action and termination statistics are macro-averaged over NQ and HotpotQA development traces. F1 is the mean over NQ, HotpotQA, and 2WikiMultiHopQA test questions:

| Metric | Frozen | +RL |
|---|---|---|
| Strategy adherence ↑ | 91.4% | 96.8% |
| Evidence-responsive actions ↑ | 74.8% | 82.6% |
| Evidence-dependent termination ↑ | 79.6% | 87.1% |
| Test F1 ↑ | 0.528 | 0.551 |

- Text summary in chunk: "GRPO improves adherence by 5.4 points, evidence responsiveness by 7.8 points, and appropriate termination by 7.5 points. F1 rises from 0.528 to 0.551 under fixed routing."

## Additional cross-model transfer details (C.8)
**Covers:** Appendix C.8, common evaluation and aggregation

- "The Qwen3-8B library, evidence encoder, E5 index, tree, thresholds, and leaf actions are frozen when the executor changes; only Conf is recomputed."
- "Discovery and verification both use the frozen Qwen3-8B checkpoint; the resulting workflows and assignments are reused directly in the transfer rows."
- "Qwen3-32B tests transfer to a larger executor within the same family, while GPT-5.4 tests cross-family transfer. Neither target executor contributes to construction of the transferred map."
- "GPT-5.4 exposes first-token log probabilities for the same closed-book confidence computation."
- Transfer rows "measure gains over each target executor's bare protocol" and "establish empirical reuse benefits, without establishing superiority over external methods on those executors or transferring source certificates."
- Deployment rule: "material executor or domain changes retain the workflow library and recertify its assignments on the target distribution," separating "transferable workflow structure from admission validity."
- Tables 35 and 36 use "the same 3,000 fixed evaluation IDs, comprising 1,000 questions each from NQ, HotpotQA, and 2WikiMultiHopQA," the primary run, the frozen P1 map, and "one matched continuation per arm and question under temperature 0.2 and top-p = 0.95."
- "A no-intervention decision reuses the identical bare-control trajectory, so its paired utility difference is zero."
- "Scores and costs are first averaged within each benchmark and then equally across benchmarks."
- For Qwen3-8B, "the primary-run bare and mapped means are (0.4481, 0.7740) and (0.5284, 0.5890) for (F1,cost)," giving "utilities 0.3707 and 0.4695, and an overall utility gain of 0.0988, matching Table 36."
- "Qwen3 provides next-token Yes/No logits without token generation; GPT-5.4 uses the one-token diagnostic in Appendix A.1."
- "The Qwen3-8B timing conversion applies only to that local serving configuration."
- "GPT-5.4 accounting includes the diagnostic request, its full input prompt, and its output token in both matched arms; the bare arm does not use the score."

## Cross-executor transfer and routing (Tables 35–36)
**Covers:** Appendix C.8, Tables 35–36, Eq. 16

Table 35 — **Cross-executor transfer of a source-certified workflow map.** Library, encoder, tree, thresholds, and certified leaf actions frozen from Qwen3-8B construction; only Conf recomputed. Macro-averaged over NQ, HotpotQA, and 2WikiMultiHopQA under matched budgets; no row uses RL; ∆ measured against the same backbone's bare protocol:

| Executor | Control | F1 ↑ | C ↓ | U | ∆F1 ↑ | ∆C |
|---|---|---|---|---|---|---|
| Qwen3-8B | Bare protocol | 0.4481 | 0.7740 | 0.3707 | 0.0 | 0.0% |
| Qwen3-8B | REMEDY-RAG (in-domain) | 0.5284 | 0.5890 | 0.4695 | +8.0 | −23.9% |
| Qwen3-32B | Bare protocol | 0.5122 | 0.8614 | 0.4261 | 0.0 | 0.0% |
| Qwen3-32B | REMEDY-RAG (map from 8B) | 0.5738 | 0.6086 | 0.5129 | +6.2 | −29.3% |
| GPT-5.4 | Bare protocol | 0.5478 | 0.8257 | 0.4652 | 0.0 | 0.0% |
| GPT-5.4 | REMEDY-RAG (map from 8B) | 0.6012 | 0.5375 | 0.5474 | +5.3 | −34.9% |

Table 36 — **Routing under the frozen 8B-derived map.** Intervened Conf-gated regions are R5 and R8; evidence-gated regions are R2, R3, R6, and R7. Final column is conditional mean paired utility gain g+ from Eq. 16, using the same primary-run outputs as Table 35:

| Executor | ∅ | Conf-gated | Evidence-gated | Mean Conf | ∆U | Conditional gain g+ |
|---|---|---|---|---|---|---|
| Qwen3-8B | 24.3% | 28.2% | 47.5% | 0.41 | 0.0988 | 0.1305 |
| Qwen3-32B | 30.0% | 22.5% | 47.5% | 0.53 | 0.0869 | 0.1241 |
| GPT-5.4 | 34.0% | 18.5% | 47.5% | 0.60 | 0.0822 | 0.1246 |

- Chunk summary: "F1 gains are 8.0, 6.2, and 5.3 points on Qwen3-8B, Qwen3-32B, and GPT-5.4; cost reductions range from 23.9% to 34.9%."
- "As mean Conf rises from 0.41 to 0.60, no-intervention routing rises from 24.3% to 34.0% through Conf-gated regions. Evidence-gated share stays at 47.5%, because SNR, Cov, and Con remain fixed (Table 36)."

## GPT-5.4 cost accounting (C.8.1)
**Covers:** Appendix C.8.1, Table 37

- Standard uncached prices: "US$2.50/M input and US$15/M output tokens."
- Bare/map means: "6,200/5,465 input tokens, 846/549 generated tokens, 3.18/2.44 retrievals, and 5.2/4.1 API requests."
- "Input totals sum the complete serialized prompt of every request, including repeated evidence and history."
- "Each arm's totals already include one confidence request and one diagnostic output token per query," so "continuation-only means are 845/548 output tokens and 4.2/3.1 requests."
- "The diagnostic is charged once per arm, including when a routed policy returns no intervention; no separate confidence surcharge is added."
- Totals: "US$28.19/21.90 per 1,000 queries."
- Latency model: "Te2e = 0.32 Nreq + 0.016 Ngen + 0.041 Nret + 0.0061 Ienc seconds," where "Ienc = 0 for the bare comparator and 1 for routed policies, including routed no-intervention decisions."
- Bare/map latencies: "15.33038/10.20214 seconds."
- Calibration: "Joint fitting over 660 timed requests gives α = 0.32365428 seconds/request and β = 0.01632580 seconds/token, with residual RMSE 0.18843 seconds," rounded "to two and three decimal places, respectively," giving "the 0.32 and 0.016 coefficients."
- Protocol: "/v1/chat/completions, snapshot gpt-5.4-2026-03-05, standard service tier, reasoning effort=none, temperature 0.2, and top-p = 0.95"; "first 30 questions in each fixed NQ/HotpotQA development set provided 60 questions"; "Bare and map prompts at output caps {32, 64, 128, 256, 512} provided 600 task requests; one confidence request per question added 60"; "fitting sample comprises 660 successful timed requests and excludes all 50 warm-up requests"; "Timing used a persistent client, concurrency 1, streaming, and returned usage enabled."

Table 37 — **Reported GPT-5.4 reference results and accounting:**

| System | F1 | C | Cbill | API US$/1k | E2E latency (s) |
|---|---|---|---|---|---|
| Bare protocol | 0.548 | 0.826 | 1.000 | 28.19 | 15.330 |
| REMEDY-RAG | 0.601 | 0.538 | 0.777 | 21.90 | 10.202 |

- Result: "22.3% lower API expenditure and 33.5% lower latency under the stated component-based model."
- Scope note: "The reported three-benchmark test contains 3,000 questions, while Table 16 reports the seed-averaged GPT-5.4 gain of 4.78 F1 points with 95% CI [3.92, 5.66] points."
