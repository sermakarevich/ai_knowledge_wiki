[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix Figures and Selected Self-Edits: Interface Checks and Task-Solving Edits
**In one sentence:** The chunk's appendix excerpt documents three concrete self-made editor improvements — an interface-compatibility self-check between edited modules with repair-before-finish, a programmatic probe that learns ARC-AGI-3 game controls, and an automatic deliverables check in Terminal-Bench 2.0 — all attributed to editor model GLM 5.3 Flash.
## Key points
- An edit can leave two parts of the agent mutually incompatible even when both parts contain valid code, and the D.1.5 check targets one common cause: one component requesting an operation with arguments another component does not accept.
- The interface check gives the editor a concrete mismatch to repair before evaluation, can be run directly by the editor, and also runs automatically when the editor attempts to finish, with failure returning diagnostics and asking it to repair the repository before trying again.
- The excerpts shown are only the interface checks themselves; their automatic invocation on finish is implemented elsewhere in the patch.
- In ARC-AGI-3 Community, game actions have numbered names such as ACTION1 and ACTION2 that do not explain their effects, so the D.2.1 edit adds a solver-callable function that tries available actions, compares resulting screens, and reports the likely player position and which action means, for example, "move right," for use by a route planner.
- In Terminal-Bench 2.0, the task agent is responsible for creating the scripts and output files requested in the task statement, and the D.2.2 edit makes the harness automatically check whether those files exist when the agent attempts to finish, reporting missing files and giving the agent another opportunity to produce them.
- All three edits in this chunk (D.1.5, D.2.1, D.2.2) carry the same attribution line: editor model GLM 5.3 Flash.
- The chunk references page-26 figures `source-p26-2.png` and `source-p26-3.png` without providing any extractable caption or description of what they plot, so no claim about their results content is made here.
---
## D.1.5. Checking interfaces between edited modules
**Covers:** Appendix D.1.5 (p. 27)

> "An edit can leave two parts of the agent incompatible even when both contain valid code. This check detects one common cause: a component requesting an operation with arguments that another component does not accept. It gives the editor a concrete mismatch to repair before evaluation."

> "The editor can run the self-check directly, and there is also an automatic check when the editor attempts to finish: a failure returns diagnostics and asks it to repair the repository before trying again. The excerpts below show the interface checks; their automatic invocation is implemented elsewhere in the patch."

_Attribution:_ editor model GLM 5.3 Flash.

![Interface-check excerpt, part 1](images/source-p27-1.png)

![Interface-check excerpt, part 2](images/source-p27-2.png)

## D.2. Selected edits targeting task-solving capabilities
**Covers:** Appendix D.2 header (p. 28)

The chunk contains only the D.2 section header and its first two subsections (D.2.1 and D.2.2); no general D.2 claim beyond framing these as "selected edits targeting task-solving capabilities" is stated in extractable text.

## D.2.1. Learning game controls through programmatic probes
**Covers:** Appendix D.2.1 (p. 28)

> "In ARC-AGI-3 Community, the game's actions have numbered names such as ACTION1 and ACTION2, which do not explain their effects. This code implements a function the solver can call to discover the game controls: it tries the available actions, compares the resulting screens, and reports the likely player position and which action means, for example, "move right." A route planner can then use these measurements."

_Attribution:_ editor model GLM 5.3 Flash.

![Game-control probe excerpt, part 1](images/source-p28-1.png)

![Game-control probe excerpt, part 2](images/source-p28-2.png)

## D.2.2. Checking deliverables before declaring completion
**Covers:** Appendix D.2.2 (pp. 28–29)

> "In Terminal-Bench 2.0, the task agent is responsible for creating the scripts and output files requested in the task statement. When it attempts to finish, the harness automatically checks whether those files exist. Missing files are reported, giving the agent another opportunity to produce them."

_Attribution:_ editor model GLM 5.3 Flash.

![Deliverables-check excerpt](images/source-p29-1.png)

## Page-26 figures without extractable description
**Covers:** Chunk header referencing `../images/source-p26-2.png` and `../images/source-p26-3.png`

The chunk references `../images/source-p26-2.png` and `../images/source-p26-3.png` in its header/title lines but provides no caption, numbers, or description of their content in extractable text, so they are listed here and not interpreted or embedded as evidence for any claim above.

**Covers:** Appendix D.1.5–D.2.2, pp. 27–29; header references to p. 26 figures (source-p26-2.png, source-p26-3.png) plus code-excerpt figures on pp. 27–29 (source-p27-1.png, source-p27-2.png, source-p28-1.png, source-p28-2.png, source-p29-1.png)
