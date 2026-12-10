> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Component Experiments: Subagents, Tool Set, and Tool-Output Handling
**In one sentence:** Controlled one-component changes to Codex and Claude Code shift cost substantially — the 2,000-token tool-output cap cuts cost 14% with Sol and 26% with Luna while aggressive early compaction raises cost 1.47–1.70× and lowers success — yet no tool-output variant yields a statistically detectable success-rate gain.
## Key points
- Figure 7 studies modify one Codex component per column while holding the rest of Codex and reasoning effort fixed, repeating each task three to seven times, with arrows showing the shift from unmodified Codex and thin lines showing 95% intervals of each variant's change from Codex.
- Tool-output handling is tested three ways on the 30 TB2 tasks: Lowfat command-specific output filters (zdk, 2026), a Pi-style preview keeping 2,000 lines or 50 KiB and saving the full output to a file, and a tool-output cap keeping 2,000 tokens of each output.
- Lowfat changes only 3 of 3,451 tool outputs because most commands are compound or dynamic and its filters skip them; the preview shortens 18 outputs in 15 of the 179 runs with logs.
- Neither Lowfat nor the preview changes cost by more than 6% with Sol; with Luna the preview costs 24% less (95% interval −35% to −7%) but shortens outputs in only 10 of 89 logged runs, so the saving is not attributed to truncation, and its cost difference from Lowfat is not statistically detectable.
- The cap shortens outputs in 107 of 180 runs and reduces cost by 26% with Luna (−36% to −12%) and by 14% with Sol (−21% to −6%), with fewer tool-output tokens per call accounting for most of the saving, and no variant changes either model's success rate by a statistically detectable amount.
- Compaction rarely triggers on short tasks — only 1 of 2,160 SWE-bench Lite runs and 2 of 2,160 TB2 runs compact versus 28% of TB4 runs — but lowering Claude Code's threshold from 167K to 100.8K or 64.8K tokens (Opus 5.5, 15 TB4 tasks) makes runs take about 1.6× as long, raises cost 1.47–1.70×, and lowers success 13–24%, while never compacting (1M-token window) has no statistically detectable effect.
- At harness level the extra cost comes from instructions, unused tool definitions, accumulated context re-sent on every call, and subagent calls; the median harness tax is 1.33× (up to 5.1×) at similar success rates, and a single component change can increase cost by up to 24× without a statistically detectable gain in success rate.
---
**Covers:** chunk 03-subagent-delegation-tool-set-tool-output-handlin (Figure 7 caption; §§8.3–8.4, 9–11)

## Figure 7 — controlled component studies in Codex
**Covers:** Figure 7 caption and garbled Figure 7 table parse

> "_Figure 7._ Controlled component studies in Codex, with one component per column. Each study modifies a single component while holding the rest of Codex and reasoning effort fixed, repeating each task three to seven times to capture run-to-run variance (full setups in Appendix D). Modifying one component can substantially shift cost, while no change in success rate is statistically detectable. Arrows show the shift from unmodified Codex (panels (a), (c), and (g) share one Codex baseline), and thin lines show 95% intervals of each variant's change from Codex. In (b), only unmodified Codex enables web search, and the hollow marker counts three passes that fetched benchmark files as failures. Pi is shown for reference from Section 4 (max effort on TB4). Appendix B.3 reports full intervals (Table 31) and additional settings (Figure 16)."

- The chunk's Figure 7 table parse is garbled (repeated fragments such as `(a) TB2, GPT-5.6 Sol`, `(b) TB-Science, GPT-5.6 Sol`, `(c) TB2, GPT-5.6 Sol`, `(d) TB4, GPT-5.6 Sol`, `(e) TB2, GPT-5.6 Sol`, `(f) TB2, GPT-5.6 Luna`, `(g) TB2, GPT-5.6 Sol`, `(h) TB2, GPT-5.6 Luna`, variant labels `Subagents enabled`, `Pi4`, `Native4`, `Lowfat`, `Preview`, `Cap`, `Concise`, and values including `3.0× −3.3%`, `−22% 0.0%`, `−21% −7.6%`, `−5% −2.2%`, `−3% −1.1%`, `−14% −5.6%`, `+2% +5.0%`, `−24%`, `−3.3%`, `14.2× +4.4%`); only the caption above is quoted as a reliable claim.
- No `../images/*.png` file reference is present in this chunk body, so no figure is embedded.

