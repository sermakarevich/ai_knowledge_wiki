> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Cross-Platform Coordinates, Observation/Action Interface, and Localization Plugins
**In one sentence:** Because coordinate origins differ across platforms, the harness states the frame explicitly and uses absolute measured poses for observation/`move_to` versus entry-relative offsets for `move_by`, pairs measured proprioception with MCP multimodal images, executes via backend adapters without built-in collision avoidance, and adds zero-shot RGB-D grounding and RGB triangulation plugins plus slime/Ray training and verifiable progress computation.
## Key points
- `coordinate_system` states the frame explicitly because origins differ: LIBERO uses the robot mounting base and RoboDojo uses a shared scene frame.
- Within that frame, positions track the measured `grip_site` and orientations use fixed-axis XYZ Euler angles `[rx, ry, rz]` in degrees under the right-hand rule, applied sequentially around fixed X, Y, and Z axes.
- Observations and `move_to` use this absolute convention, whereas `move_by` applies a relative rotation matrix to the current orientation rather than adding Euler angles component-wise.
- Each observation pairs measured proprioceptive state (`eef_position` in meters, `eef_rotation_deg` in degrees, measured `gripper` opening in meters or backend-normalized units) with multimodal camera images; all state values are physical measurements rather than echoed commands, and gripper opening measures finger separation rather than grasp success.
- Every action tool (`init`, `move_by`, `move_to`, `set_gripper`) returns an updated observation, so separate `get_observation` calls are only needed to re-inspect the scene without acting; an environment adapter translates each action into the backend native frame and runs a multi-step controller sequence within one MCP call, with smooth trajectory interpolation and no built-in collision avoidance.
- On a shared 40-episode LIBERO subset, disabling depth plus calibration causes the sharpest collapse (RoboRSI: 12.5% to 0.0%; uni-robot-agent: 15.0% to 2.5%), while retaining calibrated multiview triangulation without depth preserves 10.0% success.
- Attaching either geometric plugin zero-shot to a fixed Neso-27B checkpoint on RoboDojo without retraining boosts success from 11.7% on raw RGB to 19.2% with RGB triangulation and 31.7% with RGB-D grounding.
- Rollout generation and policy optimization alternate synchronously on 32 NVIDIA H20 GPUs, and single-object pick-and-place progress uses stage weights 0.2, 0.2, 0.2, and 0.4 for approaching, grasping, lifting, and placing.
---
## Coordinate frame and pose convention
**Covers:** coordinate-origin paragraph opening the chunk

Because coordinate origins differ across platforms — LIBERO uses the robot mounting base and RoboDojo uses a shared scene frame — `coordinate_system` states the frame definition explicitly.

Within this frame:

- Positions track the measured `grip_site`.
- Orientations use fixed-axis XYZ Euler angles `[rx, ry, rz]` in degrees under the right-hand rule, with rotations applied sequentially around fixed X, Y, and Z axes.
- Observations and `move_to` use this absolute convention.
- `move_by` applies a relative rotation matrix to the current orientation rather than adding Euler angles component-wise.

The chunk also contains this JSON fragment:

> `"robot_base_positions_m": {"left": [0.0, 0.0, 0.0]}`

## Observation
**Covers:** Observation paragraph plus MCP multimodal format

Each observation pairs a measured proprioceptive state with multimodal camera images. The state contains the 3D end-effector position (`eef_position`, in meters), 3D fixed-axis XYZ Euler orientation (`eef_rotation_deg`, in degrees), and measured gripper opening (`gripper`, in meters or backend-normalized units).

The chunk states:

> "All state values are physical measurements rather than echoed commands, enabling the policy to detect discrepancies between requested and realized motion; similarly, gripper opening measures finger separation rather than grasp success."

In accordance with the MCP multimodal format, RGB frames (such as the external main view and wrist-mounted wrist view in LIBERO) are returned as separate image content blocks, while the text JSON block carries only the state and image metadata without Base64 pixel data. Thus, visual observations enter directly through the VLM's vision encoder.

Because every action tool (`init`, `move_by`, `move_to`, `set_gripper`) returns an updated observation, separate `get_observation` calls are only needed when re-inspecting the scene without acting.

The chunk labels the adjoining example:

> "Multimodal observation Discrete gripper command while holding current EEF pose."

![Observation interface example referenced on p. 26](images/source-p26-1.png)

![Observation interface example referenced on p. 27](images/source-p27-1.png)

