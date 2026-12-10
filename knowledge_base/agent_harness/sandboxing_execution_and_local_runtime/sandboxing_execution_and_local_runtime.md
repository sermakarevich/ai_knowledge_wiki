# Sandboxing, Execution and Local Runtime

Part of [[../agent_harness|agent_harness]] — Where agents run: sandboxes, live-forking containers, local runtimes, and infrastructure for long-horizon work.

## Papers

- [[TimeTravelContainerSandbox/summary]] — TimeTravelContainer live-forks a running container (processes, memory, filesystem) in 1–3s rootless on gVisor; clones chip-design sessions 84x faster with 70% less memory.
- [[NemoClawLocalAgent/summary]] — NVIDIA's local agent: 120B model + sandbox + messaging on local GPU with interactive policy approval.
- [[AgenticAIOnMacWithMLX/summary]] — Four-layer local agent stack for Mac (MLX → MLX-LM → MLX-LM Server → any OpenAI-compatible framework); Neural Accelerators, continuous batching, and Thunderbolt RDMA enable fully on-device agentic runs.- [[Kernel/summary]] — Managed cloud-browser infrastructure for AI agents; sandboxed Chromium with stealth, auth, and observability built in, billed per second; unikernel architecture claims ~5.8x faster, ~50% cheaper than Browserbase.
- [[LocalHarnessPersonalAgents/summary]] — Local scoreboard learns implicit preferences; cloud model handles only explicit instructions.
- [[LongCapHarness/summary]] — Harnessing beats post-training for long context: a harnessing agent builds executable capability primitives that lift Llama3-8B ~64 points at a fraction of training cost.
- [[UltraLongHorizonAgenticScience/summary]] — ML-Master 2.0: Hierarchical Cognitive Caching memory runs 24h Kaggle ML tasks at 56.4% medal rate.
- [[BuildingLongRunningAgenticAISystems/summary]] — GAN-inspired Generator-Evaluator-Planner harness for 5+ hour agent runs; live Playwright evaluation and pre-build contract negotiation eliminate self-evaluation blindness; harness complexity shrinks as models improve.

- [[Kernel/summary]] — Provides unikernel-based cloud Chromium for agents with stealth, CAPTCHA solving, session persistence, and observability, claiming 5.8x faster cold starts at half the hosted cost.
- [[Ax/summary]] — Orchestrates sandboxed agent workloads declaratively via Task, Workspace, Gateway, and Model manifests reconciled through Redis onto a Kubernetes-backed substrate.
- [[FlashLib/summary]] — Rewrites classical ML operators as GPU-native online primitives with adaptive dispatch and tolerance routing, beating cuML on 193 of 194 configs with up to 208x speedups.
