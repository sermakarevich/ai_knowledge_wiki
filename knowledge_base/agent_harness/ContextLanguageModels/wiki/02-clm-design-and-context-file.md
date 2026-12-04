> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# CLM Design: Related Work, ContextBench Pilot, and Context-as-a-File

**In one sentence:** Existing harnesses restrict the model to human-defined context-management actions and fail even on simple ContextBench tasks, so Context Language Models (CLMs) replace the append-only update `c_{t+1} = c_t ⊕ f(c_t)` with `c_{t+1} = f_CLM(c_t)` by mirroring the live context as an editable file the model changes with Bash.

## Key points
- Most harnesses compact history with a fixed policy (e.g. at a length threshold or every turn); newer methods (AutoCompact, Self-Compact, Context-as-a-Tool, ACM, Sculptor) give the model more control, but only within a human-defined action space.
- Recursive Language Models (RLMs) treat a long input as a REPL variable, deciding when and what to read, but retrieved information is still appended to the live context, which keeps growing.
- ContextBench is a diagnostic suite of four synthetic tasks (Needle Retention, Sudoku Sketchpad, KV Store, Log Triage) run with a 32K context limit and context pressure (input volume / context limit) up to 24×.
- Fixed strategies fail: summary compaction can lose or hallucinate information, methods without in-place editing must regenerate the whole Sudoku state per edit, and standard coding tools can offload but not evict data from the live context. No existing method is perfect even on these simple tasks.
- A standard LM computes `c_{t+1} = c_t ⊕ f_LM(c_t)`; a CLM computes `c_{t+1} = f_CLM(c_t)`, where `f_CLM` is an arbitrary function the model controls, defining its own context-management functions implicitly or as reusable functions.
- Implementation: the live context is mirrored as an editable file whose path is in the system prompt; edits via Bash are auto-synchronized to the LLM server, and unedited output is appended by default, balancing context reuse with editing flexibility.
- Multi-agent extension: several context files can coexist, each synced to its own LLM server; subagents are created or terminated by creating or deleting context files.
- Qualitative examples (zero-shot, Section 5.1) show 163 in-place edits keeping an orchestrator at 6–8K tokens, 37 calls of a self-defined `compact_turns` function, and 21K tokens compressed into answer-relevant summaries.

---

## 2 Related Work

**From harness-defined to action-based context management.** Most existing harnesses compact accumulated histories according to a fixed harness policy (Cassano and Rush, 2026; OpenAI, 2026a; Merrill et al., 2026; Zhou et al., 2026), such as at a predefined length threshold or at every turn. Recent work gives the model increasing control through human-defined actions:

| Method | What the model controls |
|---|---|
| AutoCompact (Zhang et al., 2026b), Self-Compact (Li et al., 2026b) | when to compact |
| Context-as-a-Tool (Liu et al., 2026) | model-triggered compaction over a predefined portion of the context |
| ACM (Li et al., 2026c) | model-triggered offloading and retrieval |
| Sculptor (Li et al., 2026a) | selecting context fragments to operate on |

Across this progression, model autonomy increases but remains restricted to a human-defined action space. This work "pushes this autonomy to its limit by granting the model full agency over its context."

**Context as a REPL variable.** Recursive Language Models (Zhang et al., 2025a) treat a long input as a read-eval-print loop variable that LMs access recursively on demand. This addresses when and what to read into context, but not how the live context should be managed: retrieved information is still appended and the context keeps growing. CLMs instead make the live context editable.

Extended related work (baseline comparisons, meta-harness optimization, reinforcement learning, cache reuse, external memory) is in Appendix A.

## 3 Pilot Study with ContextBench

ContextBench isolates context management from other reasoning or knowledge capabilities. Four synthetic tasks (Figure 2):

| Task | What it tests |
|---|---|
| Needle Retention | selective verbatim retention of important information over time |
| Sudoku Sketchpad | surgical in-place updates; a Sudoku board is maintained as users stream in moves |
| KV Store | exact recall via offloading and retrieval of massive values |
| Log Triage | exact recall via offloading and retrieval of working logs |

