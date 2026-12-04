> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Open discovery problems as long-horizon benchmarks

**In one sentence:** The paper tests Context Language Models (CLMs) on three kinds of open discovery problems with growing time horizons (math optimization, single-repository optimization up to 12 hours, and multi-repository agent swarms running over 24 hours), comparing them with specialized evolutionary workflows and summary baselines.

## Key points
- Three testbed types have increasing horizons: mathematical optimization, single-repository optimization, and multi-repository optimization with agent swarms.
- Mathematical optimization uses four problems from AlphaEvolve (Novikov et al., 2025) and OpenEvolve (Sharma, 2025): circle packing, min-max/min-distance 2D, Erdős minimum overlap, and the Heilbronn triangle problem.
- Single-repository optimization uses ten EdgeBench (Zhu et al., 2026) tasks (EdgeBench-10; Appendix E); the agent optimizes inside one repository for up to 12 hours.
- Multi-repository optimization has six repositories jointly optimized by multiple agents and evaluated on held-out downstream packages; runs last over 24 hours.
- On math problems, CLMs are compared with OpenEvolve, a specialized AlphaEvolve-style workflow for program generation, evaluation, and evolutionary selection; an OpenEvolve-Agent variant is also included (its description is cut off in the chunk).
- Footnote 2: deep research needs search tools; instead of training against a fixed tool interface, the search tools are exposed as in-context skills, following a "less-is-more" principle (keep as little as possible hard-coded in the harness so tools can be defined, added, or revised at inference time).
- The garbled figure text names the compared methods: Base, Summary, CLM, CLMs (subagents), Summary (agent swarm), CLMs (agent swarm), with models Qwen3.6-27B, Claude 4.6 Sonnet and GPT-5.6-Sol.

---

## Testbeds

| Type | Horizon | Details |
|---|---|---|
| (1) Mathematical optimization | shortest | Four problems used by AlphaEvolve and OpenEvolve: circle packing, min-max/min-distance 2D, Erdős minimum overlap, Heilbronn triangle |
| (2) Single-repository optimization | up to 12 hours | Ten EdgeBench tasks (EdgeBench-10; Appendix E); agent optimizes within a repository |
| (3) Multi-repository optimization with agent swarms | over 24 hours | Six repositories jointly optimized by multiple agents; evaluated on held-out downstream packages |

## Mathematical optimization: CLMs vs. specialized evolutionary workflows

Comparison is against OpenEvolve (Sharma, 2025), "a specialized AlphaEvolve-style (Novikov et al., 2025) workflow for program generation, evaluation, and evolutionary selection." The chunk also mentions OpenEvolve-Agent, but the sentence is cut off by the page break.

## Footnote 2 (design principle)

> Deep research requires search tools. Instead of training the agent against a fixed tool interface, we expose the search tools as in-context skills. This follows our less-is-more design principle: we keep as little as possible hard-coded at the harness level, so that tools can be flexibly defined, added, or revised at inference time.

## Figure fragment (page 7, garbled extraction)

The chunk's tail is a scrambled text dump of a figure. Only these readable pieces are reliable:

- Legend: Base, Summary, CLM, CLMs (subagents), Summary (agent swarm), CLMs (agent swarm).
- Models labeled: Qwen3.6-27B, Claude 4.6 Sonnet, GPT-5.6-Sol.
- Left panels, "Best score so far" axis (about 40–45), with labels of the form score | compute: 44.6 | 179 PF, 44.2 | 181 PF, 42.3 | 437 PF ("PF" is not defined in the chunk).
- Right panels, "Held-out speedup", with a "Society (one agent per repo)" setup and packages requests, urllib3, nilearn, requests-gssapi; version labels 2.3/4.2, 2.7.0, 0.14.0, 1.4.0; values near 1.04, 1.044 and 1.026 appear. Which value belongs to which method cannot be determined from the garbled text.

**Covers:** Section "Open discovery problems provide longer horizons" (page 7 start of the testbed description, footnote 2, and a garbled figure)
