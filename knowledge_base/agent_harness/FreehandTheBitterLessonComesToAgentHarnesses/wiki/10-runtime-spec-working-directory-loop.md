[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Runtime Spec: Working Directory, Observe–Reason–Act Loop, and Execution Details
**In one sentence:** Freehand runs a single bash tool in the task working directory with a 120-second default timeout, an editable native-format transcript.json loop with status footer and bash-only multimodal inspection, under pinned isolated containers/VMs with unified cost and normalized net-time accounting.
## Key points
- Bash executes in the task working directory and returns combined stdout/stderr together with the exit code.
- Default timeout is 120 seconds from config.json when timeout_s is omitted; the model may specify any duration between 1 and 86,400 seconds (e.g., timeout_s: 1800 for long simulations or full-system builds).
- Replying without invoking bash terminates the control loop cleanly and hands control to the benchmark verifier.
- After turn t, Freehand serializes the active message array in the provider's native API schema to transcript.json inside $FREEHAND_SESSION (default /freehand); after turn t+1's bash call(s) it adopts the edited array if changed, reverting with error feedback if malformed or rejected by the API.
- Each adopted turn appends the current tool output plus the one-line status footer `[harness] turn <t> | context <c> tokens | total in <i> (cached <k>) out <o> | $<d> | <m> min elapsed`, dispatched as context on turn t+2.
- Multimodal inspection is bash-only: the model base64-encodes images and inserts native image blocks into transcript.json, later removing stale images the same way; unedited prefixes keep provider prompt-cache hits, while editing trades a partial cache rebuild for permanently lower context volume.
- All runs use isolated Docker containers or QEMU/KVM VMs managed by Harbor 0.22.0 or benchmark-native runners with identical CPU, memory, disk, and wall-clock limits per benchmark, and all three frontier models (gpt-6-astra, claude-opus-5-5, gemini-4-carbon) run with reasoning_effort = high.
- Cost uses one unified pipeline at official list prices and net agent time excludes upstream HTTP 429/5xx backoff waits, normalized across host hardware, concurrency, and API speed drift onto a reference scale anchored to each model's median API speed.
---
## Task working directory and bash execution
**Covers:** chunk pp. 18–19, bash tool paragraph

The tool runs in the task working directory and returns combined stdout/stderr together with the exit code.

| Setting | Value |
|---|---|
| Default timeout when `timeout_s` omitted | 120 seconds (from config.json) |
| Allowed `timeout_s` range | 1 to 86,400 seconds |
| Example long-run value | `timeout_s: 1800` for long scientific simulations or full-system builds |
| Loop exit | Replying without invoking bash terminates the control loop cleanly and hands control to the benchmark verifier |

> "the task working directory and returns combined stdout/stderr together with the exit code."

## Editable transcript, multimodal inspection, and status feedback
**Covers:** chunk pp. 18–19, transcript.json paragraph

After turn t, Freehand serializes the active conversation message array in the provider's native API schema to `transcript.json` inside the session directory (`$FREEHAND_SESSION`, default `/freehand`). After executing turn t+1's bash call(s), Freehand checks whether `transcript.json` was modified: if changed, it adopts the edited array (automatically reverting with error feedback if malformed or rejected by the API), appends the current turn's tool output together with the one-line status footer, and dispatches that updated context on turn t+2.

Status footer format:

`[harness] turn <t> | context <c> tokens | total in <i> (cached <k>) out <o> | $<d> | <m> min elapsed`

Because `transcript.json` carries the provider's native message format, the model inspects screenshots or figures purely through bash by base64-encoding the image and inserting the corresponding native image block into `transcript.json`, and later removes stale images via the same mechanism. Unedited prefixes retain standard provider prompt-cache hits automatically, while editing trades a partial cache rebuild against permanently lower context volume on all subsequent turns.

## Experimental setup, pinned versions, and accounting
**Covers:** chunk pp. 19–20, Sections C–D and Table 4

All evaluated runs execute inside isolated Docker containers or QEMU/KVM virtual machines managed by Harbor 0.22.0 or benchmark-native runners, with identical CPU, memory, disk, and wall-clock limits across harnesses on the same benchmark (Table 4). All three frontier models (gpt-6-astra, claude-opus-5-5, and gemini-4-carbon) run with `reasoning_effort = high`.

On OSWorld 2.1, every harness runs inside the same Ubuntu VM with identical shell and display access (`DISPLAY=:0`) and official post-state evaluators; Codex, Claude Code, OpenCode, Pi, and DeepSeek Harness connect to OSWorld 2.1's official default desktop GUI MCP server alongside shell access, whereas Freehand intentionally omits all domain-specific MCP tools and operates through its single bash interface alone (consistent with its uniform setup across all five benchmarks).

| Benchmark | Tasks | Rounds | Pinned harness versions |
|---|---|---|---|
| Terminal-Bench 4 | 63 | 5 | Codex 0.156.1; Claude Code 2.1.299; Gemini CLI 0.66.0; OpenCode 1.19.0; Pi 0.87.1; DeepSeek Harness 0.2.2rc2; mini-swe-agent 2.4.6; Freehand |
| TB-Science | 70 | 3 | Codex 0.162.1; Claude Code 2.1.299; OpenCode 1.19.0; Pi 0.87.1/1.5.2; DeepSeek Harness 0.2.2rc2; Freehand |
| Agents' Last Exam | 105 | 3 | Codex 0.162.1; Claude Code 2.1.299; OpenCode 1.19.0; Pi 0.87.1/1.5.2; DeepSeek Harness 0.2.2rc2; Freehand |
| OSWorld 2.1 | 108 | 3 | Codex 0.153.2; Claude Code 2.1.170; OpenCode 1.19.0; Pi 1.5.2; DeepSeek Harness 0.2.2rc2; Freehand |
| AutomationBench | 600 | 2 | Codex 0.162.1; Claude Code 2.1.299; OpenCode 1.19.0; Pi 1.5.2; DeepSeek Harness 0.2.2rc2; Freehand |

### Unified cost and normalized net-time accounting

| Model | Price per 10^6 tokens (official list) |
|---|---|
| GPT-6-astra | $10.00 uncached input / $1.00 cached input / $50.00 output (including reasoning tokens) |
| Claude Opus 5.5 | $4.00 uncached input / $0.20 cache-read / $5.00 cache-write / $20.00 output |
| Gemini 4 Carbon | $4.00 uncached input / $0.20 cached input / $20.00 output (including thinking tokens) |

Net agent time excludes upstream HTTP 429/5xx backoff wait intervals recorded at the API layer and is further normalized across host hardware generations, host concurrency, and API speed drift onto a unified reference scale anchored to each model's median API speed (detailed in Appendix H).

### Complete per-round results context in chunk

Table 5 reports round-by-round scores and mean token volumes across all 175 main-table evaluation rounds summarized in Table 2 (the remaining 16 controlled ablation rounds on Terminal-Bench 4 and ALE appear in Table 6, totaling 191 evaluation rounds). On AutomationBench (N = 600, 2 rounds), in addition to binary full-task pass rate (49.5% vs. 44.8% on GPT-6-astra; 54.4% vs. 47.9% on Claude Opus 5.5), Freehand leads every baseline under the official continuous assertion-level partial_credit metric (82.4% vs. Codex 79.3%, OpenCode 78.9%, Pi 81.3%, DeepSeek Harness 78.2% on Astra; 86.4% vs. Claude Code 82.9%, OpenCode 84.5%, Pi 86.1%, DeepSeek Harness 84.5% on Opus).
