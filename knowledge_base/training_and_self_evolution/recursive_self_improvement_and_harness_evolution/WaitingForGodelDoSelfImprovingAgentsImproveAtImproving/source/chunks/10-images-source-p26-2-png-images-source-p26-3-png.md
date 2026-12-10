# ![](../images/source-p26-2.png) ![](../images/source-p26-3.png) **Waiting for Gödel:** **Do

![](../images/source-p26-2.png)

![](../images/source-p26-3.png)

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

D.1.5. CHECKING INTERFACES BETWEEN EDITED MODULES

An edit can leave two parts of the agent incompatible even when both contain valid code. This check detects one common
cause: a component requesting an operation with arguments that another component does not accept. It gives the editor a
concrete mismatch to repair before evaluation.

The editor can run the self-check directly, and there is also an automatic check when the editor attempts to finish: a failure
returns diagnostics and asks it to repair the repository before trying again. The excerpts below show the interface checks;
their automatic invocation is implemented elsewhere in the patch.

_Attribution:_ editor model GLM 5.3 Flash.

27

![](../images/source-p27-1.png)

![](../images/source-p27-2.png)

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

**D.2. Selected edits targeting task-solving capabilities**

D.2.1. LEARNING GAME CONTROLS THROUGH PROGRAMMATIC PROBES

In ARC-AGI-3 Community, the game’s actions have numbered names such as ACTION1 and ACTION2, which do not
explain their effects. This code implements a function the solver can call to discover the game controls: it tries the available
actions, compares the resulting screens, and reports the likely player position and which action means, for example, “move
right.” A route planner can then use these measurements.

_Attribution:_ editor model GLM 5.3 Flash.

D.2.2. CHECKING DELIVERABLES BEFORE DECLARING COMPLETION

In Terminal-Bench 2.0, the task agent is responsible for creating the scripts and output files requested in the task statement.
When it attempts to finish, the harness automatically checks whether those files exist. Missing files are reported, giving the
agent another opportunity to produce them.

_Attribution:_ editor model GLM 5.3 Flash.

28

![](../images/source-p28-1.png)

![](../images/source-p28-2.png)

**Waiting for Gödel:** **Do Self-Improving Agents Improve at Improving?**

29

![](../images/source-p29-1.png)
