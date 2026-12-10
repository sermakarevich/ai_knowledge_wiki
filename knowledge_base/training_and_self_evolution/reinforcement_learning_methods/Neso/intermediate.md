> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning — Intermediate

## The problem

General language models can describe a pick-and-place task, but turning that description
into closed-loop robot control is a different skill. The policy must read the instruction,
ground it in RGB views and proprioceptive state, choose a small end-effector motion or
gripper command, then read the new observation and correct itself. Open robot datasets
for this exist, yet they depend on costly teleoperation and the resulting specialist
policies often break under modest visual, spatial, or linguistic shifts.

Neso asks whether an open-weight language model can learn this observe-reason-act loop
directly from its own simulated practice, without human demonstrations and without
handing execution to a frozen low-level policy. The closed-model precedent shows the
interface can work, but closed weights block post-training and self-hosted deployment,
while hierarchical designs that keep the language model frozen inherit the limits
of their perception and control modules.

Two engineering obstacles make naive reinforcement learning impractical here. First,
terminal-success-only rewards are sparse: a rollout that approaches, grasps, and lifts
an object but fumbles the final placement receives the same zero as a rollout that
never moved toward the object, so the learner gets almost no gradient about partial
progress or which turn helped. Second, rollouts are long-horizon and context-heavy:
every turn appends images, reasoning traces, tool calls, and feedback, so stalled
episodes burn memory, attention cost, and simulator time long after recovery has
become unlikely.

## Main ideas

1. **Progress-Guided Policy Optimization:** replace sparse outcome reward with verifiable
   physical progress computed from hidden simulator state across approaching, grasping,
   lifting, and placing, then use that progress both to enrich the trajectory reward
   and to correct per-turn credit, with net-gain accounting so repetitive
   approach-and-retreat or grasp-and-release cannot farm reward.

2. **Tree-Structured Curriculum Learning:** recursively decompose each full task into
   a prerequisite tree whose leaves are minimal skills such as grasping or placement,
   whose internal nodes are multi-skill objectives, and whose root is the complete task,
   then start training on leaves, unlock a parent only after its children show robust
   mastery across distinct initial states, and keep children active alongside the parent
   so composition is learned rather than assumed.

3. **Staged Annealing Strategy:** withdraw training support as competence matures,
   beginning with generous context and full dense turn-level supervision, then tightening
   the context budget and stopping stagnant rollouts early, and finally keeping short
   context while removing the turn-level shaping term and rewarding peak rather than
   final progress to allow freer discovery of effective strategies.

4. **Distillation and Continued Reinforcement Learning for a Compact Policy:** reuse
   verified successful rollouts from the large policy at no extra environment cost,
   filter them to clean interaction histories for supervised fine-tuning of a small
   backbone, then continue with on-policy reinforcement learning on full tasks so the
   compact model can run locally while retaining most capability.

## How it works

The rollout harness treats manipulation as a multi-turn tool-use dialogue. The policy
receives the task instruction, current RGB views, measured end-effector pose and gripper
state, and interaction history, reasons in text, and emits calls such as relative moves,
absolute moves, gripper open or close, or read-only observation queries. Every action
call returns a fresh observation, the simulator backend translates task-space commands
into smooth interpolated motion without built-in collision avoidance, and all reported
state values are measured rather than echoed, so the model must detect slip, missed
grasps, inverse-kinematics failures, and collisions from feedback.

Learning builds on Group Relative Policy Optimization without a learned value function.
For each instruction and start state the behavior policy samples a group of trajectories,
scores each trajectory by terminal success plus weighted physical progress plus a gated
efficiency bonus that rewards faster successes without rewarding fast failures, and
normalizes within the group to obtain a trajectory advantage broadcast to all its tokens.
A second turn-level term forms undiscounted Monte Carlo returns from per-turn progress
gains plus terminal success, normalizes across all pooled decision turns, and is added
with a weighting coefficient, so every reasoning and tool-call token in a turn inherits
both global trajectory quality and local downstream contribution.

The curriculum makes early exploration tractable. Training maintains a pool of eligible
nodes balanced across leaves and unlocked composites, rolls out groups per sampled node,
records group success rate, and counts a distinct initial-state sample as qualified only
when its success rate clears a threshold. A parent becomes eligible only after each child
accumulates enough distinct qualified samples, children remain eligible until a higher
retirement count to consolidate foundations while composition is practiced, and roots
stay permanently eligible once unlocked so late training shifts progressively toward
complete tasks with rule-generated, kinematics-verified starts disjoint from test.

Annealing controls cost and shaping bias across three stages for the large policy. The
first stage uses a wide context window with compaction and full turn-level correction to
establish manipulation and recovery behavior despite verbose early reasoning. The second
stage tightens the context to cut attention and cache overhead while keeping dense
supervision for rapid adaptation, and ends any rollout whose running maximum progress
fails to increase over a long stall window, which substantially improves throughput.
The third stage keeps short context, drops the turn-level correction to avoid exploiting
proxy-reward imperfections, and scores trajectory reward on peak rather than final
progress while retaining the success term, so a late mistake does not erase evidence of
a good approach. Successful large-policy rollouts are then curated for length, format
validity, regression behavior, and duplication into a distillation set that fits the
small-model context, used for supervised fine-tuning, followed by continued on-policy
learning on full-task instances to yield the deployable compact policy.

## Evidence

