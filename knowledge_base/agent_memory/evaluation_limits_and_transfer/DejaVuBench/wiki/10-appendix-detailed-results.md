> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix Detailed Results: Memory Growth, Token Use, Seed Variance, Noise, and Compaction

**In one sentence:** Appendix detailed results show that external file-store memory can match in-context learning (ICL) for more capable models at much lower token cost, while seed variance mainly reflects unvalidated reuse of incorrect stored procedures, retrieved noise notes do not cause core-task failures, and repeated compaction shows no clear degradation under the evaluated conditions.

## Key points
- For more capable models such as GPT-6-Astra and Claude-Opus-5.5, external file-store memory matches the accuracy of native ICL in cross-attempt runs, but falls short for less capable models; GPT-6-Astra in particular matches the corresponding ICL arm “while consuming less than one-third as many tokens.”
- In SWE-Marathon (Table 9, 15 tasks, 10-attempt budget), GPT-6-Astra reaches 80.0% at attempt 10 with both File store + oracle feedback (48 million mean cumulative tokens per task) and ICL + oracle feedback (178 million), and Claude-Opus-5.5 reaches 93.3% with both (203 million vs 200 million).
- Figure 11 compares memory-store size growth against task position for DABStep, PolicyDesk, and APIArch, contrasting File store and Mem0 against each model’s native harness.
- A major seed-variance failure mode is trusting memory notes without revalidating them: agents derive an incorrect procedure, store it, and reuse it in later tasks without checking it against the environment or task requirements.
- In DABStep total-fee tasks, the reference sums all matching rules — described as “the most literal reading of ’total fees’” — while some seeds instead take the mean or first match and reuse that incorrect aggregation rule; in APIArch history-rebate tasks, good seeds stored the correct spendable-funds rule after probing the environment, while other seeds missed that step and stored a wrong rule.
- Noise content does reach later context — with file memory the exact noise-specific line was read at the next core task on 64% of PolicyDesk boundaries and 22% of APIArch boundaries, and with Mem0 noise-specific notes were retrieved on 2% of PolicyDesk and 7% of APIArch core prompts — yet the authors found “no instance in which this content caused a core-task failure.”
- Despite multiple compactions in all ICL cross-task runs, there is “no systematic decline in task pass rate towards the end of the stream”; the authors caution this indicates robustness under the evaluated, controlled conditions “rather than establishing robustness in real-world deployments.”

---
## Opening table fragment

The chunk opens mid-table, with column headers lost in extraction. The rows as extracted are:

| Model | Values as extracted |
|---|---|
| DeepSeek-V4.1-Flash-1017 | +37 _._ 83 (3/3) +11 _._ 59 (3/3) _−_ 26 _._ 24 (0/3) |
| GPT-6.1-Sol | +2 _._ 12 (3/3) +12 _._ 25 (3/3) +10 _._ 13 (3/3) |
| Claude-Sonnet-5.5 | +2 _._ 12 (1/3) +1 _._ 69 (1/3) _−_ 0 _._ 43 (1/3) |
| GPT-6-Luna | +3 _._ 81 (2/3) +0 _._ 96 (3/3) _−_ 2 _._ 85 (1/3) |
| Claude-Haiku-5.5 | +16 _._ 96 (2/3) +9 _._ 26 (3/3) _−_ 7 _._ 70 (1/3) |
| Qwen-3.8-27B | +6 _._ 31 (1/3) _−_ 2 _._ 15 (0/3) _−_ 8 _._ 46 (2/3) |
| Nemotron-3.5-Super-VL | +23 _._ 59 (3/3) +29 _._ 84 (3/3) +6 _._ 25 (3/3) |

The chunk also contains a truncated sentence ending “…memory content than GPT-6.1-Sol, except when using its native harness, Claude Code, suggesting that Claude Code encourages more extensive memory writes.” The subject of that sentence is missing from the chunk.

## Figure 11 — Memory store size growth

> “Figure 11 _|_ Memory store size growth against the task position. File store and Mem0 are compared against each model’s native harness.”

The extracted axes are task position 0–400 for DABStep, 0–1000 for PolicyDesk, and 0–500 for APIArch.

![Figure 11, first panel: memory store size growth against task position](images/source-p28-1.png)
![Figure 11, second panel: memory store size growth against task position](images/source-p28-2.png)
![Figure 11, third panel: memory store size growth against task position](images/source-p28-3.png)

## D.1.2 Cross-attempt runs

> “We provide detailed token usage statistics for SBV-Hard and SWE-Marathon runs in Figure 12 and Figure 13 respectively.”

> “For more capable models, such as GPT-6-Astra and Claude-Opus-5.5, external file store memory matches the accuracy of native ICL, but falls short for less capable models. GPT-6-Astra uses external file store memory particularly effectively, matching the accuracy of the corresponding ICL arm while consuming less than one-third as many tokens.”

### SBV-Hard token usage (Figure 12)

Figure 12 plots token usage versus task pass rates for SBV-Hard tasks. Each marker is one attempt (1–10 per task); total tokens are input including cache plus output, stopped at first pass. The annotated texts indicate the average total tokens one task consumed over all 10 attempts. Arms shown include File store + binary feedback, ICL + binary feedback, and Best-of-N (no memory), with oracle-feedback variants also labelled in the figure legend text extracted in the chunk. Much of Figure 12’s per-panel annotation is garbled in the text extraction, so only the caption-level definitions above are reproduced here.

> “Figure 12 _|_ Token usage versus task pass rates for SBV-Hard tasks. The annotated texts indicate average total tokens one task consumed (all 10 attempts).”

### SWE-Marathon token usage (Figure 13 and Table 9)

