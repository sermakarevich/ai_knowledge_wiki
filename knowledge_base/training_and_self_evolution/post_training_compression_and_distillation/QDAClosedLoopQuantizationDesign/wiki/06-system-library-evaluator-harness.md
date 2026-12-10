[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reducing Inside the Engine: The Evaluator and Harness
**In one sentence:** QDA's evaluator hooks vLLM's prompt log-probabilities inside workers and reduces distributions to Equation (6) terms in place so a score is 350–990× cheaper than a full evaluation, while the harness isolates the evaluator from the agent and schedules scores and builds on shared GPUs with 72% busy time.
## Key points
- The evaluator hooks vLLM's prompt log-probabilities inside its workers and reduces each full-vocabulary distribution to the terms of Equation (6) in place, so only running sums leave the engine.
- A KL score runs only the checkpoint on the final evaluation's kernels and is 350–990× cheaper than a full evaluation (App. C).
- The harness keeps reference traces and test benchmarks out of the agent's reach because the agent could otherwise lower KL without improving the model, for example by calibrating on the reference traces themselves (Lin et al., 2024b).
- The agent works in a sandbox with no GPU and no network except the model API, with a supervisor outside it checking and logging every tool call (App. E).
- The evaluator runs outside the sandbox from a read-only copy of its code; each scoring job reads a frozen copy of the checkpoint and returns nothing but KL values: overall KL, KL per domain, and KL on human-written text.
- Every file the agent can read is scanned for test items beforehand so no test problem can reach the agent through calibration data or prompts (App. C).
- Scheduling uses one priority queue holding the GPUs for the whole budget; KL scores go ahead of queued builds without stopping running ones, start a median of 5 s after the agent asks over 12 searches, and keep GPUs busy 72% of the time.
---
## Reducing inside the engine — the evaluator
**Covers:** in-engine KL reduction, Eq. (6) terms, 350–990× cheaper scoring

The evaluator hooks vLLM's prompt log-probabilities inside its workers and reduces each full-vocabulary distribution to the terms of Equation (6) in place, so only running sums leave the engine.

> "A score thus runs only the checkpoint, on the final evaluation's kernels, and is 350–990× cheaper than a full evaluation (App. C)."

## Harness: keeping evaluation honest and GPUs busy
**Covers:** §5.3 Harness intro

> "A search runs without human intervention, so the harness itself must keep the evaluation honest and the GPUs busy."

## Isolating the evaluator
**Covers:** §5.3 Isolating the evaluator, sandbox, read-only evaluator, KL outputs, test-leak scan

> "If the agent could read its evaluator, it could lower the KL without improving the model, for example by calibrating on the reference traces themselves (Lin et al., 2024b)."

- Reference traces and test benchmarks are kept out of the agent's reach.
- Agent sandbox: no GPU and no network except the model API; a supervisor outside it checks and logs every tool call (App. E).
- Evaluator runs outside the sandbox from a read-only copy of its code.
- Each scoring job reads a frozen copy of the checkpoint and returns nothing but KL values: the overall KL, the KL per domain and the KL on human-written text.
- Every file the agent can read is scanned for test items beforehand, so that no test problem can reach the agent through calibration data or prompts (App. C).

## Scheduling scores and builds on the same GPUs
**Covers:** §5.3 Scheduling, priority queue, 5 s median start, 72% busy

A search runs dozens of GPU jobs, from KL scores of a few minutes to builds of several hours, and the agent submits them one by one as it works. The agent waits for each KL score before its next step, but scores and builds run on the same GPUs.

- Since the agent has no GPU in its sandbox, the harness holds these GPUs for the whole budget and runs every job from one priority queue.
- A job states how many GPUs it needs, how long it expects to run and which jobs it waits for.
- The harness copies the job's script when the job is submitted, so the agent can keep editing its files while the job waits or runs, and it runs the job in a container on GPUs that no other job uses.
- KL scores go ahead of queued builds without stopping running ones, and no job starts if its expected duration runs past the deadline.
- Over the 12 searches, a KL score starts a median of 5 s after the agent asks, and jobs keep the GPUs busy 72% of the time.

## Note on chunk file contents
**Covers:** chunk file extent vs. plan.md scope

The chunk file also contains interleaved fragments of §6 / §6.1 / §6.2 and Table 2 (models, precisions, benchmarks, baselines, agents and budget, accuracy results), which per plan.md belong to chunk 07 (`07-evaluation-results.md`); they are not detailed here to avoid duplicating the neighbouring page.
