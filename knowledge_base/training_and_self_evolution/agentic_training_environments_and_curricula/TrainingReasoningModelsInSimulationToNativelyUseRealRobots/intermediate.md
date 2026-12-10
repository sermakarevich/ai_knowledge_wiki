> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Training Reasoning Models in Simulation to Natively Use Real Robots — Intermediate
## The problem
General-purpose robot control is currently dominated by large proprietary
vision-language models, such as GPT-6 Astra and GPT-6.1 Sol from OpenAI,
which can look at a scene, reason about an instruction, and command a robot
with surprising reliability. Open-weight reasoning models, such as Qwen3.8-27B
from the Qwen Team, start far behind, succeeding in only about 1.6% of LIBERO
episodes, a widely used benchmark of simulated tabletop manipulation tasks.
The usual fix is to wrap the open model in a restrictive harness of skills,
segmentation models such as SAM 3, planners, and skill libraries, which shrinks
the action space to safe options but makes other tasks infeasible and must be
rebuilt for every new robot.
A second fix is supervised fine-tuning on demonstrations, as in the
vision-language-action model π0.5 from Physical Intelligence, which reaches
about 96.9% on LIBERO but memorizes the trained motion for each familiar scene.
When the goal changes or positions are swapped it repeats the old motion and
collapses, falling to 0.75% on a changed task in the same scene. Practitioners
need a way to keep the full expressiveness of a reasoning model, preserve its
language and world knowledge, and teach it to act on what it reads, without
collecting real-robot demonstrations.
The paper frames this as learning robot use the way computer use is now learned:
a computer-use agent observes a screenshot, reasons in a chain of thought, and
outputs a click the operating system executes, improving through reinforcement
learning on tasks with verifiable rewards. Robot use has the same structure of
observing, reasoning, and acting through a fixed interface, so the authors test
whether simulation-only reinforcement learning can turn an open reasoning model
into a native robot-use agent that runs unchanged on a real robot.
## Main ideas
1. **Robot-use agent protocol without a harness.** The model runs in repeated
rounds taking the instruction, a robot description of embodiment and workspace,
and the observation of camera frames plus arm state, then produces a chain of
thought followed by only the next end-effector pose. That pose is executed
outside the model by inverse kinematics, the conversion from hand position to
joint angles, plus the arm controller, before the next observation arrives.
Every round is appended to a growing context holding the instruction and all
earlier rounds, and the same loop runs in simulation and on the real robot.
2. **Robot-use reinforcement learning with binary simulator reward.** Training,
called RURL, maximizes a binary episode reward of 1 when the simulator reports
task completion and 0 otherwise, with no shaping and no demonstrations.
Advantages come from GRPO, a group-relative method comparing episodes that share
a task and initial state by subtracting the group mean and dividing by the group
deviation. Every generated token in an episode receives that episode's advantage,
gradients average over generated tokens, and all-success or all-fail groups are
discarded following the DAPO practice because they carry no signal.
3. **PEAR asynchronous long-horizon training engine.** PEAR, the Post-training
Engine for Agentic Robotics built on the veRL framework, trains on whole
multi-round episodes averaging about 94k tokens, 19.7 rounds, and dozens of
images. Rollouts and updates run fully asynchronously, so the rollout policy
lags one or two versions behind, corrected by score centering alone without PPO
clipping or truncated importance sampling. LMCache offloads prefix cache to CPU
for about 95% hit rates, with FSDP distributed training plus sequence
parallelism and gradient checkpointing, totalling about 50,000 H100-equivalent
GPU-hours.
4. **Sim-to-real curriculum from single-arm simulation to dual-arm reality.**
Training starts from Qwen3.8-27B on LIBERO Goal, Spatial, and Object, then all
four suites including longer-horizon LIBERO-Long, then two RoboDojo tasks on a
dual-arm robot in a different simulator. The final checkpoint Qwen3.8-27B-PEAR,
labelled Ours, is tested on unseen tasks, a new simulator and embodiment, the
RoboLab-120 tabletop benchmark, and a real dual-arm YAM with no real-robot data.
The intermediate Ours LIBERO only checkpoint isolates what each stage adds.
## How it works
Each episode starts with a system prompt, the instruction, and a detailed robot
description, then round-one camera views and arm state. The model reasons in
language, for instance that the gripper is above an eraser and should lower
until the fingers straddle it, then emits the next pose as position plus roll,
pitch, yaw, and gripper width. Inverse kinematics and the controller move the
arm there and stop, a new observation arrives, and history stays in context until
success, a 25-round real-robot limit, or a cap such as 32k reasoning tokens in
one round.
Learning uses 128 groups of 8 rollouts per step after filtering, optimized with
AdamW at learning rate 1e-6 with one update per step, token-mean loss, no KL or
entropy bonus, and sampling at temperature 1.0. Effort is fixed at xhigh long
reasoning throughout, with 256k maximum tokens on LIBERO and 160k on RoboDojo.
Steps 1 to 148 cover three LIBERO suites, 149 to 225 all four, then 115 steps on
RoboDojo pickup and align blocks, with LIBERO rendered on CPU and RoboDojo in
Isaac containers on separate nodes. Episodes shorten with competence, from about
119k tokens over 19.9 rounds to 82k over 18.5 rounds.
The interface is embodiment agnostic at the model level: the model only says
where the hand should go, while each robot's own kinematics and controller handle
how to get there. The same checkpoint can therefore move from LIBERO's single-arm
Franka to RoboDojo's dual-arm ARX to the real YAM, given a prompt describing the
new body and task. Invalid poses simply trigger a retry counted as a round, which
keeps execution safe without teaching simulator-specific control.
## Evidence & results
On LIBERO, over 2,000 episodes with 50 per each of 40 tasks, the policy rises
from about 2% to about 70% within 148 steps, reaching 64.0% overall, then 69.5%
at step 184 and 74.4% at step 225. That approaches GPT-6 Astra at 80.6% and
GPT-6.1 Sol at 76.2% at maximum effort and beats both at medium effort near
49%, while π0.5 holds 96.9% in distribution. By suite the model takes Spatial at
85.8% and Object at 97.0%, with Goal 61.4% and Long 53.2%.
Robustness separates reasoning from imitation. On observation-only LIBERO-Plus
perturbations both drop similarly, π0.5 by 11.2 points and ours by 12.2. On
LIBERO-Pro, which also changes goals and layouts, ours again loses about 12
points but π0.5 loses 43.6, turning its 22.5-point LIBERO lead into an 8.8-point
deficit. With a new-task instruction in the same scene, π0.5 falls to 0.75%
while ours holds 57.4%; with swapped positions, π0.5 falls to 20.8% while ours
holds 57.5%. The imitator repeats the trained motion, while RL teaches the model
to act on what it reads.
Transfer holds across simulators and bodies. Without Long training the model
reaches 39.0% on LIBERO-Long versus 0.4% base, rising to 53.2% once added. On
RoboDojo it reaches 39.9% pickup and 17.0% align versus 10.7% and 13.0% base,
then 71.2% and 78.8% after RoboDojo training. On RoboLab-120 over 1,200 episodes
the final model takes 37.3% versus 5.4% base, matching Cosmos3-Nano-Policy at
36.8% and beating π0.5 at 28.0%, DreamZero at 25.7%, and GR00T N1.6 at 7.2%. On
the real YAM over 30 trials it wins 18 versus 0 base and 7 LIBERO-only,
including drawing a line Starry Night and picking phenolphthalein for alkalinity.
Generality is retained: mean change minus 0.15 points over nine benchmarks
including AIME, GPQA, IFBench, LiveCodeBench, RealWorldQA, ERQA, MMMU and
MMMU-Pro, every interval including zero. Low effort cuts thought from 3.23k to
0.86k tokens per round but LIBERO falls to 21.9%, and 747 tokens per second on a
GB300 means about 4.3 seconds per xhigh round, so length buys the skill.
## How to apply it
Treat the robot as a fixed tool interface: observations are camera views plus
arm state and actions are next poses, with kinematics and the controller owning
execution and retries. Put effort into the prompt's embodiment and workspace
description, since harder tasks only succeed once that context is explicit, and
keep tasks verifiable so simulator success is a trustworthy reward. Train with
grouped rollouts from shared initial conditions, drop uninformative groups, and
add a second simulator or body before overfitting to one engine. Evaluate on new
instructions, swapped layouts, and an unseen robot from the start, since
in-distribution scores flatter imitation policies by tens of points. Budget for
long xhigh reasoning and 23k to 132k context tokens per real trial in BF16, and
use lower effort only where a drop from about 74% to 22% is acceptable.
## Limitations & open questions
The model is slow because no length penalty constrains thought, averaging 4.3
seconds per move and over half a minute at 32k tokens. The 27B base often lacks
embodiment knowledge, so success leans on detailed prompts, and it emits only
single poses rather than action chunks, leaving speed and accuracy partly to the
controller. Training covers just two simulators and stops after two RoboDojo
tasks on GPU limits, so scaling to more simulation, tasks, and a stronger base
remains open. Shorter reasoning without lost success, less prompt dependence,
reliable chunking, NVFP4 accuracy recovery for local GPUs, and placing robotics
data in pretraining rather than late fine-tuning are left to future work.
