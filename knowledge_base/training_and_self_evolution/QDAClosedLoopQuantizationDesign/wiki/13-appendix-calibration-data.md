> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Calibration data: the baselines are calibrated

**In one sentence:** Baselines are calibrated on 2,048 texts (0.91–0.96M tokens, 1,536 from llm-compressor's default mix plus 512 from UltraChat) with 20-gram decontamination against all test benchmarks, and agent-built data plus a full container scan enforce the same no-leak guarantee.

## Key points

- Baselines are calibrated on 2,048 texts totalling 0.91–0.96M tokens.
- The mix is 1,536 texts from llm-compressor's default mix and 512 texts from UltraChat.
- No 20-gram of the calibration texts occurs in any test benchmark.
- The agent may build its own calibration data only from allow-listed public datasets.
- From those datasets, every row holding a test item is removed by 20-gram matching before the search.
- Every file the agent's container can read is scanned against the test items, with one positive control per benchmark.
- A single hit stops the search; every search in the paper passed with no hit.

---

## Calibration data composition

The chunk states:

> "The baselines are calibrated on 2,048 texts (0.91–0.96M tokens), 1,536 from llm-compressor's default mix and 512 from UltraChat."

| Component | Count |
|---|---|
| Total calibration texts | 2,048 |
| From llm-compressor's default mix | 1,536 |
| From UltraChat | 512 |
| Total tokens | 0.91–0.96M |

Decontamination claim (verbatim):

> "No 20-gram of these texts occurs in any test benchmark."

## Agent data and container scan protocol

Rules for agent-built data (verbatim, reordered for clarity):

> "The agent may build its own data only from allow-listed public datasets, from which every row that holds a test item is removed by 20-gram matching before the search."

Container scan rule (verbatim):

> "Every file that the agent's container can read is then scanned against the test items, with one positive control per benchmark, and a single hit stops the search."

Outcome (verbatim):

> "Every search in this paper passed with no hit."

Note on chunk condition: the chunk file interleaves fragments from other appendix sections (library adapters, Table 7 decode throughput, agent/task-statement/ablation text); this page covers only the calibration-data claims above.

**Covers:** Appendix — Calibration data (chunk 13-calibration-data-the-baselines-are-calibrated)
