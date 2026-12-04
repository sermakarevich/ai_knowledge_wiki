> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# FAME: QoS-aware Async Service Orchestration for Agentic Workflows — X post

## Post

Interesting read on agent serving from IBM Research Bangalore, suggesting agents as serverless steps pausing free while tools run.
Suspend agent AND orchestrator or savings leak; links not copies cut input tokens 33k to 5k.
Suspend at each wait by default?
https://arxiv.org/abs/2601.14735

## Long version

Interesting read on agent serving from IBM Research Bangalore, suggesting agents as serverless steps pausing free while tools run.
Suspend agent AND orchestrator or savings leak; links not copies cut input tokens 33k to 5k.
Suspend at each wait by default?

How it works: an agent run is split into small serverless roles, one per step (planning, acting, checking); memory of past steps lives outside the functions, and big tool outputs travel as storage links instead of pasted text. For long tools, e.g. code sandboxes running minutes to hours, agent and orchestrator checkpoint, sleep, and resume on callback, so cost follows resume operations, not wait time.
On long coding tasks sync orchestration timed out on 3 of 10 runs while this finished all 10; against Durable Functions it ran about 4x cheaper.
Caveat: one AWS region, two long workloads, fixed prompts. Still, the suspend-at-every-wait pattern ports to any bursty tool-heavy agent.
https://arxiv.org/abs/2601.14735

## Reply

Kollorath et al., IBM Research Bangalore with IISc Bangalore, 2026.

## Media

Figure 12 — per-iteration latency and cost for the Tabular-2022 MLZero run (sync Step Functions 7/10 finished, FAME 10/10).

## Why this angle

The paper's core idea is that agent runs should be serverless steps that suspend for free during tool waits, carried by the post's line "agents as serverless steps pausing free while tools run". The take (suspend agent AND orchestrator, both bridges) was chosen because the critical thinking marks it the genuinely new, portable insight over repackaged FaaS-wrapping and caching. The 33k-to-5k token cut was chosen because it is the strongly evidenced number with a clear mechanism (handles plus memory), over the pricing-shaped Durable Functions ratios.