Strategies evaluated: Mini-SWE-Agent (Yang et al., 2024; base harness, no context management), Codex-style Summary (OpenAI, 2026a), Context Folding (Sun et al., 2025), RLM, Self-Compact, ACM, and CLM (introduced in Section 4). Details are in Appendix D.

Setup: context limit fixed at 32K; context pressure varied up to 24× (x-axes in Figure 2 run e.g. 0.5×–24× for Needle Retention and KV Store, 0.5×–8× for Sudoku, 0.25×–16× for Log Triage). Figure 2 uses GPT-5.4.

Findings: "these fixed strategies cannot adapt well to the live context":
- Summary-based compaction can lose or hallucinate information on Needle Retention and Sudoku Sketchpad.
- Methods without flexible in-place editing must regenerate the full Sudoku state for every fine-grained user edit.
- Standard coding tools can offload information on KV Store and Log Triage but cannot evict it from the live context on demand.

"As a result, none of the existing methods performs perfectly even on these simple tasks. These failures motivate fully adaptive, model-controlled context management."

## 4 Context Language Models

### 4.1 Formal definition and context-as-a-file implementation

Standard LM (Eq. 1): `c_{t+1} = c_t ⊕ f_θ^LM(c_t)`, where ⊕ is concatenation.

CLM (Eq. 2): `c_{t+1} = f_θ^CLM(c_t)`, where `f_θ^CLM` can be an arbitrary function controlled by the CLM.

Eq. 2 subsumes prior approaches exposing context-management tools through the harness. Prior work requires these functions to be predefined in the harness; CLMs instead are responsible for defining them as a meta-capability, "either implicitly through their planning or explicitly as reusable functions" (one example in Figure 3d).

**Context-as-a-file.** The LM's live context is mirrored as a directly editable file, with its path given in the system prompt. The LM edits it with general Bash commands like any file. Edits are automatically synchronized with the LM's context and sent to the LLM server for continued generation. If the file is not edited, generated tokens are appended by default.

**Multi-agent extensions.** Multiple context files can coexist, each synchronized with its own LLM server. An agent swarm is built by initializing the workspace with multiple context files; subagents are initialized and terminated by creating and deleting context files.

### Qualitative examples (Figure 3)

The context file uses `[[CTX_TURN n role=...]]` markers (e.g. `[[CTX_TURN 4 role=notes]]`). Examples are drawn from zero-shot CLM evaluation (Section 5.1), on tasks including Erdős minimum overlap, circle packing N = 26, and BrowseComp-Plus.

| Panel | Behavior |
|---|---|
| (a) | In-context scoreboards and trackers orchestrate and monitor subagents: 163 in-place edits, context kept at only 6–8K tokens. Example state: "STATE — Erdős Minimum Overlap Problem (compact)", ledger top 0.9992491, 21 agents launched, 5 running. |
| (b) | Creates a new role ("notes") alongside the original template roles for its own internal notes. |
| (c) | Writes for loops to remove irrelevant past search results or compact overlong outputs when creating a new view. |
| (d) | Defines and reuses `compact_turns`, invoked 37 times, to maintain a progress note while compacting detailed observations. |
| (e) | Reproduces effective baseline behaviors: compresses 21K tokens into answer-relevant summaries, or preserves untried ideas (e.g. an "EXPLORATION LEDGER - 86 scored attempts", best score 0.9931, sum_radii=2.6177) for future exploration. |

Figure 3 steps shown: Erdős minimum overlap step 455; circle packing N = 26 steps 194, 198, 332; BrowseComp-Plus steps 13, 20, 40, 109, 1509. Orchestrator example: "Budget: 7/100 used. All 5 slots BUSY", dead ends "simple grid(0.822), hexagonal(0.9977)".

### Efficiency metrics (begins)

A common serving optimization is prefix-cache reuse: cached states are reused for matching prefixes, and all tokens from the first prefix mismatch onward must be re-prefilled, as can occur after an in-the-middle edit. To account for this, the paper measures theoretical inference FLOPs with a metric called prefix-reuse FLOPs (Appendix C). The formal definition is cut off at the end of this chunk.

**Covers:** Section 2 (Related Work), Section 3 (Pilot Study with ContextBench, Figure 2), Section 4.1 (Formal definition, context-as-a-file, multi-agent, Figure 3 examples, start of efficiency metrics)