In-distribution post-training transforms near-zero backbones into capable manipulators:
Neso large reaches about seventy percent success on original LIBERO-Spatial tasks compared
with near zero for its backbone before training, while Neso small reaches just above
seventy percent compared with near zero for its own backbone, both far above an
open-weight language-model baseline at about six percent and approaching proprietary
performance with far fewer parameters, all within about one thousand H100-equivalent
GPU-hours of simulated post-training.

Robustness under perturbation separates Neso from demonstration-heavy specialists. On
the Spatial subsets of LIBERO-Plus and LIBERO-PRO, Neso large retains high-sixties
success compared with low-seventies on the original tasks, a drop of only a few points,
whereas one specialist drops by about nine points on Plus and about thirty points on
PRO compared with its own original-task score and another specialist drops by about
twenty-five points on Plus and about fifty points on PRO compared with its own
original-task score. On PRO-Spatial Neso large matches the stronger specialist at about
sixty-eight percent compared with sixty-eight percent, and beats the weaker specialist
by more than twenty points.

Zero-shot transfer to new objectives and scenes shows similar separation. On LIBERO-Goal
Neso large achieves around thirty percent on the Origin split compared with near zero
for its backbone, with mid-to-high twenties on the Plus and Pro splits compared with
the same near-zero backbone, retaining tight stability across perturbations. On
genuinely unseen LIBERO-Enhance tasks spanning new objects, new layouts, and visual
reasoning, Neso large achieves mid-sixties on Levels one and two compared with high
twenties to low thirties for the stronger specialist and zero for the weaker specialist,
and mid-thirties on Level three compared with low single digits for the stronger
specialist and zero for the weaker specialist, while also beating a strong open-weight
baseline at high forties on Levels one and two and low teens on Level three.

Cross-scenario and sim-to-real transfer is achieved despite training only on single-arm
MuJoCo LIBERO-Spatial manipulation. On RoboDojo with an unseen Isaac Sim simulator,
unseen environments, and a novel dual-arm embodiment, Neso large averages about
twenty-five percent success compared with under nine percent for its backbone, including
about sixty percent on general pick-up compared with under twenty-seven percent for its
backbone, while specialists score zero compared with their in-domain highs because the
action space is unaligned. Neso small lifts its backbone from zero to about nine percent
on general pick-up compared with zero before distillation and reinforcement learning,
averaging about three percent overall, weaker than the large policy but evidence that
distillation preserves transfer. On four unseen real-world OpenArm tasks Neso large
succeeds in twelve of forty trials for thirty percent overall compared with zero of
twenty for its backbone, with average progress near thirty-nine percent compared with
zero for its backbone, including fifty percent on bowl stacking compared with forty
percent for a proprietary agent, though its overall thirty percent trails fifty percent
for that proprietary agent over fewer episodes.

Tool extensibility and efficiency further support the engineering claim. Adding zero-shot
geometric plugins without retraining raises RoboDojo success on a shared subset from
about twelve percent on raw RGB compared with the same fixed checkpoint unaided to about
nineteen percent with RGB triangulation and about thirty-two percent with RGB-D grounding,
with process scores rising from mid-teens to high thirties in the same comparison, and
the combination of depth plus calibration remains near thirty-one percent. At inference
Neso small uses about twenty-one thousand tokens per trajectory compared with about
forty-two thousand for Neso large, driven by about two hundred tokens per step compared
with four hundred fifty and about twenty-five steps compared with forty-two, while a
proprietary baseline uses about forty-nine thousand tokens over thirty-five steps and
another open baseline uses about one hundred fifteen thousand tokens over fifty-one steps
in the same LIBERO-Spatial measurement. Training efficiency comes from learning on
partial-progress trajectories plus early termination of stalled rollouts, yielding more
signal-bearing trajectories per GPU-hour than sparse-reward baselines, with early
termination alone improving throughput by about fifty percent compared with no early
stopping. General capabilities are largely retained, with both variants within about
four points of their backbones on visual question answering compared with the same
backbones before robot post-training, within one point on instruction following in the
same comparison, and improving on coding by under one point at large scale and by over
seven points at small scale compared with their respective backbones.

## How to apply it

Treat Neso as a high-level closed-loop planner rather than a low-level servo. Give it a
clear language goal, calibrated multi-view RGB with measured proprioception, and a small
library of absolute and relative task-space moves plus discrete gripper commands, then
let it observe, reason, act, verify lift or placement visually, and replan instead of
scripting waypoints. Start new skills with the same curriculum intuition: practice
grasping and placement in isolation with varied starts before demanding full tasks, and
gate promotion on repeated success across distinct configurations rather than a single
lucky rollout.

Borrow the reward and budget tricks when training your own agent. Add a verifiable
progress measure from privileged simulation state so failures still teach, assign credit
to turns by downstream progress plus terminal outcome, enforce net-gain accounting so
oscillation cannot score, tighten context once basic competence appears, and kill
rollouts whose best progress has stalled for many turns. To deploy cheaply, log
successful large-policy episodes, filter for length, clean formatting, steady progress,
and state diversity, distill into a small backbone with supervised next-token training
on assistant outputs only, then run a short round of on-policy reinforcement learning
on full tasks. Add depth grounding or calibrated multi-view triangulation as zero-shot
plugins when grasp precision matters, keep collision avoidance in the policy or a lower
System 1 controller because the harness performs no automatic avoidance, and expect the
pattern to suit quasi-static pick-and-place and transfer to new robots and scenes rather
than fast contact-rich control without further sim-to-real work.
