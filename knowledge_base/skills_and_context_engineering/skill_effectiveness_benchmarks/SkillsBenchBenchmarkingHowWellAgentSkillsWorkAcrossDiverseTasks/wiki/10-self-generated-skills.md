[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# On all three configurations, self-generated Skills
**In one sentence:** On all three dedicated-harness configurations self-generated Skills score 8.1–11.5 pp below the no-Skills baseline while curated Skills add 18.2–24.8 pp, because generated packs often go undiscovered or unused, creator-side authoring displaces solver work, consumed packs lock in confident errors, and the clearest win is sandbox leakage rather than reuse.
## Key points
- Self-generated Skills land −8.1 to −11.5 pp below the no-Skills baseline on all three configurations, while curated Skills add +18.2 to +24.8 pp (Table 6, Figure 10).
- The deficit is not a single mechanism: packs frequently go unused, creator-side authoring displaces solver progress, and used packs can lock in confidently wrong assumptions.
- In the pre-baked Codex and Gemini CLI family, 10 of 12 audited trajectories never list, read, or mention the generated skills (zero occurrences of "skill"), so those outcomes are causally unrelated to pack content.
- In the Claude Code realization the creator and solver share one trial context: on threejs-to-obj creator work consumed the trajectory before a solver artifact was produced, even though the creator had already verified a correct OBJ export written only to /tmp.
- When consumed, generated packs become load-bearing errors: on 3d-scan-calc the pack asserted STL coordinates are millimetres with a hard-coded 1000× conversion and both solver trials submitted a mass off by three orders of magnitude; on radar-vital-signs the pack replaced the curated multi-check pipeline with a fire-and-forget script omitting the autocorrelation cross-check.
- The strongest positive case (fix-visual-stability, self-generated 1.0 vs. curated 0.0 on Claude Code) works by leakage: the pack written inside the graded sandbox names exact offender components, enumerates every data-testid the verifier checks, and prescribes fix order.
- One protocol deviation: Claude Code self-generated runs used effort level max whereas its baseline runs used high; Codex (xhigh) and Gemini CLI configurations match their baselines exactly.
---
## Self-generated vs curated vs baseline (Table 6, Figure 10)
**Covers:** Main result + Figure 10 + footnotes 2–3

> "On all three configurations, self-generated Skills land below the no-Skills baseline (−8.1 to −11.5 pp) while curated Skills add +18.2 to +24.8 pp (Table 6, Figure 10)."

> "Figure 10: Self-generated Skills underperform not only curated Skills but the no-Skills baseline on all three dedicated-harness configurations."

Figure 10 pass rates (%) extracted from the chunk:

| Configuration | No Skills | Self-Generated | Curated Skills |
|---|---|---|---|
| Opus 4.7 (Claude Code) | 43.0 | 34.9 | 61.2 |
| GPT-5.5 (Codex) | 46.8 | 35.5 | 66.5 |
| Gemini 3.1 Pro (Gemini CLI) | 36.0 | 24.5 | 60.8 |

Notes from chunk:
- `2/instruction.md` is the in-sandbox mount of the task instruction (the task.md body); `<task>` denotes the task name.
- One deviation: the Claude Code self-generated runs used effort level max, whereas its baseline runs used high; the Codex (xhigh) and Gemini CLI configurations match their baselines exactly.

## D.6.1 Why self-generated Skills underperform: trajectory audit
**Covers:** D.6.1

> "We audited twelve solver trajectories across ten (task, configuration) pairs selected for extreme condition gaps—tasks where curated Skills pass but self-generated fail, the rare cases where self-generated beats no-Skills, and skill-dependent tasks—together with a protocol check comparing trials of the same task."

Four mechanisms account for the audited gap:

1. **Generated packs frequently go unused.** In the pre-baked Codex and Gemini CLI family, 10 of 12 audited trajectories never list, read, or mention the generated skills — zero occurrences of "skill". Unlike curated Skills surfaced through native discovery mechanisms, an undiscovered pack "can only be dead weight."
2. **Authoring displaces task work.** In the Claude Code realization creator and solver share a single trial context. On threejs-to-obj, trial logs end with the SKILL.md write still pending before any solver artifact was produced, even though the creator had already produced and verified a correct OBJ export (written only to /tmp, obeying "Do not solve the task directly"). Both baselines pass; the miss is creator/solver interference, not knowledge failure.
3. **Consumed packs lock in confident errors.** On 3d-scan-calc the generated SKILL.md asserts as a "critical gotcha" that STL coordinates are millimetres with a hard-coded 1000× conversion — both solver trials ran the bundled script unquestioned and submitted a mass off by three orders of magnitude with every other step correct, opposite to the curated warning ("Do not assume millimeters . . . no unit conversion is needed"). On radar-vital-signs the generated pack replaced the curated multi-check pipeline with a fire-and-forget script whose plausibility bounds were too loose, omitting the curated autocorrelation cross-check.
4. **The clearest win is leakage, not reuse.** fix-visual-stability (self-generated 1.0 vs. curated 0.0 on Claude Code) works because the creator wrote the pack inside the graded sandbox: it names the app's exact offender components, enumerates every data-testid the verifier checks, and prescribes a fix order — "an answer key for this instance rather than reusable procedure," versus generic guidance plus measurement tooling in the curated Skill.

Two caveats (aggregate direction in Table 6 unaffected):
- Some zeros are measurement artifacts: the 3d-scan-calc verifier was patched ten days after these runs to also accept the millimetre interpretation; unscored audit records are excluded from causal interpretation.
- Audit visibility is bounded: creator sessions for the pre-baked family are not part of the released artifacts, and Gemini CLI trajectories omit tool outputs, so non-discovery there is established behaviorally rather than from pack content.

## D.7 Software and Model Versions
**Covers:** D.7, Table 7

> "Table 7 lists representative model identifiers and harnesses used in the latest aggregate."

| Display Name | API Model ID | Harness Version |
|---|---|---|
| GPT-5.5 | openai/gpt-5.5 | OpenHands / Codex CLI |
| GPT-5.4 Mini | openai/gpt-5.4-mini | OpenHands |
| Claude Opus 4.8 | claude-opus-4-8 | OpenHands |
| Claude Opus 4.7 | claude-opus-4-7 | OpenHands / Claude Code |
| Claude Sonnet 4.6 | claude-sonnet-4-6 | OpenHands |
| Gemini 3.1 Pro | gemini-3.1-pro-preview | OpenHands / Gemini CLI |
| Gemini 3.5 Flash | gemini-3.5-flash | OpenHands |
| Gemini 3.1 Flash Lite | gemini-3.1-flash-lite-preview | OpenHands |
| GLM 5.1 | glm/glm-5.1 | OpenHands |
| Kimi K2.6 | kimi/kimi-k2.6 | OpenHands |
| Grok 4.3 | xai/grok-4.3 | OpenHands |
| DeepSeek V4 Pro | deepseek/deepseek-v4-pro | OpenHands |
| DeepSeek V4 Flash | deepseek/deepseek-v4-flash | OpenHands |
| MiniMax M3 | minimax/MiniMax-M3 | OpenHands |
| MiniMax M2.7 | minimax/MiniMax-M2.7 | OpenHands |

## D.8 Container Environment
**Covers:** D.8

All tasks run in Docker containers built from an `ubuntu:24.04` base image. Per-task resources (environment block, Appendix C):
- CPUs: 1–4 cores (task-dependent)
- Memory: 2–10 GB (task-dependent)
- Storage: 10 GB (standard across all tasks)
- GPU: None (no tasks require GPU)

Containers are deleted after each trial (`delete: true`) to ensure no state leaks between runs.

## D.9 Inference Configuration
**Covers:** D.9

- Temperature: 0 (deterministic sampling)
- Reasoning effort: Highest available setting for each model
- Context management: Sliding window with 8K token limit; oldest turns dropped when exceeded
- Run selection: Public result files with complete metadata and healthy verifier-scored pass/fail outcomes preferred; timeout rows used only as failure backfill when healthy replacements are unavailable

## D.10 Experiment Orchestration
**Covers:** D.10

- Runs per task: three selected public result files for the main no-Skills and curated-Skills conditions
- Concurrent trials: 256 for the main conditions
- Retry policy: Unscored, stale, or rate-limited runs are audited and rerun
- Task scope: 87 tasks in the current released inventory
- Latest aggregate: 9,396 fixed result slots across 18 configurations, 87 tasks, and 2 conditions; 9,396 public result files currently selected.

## E Task-Level Results (intro only, as present in chunk)
**Covers:** Section E opening

> "Figure 11, Figure 12, and Figure 13 show the task-level pass rates per model across all 87 tasks. Results use the same fixed three-trial denominator as Table 2. Tasks (rows) are sorted by average with-Skills pass rate; models (columns) are sorted by aggregate with-Skills score."
