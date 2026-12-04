> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Position and Synthesis: Improving OSWorld Agentic Success
**In one sentence:** Skill-equipped computer-use agents compose a skill library with perception–grounding–action modules and MCP connectivity, and recent architectural and training advances have lifted OSWorld-style success from 5% to 27% and reached near-parity with the OSWorld-V human baseline while harder settings still expose gaps.
## Key points
- A skill-equipped computer-use agent composes a skill library, perception and grounding modules, MCP connectivity, and operating-system actions, with the active skill selected by a router and injected into the agent's context.
- The Figure 2 architecture shows the interplay between the skill library, the perception–grounding–action pipeline (Screenshot/DOM, UI Localization, CoT/Planning, Click/Type/Code), the MCP connectivity layer, and the OS environment with memory (Trajectory Trace + Skill Cache + History).
- The state of the art in CUA architectures has progressed rapidly, including UI-TARS [22] alongside the advances described in this chunk.
- Skill-driven improvements lifted OSWorld agentic success from 5% to 27%.
- RL-based self-evolutionary training (Yuan et al. [36]) enabled a 7B-parameter model to achieve 47.3% on ScreenSpot-Pro with only 3,000 training samples, outperforming the 72B UI-TARS model by 24.2 percentage points.
- GUI-Actor [34] introduces coordinate-free visual grounding via an attention-based action head, with a 7B model surpassing UI-TARS-72B on ScreenSpot-Pro.
- On OSWorld-style tasks, reported success rates climbed from single digits in early 2024 to benchmark-specific parity with the published human baseline in OSWorld-V (72.6% vs. 72.36%) by December 2025, which signals saturating narrow benchmark slices rather than generalized operational superiority over humans.
- Challenging settings that continue to expose significant gaps include professional applications (ScreenSpot-Pro), long-horizon tasks (OS-Marathon [33]), hybrid GUI-code workflows (CoAct-1 [27]), software maintenance tasks (SWE-bench [14]), and function-calling evaluations (BFCL [8]).
---
## Skill-equipped CUA architecture (Figure 2)
**Covers:** Figure 2: skill library, perception–grounding–action pipeline, MCP layer, OS environment

Figure 2 shows an architecture with an Agent Core (perception, grounding, reasoning, action), a skill library whose active skill ("expense-report" instructions + tools) is selected by the router and injected into context, an MCP layer (GitHub Server `pull_request()`, Postgres Server `execute_sql()`, Local FS Server `read_file()`), and the OS environment (Browser / SaaS App, File Explorer, `/project/finance` with `receipts.pdf`).

Verbatim caption claim from the chunk:

> "Figure 2. Architecture of a skill-equipped computer-use agent showing the interplay between the skill library, perception-grounding-action pipeline, MCP connectivity layer, and the operating system environment. The active skill (highlighted) is selected by the router and injected into the agent's context."

Verbatim composition claim:

> "Figure 2 shows how a skill-equipped CUA composes a skill library, perception and grounding modules, MCP connectivity, and operating-system actions."

## State of the art and self-evolutionary training
**Covers:** CUA progress; UI-TARS; Yuan et al. [36]; GUI-Actor [34]; 5% to 27% OSWorld gain

- "The state of the art in CUA architectures has progressed rapidly. UI-TARS [22],"
- OSWorld agentic success improved "from 5% to 27%."
- "A striking result from Yuan et al. [36] demonstrates that RL-based self-evolutionary training enables a 7B parameter model to achieve 47.3% on ScreenSpot-Pro, outperforming the 72B UI-TARS model by 24.2 percentage points with only 3,000 training samples."
- "Similarly, GUI-Actor [34] introduces coordinate-free visual grounding via an attention-based action head, with a 7B model surpassing UI-TARS-72B on ScreenSpot-Pro."

## Benchmark landscape
**Covers:** Section 5.3 Benchmark Landscape; Table 3; OSWorld-V parity; remaining gaps

- "Table 3 presents representative benchmark results for CUA-adjacent and tool-use settings."
- "The field has witnessed rapid progress: on OSWorld-style tasks, reported success rates have climbed from single digits in early 2024 to benchmark-specific parity with the published human baseline in OSWorld-V (72.6% vs. 72.36%) by December 2025."
- "This should not be read as generalized operational superiority over human users; rather, it indicates that narrow benchmark slices are beginning to saturate."
- "More challenging settings—professional applications (ScreenSpot-Pro), long-horizon tasks (OS-Marathon [33]), hybrid GUI-code workflows (CoAct-1 [27]), software maintenance tasks (SWE-bench [14]), and function-calling evaluations (BFCL [8])—continue to expose significant gaps."
