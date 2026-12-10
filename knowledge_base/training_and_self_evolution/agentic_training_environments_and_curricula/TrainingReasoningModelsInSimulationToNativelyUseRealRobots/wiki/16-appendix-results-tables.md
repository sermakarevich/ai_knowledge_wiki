[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Detailed Results Tables and Prompts
**In one sentence:** Per-trial results show 0/30 successes for the Qwen3.8-27B base model, 7/30 for the LIBERO-only trained model, and 18/30 for the full model, and the appendix gives the exact shared system prompt plus the LIBERO, RoboDojo/YAM, and RoboLab ENVIRONMENT sections.
## Key points
- The table compares three columns — Qwen3.8-27B (base), Ours (LIBERO only), and Ours — each reporting Trial Result, Rounds, and Context per trial.
- Overall successes are 0/30 for base, 7/30 for Ours (LIBERO only), and 18/30 for Ours (full).
- The Align-blocks part covers 5 scenes × 2 trials; base fails all 10 (mostly `F: rounds` at 25 rounds), while full Ours succeeds 6/10 there.
- The General-pickup part covers 10 objects × 2 trials (Air pump, Brush, Dishwashing liquid, Stapler, Remote control, Rope, Screw, Spray can, Tennis ball, Turtle plush toy); base succeeds 0/20, LIBERO-only 5/20, full 12/20.
- Failure labels in the table include `F: unaligned`, `F: unsafe`, `F: rounds`, `F: 32k tokens`, `F: toppled`, `F: wrong object`, `F: not lifted`, `F: rolled`.
- All models use one shared system-prompt template with OBSERVATION / ACTION / EXECUTION / RESPONSE FORMAT / ENVIRONMENT / TASK sections, where `{environment}` and `{instruction}` are filled per benchmark.
- The ENVIRONMENT sections fix camera frames and ending rules: LIBERO (agentview + wrist), RoboDojo/YAM (left_arm/right_arm frame, gripper orientation, head/left_wrist/right_wrist cameras), RoboLab (arm frame, gripper, over_shoulder + wrist cameras, time limit).
---
## Detailed per-trial results table
**Covers:** Appendix results table, p. 19 (Align blocks + General pickup, 30 trials per model)

Columns per model: Trial Result, Rounds, Context. `S` = success, `F: <reason>` = failure.

| Scene or object | Trial | Qwen3.8-27B (base) | Ours (LIBERO only) | Ours |
|---|---|---|---|---|
| Align blocks Scene 1 | 1 | F: unaligned, 12, 40.0k | F: unsafe, 20, 78.2k | S, 10, 54.8k |
|  | 2 | F: rounds, 25, 77.7k | S, 24, 57.8k | F: unaligned, 9, 34.5k |
| Align blocks Scene 2 | 1 | F: rounds, 25, 103.4k | F: 32k tokens, 10, 99.4k | S, 14, 47.1k |
|  | 2 | F: rounds, 25, 60.6k | F: rounds, 25, 106.0k | S, 8, 26.1k |
| Align blocks Scene 3 | 1 | F: rounds, 25, 69.6k | F: rounds, 25, 131.8k | S, 18, 80.0k |
|  | 2 | F: rounds, 25, 54.6k | F: rounds, 25, 72.0k | F: rounds, 25, 119.6k |
| Align blocks Scene 4 | 1 | F: rounds, 25, 72.1k | F: rounds, 25, 121.0k | F: unaligned, 8, 44.5k |
|  | 2 | F: rounds, 25, 176.4k | F: rounds, 25, 117.2k | S, 20, 72.0k |
| Align blocks Scene 5 | 1 | F: rounds, 25, 66.2k | F: rounds, 25, 136.8k | S, 13, 40.1k |
|  | 2 | F: rounds, 25, 141.8k | F: rounds, 25, 98.5k | F: unaligned, 11, 40.7k |
| General pickup: Air pump | 1 | F: toppled, 5, 17.6k | F: toppled, 6, 22.0k | F: toppled, 7, 28.9k |
|  | 2 | F: toppled, 3, 7.4k | F: toppled, 13, 33.4k | F: toppled, 6, 20.6k |
| General pickup: Brush | 1 | F: rounds, 25, 66.0k | F: unsafe, 19, 86.4k | F: rounds, 25, 107.5k |
|  | 2 | F: rounds, 25, 71.8k | F: rounds, 25, 126.2k | F: rounds, 25, 92.1k |
| General pickup: Dishwashing liquid | 1 | F: rounds, 25, 40.0k | F: 32k tokens, 15, 79.7k | F: rounds, 25, 108.3k |
|  | 2 | F: rounds, 25, 74.8k | F: 32k tokens, 17, 131.4k | S, 13, 33.8k |
| General pickup: Stapler | 1 | F: rounds, 25, 85.0k | F: wrong object, 10, 59.7k | S, 13, 52.5k |
|  | 2 | F: rounds, 25, 103.1k | F: rounds, 25, 93.4k | F: rounds, 25, 138.8k |
| General pickup: Remote control | 1 | F: rounds, 25, 100.0k | F: rounds, 25, 157.9k | S, 14, 48.9k |
|  | 2 | F: rounds, 25, 87.7k | S, 21, 76.5k | S, 7, 23.5k |
| General pickup: Rope | 1 | F: rounds, 25, 75.4k | S, 22, 135.7k | S, 9, 47.6k |
|  | 2 | F: rounds, 25, 38.4k | S, 7, 15.2k | S, 9, 25.6k |
| General pickup: Screw | 1 | F: rounds, 25, 46.6k | S, 13, 31.8k | S, 18, 82.3k |
|  | 2 | F: rounds, 25, 77.6k | S, 11, 33.4k | S, 24, 132.0k |
| General pickup: Spray can | 1 | F: toppled, 16, 51.9k | F: toppled, 6, 21.1k | F: rounds, 25, 129.4k |
|  | 2 | F: toppled, 15, 31.3k | F: toppled, 8, 21.5k | S, 8, 36.8k |
| General pickup: Tennis ball | 1 | F: rounds, 25, 60.8k | F: 32k tokens, 15, 141.1k | S, 22, 91.5k |
|  | 2 | F: rounds, 25, 90.3k | S, 19, 69.1k | F: rolled, 17, 81.9k |
| General pickup: Turtle plush toy | 1 | F: rounds, 25, 54.2k | F: not lifted, 11, 33.1k | S, 15, 28.2k |
|  | 2 | F: rounds, 25, 67.3k | F: not lifted, 10, 27.3k | S, 10, 23.6k |
| Successes |  | 0/30 | 7/30 | 18/30 |

## H. Prompts — shared system-prompt template
**Covers:** Section H, p. 20 (template with {environment} and {instruction})

Verbatim template (where `{environment}` and `{instruction}` stand for the benchmark's ENVIRONMENT section and the task instruction):

> "You are controlling a robot. Each turn you see the robot's current state and its camera images, and you respond with the next action."
> "## OBSERVATION"
> "The robot is made of named parts, and each part has named quantities you can set. Every turn begins with the current value of every such quantity, grouped by part, followed by the camera images:"
> "`{"<part>": {"<quantity>": <value>, ...}, ...}`"
> "Lengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing beyond these names is given about what each quantity corresponds to."
> "## ACTION"
> "The action changes the listed quantities by these amounts:"
> "`{"<part>": {"<quantity>": <change>, ...}, ...}`"
> "Write the change of every quantity; 0 leaves a quantity as it is."
> "## EXECUTION"
> "The action ends once every target is reached and the robot is at rest. If something keeps a target from being reached, the robot stops there and the action ends. Either way, you then receive the next observation."
> "## RESPONSE FORMAT"
> "End your response with exactly one fenced json block containing the action, and nothing after it:"
> "```json"
> "<action>"
> "```"
> "## ENVIRONMENT"
> "{environment}"
> "## TASK"
> "{instruction}"

## H. Prompts — LIBERO ENVIRONMENT section
**Covers:** Section H, p. 20 (LIBERO's two cameras)

Verbatim points:
- "agentview: a fixed camera; the robot's base is at the top of its image, +x points toward the bottom of the image and +y toward its left."
- "wrist: a camera on the gripper; with the gripper pointing straight down at yaw 0, +x points toward the top of its image and +y toward its right."
- "the episode ends by itself as soon as the task is done: while observations keep coming, the task is not done yet."

## H. Prompts — RoboDojo / real YAM ENVIRONMENT section
**Covers:** Section H, pp. 20–21 (frame, gripper orientation, cameras, ending, answer format)

Robot and frame:
- "left_arm and right_arm share one frame. The origin is midway between the two arms' bases, at the height they are mounted at; +x points forward, +y to the robot's left, +z up."
- "left_arm works on the +y side, right_arm on the −y side."

Gripper orientation:
- "Both grippers start pointing forward (roll −1.57, pitch 0, yaw 1.57)."
- "To grasp from above, first turn the gripper to point down: from the start, a roll change of +1.57 points it straight down."
- "Pointing down, yaw turns the gripper about the vertical: at yaw 1.57 its fingers sit on its left and right and pinch along y; at yaw 0 they sit in front and behind and pinch along x."

Cameras:
- "head: fixed above the robot, looking forward and down. Up in the image is +x (farther from the robot), left is +y."
- "left_wrist, right_wrist: one on each gripper, looking along its fingers, which show at the left and right edges of the image. With the gripper pointing straight down at yaw 1.57, up in the image is +x and left is +y."

Ending:
- "The episode ends by itself as soon as the task is done: while observations keep coming, the task is not done yet."
- "Unless the task is to end up holding something, it is done only once both arms are back near the values they started with."

Answer format:
- "Every action lists all four parts with every quantity; write 0 for whatever should not change. For example, this action only lowers the right gripper by 5 and closes it:"
- "```json"
- "`{"left_arm": {"x": 0, "y": 0, "z": 0, "roll": 0, "pitch": 0, "yaw": 0}, "right_arm": {"x": 0, "y": 0, "z": −5, "roll": 0, "pitch": 0, "yaw": 0}, "left_gripper": {"width": 0}, "right_gripper": {"width": −1}}`"
- "```"

## H. Prompts — RoboLab ENVIRONMENT section
**Covers:** Section H, p. 21 (arm frame, gripper, cameras, ending)

Robot and frame:
- "The arm's frame has its origin at the robot's base, at the height of the table top: +x points forward, +y to the robot's left, +z up."
- "The arm's position is the point between the gripper's finger pads, about 2 above the fingertips."

Gripper:
- "Pointing straight down is roll 3.14 (or −3.14) and pitch 0; pointing down, yaw turns the gripper about the vertical, and at yaw 0 its fingers pinch along y. Yaws 3.14 apart pinch alike, and the wrist turns a little less than half a turn either way from yaw 0: of two such yaws, turn to the one nearer 0."
- "Open, the fingers are about 8 cm apart. A close lasts until an open: when it left the fingers wide apart, closing again changes nothing. Closing also draws the gripper back a little along its axis, so the fingers close where they were."

Cameras:
- "over_shoulder: fixed on the robot's left, looking forward and down across the table; +x points toward the upper left of the image and +y toward its left."
- "wrist: on the gripper, behind the fingers and to their right, looking down past them; with the gripper pointing down at yaw 0, +x points toward the bottom of the image and +y toward its right, and the spot straight below the fingers lies right of the image centre, and above it while the gripper is high."

Ending:
- "The episode ends by itself as soon as the task is done."
- "The task has a time limit, and every action spends some of it."
