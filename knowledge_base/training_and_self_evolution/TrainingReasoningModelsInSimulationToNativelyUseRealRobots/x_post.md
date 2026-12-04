> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]
# Training Reasoning Models in Simulation to Natively Use Real Robots — X post
## Post
Interesting read on robots from MIT Han Lab, efficient-AI lab: sim-only RL taught an open model to run a real arm.
Sees cameras, reasons, moves one pose.
RL follows orders, copying demos repeats moves: new LIBERO sim task 57.4% vs 0.75%.
Drop demos for RL?

https://arxiv.org/pdf/2611.18562v1
## Long version
Interesting read on robots from MIT Han Lab, efficient-AI lab: sim-only RL taught an open model to run a real arm.
Sees cameras, reasons, moves one pose.
RL follows orders, copying demos repeats moves: new LIBERO sim task 57.4% vs 0.75%.
Drop demos for RL?

The method, robot-use RL on the PEAR training engine, starts from Qwen3.8-27B, an open model from the Qwen Team, rewarded only on task done in simulation: LIBERO, simulated tabletop tasks, 1.6% to 74.4%, near GPT-6 Astra, OpenAI frontier model, at 80.6%. The same checkpoint drove a real dual-arm YAM it never saw: 18 of 30 tries vs 0 before, general skills intact at -0.15 pts across 9 benchmarks.
Price is think-time, about 4.3 seconds a move, on a small 30-trial real test. Still, RL scale, not a bigger harness, looks like the lever now. What would you trust it to move first?

https://arxiv.org/pdf/2611.18562v1
## Reply
MIT Han Lab team (Tang et al.), arXiv Nov 2026.
## Media
none
## Why this angle
The source's core idea is that simulation-only RL can teach an open reasoning model to natively use a real robot, carried by the post's line "sim-only RL taught an open model to run a real arm". The take chosen is RL preserving instruction-following where demo-copying memorizes motions, because the expert rates the same-scene new-task split (57.4% vs 0.75%) the most convincing result. Sim-to-real (18/30) and frontier parity support it, while speed and small-N caveats set the price.
