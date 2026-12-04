> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# flyteorg/flyte — In Plain Language
## What is this about?
Flyte is an open-source system for running AI and data work reliably at large scale.
Think of it as a careful manager for machine-learning pipelines, models, and AI agents.
You write ordinary Python code, and Flyte takes care of running it somewhere safe and repeatable.
The current generation is called Flyte 2, which is now generally available.
The older Flyte 1 is still maintained on a separate branch for existing users.
Flyte is a Graduated project of the LF AI & Data Foundation, so it is neutral, mature open source.
Installing the basics is one command, `uv pip install flyte`, with a richer SDK in a companion repo.
A local terminal interface is available for a nicer development experience.
The production-grade hosted backend today lives on Union.ai.
The open Kubernetes-native backend is still arriving and its state is tracked in the docs.
A single unified binary can run all backend services together for simpler deploys.
There is also a bundled local development box with database and storage included.
In short: Python in, reliable results out, even when thousands of jobs run at once.
In plain terms: it is the difference between "it worked on my laptop" and "it works for everyone".
## Why does it matter?
AI work breaks easily when it moves from a laptop to a team or to production.
Steps get skipped, data changes silently, and machines run out of memory.
Nobody can reproduce a result from three weeks ago.
Flyte matters because it makes every run recorded, repeatable, and recoverable.
If a step already ran with the same inputs, Flyte can reuse the saved result instead of recomputing it.
That caching alone can save large compute bills on repeated experiments.
If a machine fails halfway, Flyte remembers what finished and can continue rather than starting over.
Teams also get one shared place to see runs, logs, versions, and who ran what.
That shared history ends arguments about which data or code produced a number.
It also helps newcomers rerun a colleague's work without tribal knowledge.
For organizations, it turns fragile notebooks into something closer to reliable infrastructure.
For regulated work, the audit trail is almost as valuable as the result itself.
## How does it work?
You describe work in pure Python using task environments and simple decorators.
A small task might double a number.
A larger workflow fans out many tasks in parallel and combines their answers.
A model-serving environment can wrap a web app so predictions are served over HTTP.
When you launch a run, the request is recorded in a central run store backed by a database.
The system creates a root action for the whole run, then queues smaller actions for each step.
An actions layer tracks each step as a Kubernetes object.
It supports watching for updates, aborting work, and signaling paused steps to continue.
A queue and state layer decides what runs next and streams live updates to watchers.
An executor operator watches those step objects and actually runs them using plug-in task types.
Different plug-ins know how to run containers, pods, Spark jobs, and remote calls.
A helper sidecar downloads inputs before your code runs and uploads outputs afterward.
Caching avoids duplicate work by keying results on inputs and versions.
A data proxy handles file uploads, downloads, offloaded inputs, and task logs.
Secrets stay in Kubernetes Secrets, with a cache that is invalidated on every write.
Long-lived apps run on autoscaling web infrastructure that can scale to zero when idle.
Scheduled jobs fire on a timetable with deterministic names so retries stay idempotent.
Every API contract is defined once and generated for Go, Python, Rust, and TypeScript.
Dashboards chart latency, throughput, and errors so operators can see health at a glance.
All of this can be installed on Kubernetes with Helm charts.
Or it can be tried locally as a bundled development box with one command.
## Where can this be used?
Training and scoring machine-learning models on a schedule or on demand.
Data pipelines that must run the same way every day with full history.
Serving a model as a web endpoint that scales up and down with traffic.
Running many experiments in parallel and comparing their outputs.
Event-driven workflows that react to new data or external signals.
Human-in-the-loop workflows where a step pauses until someone approves it.
Agentic AI systems where each agent step needs retries, memory, and observability.
Teams that need audit trails for regulated or high-stakes decisions.
Platform teams that want one runtime for data scientists, engineers, and agents.
Research groups that share expensive GPU work and must avoid duplicate runs.
Startups that want hosted production now and self-hosted control later.
Anyone who outgrew manual scripts and needs durable, shared execution.
## Conclusions & takeaways
Flyte treats reliability as the default, not an add-on.
Write Python, and the platform handles queuing, retries, caching, storage, and visibility.
Its design separates defining APIs, recording runs, queuing work, and executing work.
That separation is what lets it scale from a laptop to many teams and machines.
Caching and reservations prevent wasted compute.
Live watches and logs make debugging practical instead of guesswork.
Generated multi-language APIs keep clients and servers in agreement.
The trade-off is operational depth: many services, a database, object storage, and Kubernetes underneath.
Start locally or hosted, then adopt the full backend when scale and sharing demand it.
Evaluate it when reruns, costs, or missing history start hurting.
If you remember one idea, remember this: Flyte turns one-off runs into durable, reusable history.
## Jargon decoder
| Term | What it means in plain language |
|---|---|
| Orchestration | Deciding what runs, in what order, and what happens when something fails. |
| Pipeline / Workflow | A chain of steps where the output of one step feeds the next. |
| Task action | One tracked unit of work, like "run this function with these inputs". |
| Executor / Operator | The watcher that sees pending work and actually starts it on machines. |
| Cache reservation | A temporary "I am computing this" lock so two workers do not repeat the same job. |
| Object storage | A shared file locker for large inputs, outputs, and saved results. |
| Sidecar | A small helper container that fetches files before and uploads files after your code runs. |
| Kubernetes | A system for running many containers across many machines with self-healing. |
| Helm chart | A packaged recipe for installing software on Kubernetes. |
| Run store | The database of record: every run, step, event, and setting. |