The two figures above are the only `../images/*.png` files referenced by this chunk (`source-p26-1.png` and `source-p27-1.png`); they are embedded here as the defining observation/action interface examples the prose describes.

## Action
**Covers:** Action paragraph

The policy issues high-level task-space and gripper commands through `move_by`, `move_to`, and `set_gripper`.

- For `move_to`, the arguments specify the absolute target position and orientation directly in the declared reference frame.
- For `move_by`, the target pose is computed once at call entry from the current measured pose — adding the position offset to the entry position and applying the incremental rotation to the entry orientation — rather than accumulating increments step by step.
- In both cases, omitted pose fields keep their call-entry measured values, and active gripper targets remain unchanged.

An environment adapter translates each policy action into the backend's native coordinate frame and executes the corresponding multi-step controller sequence within a single MCP call. Depending on the backend, end-effector motion is realized through smooth trajectory interpolation, without built-in collision avoidance — so choosing collision-free intermediate waypoints remains the policy's responsibility.

For `set_gripper`, discrete `open` and `close` commands actuate the fingers while holding the current end-effector pose.

## Extensibility and geometric localization plugins
**Covers:** Section B.3 Extensibility, Tables 7–8, RGB-D grounding and RGB triangulation

Built atop Codex CLI [32], the harness inherits a modular extension mechanism based on _skills_ and _plugins_, decoupling optional capabilities and embodiment backends from the core agent loop. Specifically:

- _skills_ inject reusable procedural guidance and domain conventions into the agent context.
- _plugins_ package auxiliary callable tools together with their usage instructions and session lifecycle hooks.
- Dedicated MCP servers connect diverse robot embodiments or simulators behind a unified observation-and-control interface.

Leveraging this plugin mechanism, external tools are integrated at deployment to validate both the modular extensibility of the harness and the general tool-use capability retained by the post-trained model.

The authors ablate key modules across two representative tool-augmented harnesses — RoboRSI [47] and uni-robot-agent [55] — on a shared 40-episode LIBERO subset (Tables 7 and 8). The chunk's finding:

> "Across both harnesses, 3D spatial localization grounded in sensor and camera priors contributes substantially more than reusable skill libraries or standalone 2D perception: disabling depth and camera calibration causes the sharpest performance collapse even when detectors, segmentation models, or skills remain active, whereas retaining calibrated multiview triangulation without depth still preserves meaningful localization utility."

The stated conclusion is that scene-prior-assisted 3D localization — via RGB-D projection when depth is available, and calibrated multiview triangulation when only RGB views are present — is the most valuable tool extension for bridging 2D perception and 3D robot control.

Table 7: Component ablations on RoboRSI [47] (40 LIBERO episodes). Disabled modules are removed in direct and fallback calls; VLM pointing and primitive tools remain active.

| Removed | Success (%) | Delta (pp) |
|---|---|---:|
| None (reference) | 12.5 | Ref. |
| Depth + calibration | 0.0 | −12.5 |
| Detector (OWLv2) | 2.5 | −10.0 |
| Segmentation (SAM) | 5.0 | −7.5 |
| Detector + segmentation | 0.0 | −12.5 |
| Geometry + OWLv2 + SAM | 0.0 | −12.5 |

Table 8: Component ablations on uni-robot-agent [55] (40 LIBERO episodes). Removing depth retains multiview triangulation; also removing calibration leaves only primitive tools.

| Removed | Success (%) | Delta (pp) |
|---|---|---:|
| None (reference) | 15.0 | Ref. |
| Depth | 10.0 | −5.0 |
| Depth + calibration | 2.5 | −12.5 |
| Segmentation (SAM) | 7.5 | −7.5 |
| Reusable skill library | 10.0 | −5.0 |
| Segmentation + skill library | 7.5 | −7.5 |
| Geometry + SAM + skills | 5.0 | −10.0 |

Motivated by this finding, two plug-and-play geometric localization plugins are implemented, leaving target selection and motion decisions entirely to the policy:

**RGB-D grounding.** The RGB-D grounding plugin maps policy-selected image pixels in the main or wrist view to metric 3D surface coordinates in the robot-base frame using aligned depth and camera calibration. Following a two-step verify-then-confirm workflow, selecting a pixel first returns an annotated image and an enlarged local crop for visual verification; upon explicit confirmation, the plugin back-projects the depth measurement bound to that specific observation, preventing confirmation against stale or updated views.

