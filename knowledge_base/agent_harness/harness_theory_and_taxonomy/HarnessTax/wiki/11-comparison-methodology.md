[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Comparison Methodology: Included Runs, Call Roles, and Controlled-Study Setup
**In one sentence:** Every comparison uses all runs with per-call records and pairs means across those runs, with call roles taken from each harness's own records and controlled studies that change one harness component at a time on matched tasks.
## Key points
- Included runs: on SWE-bench Lite every comparison uses all 90 runs of each model–harness pair (matching Section 4); on TB4 it uses one run per task across all 63 tasks with paired comparisons on tasks where both runs have per-call records; TB2 enters only analyses that do not require tool definitions, such as tool-output re-sending (Table 30) and when accumulated context overtakes the prefix (Table 29).
- Call roles come from the harness's own records because a request sharing a prefix with an earlier one can come from compaction rather than a new subagent; Claude Code records each call's role directly, Pi has no subagent tool so all non-compaction calls are main-agent turns, and unmodified Codex starts subagents in only 4 of 1,937 runs (Sol and Luna start none in 243 runs each).
- Prefix vs accumulated-context scaling: the first _n_ calls send _n·p + h·(k−1)_ summed over calls, so the prefix share falls as runs grow, and in dollars the accumulated context overtakes the prefix sooner because new context costs full input price (or 1.25× input at cache-write rate) while the re-sent prefix is mostly cache reads at a tenth of input price or less — 79–97% of SWE-bench Lite input tokens are cache reads (90–97% in every pair except Pi with Opus 5.5), yet input still accounts for 54–83% of total cost.
- Crossover is defined per run by summing call-by-call input cost of prefix vs accumulated context (including compaction input), and the pair-level crossover call is the first call at which accumulated-context cost exceeds prefix cost pooled across all runs with at least that many calls, stopping once fewer than five runs remain.
- Controlled studies change one harness component, keep everything else fixed, and compare variant vs unmodified harness on the same tasks: four Codex studies (delegation, tool set, tool descriptions, tool-output handling) plus one Claude Code compaction-timing study, all in Codex 0.146.0 at high effort with GPT-5.6 Sol and Luna except the delegation study which runs Sol only.
- Task selection and repetitions are fixed before running: 15 tasks per benchmark for delegation/tool-set/tool-description studies (SWE-bench Lite and TB2 lowest pass rate strictly between 0% and 80%; TB4 five tasks from each of 0–15%, 15–35%, 35–80% bands), 3 runs per task generally vs 4–7 runs per task where a run costs about a dollar or less, with Holm correction within each study's family and 20,000 task-bootstrap draws for intervals.
- Tool-output activation is sparse except the cap: the 2,000-token cap truncates 576 outputs across 107 of 180 runs (59 of 90 Luna, 48 of 90 Sol) with no full output recoverable; Pi-style preview truncates 18 outputs across 15 of 180 runs (10 of 89 Luna runs with output records, 5 of 90 Sol) with one saved-file read; Lowfat modifies only 3 of 3,451 outputs across 1 of 89 eligible Luna runs and 2 of 89 Sol runs.
- Compaction-threshold study runs Claude Code 2.1.280 with Opus 5.5 at max effort on 15 TB4 tasks (10 whose Section 4 run compacted, 5 whose did not; all 165 runs count): default ~167K tokens (2 runs/task), 100.8K/64.8K via CLAUDE_AUTOCOMPACT_PCT_OVERRIDE 56/36 (3 runs/task each), and 1M-window claude-opus-5-5[1m] with ~967K nominal threshold no run reaches (3 runs/task).
---
**Covers:** chunk 11-included-runs-every-comparison-uses-all (Included runs through E.1 Scope and Inspection Protocol; Appendices C.2–C.3, D–D.7, E start; Figures 19–22)

## Included runs
Verbatim: "**Included runs.** Every comparison uses all runs with percall records, and each pair's mean averages across its runs."

- "On SWE-bench Lite, we use all 90 runs of each model–harness pair, matching Section 4."
- "TB2 enters only analyses that do not require tool definitions, such as how often tool outputs are re-sent (Table 30) and when the accumulated context overtakes the prefix (Table 29)."
- "On TB4, we use one run per task across all 63 tasks, and paired comparisons use the tasks where both runs have per-call records."

## C.2 Call-role classification
"Each model call has one of three roles: a main-agent turn, a subagent call, or an auxiliary call, such as a session-title or compaction request."

- "Figures 5 and 12 plot Pi's compaction calls separately from other auxiliary calls, whereas Claude Code's compaction requests count as auxiliary (see below)."
- "Claude Code records each call's role directly. Its output tags every subagent message with the tool call that started the subagent, and its session logs store each subagent's transcript in a separate file. We match each call to these records, and calls absent from them (mostly session-title and compaction requests) count as auxiliary."
- "Pi has no subagent tool, so all of its non-compaction calls are main-agent turns."
- "Codex's records name the thread of each request, and its rollouts mark any agents it spawns. By default, Codex restricts subagents to explicit user requests, and they appear in only four runs."
- "We take each call's role from the harness's own records, because a request that shares a prefix with an earlier one can come from a compaction rather than a new subagent."
- "Total calls, cost per call, run cost, cost by part, and exposure do not depend on call roles."
- _Figure 19_ caption (verbatim): "How often the main agent compacts its accumulated context in our runs. (a) TB4, every run with call records on Section 4's 63 tasks. (b) TB-Science, one run per task."

## C.3 Prefix and accumulated-context cost scaling
**Token and dollar scaling.** "If the prefix has _p_ tokens and each call adds _h_ tokens to the accumulated context," the first _n_ calls send the sum over calls of _p + h·(k−1)_, "so the prefix's share of the input falls as the run grows."

- "In dollars, the accumulated context overtakes the prefix sooner than in tokens. Newly added context costs the full input price (or the cache-write price of 1.25× input), whereas the re-sent prefix is mostly read from cache at a tenth of the input price or less (Table 41)."
- "Although 79–97% of SWE-bench Lite input tokens are cache reads (90–97% in every pair except Pi with Opus 5.5), input still accounts for 54–83% of total cost."

**Crossover call definition.** "For each run, we sum call by call the input cost of the prefix and of the accumulated context (including compaction input), split as in Appendix C.1."

- "A run _passes_ the crossover if, by its final call, its accumulated context costs more than its prefix."
- "For a model–harness pair on one benchmark, the _crossover call_ is the first call at which the total cost of the accumulated context exceeds that of the prefix across all runs with at least that many calls (stopping once fewer than five runs remain; results in Appendix B.2.6)."
- "Pooling across runs prevents a few runs with large early tool outputs from setting the crossover within the first few calls."
- _Figure 20_ caption (verbatim): "Main-agent context at each model call in one run per compaction setting (Claude Code with Opus 5.5 on the TB4 task sglang-qwen-burst, showing the median-cost run of each setting). At lower thresholds, the context fills again soon after each compaction, whereas with the 1M-token window it grows to about 670K tokens without compacting. Each drop marks a compaction, and the dashed line marks the threshold. Each strip uses its own vertical scale."

## D Controlled-study experiment setup
"Each controlled study changes one component of a harness, keeps everything else fixed, and compares the variant with the unmodified harness on the same tasks: four studies modify Codex, and one changes when Claude Code compacts its accumulated context (Appendix D.7). Appendix B.3 reports every result and confidence interval."

**Setup.**

- "The four Codex studies modify delegation instructions (Appendix D.1), the tool set (Appendix D.2), tool descriptions (Appendix D.3), and tool-output handling (Appendices D.4 and D.5)."
- "All four run Codex 0.146.0 (referred to simply as 'Codex' in Section 8) at high effort with GPT-5.6 Sol and Luna, except the delegation study, which runs Sol only (at high effort on TB2 and at max effort on SWE-bench Lite, TB2, and TB-Science)."
- "At max effort, the delegation study runs Codex with a small patch that applies Claude Code's subagent defaults (Appendix D.1)."
- Task selection (verbatim basis): "On SWE-bench Lite, TB2, and TB4, the delegation, tool-set, and tool-description studies evaluate 15 tasks per benchmark, selected before any controlled-study run by their mean pass rate across the model–harness pairs in our runs. On SWE-bench Lite and TB2, we select the tasks with the lowest pass rate strictly between 0% and 80%. On TB4, we draw five tasks at random from each of three pass-rate bands (above 0% and below 15%, 15–35%, and 35–80%)."
- "On TB-Science, the delegation study takes the first 15 tasks in a fixed order that ranks tasks by how many of Codex's three unmodified runs with Sol are valid and breaks ties at random, with no filter on pass rate or cost."
- "The tool-output study uses the 30 TB2 tasks of Section 3."
- "Tests follow Appendix G.3, with Holm correction within the family of comparisons specified for each study below; a run whose verifier does not finish within its 900-second time limit counts as a failure."
- Repetitions: "Where a run costs about a dollar or less (TB2 at high effort), we run each task four to seven times for subagents, the tool sets with Sol, and the concise descriptions to narrow the confidence intervals. Every other Codex setting runs three times per task."
- Shared controls: "With Sol, four variants (subagents enabled at high effort, concise descriptions, Pi4, and Native4) run four times per task and share one set of unmodified Codex runs."
- "Each tool set also runs three times per task compared with its own Codex runs, giving seven runs per task in total (Appendix D.2). With Luna, the concise descriptions run four times per task compared with their own unmodified Codex runs."
- Correction scope: "For subagents and concise descriptions with Sol, we apply Holm correction across the four variants that share one set of unmodified Codex runs. We correct Pi4's and Native4's estimates across all seven runs per task within the twelve tool-set comparisons (Appendix D.2). Because the concise descriptions with Luna have their own control, their tests stand alone."

## D.1 Subagent delegation
**Default delegation policy.** "In Codex 0.146.0, Sol uses the version-2 multi-agent tools. Without a custom policy, only the ultra effort level adds instructions that let the model start subagents on its own. Every other level adds instructions that allow a subagent only when the user or a project instruction file explicitly asks for one."

- "In this version, ultra requests the same API reasoning effort as max, so ultra differs from max only in the delegation instructions."
- "Our other runs confirm that unmodified Codex almost never delegates: across 1,937 runs of unmodified Codex spanning eight models, only four start subagents (two with Claude Sonnet 4.6 on TB2, and one each with Claude Fable 5 and Claude Sonnet 4.6 on TB4), and Sol and Luna start none in 243 runs each."
- "A separate 1,080-run comparison with Luna and Sol on SWE-bench Lite, TB2, and TB4 disables subagents or applies Claude Code's subagent settings, comparing each configuration with its own unmodified Codex runs. Neither configuration starts a subagent."

**Control and variant setup.** "Both configurations run Codex 0.146.0 with Sol in two effort settings."

- "At high effort, the control and variant differ in a single configuration value (the delegation instructions), while keeping unmodified Codex's tools, subagent limits, and effort."
- "At max effort, both configurations also apply Claude Code 2.1.224's local subagent defaults through a small patch to Codex 0.146.0 (included in our data release): up to 20 concurrent subagents excluding the main agent, depth three, a fresh conversation for each subagent, and the parent's model and effort for every subagent."
- "The control keeps Codex's explicit-request-only instructions, whereas the subagent-enabled variant replaces that instruction block throughout the agent tree with the delegation instructions Codex uses at ultra, leaving the rest of the system prompt unchanged."
- "At max effort, each configuration runs the 15 SWE-bench Lite and 15 TB2 tasks of the tool-set study three times, with Holm correction across the two benchmarks."
- "At high effort, each configuration runs the 15 TB2 tasks four times, corrected alongside the other variants that share its Codex runs (above), while the TB-Science comparison stands alone."
- "On TB-Science, the subagent-enabled variant runs 15 tasks three times at max effort (with native web search disabled), compared with three unmodified Codex runs per task, one of which Section 4 reports."
- "Run cost sums every model call across the main agent and all subagents in the agent tree, priced as in Appendix G.2, and each cost ratio divides the variant's mean cost per run by the control's."
- "We do not evaluate Luna because Codex 0.146.0 defers Luna's spawn tool and omits it from Luna's initial tool list, so testing delegation with Luna would also require changing tool exposure."

## D.2 Tool-set variants (Pi4 and Native4)
**Tool execution and variants.** "In our unmodified GPT-5.6 Codex configuration, the model invokes tools from JavaScript submitted to the exec tool (code mode), where a single call can invoke several tools (Figure 21); Codex also exposes a few tools directly, such as request_user_input and, with Sol, the subagent-spawning tools."

- "Both four-tool variants replace Codex's tool set while keeping the rest of Codex unchanged, so neither can start subagents."
- "Native4 exposes four Codex tools directly (exec_command, write_stdin, apply_patch, and view_image) without code mode."
- "Pi4 instead routes direct calls to Pi 0.73.1's read, bash, edit, and write, bringing Pi's tool behavior (including each tool's output selection) without Pi's agent loop."

![Tool execution paths in unmodified Codex and the two four-tool variants](images/source-p50-1.png)

_Figure 21_ caption (verbatim): "Tool execution paths in unmodified Codex and the two four-tool variants. Native4 and Pi4 skip Codex's code-mode execution, and Pi4 also replaces the tool implementations. All three paths retain the Codex controller. (a) Tool results become input to later model requests. (b) The unmodified nested-tool path and the two replacements, which can format results differently." Plus note: "Unmodified Codex also exposes model-dependent direct tools." And panel labels: "(a) Shared execution loop" / "(b) Tool-call paths inside the Codex controller" / "Unmodified".

**Runs and controls.** "Each of the two tool-set studies contains 540 scored runs in Codex 0.146.0: 15 tasks per benchmark, two models, two conditions, and three repetitions."

- "We pair each variant with its own unmodified Codex runs and apply Holm correction across the twelve comparisons (two tool sets, three benchmarks, and two models)."
- "Figure 7c–d and Figure 16c–d compare each variant against its own unmodified Codex runs at high effort. Each panel plots one Codex baseline point and places each variant at that point shifted by its own change."
- "On TB2 with Sol, this baseline point is the one shared by Figure 7a and g. On TB4, it is the mean of both studies' Codex runs, and on TB2 with Luna, it matches the Codex point of Figure 7h on the same tasks and effort."
- "Native Pi points from Section 4 on the same 15 tasks (using the subscription login on TB2 and max effort on TB4) are plotted for reference only."
- Weighting: "On TB2 with Sol, each variant runs seven times per task across two batches, each paired with its own unmodified Codex runs: three runs per task against the tool-set study's three, and four against the four shared with the subagent and concise-description studies. We compute each variant's change within each batch, average the two changes with weights three and four (averaging cost ratios on the log scale), and apply exact sign-flip tests across tasks to this weighted average."
- "Figure 7c, Table 31, and the twelve tool-set comparisons report this weighted estimate, while the pooled success-rate analysis (Appendix B.3.2) enters the two batches separately."
- "Intervals come from 20,000 task-bootstrap draws that keep all repetitions and both conditions of a task together."

## D.3 Concise tool descriptions
**Design.** "The concise variant shortens only the text of Codex's tool descriptions, leaving tool names, parameter schemas, JSON structure, tool order, grammars, and handlers unchanged."

- Verbatim example: "'The apply_patch tool can be used to edit files. This is a FREEFORM tool, so do not wrap the patch in JSON.' becomes 'Edit files with a raw patch; do not wrap it in JSON.'"
- "With either model, the first call of every concise run carries 492 fewer input tokens than Codex's, equal to 5% of Sol's first-call input and 6% of Luna's (7,775 tokens on average)."
- Comprehension check: "Sol answers 39 questions about the tools from the descriptions alone, three times each, and gets all 117 answers right on both the concise text and Codex's original descriptions."

**Analysis.** "For both cost and success rate, we average each configuration's four runs within a task and weight the 15 tasks equally. Intervals come from 20,000 task-bootstrap draws, and tests are exact sign-flip tests across tasks."

## D.4 Tool-output handling variants
"All three tool-output variants modify only the formatted tool result returned to the model, never the command the model invokes."

- "By default, Codex keeps the head and tail of each tool output (about 10,000 tokens with GPT-5.6 models) before sending it to the model (Figure 22)."
- "The tool-output cap keeps the head and tail of each output within 2,000 tokens, discarding the middle irrecoverably."
- "Lowfat applies command-specific filters before Codex's own handling and passes all other outputs through unchanged."
- "The Pi-style preview keeps the head and tail within 2,000 lines and 50 KiB while saving the full output to a file that the agent can page through; unlike Pi (whose shell tool keeps the tail and whose read tool keeps the head), preview retains both ends so it isolates output policy within Codex rather than reproducing Pi."

## D.5 Tool-output experimental setup and activation
"We compare all three tool-output variants with the unmodified Codex runs paired with the cap, because Codex under a different access and web-search setup can differ in cost by roughly as much as the variants themselves (by 22.5% with Sol; with Luna, 95% interval −27% to +29%)."

**Controls and run configuration.** "The study schedules 180 runs per configuration (30 TB2 tasks, two models, and three repetitions), all routed through the API gateway without web search."

- "Every scheduled run in every configuration is scored and priced, so the shared comparison includes all 180 runs per configuration (90 per model), matched by task, model, and repetition for both cost and task success."
- "Apart from the filtered outputs, the Lowfat integration makes no change visible to the model."

**Truncation and filter activation.**

- "Across its 180 runs, the tool-output cap truncates 576 outputs across 107 runs (59 of 90 with Luna and 48 of 90 with Sol), and no full output is recoverable."
- "The Pi-style preview truncates 18 outputs across 15 of 180 runs (10 of 89 Luna runs with output records and 5 of 90 Sol runs), all exceeding 50 KiB, and agents read a saved file once."
- "Lowfat modifies only 3 of 3,451 outputs across 1 of 89 eligible Luna runs and 2 of 89 Sol runs: of its 3,451 filter checks, 2,092 encounter compound or dynamic commands, 886 encounter incomplete outputs, and 313 encounter unsuccessful commands, all of which its filters skip."

![Tool-output handling pipeline in unmodified Codex and the three modified variants](images/source-p51-1.png)

_Figure 22_ caption (verbatim): "Tool-output handling pipeline in unmodified Codex and the three modified variants. Each row follows a tool result toward the accumulated context and the next model request, with colored stages marking modified handling. The Pi-style file stores the bytes of that result (which may be a single polling segment), and code-mode aggregates can create a separate recoverable preview. Ineligible Lowfat outputs pass through unchanged." Panels: "(a) Unmodified Codex" / "(b) Tool-output cap (2k tokens)" / "(c) Pi-style recoverable preview" / "(d) Lowfat". Notes: "Native formatting includes tool/code-mode budgets; context trimming adds its serialization allowance." / "Pi-style may preview aggregates again; retrieved pages return through the tool-output path."

**Intervals.** "All intervals are 95% task-bootstrap intervals with 20,000 draws that keep a task's repetitions and variants together, recomputing pooled means from the resampled runs."

- "For the same-setup comparisons of Appendix B.3.6 (the cap vs. its paired Codex runs and the preview vs. Lowfat, across two models), we apply Holm correction across the four comparisons for each outcome using exact two-sided sign-flip _p_-values."

## D.6 Five-part cost-difference decomposition
"We decompose the difference in mean cost per run between two configurations into five exact terms: calls per run, tool-output tokens per call, other input tokens per call, the share of input read from the cache, and output tokens."

- "For each configuration we count, per run, the model calls _n_, the input tokens _P_ (cached tokens included), the cached tokens _K_, the output tokens _O_, and the tool-output tokens _T_ among the input."
- "_T_ comes from the per-call split of Section 6 (Appendix C.1): we split each call's input tokens into content classes, and _T_ sums the tool results present in the call, counted on every call that re-sends them."
- Cache share and effective price: "With cache share _h = K/P_, the effective input price is _p = p_fresh − h(p_fresh − p_cache)_, plus 0.25·_p_fresh·W/P_ for the _W_ input tokens billed at the cache-write rate (the cache writes recorded in nine unmodified runs, and all uncached input in every other run, whose records do not separate cache writes; Appendix G.2)."
- "The mean cost per run is then _P̄·p̄ + Ō·p_output_. Writing _P̄ = n̄(t̄ + q̄)_, with _t̄_ and _q̄_ the tool-output and other input tokens per call, the cost difference between two configurations splits into five exact parts via midpoint weights: calls per run, tool-output tokens per call, other input tokens per call, cache share, and output."
- "For the cap and its paired control, we use all 180 pairs, and the split reproduces the cost changes of Section 8.3 (−25.8% and −14.3%)."

## D.7 Compaction threshold
**Setup.** "To test when Claude Code compacts its accumulated context (replacing earlier turns with a summary), Claude Code 2.1.280 runs Opus 5.5 at max effort on 15 TB4 tasks drawn at random with a fixed seed from the 63 TB4 tasks: 10 tasks whose Section 4 run with this harness and model compacted, and 5 whose run did not."

- "Four settings run from one configuration:"
  - "the default, which compacts at about 167K tokens (two runs per task);"
  - "compaction at 100.8K or 64.8K tokens, set with Claude Code's CLAUDE_AUTOCOMPACT_PCT_OVERRIDE at 56 and 36 (three runs per task each);"
  - "the same model with its 1M-token window, claude-opus-5-5[1m], whose nominal threshold of about 967K tokens no run reaches (three runs per task; through the API gateway, Claude Code compacts it only if a request is rejected as too long)."
- "Each threshold applies to the main agent and to its subagents."
- "Web tools are enabled in all four settings (whereas Section 4's TB4 runs disable them), so we compare each setting with the study's own runs at the default threshold."
- "All 165 runs of the design (15 tasks, 11 runs each) count."

**Scoring and statistical analysis.** "Runs stopped by Claude Code's guard against repeated compaction count as failures, whereas a run ended by a refusal keeps the verifier's grade, matching Section 4's TB4 runs (3 of the study's 17 runs in which the main agent's request is refused pass)."

- "A run's cost is Claude Code's reported cost total at the end of the run, which matches its tokens priced as in Table 41 to within 0.15%. Because Claude Code reports a running total after each top-level turn, we take its final reported total."
- "Wall time is the agent's runtime."
- "Every mean weights the 15 tasks equally. Intervals are 95% paired task-bootstrap intervals, and tests are exact sign-flip tests across all 2^15 sign patterns of the per-task differences, with Holm correction across the three modified settings."

**Compaction detection in end-to-end runs.** "Figure 19 and Appendix B.3.7 count the main agent's compactions in Section 4's runs. Pi and Claude Code log each compaction directly. Codex records compactions only in its session rollouts, so in our call records a compaction appears as a drop of more than 20K input tokens on the next call."

## E Qualitative trajectory analysis (start)
"This observational analysis inspects full run archives and sample trajectories without modifying any harness component; Table 35 classifies how the scored TB-Science runs with Opus 5.5 end, and Table 37 classifies the scored TB4 runs with Opus 4.8."

**E.1 Scope and inspection protocol.** "We classify how each scored run of the compared pairs ends and read a sample of trajectories in full. Our primary comparison pairs Claude Opus 5.5 in Claude Code and Pi on TB-Science." [Chunk ends here.]

## Chunk fidelity note
The source chunk is a fragmented PDF parse with split figure debris for Figure 19 (source-p47-1 through source-p47-4 are axis fragments, so they are not embedded), while Figure 21 (source-p50-1) and Figure 22 (source-p51-1) are embedded as the architectures the prose cannot convey; Figure 20 has no image file in the chunk. All numbers, thresholds, and verbatim quotes above come only from the chunk body.
