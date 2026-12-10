[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Robot-Use Protocol and Interaction Round
**In one sentence:** The model operates a robot in repeated rounds where it observes camera views and arm state, reasons in a chain of thought, outputs the end-effector's next pose, and inverse kinematics plus the arm controller move the arm there, with each round added to a context that also holds the instruction.
## Key points
- Each round starts from two inputs: the camera views and the arm's state.
- The model then produces a chain of thought before acting, as shown in the Figure 2 example: "The gripper is right above the eraser. Lower it until the fingers are on either side."
- The model's action output is the end-effector's next pose, shown in the chunk as a JSON fragment with `"x": 0.0, "y": 1.0, "z": -17.4, ...`.
- Execution is handled outside the model by inverse kinematics (IK) and the arm's controller, which move the arm to that pose.
- The computer-use analogy in the chunk is direct: a computer-use agent observes a screenshot and outputs a click or keystroke executed by the operating system; this model observes camera and arm state and outputs a pose executed by IK plus controller.
- Context grows round by round: it holds the instruction and all earlier rounds, plus the current round's observation, thought, and pose.
- The same round-by-round steps are used in simulation and on the real robot.
---
## One round of robot use
**Covers:** Robot-use interaction round: observe, reason, act, execute (Figure 2).

The chunk's Figure 2 caption describes the loop verbatim:

> "One round of robot use. A computer-use agent (top) observes a screenshot, reasons about the task and outputs a click or a keystroke, which the operating system executes. Our model (bottom) operates a robot in a similar way: it observes the camera views and the arm's state, reasons in a chain of thought and outputs the end-effector's next pose, and inverse kinematics and the arm's controller then move the arm. Each round is added to the context, which also holds the instruction and all earlier rounds. The same steps are used in simulation and on the real robot."

Sequence per round, mirroring the figure labels:

| Step | What happens | Who does it |
|------|--------------|-------------|
| Observe | Camera views and arm state are observed | Input to model |
| Reason | A chain of thought reasons about the task | Model |
| Act | The end-effector's next pose is output | Model |
| Execute | The arm is moved to that pose | IK + controller |

## Example thought and pose from the chunk
**Covers:** Figure 2 example labels (chain-of-thought text and pose JSON fragment).

- Example chain of thought (verbatim from chunk): "The gripper is right above the eraser. Lower it until the fingers are on either side."
- Example pose output (verbatim fragment from chunk): `"x": 0.0, "y": 1.0, "z": -17.4, ...`
- The chunk labels the execution block as `IK + controller` and the accumulation as `Context: the episode, round by round`, with `Instruction`, `Round 1 {} ... Round t-1 {} Round t {}` and `Next round`.
