> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A. Leftover details
**In one sentence:** Appendix A positions DejaVuBench in Table 3 as the only listed benchmark with all four binary properties marked ✓ and a 6M–35M token scale per session, then presents the memory instructions as figures on pages 21–22.
## Key points
- DejaVuBench (ours) is the only row in Table 3 with ✓ ✓ ✓ ✓ across the four binary-property columns; the next-closest rows (CL-Bench, EvoMemBench, and MemoryArena) have ✓ ✓ ✓ ✗.
- DejaVuBench's token scale is 6M–35M per session, above every other listed range, including BEAM's 128K–10M, LongMemEval's 115K–1.5M, and MemoryAgentBench's 103K–1.44M.
- Per the Table 3 caption, "Online memory" indicates whether memory can be updated during task execution, rather than constructed in a separate phase; token scales are per session and approximated, and dashes indicate unspecified values.
- LoCoMo (~9K), LongMemEval (115K–1.5M), and BEAM (128K–10M) are all marked ✗ ✗ ✗ ✗ and are all listed with the domain "Conversational assistant".
- DejaVuBench's listed domains are data science, API/financial workflows, ops ticketing, SWE, and algorithmic optimization.
- Five benchmarks — EvoMemBench, VibeMemBench, SWE-ContextBench, DolphinBench, and FrontierMemory — have "-" (unspecified) in the token-scale column, while the remaining benchmarks give a per-session scale ranging from ~9K (LoCoMo) to a single value of 500K (STATE-Bench) or explicit ranges up to 10M (BEAM).
- The chunk opens with a bibliography tail on pages 18–20 (from Qwen Team's Qwen3.8-27B entry through Sibo Zhu et al., 2026c) before Appendix A begins, and §A.2 "Memory instructions" contains no extracted prose — its content is given only in the two referenced figures.
---
## Bibliography tail preceding Appendix A (pp. 18–20)

The chunk begins mid-bibliography, before the Appendix A heading on page 20. The entries run from Qwen Team. *Qwen3.8-27B.* Hugging Face model card, August 2026 (accessed 2026-11-18), through entries including DolphinBench (Rathi et al., 2026), LongMemEval (Wu et al., 2024), LongMemEval-v2 (Wu et al., 2026a), Voyager (Wang et al., 2023), and EvoMemBench (Wang et al., 2026), ending with Sibo Zhu, Shicheng Fan, et al. "Rsiagent: Autonomous exploration for recursive self-improvement in new environments," 2026c.

## A.1. Comparison of DejaVuBench to other benchmarks

> "We compare DejaVuBench with existing memory benchmarks in Table 3."

Table 3 caption (verbatim):

> "Comparison with existing memory benchmarks. *Online memory* indicates whether memory can be updated during task execution, rather than constructed in a separate phase. Token scales are per session and numbers are approximated; dashes indicate unspecified values."

The chunk's extracted text preserves the four binary columns as ✓/✗ symbols but not their individual headings, so the table below reproduces those columns in order without assigning headings the chunk does not give.

| Benchmark | 1 | 2 | 3 | 4 | Token scale | Domains |
|---|---|---|---|---|---|---|
| LoCoMo (Maharana et al., 2024) | ✗ | ✗ | ✗ | ✗ | ∼9K | Conversational assistant |
| LongMemEval (Wu et al., 2024) | ✗ | ✗ | ✗ | ✗ | 115K–1.5M | Conversational assistant |
| BEAM (Tavakoli et al., 2026) | ✗ | ✗ | ✗ | ✗ | 128K–10M | Conversational assistant |
| MemoryAgentBench (Hu et al., 2026b) | ✓ | ✗ | ✓ | ✗ | 103K–1.44M | Text-only QA |
| CL-Bench (Asawa et al., 2026) | ✓ | ✓ | ✓ | ✗ | < 300K | SWE, signal processing, disease and demand forecasting, database querying, games |
| STATE-Bench (Liu & Yadav, 2026) | ✓ | ✗ | ✓ | ✗ | 500K | Travel, customer support, shopping |
| EvoMemBench (Wang et al., 2026) | ✓ | ✓ | ✓ | ✗ | - | Mixed general tasks |
| MemoryArena (He et al., 2026) | ✓ | ✓ | ✓ | ✗ | 14.1K–122.4K | Web shopping, travel planning, progressive search, math/physics |
| VibeMemBench (Fan et al., 2026) | ✓ | ✗ | ✓ | ✗ | - | SWE |
| SWE-ContextBench (Zhu et al., 2026b) | ✓ | ✗ | ✓ | ✗ | - | SWE |
| DolphinBench (Rathi et al., 2026) | ✓ | ✗ | ✓ | ✗ | - | Knowledge work: CEO, infrastructure engineer, PM |
| FrontierMemory (Letta Research, 2026) | ✓ | ✗ | ✓ | ✗ | - | SWE and knowledge work |
| **DejaVuBench (ours)** | ✓ | ✓ | ✓ | ✓ | **6M–35M** | Data science, API/financial workflows, ops ticketing, SWE, algorithmic optimization |

## A.2. Memory instructions

The memory instructions are presented only as figures in the chunk (pages 21–22), with no extracted prose text:

![Memory instructions, page 21](images/source-p21-1.png)

![Memory instructions, page 22](images/source-p22-1.png)

**Covers:** Appendix A ("Leftover details"): §A.1 Table 3 comparison of DejaVuBench with existing memory benchmarks (p. 20), and §A.2 Memory instructions (pp. 21–22); the chunk also opens with a bibliography tail on pp. 18–20 preceding Appendix A.
