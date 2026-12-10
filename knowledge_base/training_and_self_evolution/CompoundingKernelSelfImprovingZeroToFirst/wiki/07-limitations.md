> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Limitations
**In one sentence:** The evidence comes from one benchmark (SOL-ExecBench on B200), one model (Claude Opus 5.5 as every agent), and one cold-started final run plus separate A/B runs, with correctness resting on outside-model testing rather than proof, so the headline claims carry the qualifiers, as-of times, and next steps stated in the chunk.
## Key points
- The evidence is scoped to one benchmark (SOL-ExecBench on B200), one model (Claude Opus 5.5 as every agent), and one cold-started final run plus separate A/B runs.
- Correctness is tested, not proved: it rests on testing outside the model (§3.6, Appendix B), because the examined formal and SMT-based tools do not model Blackwell's asynchronous tensor-core operations (tcgen05, TMA, mbarrier).
- During the run the robustness check covered each run's new bests — 94.9% of them were checked — not every candidate (§5.3).
- Local timing reads high against the site's (§3.4); people correct for this when choosing sends, and the estimate can miss when a design changes a lot (Appendix A).
- The cold start has the qualifiers stated in §3.5: people chose which kernels to send and when to publish using public standings, and child slots followed each problem's gap to #1.
- Design tests ran on pre-final harness versions or as a short screen with one run per arm (§6), so their verdicts may not hold for the final harness or the full run's horizon.
- The final run kept going after the data were read, so each headline number carries its as-of time in Appendix J; the stated conclusion is 235/235 site-correct kernels and #1 on L1, L2 and Quantization as of 2026-11-11, with reliable measurement rate — not agent count — as the apparent scale limit.
---
## Limitations
**Covers:** Limitations section (single-benchmark/model/run scope, correctness, timing, cold-start, design-test, and as-of-time caveats)

- Evidence scope: "one benchmark (SOL-ExecBench on B200), one model (Claude Opus 5.5 as every agent) and one cold-started final run, plus separate A/B runs."
- Correctness basis: "Correctness is tested, not proved: it rests on testing outside the model (§3.6, Appendix B), because the formal and SMT-based tools we examined do not model Blackwell's asynchronous tensor-core operations (tcgen05, TMA, mbarrier)."
- Robustness coverage: "During the run the robustness check covered each run's new bests (94.9% of them were checked), not every candidate (§5.3)."
- Timing caveat: "Local timing reads high against the site's (§3.4); people correct for this when choosing sends, and the estimate can miss when a design changes a lot (Appendix A)."
- Cold-start qualifiers: "The cold start has the qualifiers stated in §3.5. People chose which kernels to send and when to publish, using the public standings, and child slots followed each problem's gap to #1."
- Design-test caveat: "The design tests ran on pre-final harness versions or as a short screen, with one run per arm (§6), so their verdicts may not hold for the final harness or the full run's horizon."
- As-of times: "Finally, the final run kept going after the data were read, so each headline number carries its as-of time in Appendix J."

## Artifacts
**Covers:** Artifacts release plan

- "We plan to release our code (the search loop, the SOL-ExecBench interface, the checks and an example configuration; not the agent prompts) and our final kernels for all 235 problems at URL, which already lists the 235 problems by board and operation type."

## Conclusion
**Covers:** Conclusion (235/235 correct, #1 ranks, compounding-tries mechanism, measurement-rate limit)

- "Starting from PyTorch definitions, with a fixed model and official scores kept out of the search, CompoundingKernel wrote a site-correct kernel for every one of the 235 SOL-ExecBench problems."
- "As of 2026-11-11 it ranks #1 on L1, L2 and Quantization."
- "The gains came from making many measured tries build on each other, and the rate of reliable measurements, not agent count, appears to be the limit on scale."
- "Every candidate still needs a full build and a timed run on a B200."

## Next steps
**Covers:** Next steps (cheaper verification, other GPUs/benchmarks, serving-framework measurement)

- "We will work on cheaper verification, so that more tries can be measured reliably, and test the loop on other GPUs and benchmarks."
- "We will also swap our kernels into a serving framework for models with matching shapes, and measure time to first token and throughput."
- "That gain will be smaller than the per-kernel speedups, because serving stacks already use tuned library kernels."
