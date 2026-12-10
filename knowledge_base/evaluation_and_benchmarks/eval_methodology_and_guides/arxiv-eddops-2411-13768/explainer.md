> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture — In Plain Language

Think of this paper as an owner's manual for keeping AI agents reliable after they leave the lab.
It does not invent a new model — it describes a disciplined routine for testing, watching, and fixing agents continuously.

## What is this about?

This paper asks a simple question: how should we build and run AI agents you can actually trust?

An LLM agent is an AI system that takes a vague goal from a user ("plan my trip", "fix this bug"), makes a plan, calls tools, looks things up, and carries out several steps on its own. It is more than a chatbot: it is a whole pipeline of model, memory, tools, and guardrails working together.

The paper's answer is a method called EDDOps (Evaluation-Driven Development and Operations). The core idea: testing should not be a one-time exam before launch. It should be a permanent control system — like a dashboard plus a feedback loop — that watches the agent before and after deployment and turns what it learns into concrete fixes.

To ground this, the authors reviewed 161 sources (134 academic papers plus 27 practitioner reports) and found that most current testing is narrow, one-off, and disconnected from fixes. From that evidence they built two things: a step-by-step process model (what to do) and a reference architecture (how to wire it into the system).

## Why does it matter?

Because agents fail in ways that normal software tests do not catch. An agent can misunderstand the goal, drift off-task over a long workflow, call the wrong tool, leak private data, or produce a confident but wrong answer. These failures emerge from the whole system interacting over time — not from a single bad line of code.

The review shows how big the gap is:

- About 93% of academic studies only test before deployment, so problems that appear in real use go unseen.
- About 98% of academic evaluations use fixed, static test sets, even though the real world keeps changing.
- Over 90% report only a single overall score (like "85% pass rate"), which hides where exactly the agent breaks.
- About 71% treat evaluation as a checkpoint with no linked fix — the report is filed, nothing changes.
- About 88% rely on AI-only grading, which can miss reasoning errors, bias, and sensitive cases a human would catch.

Meanwhile the classic methods from normal software — TDD (write a test, then code) and BDD (check agreed-upon scenarios) — assume fixed requirements and yes/no answers. Agents have shifting goals, uncertain answers, and keep changing after launch, so those methods alone fall short.

## How does it work?

EDDOps runs as a loop with four steps, fed by two kinds of evaluation.

**Step 1 — Plan what to check.** Turn user goals and safety rules into a written, versioned evaluation plan. Decide what to measure, which situations matter most, and what "good enough" means (targets for accuracy, speed, cost, safety). High-risk areas get the most attention.

**Step 2 — Build the test collection.** Gather three kinds of test cases: standard benchmarks (pinned so results are comparable), expert-written cases for your domain, and synthetic cases generated for tricky or rare situations. Every case gets a clear grading rule, a label saying when it runs (offline baseline, regular online probe, or triggered by a warning signal), and tags saying which slice it belongs to (task type, user group, tool used).

**Step 3 — Evaluate in two places.** Offline evaluation runs the full suite in a controlled setting to set baselines: did the task succeed, was the answer exact, were the middle steps (plan, retrieved facts, tool calls) sound? Online evaluation watches the live system using real-world signals: completion rates, user satisfaction, escalation rates, latency, cost per task. Risky rollouts use safety controls like shadow mode (new version watches but does not act), canary releases (small share of traffic), feature flags, and kill switches. AI graders do the bulk work at scale; humans review the uncertain, sensitive, or high-stakes cases.

**Step 4 — Turn findings into fixes.** Each problem is mapped to a concrete change, aimed at the slice that failed. Prefer the smallest fix that works — adjust a prompt or routing rule before rebuilding architecture or retraining a model. Small, safe tweaks can apply at runtime within pre-approved limits; bigger changes go through the normal rebuild-and-retest path. Every change is recorded, linked back to the evidence that caused it, and re-tested before it counts as done. If safety claims change, the safety case is updated too.

Six design rules hold the whole thing together: cover the full lifecycle, look beyond single overall scores, test the whole system (not just the model), keep adding new targeted tests, always close the loop from finding to fix, and keep humans in charge of the risky calls.

## Where can this be used?

Anywhere an AI agent acts over multiple steps with real consequences:

- Customer-support agents: track resolution rates, escalation rates, and satisfaction per topic, and fix the topics that fail most.
- Coding and data assistants: check not just the final answer but the middle steps — the plan, the retrieved code, the tool calls.
- Regulated work (health, finance, legal): keep auditable evidence linking each test result to each change, and update the safety case when controls change.
- Multi-agent and tool-heavy workflows: catch coordination mistakes, wrong tool calls, and error chains that model-only tests miss.
- Operations teams (AgentOps): use live monitoring plus scheduled probes so drift, cost spikes, or new failure patterns trigger new tests automatically.

The pattern the paper recommends: keep one stable baseline suite you always run, add a small set of targeted adaptive checks tied to real changes, and let humans handle the cases where automation is uncertain.

## Conclusions & takeaways

- Treat evaluation as a permanent governing function, not a launch-day exam.
- Test the whole system in real conditions, not just the model on a fixed dataset.
- Report slice-by-slice results (which tasks, which users, which tools), not just one overall score.
- Run two loops: careful offline baselines plus live online monitoring with safe rollout controls.
- Every finding should produce a tracked fix, starting with the smallest change that works.
- Automate grading for scale, but escalate uncertain or high-stakes calls to humans — and keep calibrating the AI graders against human judgment.
- Keep every test result, test case, and safety argument versioned, so any change can be traced back to the evidence behind it.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| LLM agent | An AI system that plans and acts across several steps, using tools and memory to reach a goal |
| Evaluation | Checking what the agent did against clear criteria to judge whether it is acceptable |
| EDDOps | This paper's method: letting evaluation evidence drive both live tweaks and rebuilds |
| Offline evaluation | Testing in a controlled setting before deployment, to set baselines |
| Online evaluation | Watching the live system during real use, using operational signals |
| Process model | The step-by-step recipe: plan, build tests, evaluate, fix |
| Reference architecture | A blueprint showing which parts the system needs (monitoring, graders, evidence stores) and how they connect |
| AI judge (LLM-as-a-judge) | Using one AI model to grade another's work — fast and cheap, but needs human checks |
| Safety case | A written argument with evidence for why the system is safe enough to run |
| AgentOps | The operations practice of monitoring, managing, and updating live agents |
| Slice | A subgroup of tests or traffic (by task, user group, or tool) reported separately to pinpoint failures |
