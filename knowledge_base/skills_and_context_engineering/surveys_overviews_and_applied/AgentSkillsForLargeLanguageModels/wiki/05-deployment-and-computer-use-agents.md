> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Deployment and Computer-Use Agents
**In one sentence:** Skill-equipped computer-use agents compose a skill library with perception-grounding-action plus MCP connectivity to act on OS environments, and this position-and-synthesis recipe has lifted OSWorld-style agentic success while small RL-evolved models now rival far larger UI models on grounding benchmarks even as harder settings still gap.
## Key points
- Figure 2 shows a skill-equipped computer-use agent where a router-selected active skill is injected into the agent's context alongside perception, grounding, reasoning, action, memory, MCP, and OS-environment layers.
- The state of the art in CUA architectures has progressed rapidly, with UI-TARS [22] named as a reference point in this chunk.
- A position-and-synthesis approach improved OSWorld agentic success from 5% to 27%.
- RL-based self-evolutionary training enabled a 7B-parameter model to reach 47.3% on ScreenSpot-Pro with only 3,000 training samples, outperforming the 72B UI-TARS model by 24.2 percentage points (Yuan et al. [36]).
- GUI-Actor [34] introduces coordinate-free visual grounding via an attention-based action head, with a 7B model surpassing UI-TARS-72B on ScreenSpot-Pro.
- On OSWorld-style tasks, reported success rates climbed from single digits in early 2024 to 72.6% vs. the published 72.36% human baseline in OSWorld-V by December 2025, which the chunk cautions is narrow-slice saturation rather than generalized operational superiority over humans.
- Challenging settings that still expose significant gaps are professional applications (ScreenSpot-Pro), long-horizon tasks (OS-Marathon [33]), hybrid GUI-code workflows (CoAct-1 [27]), software maintenance tasks (SWE-bench [14]), and function-calling evaluations (BFCL [8]).
---
## Skill-equipped computer-use agent architecture (Figure 2)
**Covers:** deployment at scale: computer-use agents and OSWorld-class benchmarks

Figure 2 is captioned in the chunk as:

> "Figure 2. Architecture of a skill-equipped computer-use agent showing the interplay between the skill library, perception-grounding-action pipeline, MCP connectivity layer, and the operating system environment. The active skill (highlighted) is selected by the router and injected into the agent's context."

Figure 2 shows how a skill-equipped CUA composes:

- a skill library;
- perception and grounding modules;
- MCP connectivity;
- operating-system actions.

Legible Figure 2 elements in the chunk include:

| Layer / block | Chunk text |
|---|---|
| Agent Core — Cognitive Architecture | Active Context / Working Memory; Injected: "expense-report" Instructions + Tools |
| Perception | Screenshot/DOM |
| Grounding | UI Localization |
| Reasoning | CoT / Planning |
| Action | Click / Type / Code |
| Memory | Trajectory Trace + Skill Cache + History |
| Control / flow labels | Control Flow; State Feedback; Execute; Context Injection; Injection; MCP I/O; Memory R/W |
| MCP Layer | GitHub Server `pull_request()`; Postgres Server `execute_sql()`; Local FS Server `read_file()` |
| OS Environment | Browser / SaaS App; File Explorer; `/project/finance - receipts.pdf`; `$ python submit.py`, `[INFO] Validating...`, `Uploading report...` |
| Skill-folder artifacts shown | `assets/template.xlsx`, `scripts/extract.py`, `scripts/ocr.py`, `scripts/verify.py`, `scripts/submit.py`, `scripts/plot.py` |

The chunk states:

> "The state of the art in CUA architectures has progressed rapidly. UI-TARS [22],"

## Position and synthesis improving OSWorld
**Covers:** deployment at scale: computer-use agents and OSWorld-class benchmarks

The chunk heading fragment is:

> "position and synthesis, improving OSWorld agentic success"

The only complete quantitative claim under that heading preserved in the chunk is improvement:

| Setting | Success rate |
|---|---|
| Before | 5% |
| After position and synthesis | 27% |

The chunk text preserves this as "from 5% to 27%."

## Efficient grounding: RL self-evolution and GUI-Actor
**Covers:** deployment at scale: computer-use agents and OSWorld-class benchmarks

Verbatim-preserved claims:

> "A striking result from Yuan et al. [36] demonstrates that RL-based self-evolutionary training enables a 7B parameter model to achieve 47.3% on ScreenSpot-Pro, outperforming the 72B UI-TARS model by 24.2 percentage points with only 3,000 training samples."

> "Similarly, GUI-Actor [34] introduces coordinate-free visual grounding via an attention-based action head, with a 7B model surpassing UI-TARS-72B on ScreenSpot-Pro."

| Model / method | Benchmark | Result preserved in chunk |
|---|---|---|
| 7B with RL-based self-evolutionary training (Yuan et al. [36]) | ScreenSpot-Pro | 47.3% with only 3,000 training samples; +24.2 percentage points over 72B UI-TARS |
| GUI-Actor 7B [34], coordinate-free visual grounding via attention-based action head | ScreenSpot-Pro | Surpasses UI-TARS-72B |

## Benchmark landscape
**Covers:** deployment at scale: computer-use agents and OSWorld-class benchmarks

The chunk introduces this as section "5.3 Benchmark Landscape" with:

> "Table 3 presents representative benchmark results for CUA-adjacent and tool-use settings."

Preserved progress claim:

> "The field has witnessed rapid progress: on OSWorld-style tasks, reported success rates have climbed from single digits in early 2024 to benchmark-specific parity with the published human baseline in OSWorld-V (72.6% vs. 72.36%) by December 2025."

Preserved caution:

> "This should not be read as generalized operational superiority over human users; rather, it indicates that narrow benchmark slices are beginning to saturate."

Preserved remaining gaps:

> "More challenging settings—professional applications (ScreenSpot-Pro), long-horizon tasks (OS-Marathon [33]), hybrid GUI-code workflows (CoAct-1 [27]), software maintenance tasks (SWE-bench [14]), and function-calling evaluations (BFCL [8])—continue to expose significant gaps."

| OSWorld-style tasks | Reported success |
|---|---|
| Early 2024 | Single digits |
| OSWorld-V by December 2025 | 72.6% vs. published human baseline 72.36% |