## 8.3 Tool-Output Handling
**Covers:** §8.3 (30 TB2 tasks; Figure 7e–f)

> "Since every tool output stays in the context until compaction and is billed again with each later call (Section 6.2), we test how cost and success rate change when Codex keeps less of each output."

- Three shortenings on the 30 TB2 tasks of Section 3 (Figure 7e–f): "Lowfat applies command-specific output filters (zdk, 2026), the Pi-style preview keeps 2,000 lines or 50 KiB and saves the full output to a file, and the _tool-output cap_ keeps 2,000 tokens of each output (Appendix D.4)."
- "Lowfat and the preview rarely change a tool output, while the cap lowers the cost with both models."
- "Lowfat changes 3 of 3,451 tool outputs because most of the agent's commands are compound or dynamic, and its filters skip them."
- "The preview shortens 18 outputs in 15 of the 179 runs with logs (Appendix D.5)."
- "Neither Lowfat nor the preview changes cost by more than 6% with Sol."
- "With Luna, the preview costs 24% less (95% interval _−_ 35% to _−_ 7%), but it shortens outputs in only 10 of 89 logged runs, so we do not attribute the saving to output truncation."
- "Its cost difference from Lowfat, which changes almost no outputs, is not statistically detectable."
- "The cap shortens outputs in 107 of 180 runs and reduces the cost by 26% with Luna ( _−_ 36% to _−_ 12%) and by 14% with Sol ( _−_ 21% to _−_ 6%)."
- "No variant changes either model's success rate by a statistically detectable amount."
- "With both models, fewer tool-output tokens per call account for most of the cap's saving (Appendix B.3.6)."
- "Tool outputs are only part of the accumulated context (Section 6.2), so policies that trim earlier context, such as masking old tool outputs or summarizing prior turns (Lindenbauer et al., 2025), target more of the cost."

## 8.4 Compaction
**Covers:** §8.4 (Claude Code threshold experiment; Figure 18 in Appendix B.3.7)

> "Compaction rarely triggers on short tasks. Only 1 of 2,160 SWE-bench Lite runs and 2 of 2,160 TB2 runs compact, compared with 28% of TB4 runs (Appendix B.3.7)."

- "To study its effect, we make Claude Code compact more often by lowering its threshold from 167K to 100.8K or 64.8K tokens, with Opus 5.5 on 15 TB4 tasks (Figure 18 in Appendix B.3.7)."
- "We observe that compacting earlier makes runs take about 1.6 _×_ as long, a statistically detectable change at both thresholds."
- "It also increases the cost by 1.47–1.70 _×_ (statistically detectable at 100.8K) and lowers the success rate by 13–24% (statistically detectable at 64.8K)."
- "In contrast, never compacting (using a 1M-token window) has no statistically detectable effect on wall time (28% shorter on average), cost, or success rate."

## 9 Discussion
**Covers:** §§9.1–9.3

### 9.1 Does the Harness Matter?
- "The harness matters most for cost, though on some long tasks it also changes whether runs succeed (Observations 1 and 7)."
- "If the model is the CPU of a coding agent, the harness is its operating system. It runs on top of the model and provides the system-call interface (the tool set), manages memory (the context), monitors execution (tool timeouts), and runs processes (subagents)."
- "Tool outputs, for example, raise a system interface design question that goes beyond context management or prompt engineering, because the harness decides how much of each output the model sees and how long later calls keep paying for it."
- "Only the harness can stop a hung command, since the model is not called while a blocking command runs."
- "Likewise, a subagent knows only what the main agent passes to it, unless the harness forks the parent's conversation (Codex's default for GPT5.6 Sol)."
- "These results raise a key research question for the community: what should a harness leave to the model, and what is core to the harness system?"
- "Researchers can study this question in open-source harnesses such as Codex and Pi, because models can perform competitively outside their provider's harness (Section 5)."