**RGB triangulation.** Building on calibrated multiview localization in uni-robot-agent [55], the depth-free triangulation plugin estimates 3D surface points from cross-view correspondences between the main and wrist cameras. Correspondence selection is structured as a two-stage epipolar-guided interaction: selecting a point in the main view projects an epipolar search band onto the wrist view (accompanied by annotated local crops, with out-of-band picks rejected prior to triangulation). Candidate 3D points are accepted only if they pass parallax, positive-depth, and reprojection-consistency checks, while failed queries return bounded corrective or viewpoint-adjustment hints.

Zero-shot plugin result reported in the chunk:

> "Attaching either plugin zero-shot to a fixed Neso-27B checkpoint on RoboDojo without retraining substantially boosts task success from 11.7% on raw RGB to 19.2% with RGB triangulation and 31.7% with RGB-D grounding (Section 3, Table 4), confirming that targeted geometric localization plugins serve as effective plug-and-play enhancers."

## Implementation details: training framework and task progress
**Covers:** Sections C, C.1 Training framework, C.2 Task Progress Computation; C.3 header only

### C.1 Training framework

Built on slime [65], adapting its rollout and training interfaces to support multimodal robot trajectories and progress-supervised policy optimization. A Ray-based resource manager integrates simulation environments into the distributed pipeline by allocating environment slots across inference nodes and coordinating their lifecycles.

Each rollout executes in an independent worker process pairing an isolated agent session with a dedicated simulator subprocess, preventing CPU-intensive multimodal processing from blocking a shared event loop or stalling concurrent rollouts. Each environment further separates its policy-facing MCP frontend (exposing observations and control primitives) from an internal evaluation backend (computing task progress and training feedback), cleanly decoupling agent interaction from reward computation.

To balance inference workloads while preserving node locality and session affinity, a load-aware router combines session-based consistent hashing with active in-flight request counts — tracking only active model-generation requests and excluding episodes awaiting tool execution. Rollout generation and policy optimization alternate synchronously on 32 NVIDIA H20 GPUs.

### C.2 Task progress computation

Following Section 2, the evaluation backend computes verifiable task progress _ps_ = sum over _v_ in _V_ of _wv cv,s_ in [0, 1] from privileged simulator states (hidden from the policy) and sets _ps_ = 1 upon verified task completion.

On single-object pick-and-place branches, the four stages — approaching, grasping, lifting, and placing — carry weights of 0.2, 0.2, 0.2, and 0.4; for curriculum subtasks (e.g., picking or placement only), weights over the active subgraph are renormalized to sum to 1.

Each stage credit _cv,s_ in [0, 1] is computed as follows:

_(1) Approaching._ The distance is measured from the gripper reference point to an object-specific grasp region — for bowls, a circular ring along the wall positioned half a bowl height below the fitted rim (zero default tolerance, with a fallback scale of six times the fitted radius if initially within tolerance). This distance is normalized into a proximity score relative to the geometric tolerance and initial separation, and combined with wrist-camera target visibility and orientation alignment (15-degree tolerance, where applicable) in a normalized 3:1:1 ratio. Completion requires reaching the target region with valid visibility and orientation, encouraging visually grounded pre-grasp alignment.

_(2) Grasping._ Grasp establishment is evaluated continuously through simulator contact checks, assigning a binary credit for valid contact. Requiring physical contact predicates encourages grounded grasp acquisition rather than closing the gripper near the object.

_(3) Lifting._ The object's vertical displacement is measured relative to its initial reference height. A valid lift requires maintaining an active grasp, raising the object beyond _h_lift_ = 0.05 m (or a task-specific threshold), and breaking supporting contact with non-robot geometry to distinguish true lifting from pushing. Completion grants a retained binary milestone credit throughout subsequent transport and placement so that lowering the object does not erase prior progress.

_(4) Placing._ Geometric alignment to the destination is combined with task-specific contact conditions — for bowl-on-plate placement, measuring horizontal and vertical offsets with horizontal tolerance _epsilon_xy_ = 0.03 m and shaping scale _l_place_ = 0.15 m — and this offset is mapped to a smooth proximity score that doubles upon physical contact with the destination. Once the grasped object leaves its initial support, credit is measured as net gain over the initial layout so favorable starting configurations yield no unearned progress. Placement predicates are evaluated continuously: an inaccurate or crooked placement lowers the proximity score, and releasing while misaligned forfeits grasping credit without earning placement completion, causing a net progress drop that discourages off-center release.

### C.3 Reinforcement Learning Configurations

The chunk ends at the heading **C.3 Reinforcement Learning Configurations** with no further body present in this chunk; no claims from that section are included here.