> “Figure 13 _|_ SWE-Marathon pass rates versus total token consumption (a curve to the upper and left corner is ideal). The exact token usage is in Table 9.”

![Figure 13, SWE-Marathon pass rates versus total token consumption](images/source-p29-1.png)

Table 9 caption, verbatim in substance: “SWE-Marathon token usage per arm (in millions of tokens): mean cumulative total tokens per task (millions; input including cache, plus output) after the full 10-attempt budget, with tokens counted only up to each task’s first pass. Pass rate at attempt 10 in parentheses. Averages are over the 15 tasks; tasks not launched count as zero tokens.”

| Model | File store + oracle | File store + binary | ICL + oracle | ICL + binary | Best-of-N |
|---|---|---|---|---|---|
| GPT-6-Luna | 630 (26.7%) | 1,208 (6.7%) | 1,111 (26.7%) | 1,103 (20.0%) | 1,098 (6.7%) |
| GPT-6.1-Sol | 54 (73.3%) | 92 (46.7%) | 56 (80.0%) | 67 (53.3%) | 49 (60.0%) |
| GPT-6-Astra | 48 (80.0%) | 246 (46.7%) | 178 (80.0%) | 439 (53.3%) | 56 (46.7%) |
| Claude-Haiku-5.5 | 254 (53.3%) | 226 (26.7%) | 359 (60.0%) | 334 (33.3%) | 391 (53.3%) |
| Claude-Sonnet-5.5 | 227 (80.0%) | 164 (46.7%) | 474 (86.7%) | 478 (40.0%) | 551 (53.3%) |
| Claude-Opus-5.5 | 203 (93.3%) | 396 (60.0%) | 200 (93.3%) | 481 (46.7%) | 527 (53.3%) |

## D.2 More analysis on the results

### D.2.1 Case studies on seed variance

Beyond retrieving stale rules, another major failure mode is trusting memory notes without revalidating them, either against the task environment or by reasoning about validity before re-use. Agents sometimes overlook available rules, derive an incorrect procedure, and store it in memory, then reuse that procedure in later tasks without checking its validity.

- **DABStep total fees (Table 10, Figure 14):** the task definition calls for summing all matching items. The reference sums all matching rules, “which is the most literal reading of ’total fees’.” Some runs instead took the mean or first match, stored that aggregation rule, and reused it without reconsidering whether it aligned with the task. Table 10 is headed “DABStep _total_ _fees_ (45 tasks): pass rate per seed and the cause of the variance,” but its per-seed table body is not present in the chunk extraction.
- **APIArch history rebate (Figure 15, Table 12):** a good seed stored the correct spendable-funds rule after probing the task environment, while some seeds missed this step and stored a wrong rule for re-use. Figure 15 shows the Claude Sonnet 5.5 APIArch history-rebate stream (n=88 tasks, stream order), composed of composition (2–4 skills/task), workflow (4–6 skills/task), and capstone (6–8 skills/task) tasks, each giving the agent 8 orders to pay a rebate for through the platform’s HTTP API; the authors state they “have not observed task performance degradation due to the need of compositing more skills.”

![Figure 14, seed variance across arms on two DABStep template families](images/source-p30-1.png)

> “Figure 14 _|_ Seed variance across different arms on two template families of DABStep. The cause of seed variance is presented in Table 10 and 11.”

The Figure 14 families are “Total fees (merchant, day/month) (n=45 tasks, stream order)” and “Applicable fee IDs (merchant) (n=45 tasks, stream order),” each marked pass / fail / no verdict.

### Noise notes get retrieved but do not cause a task failure

Both PolicyDesk and APIArch include 100 noise tasks in the task stream. In PolicyDesk these are interruptions that explicitly change no company policy and forbid operational writes. In APIArch they are routine renaming and input-correction tasks, plus one-off and temporary entitlement overrides that apply to a single run only.

Retrieval rates for noise content in later context:

| Memory type | PolicyDesk | APIArch |
|---|---|---|
| File memory: exact noise-specific line read at next core task | 64% of boundaries | 22% of boundaries |
| Mem0: noise-specific notes retrieved on core prompts | 2% of core prompts | 7% of core prompts |
| Sampled ICL histories | noise signatures at nearly every probe | — |

Despite this retrieval, the authors found no instance in which the noise content caused a core-task failure.

### D.2.2 On compaction

**No clear degradation associated with compaction.** All ICL runs in the cross-task setting undergo multiple compactions, yet no systematic decline in task pass rate towards the end of the stream was observed (Figure 16). The authors note this is consistent with Salle et al. (2026) and Belcak et al. (2026), who find compaction largely preserves task precision on current benchmarks.

The caveat is explicit: the evaluated environments are controlled and “may not capture the clutter and complexity of real-world workspaces,” and compaction-related degradation was the most frequently reported failure mode in the authors’ user survey (Figure 2). Hence the result indicates robustness to repeated compaction under the evaluated conditions, rather than establishing robustness in real-world deployments.

The same check is made on SWE-Marathon, described as the longest cross-attempt task suite, where compactions are frequent particularly in the ICL arm: “ICL with oracle feedback performs on par with File store memory with oracle feedback, which is strong evidence that compaction does not hurt performance.” The chunk ends mid-figure on “SWE-Marathon v1.1: compactions per model and arm,” so the per-model compaction counts are not present.

> “Figure 16 _|_ Streaming task pass rates with ICL arm versus control arm. ICL arms trigger many compactions, yet we have not noticed a decrease in task pass rate relative to the control arm towards the end of the task stream. All models use their max context length.”

**Covers:** Appendix D.1.2 “Cross-attempt runs” through D.2.2 “On compaction” (chunk pp. 28–32), including Figures 11–16 and Tables 9–10; the opening table fragment and the closing SWE-Marathon compaction figure are truncated in the chunk.