### 9.2 General vs. Workload-Tuned Harnesses
- "Recent work builds harnesses for one domain or even one benchmark (e.g., Qin et al., 2026), and self-improving harnesses learn from past runs (Robeyns et al., 2025; Zhang et al., 2026a; Wei et al., 2026; Sen, 2026)."
- "General-purpose coding harnesses should instead prioritize cost efficiency and reliability, since models are already extensively trained for coding and the harness changes success rates little."
- "Harness research can thus pursue two directions: defining what the core architecture of a harness should be for all tasks, or specializing harness design for particular domains or tasks."

### 9.3 Limitations
- "All four benchmarks are public, so models may have seen their tasks in training, which could hide differences between harnesses."
- "We do not measure user experience, safety, or real user sessions, where interactive features may justify their cost (Wu et al., 2026)."
- "Running these evaluations is expensive and compute-intensive, so our full evaluation focuses on three general-purpose harnesses (plus Cursor CLI on a subset of pairs)."

## 10 Related Work
**Covers:** §10 (harness evaluation; harness components; agent workloads and cost)

- "Prior and concurrent studies comparing the same model across harnesses similarly find that cost varies far more than success rate (Vats & Golev, 2026; Chu et al., 2026; Gaba et al., 2026; Liu & Han, 2026; Weinberger & Hozez, 2026), success depends mainly on the model (Bandel et al., 2026; Mehtiyev & Assunção, 2026), and a provider's harness shows no clear average advantage over a neutral one (Arjmandi, 2026)."
- Component findings cited: "Masking old tool outputs halves cost relative to keeping them and matches the success rate of LLM summarization (Lindenbauer et al., 2025)"; "Restricting Claude Code or Codex to fewer tools leaves success rates about the same (Yang et al., 2026; Liu & Han, 2026)"; "repository context files raise cost by over 20% on average without generally raising success rates (Gloaguen et al., 2026)."
- "Fan et al. (2026) vary planning, the tool set, and context management in their own lightweight harness, where models fluent in bash work well with bash alone at much lower cost."
- Positioning claim: "We instead modify five components of production harnesses one at a time, including subagents, which prior component studies omit."
- Beyond end-to-end outcomes: "Beyond evaluating eight models across Claude Code, Codex CLI, and Pi on four benchmarks ( _RQ1_ _RQ2_ ), we trace where the harness tax comes from ( _RQ3_ ), analyze when a harness changes the success rate ( _RQ4_ ), and isolate individual components in controlled experiments ( _RQ5_ )."
- Cost attribution: "We go further by attributing per-call cost to specific harness components, such as unused tool definitions and subagent calls, across tasks ranging from minutes to hours."

## 11 Conclusion
**Covers:** §11

> "We present the first systematic study of how production coding-agent harnesses and their individual components affect cost and success rate across eight models, three harnesses, and four benchmarks."

- "Our results show that while the model largely determines what an agent can solve, the harness can change run cost severalfold, with a median harness tax of 1.33 _×_ (and up to 5.1 _×_ ) at _similar_ success rates."
- "Evaluations that report only success rates miss these cost differences."
- "A simple four-tool harness like Pi reaches the cost–success Pareto frontier on every benchmark, and models achieve competitive success rates outside their provider's harness, often at lower end-to-end cost."
- "At harness level, most of this extra cost comes from instructions, unused tool definitions, accumulated context re-sent on every call, and subagent calls."
- "On long tasks where success rates do differ, part of the gap comes from system-level features that the model cannot provide on its own, such as resizing large images or timing out hung commands."
- "We also run controlled experiments on five components (subagents, the tool set, tool-output handling, and tool descriptions in Codex, and compaction in Claude Code) and find that extra harness complexity rarely improves the success rate."
- "A single change can increase cost by up to 24 _×_ without a statistically detectable gain in success rate, and aggressive compaction can even lower it."
